"""Local OCR + layout reconstruction.

Engine: RapidOCR (PaddleOCR PP-OCR models converted to ONNX, shipped inside the pip wheel,
run by onnxruntime on the CPU). No network, no API key. If the `tesseract` binary and
pytesseract are installed, `engine='tesseract'` uses them instead.

OCR engines return *line boxes* in reading order only roughly. To get real multi-line /
multi-paragraph text we rebuild the layout ourselves:
  1. boxes whose vertical extents overlap >= 50% are the same visual line -> sort by x
  2. a vertical gap clearly larger than the normal line spacing starts a new paragraph
  3. a line starting well to the right of the left margin keeps its indent (code, lists)
"""
import threading
import time
import numpy as np

import re
_BULLET = re.compile(r"^[\u00b7\u2022\u2219\u25cf*.]\s+(?=\S)")  # OCR'd bullet dots -> one bullet
_engine = None
_lock = threading.Lock()


class OCRUnavailable(RuntimeError):
    pass


def _rapid():
    global _engine
    if _engine is None:
        try:
            from rapidocr_onnxruntime import RapidOCR
        except ImportError as e:  # pragma: no cover
            raise OCRUnavailable("rapidocr-onnxruntime is not installed (pip install -r requirements.txt)") from e
        _engine = RapidOCR()
    return _engine


def _tesseract_boxes(img):  # pragma: no cover - optional engine
    import pytesseract
    d = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
    groups = {}
    for i, t in enumerate(d["text"]):
        if not t.strip():
            continue
        key = (d["block_num"][i], d["par_num"][i], d["line_num"][i])
        x, y, w, h = d["left"][i], d["top"][i], d["width"][i], d["height"][i]
        g = groups.setdefault(key, {"words": [], "conf": [], "box": [x, y, x + w, y + h]})
        g["words"].append(t)
        g["conf"].append(max(float(d["conf"][i]), 0) / 100.0)
        b = g["box"]
        g["box"] = [min(b[0], x), min(b[1], y), max(b[2], x + w), max(b[3], y + h)]
    out = []
    for g in groups.values():
        x0, y0, x1, y1 = g["box"]
        out.append({"box": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], "text": " ".join(g["words"]),
                    "conf": float(np.mean(g["conf"]))})
    return out


def raw_boxes(img, engine="rapid", use_cls=True):
    """Run the OCR engine. Returns list of {box: 4 pts, text, conf}."""
    if engine == "tesseract":
        return _tesseract_boxes(img)
    eng = _rapid()
    with _lock:  # onnxruntime sessions are shared; keep calls serial
        res, _ = eng(img, use_cls=use_cls)
    out = []
    for box, text, conf in res or []:
        out.append({"box": [[float(x), float(y)] for x, y in box], "text": text, "conf": float(conf)})
    return out


def layout(boxes, para_gap=0.75):
    """Rebuild lines and paragraphs from OCR boxes. Returns (text, lines)."""
    items = []
    for b in boxes:
        p = np.array(b["box"], dtype=np.float64)
        x0, y0 = p.min(axis=0)
        x1, y1 = p.max(axis=0)
        if not b["text"].strip():
            continue
        items.append({"x0": x0, "y0": y0, "x1": x1, "y1": y1, "h": y1 - y0, "text": b["text"].strip(),
                      "conf": b["conf"], "box": b["box"]})
    if not items:
        return "", []
    items.sort(key=lambda r: (r["y0"] + r["y1"]) / 2)
    lines = []
    for it in items:
        placed = False
        for ln in lines[-3:]:  # only recent lines can share a row
            ov = min(ln["y1"], it["y1"]) - max(ln["y0"], it["y0"])
            if ov >= 0.5 * min(ln["y1"] - ln["y0"], it["h"]):
                ln["parts"].append(it)
                ln["y0"], ln["y1"] = min(ln["y0"], it["y0"]), max(ln["y1"], it["y1"])
                placed = True
                break
        if not placed:
            lines.append({"parts": [it], "y0": it["y0"], "y1": it["y1"]})
    lines.sort(key=lambda l: (l["y0"] + l["y1"]) / 2)
    heights = [l["y1"] - l["y0"] for l in lines]
    med_h = float(np.median(heights))
    left = float(np.percentile([min(p["x0"] for p in l["parts"]) for l in lines], 10))
    char_w = float(np.median([(p["x1"] - p["x0"]) / max(len(p["text"]), 1) for l in lines for p in l["parts"]]))
    out_lines, text_lines, prev = [], [], None
    for ln in lines:
        parts = sorted(ln["parts"], key=lambda p: p["x0"])
        s = parts[0]["text"]
        for a, b in zip(parts, parts[1:]):
            s += " " + b["text"]
        x0 = parts[0]["x0"]
        indent = int(round((x0 - left) / max(char_w, 1)))
        if prev is not None:
            gap = ln["y0"] - prev["y1"]
            if gap > para_gap * med_h:
                text_lines.append("")
        s = _BULLET.sub("\u2022 ", s)
        lead = " " * min(indent, 12) if indent >= 4 else ""
        text_lines.append(lead + s)
        conf = sum(p["conf"] * len(p["text"]) for p in parts) / max(sum(len(p["text"]) for p in parts), 1)
        x1 = max(p["x1"] for p in parts)
        out_lines.append({"text": s, "conf": round(conf, 4), "indent": indent,
                          "bbox": [round(x0, 1), round(ln["y0"], 1), round(x1, 1), round(ln["y1"], 1)],
                          "parts": [{"text": p["text"], "bbox": [round(p["x0"], 1), round(p["y0"], 1),
                                                                 round(p["x1"], 1), round(p["y1"], 1)]}
                                    for p in parts]})
        prev = ln
    return "\n".join(text_lines), out_lines


def recognize(img, engine="rapid", use_cls=True):
    """OCR a cleaned page. Returns dict(text, lines, confidence, chars, seconds, engine)."""
    t = time.time()
    boxes = raw_boxes(img, engine=engine, use_cls=use_cls)
    text, lines = layout(boxes)
    n = sum(len(b["text"]) for b in boxes)
    conf = sum(b["conf"] * len(b["text"]) for b in boxes) / n if n else 0.0
    return {"text": text, "lines": lines, "confidence": round(conf, 4), "chars": n,
            "seconds": round(time.time() - t, 2), "engine": engine}


def words(text):
    import re
    return re.findall(r"[A-Za-z0-9]+", text.lower())


def word_recall(truth, got):
    """Share of ground-truth words found (multiset) - used by the tests and the benchmark."""
    from collections import Counter
    t, g = Counter(words(truth)), Counter(words(got))
    tot = sum(t.values())
    return sum(min(c, g[w]) for w, c in t.items()) / tot if tot else 1.0
