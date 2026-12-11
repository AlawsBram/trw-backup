"""Corner ordering, true-aspect-ratio estimation and the perspective warp."""
import math
import numpy as np
import cv2

PAPER_RATIOS = {"A4": math.sqrt(2), "Letter": 11 / 8.5, "Legal": 14 / 8.5, "A5": math.sqrt(2)}


def order_points(pts):
    """Return the 4 points ordered top-left, top-right, bottom-right, bottom-left.

    The classic sum/diff trick (tl = min(x+y), br = max(x+y), ...) breaks when the page is
    rotated ~45 degrees (two points tie). Instead: sort by angle around the centroid, which
    always gives a consistent clockwise cycle (image y points down), then rotate the cycle
    so it starts at the corner that is 'most top-left' (min x+y).
    """
    p = np.asarray(pts, dtype=np.float64).reshape(-1, 2)
    if p.shape[0] != 4:
        raise ValueError("need exactly 4 points, got %d" % p.shape[0])
    c = p.mean(axis=0)
    ang = np.arctan2(p[:, 1] - c[1], p[:, 0] - c[0])
    cyc = p[np.argsort(ang)]          # clockwise on screen, starting from ~left
    start = int(np.argmin(cyc[:, 0] + cyc[:, 1]))
    out = np.roll(cyc, -start, axis=0)
    return out.astype(np.float32)


def quad_area(q):
    q = np.asarray(q, dtype=np.float64).reshape(4, 2)
    x, y = q[:, 0], q[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def is_convex(q):
    q = np.asarray(q, dtype=np.float64).reshape(4, 2)
    s = []
    for i in range(4):
        a, b, c = q[i], q[(i + 1) % 4], q[(i + 2) % 4]
        u, v = b - a, c - b
        s.append(u[0] * v[1] - u[1] * v[0])
    return all(v > 0 for v in s) or all(v < 0 for v in s)


def corner_angles(q):
    q = np.asarray(q, dtype=np.float64).reshape(4, 2)
    out = []
    for i in range(4):
        a, b, c = q[i - 1], q[i], q[(i + 1) % 4]
        v1, v2 = a - b, c - b
        cosv = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-9)
        out.append(math.degrees(math.acos(max(-1.0, min(1.0, cosv)))))
    return out


def edge_size(q):
    """Naive output size: the longest of each pair of opposite edges."""
    tl, tr, br, bl = np.asarray(q, dtype=np.float64)
    w = max(np.linalg.norm(tr - tl), np.linalg.norm(br - bl))
    h = max(np.linalg.norm(bl - tl), np.linalg.norm(br - tr))
    return w, h


def aspect_with_focal(q, image_size, f):
    """Aspect ratio of the real rectangle for a known focal length f (pixels).
    H maps the unit square to the quad; with K known, K^-1 H = [r1*sx, r2*sy, t] up to
    scale, so the lengths of the first two columns give the side ratio sx/sy."""
    w_img, h_img = image_size
    src = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], np.float32)
    H = cv2.getPerspectiveTransform(src, np.asarray(q, np.float32)).astype(np.float64)
    K = np.array([[f, 0, w_img / 2.0], [0, f, h_img / 2.0], [0, 0, 1.0]])
    B = np.linalg.inv(K) @ H
    n1, n2 = np.linalg.norm(B[:, 0]), np.linalg.norm(B[:, 1])
    return float(n1 / n2) if n2 > 0 else None


def true_aspect(q, image_size, default_f=None):
    """Aspect from Zhang's method; when the focal length is not observable (a pair of
    edges is parallel in the image - e.g. a page tilted straight away from the camera),
    assume a typical phone/webcam focal length (~0.9 x the long image side)."""
    r = _zhang_aspect(q, image_size)
    if r is None:
        f = default_f or 0.9 * max(image_size)
        r = aspect_with_focal(q, image_size, f)
    return r


def _zhang_aspect(q, image_size):
    """Estimate the real width/height ratio of the rectangle that projected to quad q.

    Zhang & He, 'Whiteboard scanning and image enhancement' (2007): with the principal
    point at the image centre and square pixels, the focal length and the rectangle's
    aspect follow from the vanishing geometry. Returns None when the quad is (close to)
    a parallelogram - then perspective is negligible and the edge ratio is already right.
    """
    w_img, h_img = image_size
    u0, v0 = w_img / 2.0, h_img / 2.0
    tl, tr, br, bl = np.asarray(q, dtype=np.float64)
    # Zhang's numbering: m1=tl, m2=tr, m3=bl, m4=br (homogeneous, centred)
    m1 = np.array([tl[0] - u0, tl[1] - v0, 1.0])
    m2 = np.array([tr[0] - u0, tr[1] - v0, 1.0])
    m3 = np.array([bl[0] - u0, bl[1] - v0, 1.0])
    m4 = np.array([br[0] - u0, br[1] - v0, 1.0])
    d = np.dot(np.cross(m2, m4), m3)
    if abs(d) < 1e-9:
        return None
    k2 = np.dot(np.cross(m1, m4), m3) / d
    k3 = np.dot(np.cross(m1, m4), m2) / np.dot(np.cross(m3, m4), m2)
    n2 = k2 * m2 - m1
    n3 = k3 * m3 - m1
    if abs(n2[2]) < 1e-6 or abs(n3[2]) < 1e-6:
        return None  # parallel edges -> affine case
    f2 = -(n2[0] * n3[0] + n2[1] * n3[1]) / (n2[2] * n3[2])
    if not np.isfinite(f2) or f2 <= 0:
        return None
    f = math.sqrt(f2)
    A = np.array([[f, 0, 0], [0, f, 0], [0, 0, 1.0]])
    Ai = np.linalg.inv(A)
    num = n2 @ Ai.T @ Ai @ n2
    den = n3 @ Ai.T @ Ai @ n3
    if den <= 0 or num <= 0:
        return None
    return math.sqrt(num / den)


def output_size(q, image_size, max_side=None, snap_paper=True):
    """Pick the warp output size (w, h) using the estimated true aspect ratio.

    Resolution comes from the longest observed edges (no upscaling beyond what the camera
    saw); the shape comes from true_aspect(). If the ratio is within 2.5% of a standard
    paper size it is snapped to it, so an A4 photo produces an exactly-A4 scan.
    """
    ew, eh = edge_size(q)
    ratio = ew / max(eh, 1e-6)
    est = true_aspect(q, image_size)
    if est is not None and 0.2 < est < 5 and abs(math.log(est / ratio)) < 0.6:
        ratio = est
    snapped = None
    if snap_paper:
        for name, r in PAPER_RATIOS.items():
            for cand, orient in ((1 / r, "portrait"), (r, "landscape")):
                if abs(ratio / cand - 1) < 0.025:
                    ratio, snapped = cand, "%s %s" % (name, orient)
                    break
            if snapped:
                break
    long_side = max(ew, eh)
    if max_side:
        long_side = min(long_side, max_side)
    if ratio >= 1:
        w, h = long_side, long_side / ratio
    else:
        w, h = long_side * ratio, long_side
    return int(round(w)), int(round(h)), ratio, snapped


def warp(image, quad, size=None, max_side=None, snap_paper=True):
    """Perspective-correct the quad to a flat, cropped rectangle.

    Returns (warped, info). The quad must be ordered tl,tr,br,bl.
    """
    q = order_points(quad)
    h_img, w_img = image.shape[:2]
    if size is None:
        w, h, ratio, snapped = output_size(q, (w_img, h_img), max_side, snap_paper)
    else:
        (w, h), ratio, snapped = size, size[0] / size[1], None
    w, h = max(w, 8), max(h, 8)
    dst = np.array([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]], dtype=np.float32)
    M = cv2.getPerspectiveTransform(q, dst)
    out = cv2.warpPerspective(image, M, (w, h), flags=cv2.INTER_CUBIC,
                              borderMode=cv2.BORDER_REPLICATE)
    return out, {"width": w, "height": h, "ratio": round(ratio, 4), "paper": snapped,
                 "matrix": M.tolist()}


def trim_border(img, frac=0.008):
    """Shave a thin margin so no background sliver survives along the page edge."""
    h, w = img.shape[:2]
    dx, dy = int(round(w * frac)), int(round(h * frac))
    if dx * 4 >= w or dy * 4 >= h:
        return img
    return img[dy:h - dy, dx:w - dx]


def rotate90(img, k):
    """Rotate clockwise by k*90 degrees (k may be negative)."""
    k = k % 4
    if k == 0:
        return img
    return cv2.rotate(img, [None, cv2.ROTATE_90_CLOCKWISE, cv2.ROTATE_180,
                            cv2.ROTATE_90_COUNTERCLOCKWISE][k])
