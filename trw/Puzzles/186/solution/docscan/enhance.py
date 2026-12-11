"""Make the flattened page readable.

The key step is ILLUMINATION NORMALISATION: estimate the paper's own brightness at every
pixel (a big morphological close wipes out the text, a median blur smooths it), then divide
the page by that background. Shadows, lighting gradients and yellowish light all disappear
and the paper becomes uniformly white - after that, contrast stretching and thresholding
behave the same everywhere on the page instead of failing inside a shadow.

Modes
  original  - perspective-corrected photo, untouched
  color     - shadows removed, white balanced, colours kept (photos, stamps, highlighter)
  gray      - shadows removed, contrast stretched (CLAHE) - the best input for OCR
  bw        - adaptive threshold of the normalised grey + speck removal: crisp 'photocopy'
"""
import numpy as np
import cv2

MODES = ("original", "color", "gray", "bw")


def _background(ch):
    h, w = ch.shape[:2]
    k = max(15, (min(h, w) // 30) | 1)
    bg = cv2.morphologyEx(ch, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    bg = cv2.medianBlur(bg, 21 if k > 21 else (k | 1))
    return cv2.GaussianBlur(bg, (0, 0), k / 3.0)


def normalize_illumination(ch):
    """Divide a single channel by its estimated paper background -> paper ~= 255."""
    bg = _background(ch).astype(np.float32)
    out = ch.astype(np.float32) / np.maximum(bg, 1.0) * 255.0
    return np.clip(out, 0, 255).astype(np.uint8)


def _stretch(gray, lo_pct=1.0, hi_pct=99.0):
    lo, hi = np.percentile(gray, lo_pct), np.percentile(gray, hi_pct)
    if hi - lo < 10:
        return gray
    out = (gray.astype(np.float32) - lo) * (255.0 / (hi - lo))
    return np.clip(out, 0, 255).astype(np.uint8)


def to_gray(img):
    return img if img.ndim == 2 else cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def enhance_color(img):
    chans = [normalize_illumination(c) for c in cv2.split(img)]
    out = cv2.merge(chans)
    # gentle ink darkening keeps text crisp without crushing colours
    lab = cv2.cvtColor(out, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = _stretch(l, 0.5, 99.5)
    return cv2.cvtColor(cv2.merge([l, a, b]), cv2.COLOR_LAB2BGR)


def enhance_gray(img):
    """Normalised grey with a tone curve: ink stays dark and smooth (anti-aliased edges
    help OCR), paper - the majority of pixels - is clipped to pure white so paper grain
    and JPEG noise vanish."""
    g = normalize_illumination(to_gray(img))
    g = cv2.GaussianBlur(g, (3, 3), 0)
    paper = float(np.percentile(g, 55))
    ink = float(np.percentile(g, 0.5))
    white = max(ink + 40.0, paper - 18.0)
    out = (g.astype(np.float32) - ink) * (255.0 / max(white - ink, 1.0))
    out = np.clip(out, 0, 255) / 255.0
    return (np.power(out, 1.3) * 255.0).astype(np.uint8)


def enhance_bw(img, block=None, C=12):
    g = normalize_illumination(to_gray(img))
    g = cv2.GaussianBlur(g, (3, 3), 0)
    h, w = g.shape
    if block is None:
        block = max(15, (min(h, w) // 40) | 1)
    bw = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, block, C)
    # since the page was normalised, a global floor also helps: pure-paper pixels stay white
    bw[g > 235] = 255
    return remove_specks(bw)


def remove_specks(bw, max_area=None):
    """Delete tiny isolated black dots (sensor noise / paper texture) but keep i-dots and
    full stops, whose size scales with the page."""
    h, w = bw.shape
    if max_area is None:
        max_area = max(2, int(h * w / 600000))
    inv = 255 - bw
    n, lab, stats, _ = cv2.connectedComponentsWithStats(inv, connectivity=8)
    small = np.where(stats[1:, cv2.CC_STAT_AREA] <= max_area)[0] + 1
    if len(small):
        bw = bw.copy()
        bw[np.isin(lab, small)] = 255
    return bw


def enhance(img, mode="gray"):
    if mode == "original":
        return img
    if mode == "color":
        return enhance_color(img)
    if mode == "gray":
        return enhance_gray(img)
    if mode == "bw":
        return enhance_bw(img)
    raise ValueError("unknown mode %r (choose from %s)" % (mode, ", ".join(MODES)))


def text_orientation_score(gray):
    """How 'horizontal-text-like' an image is: variance of the row ink profile.
    Horizontal lines of text give strongly alternating rows (ink / gap) -> high variance;
    the same page turned 90 degrees gives a flat row profile. Used to pick 0/180 vs 90/270
    cheaply before asking OCR to break the 0 vs 180 tie."""
    g = to_gray(gray)
    s = cv2.resize(g, (0, 0), fx=600.0 / max(g.shape), fy=600.0 / max(g.shape),
                   interpolation=cv2.INTER_AREA)
    ink = (255 - s).astype(np.float32)
    ink = ink - ink.mean()
    rows = ink.mean(axis=1)
    cols = ink.mean(axis=0)
    return float(rows.var()), float(cols.var())
