"""True redaction: remove content, scrub the file, then prove it.

A redaction here is NOT a rectangle drawn on top. For every approved item
MuPDF's redaction engine deletes the glyphs from the page content stream,
blanks image pixels and removes covered vector art underneath; the black
box is painted only after the content is gone. The document is then
scrubbed (metadata, XMP, attachments, annotations, links, JavaScript,
form fields, thumbnails, hidden text, bookmarks) and re-written from scratch
with garbage collection so no earlier revision or orphaned object survives.
Finally the output is reopened and verified; if any check fails the export
is refused.
"""
import hashlib
import re

import pymupdf

from . import detect, textmap

CAT_COLOURS = {
    "Personal Information": (0.55, 0.42, 0.95),
    "Financial": (0.18, 0.72, 0.45),
    "Confidential": (0.95, 0.62, 0.15),
    "Legal": (0.25, 0.55, 0.95),
    "Custom": (0.93, 0.30, 0.55),
}


def _label(item, style):
    if style == "label":
        return "[%s]" % detect.TYPES.get(item["type"], (item["type"].upper(),))[0].upper()
    return None


def apply_to_doc(doc, items, style="black", pages=None, colour_by_category=False):
    """Add redaction annotations for items and APPLY them (content removal)."""
    by_page = {}
    for it in items:
        by_page.setdefault(it["page"], []).append(it)
    for pno, its in by_page.items():
        if pages is not None and pno not in pages:
            continue
        page = doc[pno]
        for it in its:
            fill = CAT_COLOURS.get(it["category"], (0, 0, 0)) if colour_by_category else ((1, 1, 1) if style == "white" else (0, 0, 0))
            for r in it["rects"]:
                rect = pymupdf.Rect(r)
                lab = _label(it, style)
                page.add_redact_annot(rect, text=lab if lab and rect.height >= 7 else None, fontname="helv",
                                      fontsize=min(7, rect.height * 0.7), fill=fill, text_color=(1, 1, 1),
                                      cross_out=False)
        page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_PIXELS,
                              graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
                              text=pymupdf.PDF_REDACT_TEXT_REMOVE)


def render(doc, pno, scale=1.5):
    return doc[pno].get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False).tobytes("png")


def preview_after(orig_bytes, items, pno, style="black", scale=1.5):
    doc = pymupdf.open(stream=orig_bytes, filetype="pdf")
    apply_to_doc(doc, [i for i in items if i["page"] == pno], style, pages={pno})
    png = render(doc, pno, scale)
    doc.close()
    return png


def preview_masked(orig_bytes, items, pno, scale=1.5):
    """'Before' view for confidential documents: every detection (any status)
    is genuinely removed and replaced by its category colour before the
    page is rasterised, so the browser never receives the sensitive values."""
    doc = pymupdf.open(stream=orig_bytes, filetype="pdf")
    apply_to_doc(doc, [i for i in items if i["page"] == pno], pages={pno}, colour_by_category=True)
    png = render(doc, pno, scale)
    doc.close()
    return png


def rasterize(doc, dpi=150):
    out = pymupdf.open()
    for page in doc:
        pix = page.get_pixmap(dpi=dpi, alpha=False)
        np_ = out.new_page(width=page.rect.width, height=page.rect.height)
        np_.insert_image(np_.rect, stream=pix.tobytes("png"))
    return out


def export(orig_bytes, items, opts):
    """Return (pdf_bytes, verification). opts: style, rasterize, remove_hidden,
    strip_annotations, strip_bookmarks."""
    doc = pymupdf.open(stream=orig_bytes, filetype="pdf")
    approved = [i for i in items if i["status"] == "approved"]
    apply_to_doc(doc, approved, opts.get("style", "black"))
    # strip everything that is not page content
    for page in doc:
        if opts.get("strip_annotations", True):
            for a in list(page.annots() or []):
                page.delete_annot(a)
        for w in list(page.widgets() or []):
            page.delete_widget(w)
        for ln in page.get_links():
            page.delete_link(ln)
    doc.scrub(attached_files=True, clean_pages=True, embedded_files=True,
              hidden_text=opts.get("remove_hidden", True), javascript=True, metadata=True,
              redactions=True, remove_links=True, reset_fields=True, reset_responses=True,
              thumbnails=True, xml_metadata=True)
    for name in list(doc.embfile_names()):
        doc.embfile_del(name)
    if opts.get("strip_bookmarks", True):
        doc.set_toc([])
    doc.set_metadata({k: "" for k in ("title", "author", "subject", "keywords", "creator", "producer",
                                       "creationDate", "modDate", "trapped")})
    doc.del_xml_metadata()
    if opts.get("rasterize"):
        r = rasterize(doc, opts.get("dpi", 150))
        doc.close()
        doc = r
        doc.set_metadata({k: "" for k in ("title", "author", "subject", "keywords", "creator", "producer",
                                           "creationDate", "modDate")})
    try:
        doc.subset_fonts()  # drop unused glyphs (incl. ones only the removed text used)
    except Exception:
        pass
    data = doc.tobytes(garbage=4, deflate=True, clean=True, no_new_id=True)
    doc.close()
    return data, verify(data, approved, items, opts)


LABEL_RE = re.compile(r"\[[A-Z0-9 /.\-]+\]")


def _norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def verify(data, approved, all_items, opts=None):
    """Reopen the exported bytes and prove the redaction actually happened."""
    doc = pymupdf.open(stream=data, filetype="pdf")
    checks = []

    def chk(key, label, ok, detail=""):
        checks.append({"key": key, "label": label, "ok": bool(ok), "detail": detail})

    # 1. nothing left inside any approved rectangle
    residual = 0
    pts = {}
    for it in approved:
        for r in it["rects"]:
            rect = pymupdf.Rect(r)
            inner = pymupdf.Rect(rect.x0 + 0.6, rect.y0 + 0.6, rect.x1 - 0.6, rect.y1 - 0.6)
            if it["page"] not in pts:
                pts[it["page"]] = textmap.PageText(doc[it["page"]])
            t = LABEL_RE.sub("", pts[it["page"]].chars_in_rect(tuple(inner)))
            if re.sub(r"\W", "", t):
                residual += 1
    chk("content", "Text removed from content layer", residual == 0,
        "%d approved region(s) checked, %d still contain text" % (sum(len(i["rects"]) for i in approved), residual))

    # 2. Ctrl+A / copy test: the full extractable text must not contain approved values
    full = _norm(" ".join(p.get_text() for p in doc))
    leaks, elsewhere = [], 0
    other_vals = {_norm(i["text"]) for i in all_items if i["status"] != "approved" and i.get("text")}
    for it in approved:
        v = _norm(it.get("text") or "")
        if len(re.sub(r"\W", "", v)) < 3 or it["type"] in ("area", "freehand"):
            continue
        if v in full:
            if v in other_vals:
                elsewhere += 1
            else:
                leaks.append(it["id"])
    chk("copy", "No hidden text remains (select-all / copy test)", not leaks,
        "%d value(s) checked; leaked: %s%s" % (len(approved), ", ".join(leaks) or "none",
                                                "; %d also occur in rejected/pending items" % elsewhere if elsewhere else ""))

    # 3. raw object scan (decompressed streams + strings) for literal values
    raw_hits = 0
    fontprog = set()
    for x in range(1, doc.xref_length()):
        for key in ("FontFile", "FontFile2", "FontFile3"):
            t, v = doc.xref_get_key(x, key)
            if t == "xref":
                fontprog.add(int(v.split()[0]))
    blobs = []
    for x in range(1, doc.xref_length()):
        try:
            if doc.xref_is_stream(x) and x not in fontprog:
                blobs.append(doc.xref_stream(x) or b"")
            blobs.append(doc.xref_object(x, compressed=False).encode("latin-1", "ignore"))
        except Exception:
            pass
    raw = b"\n".join(blobs).lower()  # font programs excluded: they hold glyph outlines, not document text
    for it in approved:
        v = (it.get("text") or "").strip().lower()
        if len(v) >= 5 and it["type"] not in ("area", "freehand") and _norm(v) not in other_vals:
            if v.encode("latin-1", "ignore") in raw or v.encode("utf-16-be", "ignore") in raw:
                raw_hits += 1
    chk("raw", "No literal values in raw PDF objects", raw_hits == 0, "%d hit(s) in %d objects (font programs skipped: %d)" % (raw_hits, len(blobs), len(fontprog)))

    # 4. traps: text under boxes / invisible text
    traps = 0
    for p in doc:
        ptx = textmap.PageText(p)
        for bb, why in detect.trap_regions(p):
            if LABEL_RE.sub("", ptx.chars_in_rect(tuple(bb))).strip(" ,.;:"):
                traps += 1
    chk("hidden", "No text under boxes or invisible text", traps == 0, "%d hidden-text region(s)" % traps)

    # 5. metadata
    md = {k: v for k, v in (doc.metadata or {}).items() if v and k not in ("format", "encryption")}
    xmp = doc.get_xml_metadata()
    chk("metadata", "Metadata removed", not md and not xmp,
        "info: %s; XMP: %s" % (", ".join(md) or "empty", "present" if xmp else "none"))

    # 6. other carriers
    annots = sum(len(list(p.annots() or [])) for p in doc)
    links = sum(len(p.get_links()) for p in doc)
    emb = doc.embfile_count()
    toc = len(doc.get_toc())
    js = sum(1 for x in range(1, doc.xref_length()) if "/JavaScript" in (doc.xref_object(x) or "") or "/JS " in (doc.xref_object(x) or ""))
    chk("carriers", "No annotations, attachments, links, scripts or bookmarks", not (annots or emb or links or js or toc),
        "annotations %d, attachments %d, links %d, scripts %d, bookmarks %d" % (annots, emb, links, js, toc))

    # 7. single revision (no incremental-update history with old content)
    eofs = data.count(b"%%EOF")
    chk("history", "Single clean revision (no recoverable edit history)", eofs == 1, "%d %%EOF marker(s)" % eofs)

    doc.close()
    ok = all(c["ok"] for c in checks)
    return {"ok": ok, "checks": checks, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
