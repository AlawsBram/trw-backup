"""A scanning session: an ordered list of pages, persisted to a folder.

    <session dir>/
      session.json            manifest (order, corners, rotation, mode, OCR text + boxes)
      originals/p001.jpg      the untouched input photo/frame (so corners can be re-edited)
      pages/page_01.png       cleaned scans          (written by export / save_image)
      text/page_01.txt        OCR text per page
      document.txt            all pages, with ==== Page N ==== separators
      document.pdf            all pages combined, searchable (invisible OCR text layer)

Every edit (corners, rotation, mode) re-renders from the original, so nothing degrades
however many times a page is adjusted. OCR results are dropped when the pixels change.
"""
import json
import os
import shutil
import threading
import time
import uuid
import numpy as np
import cv2

from . import ocr as ocr_mod
from .detect import detect_document
from .enhance import MODES, enhance_bw
from .geometry import rotate90
from .pdf import write_pdf
from . import scanner


def _now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


class Page:
    FIELDS = ("id", "name", "source", "quad", "detection", "rotation", "mode", "added",
              "ocr", "created", "warp", "suggested_rotation", "src_size")

    def __init__(self, **kw):
        self.id = kw.get("id") or uuid.uuid4().hex[:8]
        self.name = kw.get("name") or "page"
        self.source = kw.get("source")
        self.quad = kw.get("quad")
        self.detection = kw.get("detection")
        self.rotation = int(kw.get("rotation") or 0) % 360
        self.mode = kw.get("mode") or "gray"
        self.added = bool(kw.get("added"))
        self.ocr = kw.get("ocr")
        self.created = kw.get("created") or _now()
        self.warp = kw.get("warp")
        self.suggested_rotation = kw.get("suggested_rotation")
        self.src_size = kw.get("src_size")
        self._flat = None      # perspective-corrected, before cleaning/rotation (cache)
        self._clean = None     # final image (cache)
        self.version = 0       # bumps whenever the output pixels change (cache-busting)

    def to_json(self, full=False):
        d = {k: getattr(self, k) for k in self.FIELDS}
        if not full and d["ocr"]:
            d["ocr"] = {k: v for k, v in d["ocr"].items() if k != "lines"}
        d["version"] = self.version
        return d


class Session:
    def __init__(self, root, ocr_engine="rapid"):
        self.root = os.path.abspath(root)
        self.ocr_engine = ocr_engine
        self.pages = []
        self.lock = threading.RLock()
        for sub in ("originals", "pages", "text"):
            os.makedirs(os.path.join(self.root, sub), exist_ok=True)
        self._load()

    # ---------- persistence ----------
    @property
    def manifest(self):
        return os.path.join(self.root, "session.json")

    def _load(self):
        if os.path.exists(self.manifest):
            with open(self.manifest) as f:
                data = json.load(f)
            self.pages = [Page(**p) for p in data.get("pages", [])
                          if p.get("source") and os.path.exists(os.path.join(self.root, p["source"]))]

    def save(self):
        with self.lock:
            data = {"saved": _now(), "pages": [p.to_json(full=True) for p in self.pages]}
            tmp = self.manifest + ".tmp"
            with open(tmp, "w") as f:
                json.dump(data, f, indent=1)
            os.replace(tmp, self.manifest)

    # ---------- pages ----------
    def get(self, pid):
        for p in self.pages:
            if p.id == pid:
                return p
        raise KeyError(pid)

    def added_pages(self):
        return [p for p in self.pages if p.added]

    def original(self, page):
        img = cv2.imread(os.path.join(self.root, page.source), cv2.IMREAD_COLOR)
        if img is None:
            raise IOError("cannot read " + page.source)
        return img

    def add_image(self, img, name="page", mode="gray", added=False, quad=None, detection=None):
        """Store an input image, detect the page, render the scan. Returns the Page."""
        if img is None or img.size == 0:
            raise ValueError("empty image")
        if img.ndim == 2:
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        elif img.shape[2] == 4:
            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        with self.lock:
            p = Page(name=os.path.splitext(os.path.basename(name))[0][:60] or "page", mode=mode, added=added)
            p.source = "originals/%s.jpg" % p.id
            p.src_size = [int(img.shape[1]), int(img.shape[0])]
            cv2.imwrite(os.path.join(self.root, p.source), img, [cv2.IMWRITE_JPEG_QUALITY, 95])
            if quad is None:
                det = detection or detect_document(img)
                p.detection = {k: det[k] for k in ("found", "score", "method", "refined")}
                p.quad = det["quad"]
            else:
                p.quad = scanner.order_points(np.asarray(quad, float).reshape(4, 2)).astype(float).round(2).tolist()
                p.detection = detection or {"found": True, "score": None, "method": "manual", "refined": False}
            self.pages.append(p)
            self._render(p, img)
            self.save()
            return p

    def _render(self, p, img=None):
        if p._flat is None:
            img = img if img is not None else self.original(p)
            p._flat, info = scanner.flatten(img, np.array(p.quad, np.float32))
            p.warp = {k: v for k, v in info.items() if k != "matrix"}
        p._clean = rotate90(scanner.enhance(p._flat, p.mode), p.rotation // 90)
        p.version += 1
        return p._clean

    def clean(self, p):
        return p._clean if p._clean is not None else self._render(p)

    def flat(self, p):
        if p._flat is None:
            self._render(p)
        return p._flat

    def update(self, pid, quad=None, rotation=None, mode=None, rotate_by=None):
        with self.lock:
            p = self.get(pid)
            changed = False
            if quad is not None:
                q = np.asarray(quad, float).reshape(4, 2)
                p.quad = scanner.order_points(q).tolist()
                p.detection = dict(p.detection or {}, method="manual")
                p._flat = None
                changed = True
            if mode is not None and mode != p.mode:
                if mode not in MODES:
                    raise ValueError("mode must be one of " + ", ".join(MODES))
                p.mode = mode
                changed = True
            if rotate_by is not None:
                rotation = (p.rotation + int(rotate_by)) % 360
            if rotation is not None and int(rotation) % 360 != p.rotation:
                if int(rotation) % 90:
                    raise ValueError("rotation must be a multiple of 90")
                p.rotation = int(rotation) % 360
                changed = True
            if changed:
                geometry_changed = quad is not None or rotation is not None
                if geometry_changed:
                    p.ocr = None  # boxes/text no longer match the pixels
                self._render(p)
                self.save()
            return p

    def auto_orient(self, pid):
        with self.lock:
            p = self.get(pid)
            base = rotate90(enhance_bw(self.flat(p)), 0)
        rot, ev = scanner.suggest_rotation(base)
        p.suggested_rotation = {"rotation": rot, **ev}
        self.update(pid, rotation=rot)
        return p, ev

    def ocr_input(self, p):
        """OCR always reads the B&W rendition at the page's rotation: in the benchmark it
        gives the best word recall whatever display mode the user picked."""
        return rotate90(enhance_bw(self.flat(p)), p.rotation // 90)

    def run_ocr(self, pid, force=False):
        p = self.get(pid)
        if p.ocr and not force:
            return p
        res = ocr_mod.recognize(self.ocr_input(p), engine=self.ocr_engine)
        with self.lock:
            p.ocr = res
            self.save()
        return p

    def set_added(self, pid, added=True):
        with self.lock:
            p = self.get(pid)
            p.added = added
            self.save()
            return p

    def remove(self, pid):
        with self.lock:
            p = self.get(pid)
            self.pages.remove(p)
            try:
                os.remove(os.path.join(self.root, p.source))
            except OSError:
                pass
            self.save()

    def reorder(self, ids):
        with self.lock:
            by = {p.id: p for p in self.pages}
            if set(ids) - set(by):
                raise KeyError("unknown page id")
            rest = [p for p in self.pages if p.id not in ids]
            self.pages = [by[i] for i in ids] + rest
            self.save()

    def clear(self):
        with self.lock:
            for p in list(self.pages):
                self.remove(p.id)
            for sub in ("pages", "text"):
                shutil.rmtree(os.path.join(self.root, sub), ignore_errors=True)
                os.makedirs(os.path.join(self.root, sub), exist_ok=True)
            for fn in ("document.pdf", "document.txt"):
                try:
                    os.remove(os.path.join(self.root, fn))
                except OSError:
                    pass
            self.save()

    # ---------- outputs ----------
    def save_image(self, pid, path=None):
        p = self.get(pid)
        idx = self.added_pages().index(p) + 1 if p in self.added_pages() else len(self.added_pages()) + 1
        path = path or os.path.join(self.root, "pages", "page_%02d.png" % idx)
        cv2.imwrite(path, self.clean(p))
        return path

    def document_text(self, pages=None):
        pages = pages if pages is not None else self.added_pages()
        parts = []
        for i, p in enumerate(pages, 1):
            parts.append("==== Page %d (%s) ====\n%s\n" % (i, p.name, (p.ocr or {}).get("text", "").rstrip()))
        return "\n".join(parts)

    def export(self, title="Scanned document", ocr=True, pdf_name="document.pdf"):
        """Write every added page's image + text, document.txt and the combined PDF."""
        pages = self.added_pages()
        if not pages:
            raise ValueError("no pages in the session - add a page first")
        if ocr:
            for p in pages:
                self.run_ocr(p.id)
        written = {"images": [], "texts": []}
        for sub in ("pages", "text"):
            for fn in os.listdir(os.path.join(self.root, sub)):
                os.remove(os.path.join(self.root, sub, fn))
        for i, p in enumerate(pages, 1):
            ip = os.path.join(self.root, "pages", "page_%02d.png" % i)
            cv2.imwrite(ip, self.clean(p))
            written["images"].append(ip)
            tp = os.path.join(self.root, "text", "page_%02d.txt" % i)
            with open(tp, "w", encoding="utf-8") as f:
                f.write((p.ocr or {}).get("text", ""))
            written["texts"].append(tp)
        dp = os.path.join(self.root, "document.txt")
        with open(dp, "w", encoding="utf-8") as f:
            f.write(self.document_text(pages))
        written["text"] = dp
        pp = os.path.join(self.root, pdf_name)
        size = write_pdf(pp, [{"image": self.clean(p), "lines": (p.ocr or {}).get("lines"),
                               "paper": (p.warp or {}).get("paper")} for p in pages], title=title)
        written["pdf"] = pp
        written["pdf_bytes"] = size
        written["pages"] = len(pages)
        return written
