"""Find the page in a photo: contour candidates -> 4 corners -> scored -> sub-pixel refined.

Why several candidate maps: one edge detector is never enough. A white page on a dark desk
is trivial for Canny, but a white page on a light table has weak edges while still being
*brighter and less saturated* than the table, and a page with a shadow over one side breaks
global thresholds. So we generate contours from 3 maps and let a score pick:

  canny  - Canny on a 'text-erased' grey image (morphological close wipes the dark print
           off the page, so the only strong edges left are the page border)
  bright - Otsu on that same text-erased grey (page = brightest big blob)
  paper  - Otsu on 'whiteness' = V - S (paper is bright AND unsaturated; wood/fabric is not)

Every contour is turned into a quad (approxPolyDP with growing epsilon, then the
best-area 4-gon of its hull via cv2.approxPolyN), and scored by how much of its perimeter
lies on real edges, how well it fills the contour, its size and its corner angles.
"""
import math
import numpy as np
import cv2
from .geometry import order_points, quad_area, is_convex, corner_angles

WORK_SIDE = 640


class Detection(dict):
    """dict with keys: quad (tl,tr,br,bl full-res floats), score 0..1, method, found."""

    @property
    def quad(self):
        return np.array(self["quad"], dtype=np.float32)


def _auto_canny(img, pct=92):
    """Canny with thresholds from the gradient distribution, not the brightness median
    (the median rule sets hi=255 on a bright scene and loses a white-on-white page)."""
    gx = cv2.Sobel(img, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(img, cv2.CV_32F, 0, 1, ksize=3)
    mag = cv2.magnitude(gx, gy)
    hi = float(np.percentile(mag, pct))
    hi = min(max(hi, 40.0), 400.0)
    return cv2.Canny(img, hi * 0.4, hi, L2gradient=True)


def _quad_from_contour(cnt):
    hull = cv2.convexHull(cnt)
    peri = cv2.arcLength(hull, True)
    for eps in (0.01, 0.015, 0.02, 0.03, 0.04, 0.05):
        ap = cv2.approxPolyDP(hull, eps * peri, True)
        if len(ap) == 4:
            return ap.reshape(4, 2).astype(np.float32)
    try:
        ap = cv2.approxPolyN(hull, 4, ensure_convex=True)
        if ap is not None and len(ap.reshape(-1, 2)) == 4:
            return ap.reshape(4, 2).astype(np.float32)
    except Exception:  # pragma: no cover - older OpenCV
        pass
    box = cv2.boxPoints(cv2.minAreaRect(hull))
    return box.astype(np.float32)


def _edge_support(q, edges, step=3):
    """Fraction of points along the quad perimeter that sit on an edge pixel."""
    h, w = edges.shape
    hit = tot = 0
    for i in range(4):
        a, b = q[i], q[(i + 1) % 4]
        n = max(int(np.linalg.norm(b - a) / step), 2)
        for t in np.linspace(0.04, 0.96, n):  # ignore the corners themselves
            x, y = a + (b - a) * t
            xi, yi = int(round(x)), int(round(y))
            tot += 1
            if 0 <= xi < w and 0 <= yi < h and edges[yi, xi]:
                hit += 1
    return hit / max(tot, 1)


def _candidates(small):
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    k = max(5, (min(gray.shape) // 40) | 1)
    erased = cv2.morphologyEx(gray, cv2.MORPH_CLOSE,
                              cv2.getStructuringElement(cv2.MORPH_RECT, (k, k)))
    blur = cv2.GaussianBlur(erased, (5, 5), 0)
    edges = _auto_canny(blur)
    edges_d = cv2.dilate(edges, np.ones((3, 3), np.uint8))

    hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
    white = cv2.subtract(hsv[:, :, 2], hsv[:, :, 1])
    white = cv2.morphologyEx(white, cv2.MORPH_CLOSE,
                             cv2.getStructuringElement(cv2.MORPH_RECT, (k, k)))
    white = cv2.GaussianBlur(white, (5, 5), 0)

    maps = {}
    maps["canny"] = cv2.morphologyEx(edges_d, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    _, maps["bright"] = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    _, maps["paper"] = cv2.threshold(white, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # support edges: from the plain image too, so a quad on a real border always scores
    edges_raw = cv2.dilate(_auto_canny(cv2.GaussianBlur(gray, (5, 5), 0)), np.ones((3, 3), np.uint8))
    support = cv2.bitwise_or(edges_d, edges_raw)
    maps["edges"] = cv2.morphologyEx(edges_raw, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    return maps, support, erased


def score_quad(q, cnt_area, support, img_area):
    """0..1 plausibility of a page quad. Returns (score, parts) or (0, reason)."""
    if not is_convex(q):
        return 0.0, "not convex"
    angs = corner_angles(q)
    if min(angs) < 40 or max(angs) > 140:
        return 0.0, "bad angles"
    qa = quad_area(q)
    frac = qa / img_area
    if frac < 0.06:
        return 0.0, "too small"
    fill = min(cnt_area / max(qa, 1), 1.0)
    es = _edge_support(q, support)
    if es < 0.3:  # a page has a visible border; a blob without one is texture, not paper
        return 0.0, "no border"
    ang_pen = sum(abs(a - 90) for a in angs) / 200.0
    s = 0.55 * es + 0.25 * fill + 0.20 * min(frac / 0.45, 1.0) - 0.15 * ang_pen
    if frac > 0.97:  # the whole frame is not a detection
        s -= 0.3
    return max(0.0, min(1.0, s)), {"edge": round(es, 3), "fill": round(fill, 3),
                                   "area": round(frac, 3), "angles": [round(a) for a in angs]}


def _refine(gray_full, q, scale):
    """Snap each edge to the strongest gradient near it at full resolution, fit lines,
    intersect neighbours -> sub-pixel corners. Falls back to the input on any doubt."""
    h, w = gray_full.shape
    diag = math.hypot(w, h)
    band = max(4.0, diag * 0.012)
    g = cv2.GaussianBlur(gray_full, (5, 5), 0).astype(np.float32)
    gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
    lines = []
    c = q.mean(axis=0)
    for i in range(4):
        a, b = q[i], q[(i + 1) % 4]
        d = b - a
        L = np.linalg.norm(d)
        if L < 10:
            return q, False
        d /= L
        nrm = np.array([-d[1], d[0]])
        if np.dot(nrm, (a + b) / 2 - c) < 0:
            nrm = -nrm  # outward normal
        pts = []
        for t in np.linspace(0.08, 0.92, 40):
            p = a + d * L * t
            best, bv = None, 0.0
            for s in np.arange(-band, band + 0.5, 1.0):
                x, y = p + nrm * s
                xi, yi = int(round(x)), int(round(y))
                if 1 <= xi < w - 1 and 1 <= yi < h - 1:
                    v = abs(gx[yi, xi] * nrm[0] + gy[yi, xi] * nrm[1])
                    if v > bv:
                        bv, best = v, (x, y)
            if best is not None and bv > 20:
                pts.append(best)
        if len(pts) < 12:
            return q, False
        vx, vy, x0, y0 = cv2.fitLine(np.array(pts, np.float32), cv2.DIST_HUBER, 0, 0.01, 0.01).ravel()
        lines.append((np.array([x0, y0]), np.array([vx, vy])))
    out = []
    for i in range(4):
        (p1, d1), (p2, d2) = lines[i - 1], lines[i]
        A = np.array([d1, -d2]).T
        if abs(np.linalg.det(A)) < 1e-6:
            return q, False
        t = np.linalg.solve(A, p2 - p1)
        out.append(p1 + d1 * t[0])
    out = np.array(out, np.float32)
    if np.max(np.linalg.norm(out - q, axis=1)) > diag * 0.025 or not is_convex(out):
        return q, False
    return out, True


def detect_document(image, refine=True, work_side=WORK_SIDE, min_score=0.35):
    """Detect the page. Always returns a Detection; found=False means 'use full frame'."""
    h, w = image.shape[:2]
    scale = work_side / float(max(h, w))
    if scale < 1:
        small = cv2.resize(image, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)
    else:
        small, scale = image, 1.0
    sh, sw = small.shape[:2]
    maps, support, _ = _candidates(small)
    best = None
    tried = 0
    for method, m in maps.items():
        cnts, _ = cv2.findContours(m, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
        cnts = sorted(cnts, key=cv2.contourArea, reverse=True)[:6]
        for cnt in cnts:
            area = cv2.contourArea(cnt)
            if area < 0.05 * sw * sh:
                break
            q = order_points(_quad_from_contour(cnt))
            tried += 1
            s, parts = score_quad(q, area, support, sw * sh)
            if s > 0 and (best is None or s > best[0]):
                best = (s, q, method, parts)
    full = np.array([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]], np.float32)
    if best is None or best[0] < min_score:
        return Detection(found=False, quad=full.tolist(), score=round(best[0], 3) if best else 0.0,
                         method="full-frame", parts=best[3] if best else None, candidates=tried,
                         refined=False)
    s, q, method, parts = best
    qf = (q / scale).astype(np.float32)
    refined = False
    if refine:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        k = max(5, (min(gray.shape) // 40) | 1)
        erased = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (k, k)))
        qf, refined = _refine(erased, qf, scale)
    qf[:, 0] = np.clip(qf[:, 0], 0, w - 1)
    qf[:, 1] = np.clip(qf[:, 1], 0, h - 1)
    return Detection(found=True, quad=order_points(qf).tolist(), score=round(float(s), 3),
                     method=method, parts=parts, candidates=tried, refined=refined)
