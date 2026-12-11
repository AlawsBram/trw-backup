"""A small, dependency-free PDF writer: one scanned image per page + an invisible OCR
text layer, so the combined PDF looks like the scans but is searchable/selectable.

Images: colour/grey pages are embedded as JPEG (DCTDecode, the bytes go in unchanged);
black-and-white pages as 1-bit Flate (a full A4 page is ~30-60 KB instead of ~400 KB).
Text: rendering mode 3 (invisible), Helvetica/WinAnsi, each OCR word-group placed at its
box and stretched with Tz to the box width so selection highlights line up with the ink.
"""
import datetime
import zlib
import numpy as np
import cv2

# Helvetica advance widths (1/1000 em) for ASCII 32..126, from the standard AFM
_HELV = [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278,
         556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556,
         1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778,
         667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556,
         333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556,
         556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584]

PAPER_PT = {"A4": (595.28, 841.89), "Letter": (612.0, 792.0), "Legal": (612.0, 1008.0),
            "A5": (419.53, 595.28)}


def text_width(s, size):
    w = 0
    for ch in s:
        o = ord(ch)
        w += _HELV[o - 32] if 32 <= o <= 126 else 556
    return w * size / 1000.0


def _esc(b):
    return b.replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")


def _pdf_date(dt=None):
    dt = dt or datetime.datetime.now()
    return dt.strftime("D:%Y%m%d%H%M%S")


class PDFWriter:
    def __init__(self):
        self.objs = []  # bytes bodies, index = obj number - 1

    def add(self, body):
        self.objs.append(body)
        return len(self.objs)

    def reserve(self):
        self.objs.append(None)
        return len(self.objs)

    def set(self, n, body):
        self.objs[n - 1] = body

    @staticmethod
    def stream(dict_entries, data):
        return b"<< " + dict_entries + b" /Length %d >>\nstream\n" % len(data) + data + b"\nendstream"

    def tobytes(self, root, info):
        out = bytearray(b"%PDF-1.5\n%\xe2\xe3\xcf\xd3\n")
        offs = []
        for i, body in enumerate(self.objs, 1):
            offs.append(len(out))
            out += b"%d 0 obj\n" % i + body + b"\nendobj\n"
        x = len(out)
        out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(self.objs) + 1)
        for o in offs:
            out += b"%010d 00000 n \n" % o
        out += b"trailer\n<< /Size %d /Root %d 0 R /Info %d 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (
            len(self.objs) + 1, root, info, x)
        return bytes(out)


def _image_object(img, quality=85):
    """Return (dict entries, data) for an XObject image."""
    if img.ndim == 2 and set(np.unique(img[::7, ::7]).tolist()) <= {0, 255}:
        h, w = img.shape
        bits = np.packbits((img > 127).astype(np.uint8), axis=1)  # 1 = white in DeviceGray
        data = zlib.compress(bits.tobytes(), 9)
        d = b"/Type /XObject /Subtype /Image /Width %d /Height %d /ColorSpace /DeviceGray " \
            b"/BitsPerComponent 1 /Filter /FlateDecode" % (w, h)
        return d, data
    h, w = img.shape[:2]
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, quality])
    cs = b"/DeviceGray" if img.ndim == 2 else b"/DeviceRGB"
    d = b"/Type /XObject /Subtype /Image /Width %d /Height %d /ColorSpace " % (w, h) + cs + \
        b" /BitsPerComponent 8 /Filter /DCTDecode"
    return d, buf.tobytes()


def page_size_pt(img_w, img_h, paper=None):
    """Fit the page onto its paper size if known (e.g. 'A4 portrait'), otherwise use the
    A4 long edge so every page prints at a sensible physical size."""
    name = (paper or "A4").split()[0]
    pw, ph = PAPER_PT.get(name, PAPER_PT["A4"])
    long_pt = max(pw, ph)
    if img_w >= img_h:
        return long_pt, long_pt * img_h / img_w
    return long_pt * img_w / img_h, long_pt


def write_pdf(path, pages, title="Scanned document", jpeg_quality=85):
    """pages: list of dicts {image: ndarray (BGR or gray), lines: OCR lines (optional),
    paper: 'A4 portrait' (optional)}. Returns the number of bytes written."""
    W = PDFWriter()
    catalog = W.reserve()
    pages_obj = W.reserve()
    font = W.add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    kids = []
    for pg in pages:
        img = pg["image"]
        h, w = img.shape[:2]
        pw, ph = page_size_pt(w, h, pg.get("paper"))
        sx, sy = pw / w, ph / h
        d, data = _image_object(img, jpeg_quality)
        im_obj = W.add(W.stream(d, data))
        content = [b"q %.3f 0 0 %.3f 0 0 cm /Im0 Do Q" % (pw, ph)]
        for ln in pg.get("lines") or []:
            for part in ln.get("parts") or [{"text": ln["text"], "bbox": ln["bbox"]}]:
                t = part["text"].strip()
                if not t:
                    continue
                x0, y0, x1, y1 = part["bbox"]
                size = max((y1 - y0) * sy * 0.82, 1.0)
                natural = text_width(t, size)
                tz = 100.0 * (x1 - x0) * sx / natural if natural > 0 else 100.0
                base = ph - y1 * sy + (y1 - y0) * sy * 0.18
                enc = _esc(t.encode("cp1252", "replace"))
                content.append(b"BT 3 Tr /F1 %.2f Tf %.2f Tz 1 0 0 1 %.2f %.2f Tm (" % (size, tz, x0 * sx, base)
                               + enc + b") Tj ET")
        cdata = zlib.compress(b"\n".join(content), 6)
        c_obj = W.add(W.stream(b"/Filter /FlateDecode", cdata))
        p = W.add(b"<< /Type /Page /Parent %d 0 R /MediaBox [0 0 %.2f %.2f] /Contents %d 0 R "
                  b"/Resources << /XObject << /Im0 %d 0 R >> /Font << /F1 %d 0 R >> >> >>"
                  % (pages_obj, pw, ph, c_obj, im_obj, font))
        kids.append(p)
    W.set(pages_obj, b"<< /Type /Pages /Kids [" + b" ".join(b"%d 0 R" % k for k in kids) +
          b"] /Count %d >>" % len(kids))
    W.set(catalog, b"<< /Type /Catalog /Pages %d 0 R >>" % pages_obj)
    info = W.add(b"<< /Title (" + _esc(title.encode("cp1252", "replace")) + b") /Producer (docscan) "
                 b"/Creator (docscan Smart Document Scanner) /CreationDate (" + _pdf_date().encode() + b") >>")
    data = W.tobytes(catalog, info)
    with open(path, "wb") as f:
        f.write(data)
    return len(data)
