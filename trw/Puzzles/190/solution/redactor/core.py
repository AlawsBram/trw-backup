"""Document sessions: review state, audit log, search, manual tools, export,
and temp-file lifecycle."""
import atexit
import datetime as dt
import hashlib
import os
import re
import secrets
import shutil
import tempfile
import threading
import time

import pymupdf

from . import detect, llm, redact, textmap

TMP_ROOT = tempfile.mkdtemp(prefix="redactai-")
TTL = int(os.environ.get("REDACT_TTL", "900"))  # idle seconds before a session is destroyed
HIGH_RISK = {"iban", "card", "national_id", "passport", "credential", "hidden_text", "dob", "account_number",
             "sort_code", "health"}

SESSIONS = {}
DOWNLOADS = {}  # token -> (path, filename, session id)
LOCK = threading.RLock()


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def secure_delete(path):
    """Overwrite then unlink (best effort on journaling/SSD filesystems)."""
    try:
        n = os.path.getsize(path)
        with open(path, "r+b") as f:
            f.write(b"\0" * n)
            f.flush()
            os.fsync(f.fileno())
        os.remove(path)
        return True
    except FileNotFoundError:
        return False


def mask(text, typ):
    n = len(text)
    return "%s ••••• (%d chars)" % (detect.TYPES.get(typ, (typ,))[0], n)


class Session:
    def __init__(self, data, name, confidential=False, settings=None):
        self.id = secrets.token_urlsafe(12)
        self.lock = threading.RLock()
        self.name = os.path.basename(name or "document.pdf")[:120]
        self.confidential = bool(confidential)
        self.dir = tempfile.mkdtemp(prefix="doc-", dir=TMP_ROOT)
        self.path = os.path.join(self.dir, "original.pdf")
        with open(self.path, "wb") as f:
            f.write(data)
        self.size = len(data)
        self.salt = secrets.token_bytes(16)
        self.items = {}
        self.audit = []
        self.counter = 0
        self.closed = False
        self.last = time.time()
        self.export_info = None
        self.preview_cache = {}
        self.settings = {"threshold": 0.90, "style": "black", "rasterize": False, "cloud_ai": False,
                         "auto_delete": True}
        self.settings.update(settings or {})
        if self.confidential:
            self.settings["cloud_ai"] = False
        self.log("Document uploaded", "%s (%.1f KB)%s" % (self.name, self.size / 1024,
                                                        ", marked CONFIDENTIAL" if self.confidential else ""))
        self._analyse()

    # ------------------------------------------------------------ helpers
    def data(self):
        if self.closed:
            raise PermissionError("original destroyed")
        with open(self.path, "rb") as f:
            return f.read()

    def log(self, event, detail="", actor="system"):
        self.audit.append({"t": now(), "event": event, "detail": detail, "actor": actor})

    def vhash(self, text):
        return hashlib.sha256(self.salt + text.encode()).hexdigest()[:12]

    def new_item(self, page, typ, text, rects, conf, sources, reasons, status=None, category=None, start=None, end=None):
        self.counter += 1
        iid = "d%d" % self.counter
        label, cat, auto = detect.TYPES.get(typ, (typ, "Custom", False))
        if status is None:
            status = "approved" if (auto and conf >= self.settings["threshold"]) else "pending"
        it = {"id": iid, "page": page, "type": typ, "label": label, "category": category or cat, "text": text,
              "rects": rects, "conf": round(conf, 3), "sources": sources, "reasons": reasons, "status": status,
              "start": start, "end": end, "hash": self.vhash(text or "")}
        self.items[iid] = it
        self.preview_cache.clear()
        return it

    def page_texts(self, doc):
        return [textmap.PageText(p) for p in doc]

    # ------------------------------------------------------------ analysis
    def _analyse(self):
        t0 = time.time()
        doc = pymupdf.open(stream=self.data(), filetype="pdf")
        self.pages = [{"w": p.rect.width, "h": p.rect.height} for p in doc]
        self.warnings = []
        md = {k: v for k, v in (doc.metadata or {}).items() if v and k not in ("format", "encryption")}
        if md:
            self.warnings.append("Metadata present: " + ", ".join(sorted(md)) + " (removed on export)")
        if doc.get_xml_metadata():
            self.warnings.append("XMP metadata packet present (removed on export)")
        if doc.embfile_count():
            self.warnings.append("%d embedded file attachment(s) (removed on export)" % doc.embfile_count())
        na = sum(len(list(p.annots() or [])) for p in doc)
        if na:
            self.warnings.append("%d annotation(s) / comment(s) (removed on export)" % na)
        if doc.get_toc():
            self.warnings.append("%d bookmark(s) that may contain names (removed on export)" % len(doc.get_toc()))
        use_llm = self.settings.get("cloud_ai") and not self.confidential and llm.available()[0]
        n_ai = 0
        for p in doc:
            pt = textmap.PageText(p)
            if not pt.text.strip():
                self.warnings.append("Page %d has no text layer (scanned image) - use area redaction or rasterised export" % (p.number + 1))
            extra = []
            if use_llm and pt.text.strip():
                try:
                    extra = [(*r, "claude") for r in llm.find_entities(pt.text)]
                    n_ai += len(extra)
                except Exception as e:  # network / auth problems must not break local analysis
                    self.warnings.append("Claude pass failed on page %d: %s" % (p.number + 1, type(e).__name__))
                    use_llm = False
            for d in detect.detect_page(p, pt, extra):
                self.new_item(p.number, d["type"], d["text"], d["rects"], d["conf"], d["sources"], d["reasons"],
                              start=d["start"], end=d["end"])
        doc.close()
        n = len(self.items)
        self.log("Scanning completed", "%d items detected in %.2fs (code rules + local NER%s)" %
                 (n, time.time() - t0, " + Claude" if use_llm else ""))
        auto = sum(1 for i in self.items.values() if i["status"] == "approved")
        self.log("Auto-approved", "%d high-confidence items (>= %d%%)" % (auto, self.settings["threshold"] * 100))
        for i in self.items.values():
            if i["type"] == "hidden_text":
                self.log("Hidden text found", "%s on page %d: %s [#%s]" % (i["id"], i["page"] + 1, i["reasons"][0], i["hash"]))

    # ------------------------------------------------------------ public views
    def item_view(self, it):
        v = {k: it[k] for k in ("id", "page", "type", "label", "category", "rects", "conf", "sources",
                                "reasons", "status", "hash")}
        v["text"] = mask(it["text"] or "", it["type"]) if self.confidential and it["type"] not in ("area", "freehand") else it["text"]
        if it["type"] in ("area", "freehand"):
            v["text"] = "%s region on page %d" % (it["label"], it["page"] + 1)
        return v

    def summary(self):
        its = list(self.items.values())
        cats = {c: 0 for c in detect.CATEGORIES}
        types = {}
        for i in its:
            cats[i["category"]] = cats.get(i["category"], 0) + 1
            types[i["label"]] = types.get(i["label"], 0) + 1
        high = [i for i in its if i["type"] in HIGH_RISK]
        high_pages = sorted({i["page"] + 1 for i in high})
        hidden = [i for i in its if i["type"] == "hidden_text"]
        pending = sum(1 for i in its if i["status"] == "pending")
        approved = sum(1 for i in its if i["status"] == "approved")
        top = sorted(types.items(), key=lambda x: -x[1])[:4]
        lines = ["The document contains %d potential sensitive item%s across %d page%s." %
                 (len(its), "" if len(its) == 1 else "s", len(self.pages), "" if len(self.pages) == 1 else "s")]
        if top:
            lines.append("Most common: " + ", ".join("%s (%d)" % t for t in top) + ".")
        if high:
            kinds = sorted({i["label"] for i in high})
            lines.append("High-risk items (%s) appear on page%s %s." % (", ".join(kinds[:5]), "" if len(high_pages) == 1 else "s",
                                                                      ", ".join(map(str, high_pages))))
        if hidden:
            lines.append("%d hidden-text item%s already look redacted or invisible but are still copyable - "
                         "a censor-bar tool would leak them." % (len(hidden), "" if len(hidden) == 1 else "s"))
        lines.append("%d approved for redaction, %d awaiting review." % (approved, pending))
        stats = {"categories": cats, "types": types, "high_risk_pages": high_pages, "hidden_text": len(hidden),
                 "pending": pending, "approved": approved, "pages": len(self.pages)}
        return {"text": " ".join(lines), "categories": cats, "stats": stats, "risk": "high" if high else ("medium" if its else "low")}

    def state(self):
        return {"id": self.id, "name": self.name, "size": self.size, "pages": self.pages, "confidential": self.confidential,
                "closed": self.closed, "settings": self.settings, "warnings": self.warnings,
                "items": [self.item_view(i) for i in sorted(self.items.values(), key=lambda x: (x["page"], x["rects"][0][1] if x["rects"] else 0, x["rects"][0][0] if x["rects"] else 0))],
                "summary": self.summary(), "audit": self.audit[-200:], "export": self.export_info,
                "llm": {"available": llm.available()[0], "detail": llm.available()[1]}}

    # ------------------------------------------------------------ actions
    def set_status(self, ids, status, actor="user"):
        changed = []
        for iid in ids:
            it = self.items.get(iid)
            if it and it["status"] != status and status in ("approved", "rejected", "pending"):
                it["status"] = status
                changed.append(it)
        if changed:
            self.preview_cache.clear()
            if len(changed) == 1:
                it = changed[0]
                self.log("Redaction %s" % status, "%s %s on page %d [#%s]" % (it["id"], it["label"], it["page"] + 1, it["hash"]), actor)
            else:
                self.log("%d redactions %s" % (len(changed), status), "bulk action", actor)
        return len(changed)

    def set_category(self, iid, cat):
        it = self.items.get(iid)
        if it and cat in detect.CATEGORIES:
            old, it["category"] = it["category"], cat
            self.log("Category changed", "%s: %s -> %s" % (iid, old, cat), "user")

    def search(self, query, regex=False, case=False, whole=False):
        if not query or len(query) > 300:
            return []
        flags = 0 if case else re.I
        pat = query if regex else re.escape(query)
        if whole:
            pat = r"\b(?:%s)\b" % pat
        try:
            rx = re.compile(pat, flags)
        except re.error as e:
            raise ValueError("bad pattern: %s" % e)
        doc = pymupdf.open(stream=self.data(), filetype="pdf")
        res = []
        for p in doc:
            pt = textmap.PageText(p)
            for m in rx.finditer(pt.text):
                if m.end() == m.start():
                    continue
                rects = pt.rects(m.start(), m.end())
                if not rects:
                    continue
                txt = re.sub(r"\s+", " ", m.group()).strip()
                covered = any(i["page"] == p.number and i["status"] == "approved" and i["start"] is not None
                              and i["start"] <= m.start() and i["end"] >= m.end() for i in self.items.values())
                a, b = max(0, m.start() - 30), min(len(pt.text), m.end() + 30)
                snip = re.sub(r"\s+", " ", pt.text[a:m.start()] + "[[" + m.group() + "]]" + pt.text[m.end():b])
                res.append({"page": p.number, "start": m.start(), "end": m.end(), "text": txt, "rects": rects,
                            "covered": covered,
                            "snippet": mask(txt, "search") if self.confidential else snip})
                if len(res) >= 500:
                    break
        doc.close()
        return res

    def add_search(self, query, regex=False, case=False, whole=False, category="Custom"):
        res = [r for r in self.search(query, regex, case, whole) if not r["covered"]]
        for r in res:
            self.new_item(r["page"], "search", r["text"], r["rects"], 1.0, ["search"], ["user search: %s" % ("regex" if regex else "text")],
                          status="approved", category=category, start=r["start"], end=r["end"])
        self.log("Search redaction added", "%d match(es) for a %s query (%s)" % (len(res), "regex" if regex else "text", category), "user")
        return len(res)

    def add_text_select(self, page, rect, category="Custom"):
        doc = pymupdf.open(stream=self.data(), filetype="pdf")
        pt = textmap.PageText(doc[page])
        doc.close()
        made = []
        for s, e in pt.ranges_in_rect(rect):
            txt = re.sub(r"\s+", " ", pt.text[s:e]).strip()
            if txt:
                made.append(self.new_item(page, "manual_text", txt, pt.rects(s, e), 1.0, ["manual"], ["selected by user"],
                                          status="approved", category=category, start=s, end=e))
        if made:
            self.log("Text redaction added", "%d selection(s) on page %d" % (len(made), page + 1), "user")
        return made

    def add_area(self, page, rect, category="Custom", kind="area", rects=None):
        x0, y0, x1, y1 = rect
        rect = [min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)]
        doc = pymupdf.open(stream=self.data(), filetype="pdf")
        pt = textmap.PageText(doc[page])
        doc.close()
        inside = "".join(pt.chars_in_rect(r) for r in (rects or [rect]))
        it = self.new_item(page, kind, re.sub(r"\s+", " ", inside).strip(), rects or [rect], 1.0, ["manual"],
                           ["%s drawn by user" % kind], status="approved", category=category)
        self.log("%s redaction added" % ("Rectangle" if kind == "area" else "Freehand"), "%s on page %d" % (it["id"], page + 1), "user")
        return it

    def add_freehand(self, page, points, width=10, category="Custom"):
        pts = [(float(x), float(y)) for x, y in points[:2000]]
        if len(pts) < 2:
            pts = pts * 2
        h = width / 2
        rects = []
        step = max(1, len(pts) // 300)
        pts = pts[::step] + [pts[-1]]
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            rects.append([round(min(ax, bx) - h, 2), round(min(ay, by) - h, 2), round(max(ax, bx) + h, 2), round(max(ay, by) + h, 2)])
        xs = [r[0] for r in rects] + [r[2] for r in rects]
        ys = [r[1] for r in rects] + [r[3] for r in rects]
        return self.add_area(page, [min(xs), min(ys), max(xs), max(ys)], category, "freehand", rects)

    def delete_item(self, iid):
        it = self.items.pop(iid, None)
        if it:
            self.preview_cache.clear()
            self.log("Redaction removed", "%s %s" % (iid, it["label"]), "user")

    def page_png(self, pno, mode, scale=1.5):
        key = (pno, mode, scale, self.settings["style"],
               tuple(sorted(i["id"] for i in self.items.values() if i["status"] == "approved" and i["page"] == pno)),
               len(self.items))
        if key in self.preview_cache:
            return self.preview_cache[key]
        items = [i for i in self.items.values() if i["page"] == pno]
        data = self.data()
        if mode == "after":
            png = redact.preview_after(data, [i for i in items if i["status"] == "approved"], pno, self.settings["style"], scale)
        elif self.confidential:
            png = redact.preview_masked(data, items, pno, scale)
        else:
            doc = pymupdf.open(stream=data, filetype="pdf")
            png = redact.render(doc, pno, scale)
            doc.close()
        if len(self.preview_cache) > 40:
            self.preview_cache.clear()
        self.preview_cache[key] = png
        return png

    def export(self):
        items = list(self.items.values())
        opts = {"style": self.settings["style"], "rasterize": self.settings["rasterize"]}
        out, ver = redact.export(self.data(), items, opts)
        approved = [i for i in items if i["status"] == "approved"]
        pending = sum(1 for i in items if i["status"] == "pending")
        info = {"ok": ver["ok"], "checks": ver["checks"], "sha256": ver["sha256"], "bytes": ver["bytes"],
                "approved": len(approved), "pending": pending, "at": now(), "token": None,
                "filename": "Redacted_" + re.sub(r"[^\w.\-]", "_", self.name)}
        if ver["ok"]:
            tok = secrets.token_urlsafe(16)
            path = os.path.join(self.dir, "export-%s.pdf" % tok[:8])
            with open(path, "wb") as f:
                f.write(out)
            with LOCK:
                DOWNLOADS[tok] = (path, info["filename"], self.id)
            info["token"] = tok
            self.log("Document exported", "%s - %d redactions applied, %d pending not applied, sha256 %s" %
                     (info["filename"], len(approved), pending, ver["sha256"][:16]))
        else:
            failed = [c["label"] for c in ver["checks"] if not c["ok"]]
            self.log("Export refused", "verification failed: " + "; ".join(failed))
        self.export_info = info
        return info

    def destroy_original(self, reason):
        if self.closed:
            return
        for fn in os.listdir(self.dir):
            secure_delete(os.path.join(self.dir, fn))
        shutil.rmtree(self.dir, ignore_errors=True)
        self.closed = True
        self.preview_cache.clear()
        for it in self.items.values():  # keep only what the audit report needs
            it["text"] = mask(it["text"] or "", it["type"])
        self.log("Original file destroyed", reason)

    def audit_pdf(self):
        doc = pymupdf.open()
        page = doc.new_page(width=595, height=842)
        y = [60]

        def line(t, size=9, bold=False, colour=(0, 0, 0)):
            if y[0] > 800:
                p2 = doc.new_page(width=595, height=842)
                y[0] = 60
                line.page = p2
            line.page.insert_text((50, y[0]), t[:120], fontsize=size, fontname="hebo" if bold else "helv", color=colour)
            y[0] += size + 5
        line.page = page
        s = self.summary()
        line("RedactAI - Redaction Audit Report", 16, True)
        line("Document: %s   Pages: %d   Confidential: %s" % (self.name, len(self.pages), "yes" if self.confidential else "no"))
        line("Generated: %s   Values are never printed; #hash = salted SHA-256 prefix." % now(), 8, colour=(.4, .4, .4))
        y[0] += 6
        line("Summary", 12, True)
        words = s["text"].split()
        cur = ""
        for w in words:
            if len(cur) + len(w) > 105:
                line(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        line(cur)
        y[0] += 6
        line("Detections", 12, True)
        for it in sorted(self.items.values(), key=lambda i: (i["page"], i["id"])):
            line("%-5s p%-3d %-18s %-21s %3d%%  %-9s %-14s #%s" % (it["id"], it["page"] + 1, it["label"][:18], it["category"][:21],
                                                         round(it["conf"] * 100), it["status"], "+".join(it["sources"])[:14], it["hash"]), 8)
        y[0] += 6
        if self.export_info:
            line("Export verification", 12, True)
            for c in self.export_info["checks"]:
                line("[%s] %s - %s" % ("PASS" if c["ok"] else "FAIL", c["label"], c["detail"]), 8,
                     colour=(0, .45, .2) if c["ok"] else (.8, 0, 0))
            line("Output sha256: %s" % self.export_info["sha256"], 8)
            y[0] += 6
        line("Event log", 12, True)
        for e in self.audit:
            line("%s  %-6s  %-28s %s" % (e["t"], e["actor"], e["event"][:28], e["detail"][:70]), 7.5)
        doc.set_metadata({})
        return doc.tobytes(garbage=4, deflate=True)


# ------------------------------------------------------------------ registry
def create(data, name, confidential=False, settings=None):
    s = Session(data, name, confidential, settings)
    with LOCK:
        SESSIONS[s.id] = s
    return s


def get(sid):
    with LOCK:
        s = SESSIONS.get(sid)
    if s:
        s.last = time.time()
    return s


def take_download(tok):
    with LOCK:
        return DOWNLOADS.pop(tok, None)


def remove(sid, reason="deleted by user"):
    with LOCK:
        s = SESSIONS.pop(sid, None)
        for t, v in list(DOWNLOADS.items()):
            if v[2] == sid:
                DOWNLOADS.pop(t)
    if s:
        s.destroy_original(reason)
    return s


def sweep():
    cutoff = time.time() - TTL
    for sid, s in list(SESSIONS.items()):
        if s.last < cutoff:
            remove(sid, "idle timeout (%ds)" % TTL)


def _sweeper():
    while True:
        time.sleep(30)
        try:
            sweep()
        except Exception:
            pass


def purge_stale():
    """Remove temp dirs left behind by a previous run that was killed hard."""
    n = 0
    base = os.path.dirname(TMP_ROOT)
    for d in os.listdir(base):
        full = os.path.join(base, d)
        if d.startswith("redactai-") and full != TMP_ROOT and os.path.isdir(full):
            try:
                if os.stat(full).st_uid != os.getuid():
                    continue
                for root, _, files in os.walk(full):
                    for f in files:
                        secure_delete(os.path.join(root, f))
                shutil.rmtree(full, ignore_errors=True)
                n += 1
            except OSError:
                pass
    return n


def start_sweeper():
    threading.Thread(target=_sweeper, daemon=True).start()


@atexit.register
def _cleanup():
    for sid in list(SESSIONS):
        remove(sid, "server shutdown")
    shutil.rmtree(TMP_ROOT, ignore_errors=True)
