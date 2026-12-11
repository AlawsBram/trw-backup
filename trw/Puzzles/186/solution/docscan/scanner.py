"""The whole pipeline in one call: detect -> order -> warp -> crop -> clean -> rotate."""
import numpy as np
import cv2
from .detect import detect_document
from .geometry import order_points, warp, trim_border, rotate90
from .enhance import enhance, text_orientation_score, to_gray

MIN_LONG = 1600   # upsample small pages so OCR sees ~20px x-heights
MAX_LONG = 2600


def flatten(image, quad):
    """Perspective-correct + crop. Resolution: what the camera saw, but at least MIN_LONG."""
    q = order_points(quad)
    flat, info = warp(image, q)
    long_side = max(flat.shape[:2])
    target = min(max(long_side, MIN_LONG), MAX_LONG)
    if target != long_side:
        w, h = info["width"], info["height"]
        f = target / float(long_side)
        first = info
        flat, info = warp(image, q, size=(int(round(w * f)), int(round(h * f))))
        info["ratio"], info["paper"] = first["ratio"], first["paper"]
    return trim_border(flat), info


def scan(image, quad=None, mode="gray", rotation=0, detection=None):
    """Return (clean_image, meta). rotation is clockwise degrees (multiple of 90)."""
    if quad is None:
        detection = detection or detect_document(image)
        quad = detection["quad"]
    flat, info = flatten(image, np.array(quad, np.float32))
    out = enhance(flat, mode)
    out = rotate90(out, int(rotation) // 90)
    meta = {"warp": {k: v for k, v in info.items() if k != "matrix"}, "mode": mode,
            "rotation": int(rotation) % 360, "quad": np.round(np.array(quad, float), 2).tolist(),
            "size": [int(out.shape[1]), int(out.shape[0])]}
    if detection is not None:
        meta["detection"] = {k: detection[k] for k in ("found", "score", "method", "refined")}
    return out, meta


def suggest_rotation(clean, ocr_probe=None):
    """Guess the clockwise rotation (0/90/180/270) that makes the text upright.

    Step 1 (cheap): row vs column ink-profile variance tells horizontal from vertical
    text lines -> candidates {0,180} or {90,270}.
    Step 2 (OCR): recognise a downscaled copy at both candidates WITHOUT the per-line
    angle classifier; upside-down text reads as low-confidence garbage, so the candidate
    with more confident characters wins. Returns (rotation, evidence)."""
    rv, cv = text_orientation_score(clean)
    cands = (0, 180) if rv >= cv else (90, 270)
    evidence = {"row_var": round(rv, 2), "col_var": round(cv, 2), "candidates": list(cands)}
    if ocr_probe is None:
        from . import ocr as ocr_mod
        ocr_probe = lambda im: ocr_mod.raw_boxes(im, use_cls=False)
    g = to_gray(clean)
    f = 1200.0 / max(g.shape)
    small = cv2.resize(g, (0, 0), fx=f, fy=f, interpolation=cv2.INTER_AREA) if f < 1 else g
    scores = {}
    for r in cands:
        boxes = ocr_probe(rotate90(small, r // 90))
        scores[r] = sum(b["conf"] ** 2 * len(b["text"]) for b in boxes)
    evidence["scores"] = {str(k): round(v, 1) for k, v in scores.items()}
    best = max(cands, key=lambda r: scores[r])
    return best, evidence
