"""Synthetic test photos: render real text pages, then 'photograph' them.

Ground truth matters: every sample stores the exact page corners and page text, so the
tests can measure corner error in pixels and OCR word recall instead of eyeballing.
"""
import json
import math
import os
import random
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def _font(size, bold=False, mono=False):
    names = ["DejaVuSansMono.ttf" if mono else ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")]
    for n in names + ["DejaVuSans.ttf"]:
        p = os.path.join(FONT_DIR, n)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


PAGES = [
    {"title": ["Python Programming", "Guide for Beginners"],
     "blocks": [
         ("p", "Python is a powerful, high-level programming language. It is easy to learn "
               "and has a large standard library. Python is widely used in web development, "
               "data analysis, artificial intelligence, and more."),
         ("h", "What you will learn:"),
         ("ul", ["Variables and Data Types", "Control Flow", "Functions",
                 "Lists and Dictionaries", "File Handling"])]},
    {"title": ["Variables and Data Types"],
     "blocks": [
         ("p", "In Python, variables are used to store data values. You do not need to "
               "declare a type; the interpreter works it out when the program runs."),
         ("h", "Examples:"),
         ("code", ['name = "Alice"', "age = 25", "height = 1.75", "is_student = True"]),
         ("p", "Strings, integers, floats and booleans are the four basic types you will "
               "meet first. Lists and dictionaries come next.")]},
    {"title": ["Control Flow"],
     "blocks": [
         ("p", "Control flow statements help your program make decisions and repeat work. "
               "Indentation shows which lines belong to each block."),
         ("h", "Examples:"),
         ("ul", ["if statement", "for loops", "while loops", "break and continue"]),
         ("p", "A loop that never changes its condition will run forever, so always make "
               "sure something inside the loop moves it towards the end.")]},
    {"title": ["Functions"],
     "blocks": [
         ("p", "Functions are reusable blocks of code. They take inputs called parameters "
               "and can return a result to the caller."),
         ("h", "Example:"),
         ("code", ["def greet(name):", '    return "Hello, " + name', "", 'print(greet("Alice"))']),
         ("p", "Small functions with clear names make a program much easier to read, "
               "test and change later.")]},
]


def _wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_page(spec, width=1240, height=1754):
    """Render a page spec to an A4-proportioned RGB image (150 dpi). Returns (bgr, text)."""
    im = Image.new("RGB", (width, height), (250, 250, 247))
    d = ImageDraw.Draw(im)
    m = int(width * 0.11)
    y = int(height * 0.08)
    ft, fb, fh, fc = _font(46, True), _font(27), _font(28, True), _font(26, mono=True)
    out = []
    for t in spec["title"]:
        tw = d.textlength(t, font=ft)
        d.text(((width - tw) / 2, y), t, font=ft, fill=(20, 20, 24))
        y += 62
        out.append(t)
    y += 40
    out.append("")
    for kind, body in spec["blocks"]:
        if kind == "p":
            for line in _wrap(d, body, fb, width - 2 * m):
                d.text((m, y), line, font=fb, fill=(30, 30, 34))
                y += 40
            out.append(body)
        elif kind == "h":
            d.text((m, y), body, font=fh, fill=(15, 15, 18))
            y += 46
            out.append(body)
        elif kind == "ul":
            for item in body:
                d.ellipse((m + 8, y + 12, m + 18, y + 22), fill=(30, 30, 34))
                d.text((m + 40, y), item, font=fb, fill=(30, 30, 34))
                y += 44
                out.append(item)
        elif kind == "code":
            for line in body:
                d.text((m + 20, y), line, font=fc, fill=(30, 30, 34))
                y += 38
                out.append(line)
        y += 34
        out.append("")
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR), "\n".join(out).strip()


def _background(w, h, kind, rng):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    if kind == "wood":
        base = np.array([40, 75, 125], np.float32)  # BGR brown
        grain = np.sin((xx * 0.02 + np.sin(yy * 0.004) * 6 + rng.random() * 9) * 3.0)
        grain += 0.5 * np.sin(xx * 0.11 + yy * 0.01)
        img = base[None, None, :] * (0.85 + 0.12 * grain[..., None])
    elif kind == "desk":
        img = np.full((h, w, 3), (38, 36, 34), np.float32)
    elif kind == "fabric":
        weave = (np.sin(xx * 0.9) * np.sin(yy * 0.9)) * 10
        img = np.array([120, 90, 60], np.float32)[None, None, :] + weave[..., None]
    else:  # light table: hard case, page barely brighter than the table
        img = np.full((h, w, 3), (188, 196, 204), np.float32)
    img += rng.normal(0, 4, (h, w, 1)).astype(np.float32)
    return img


def photograph(page, quad, size=(2400, 1800), bg="wood", seed=0, shadow=True, blur=1.2,
               light=0.25, jpeg=88):
    """Warp a flat page onto a background at the given corner quad (tl,tr,br,bl) and add
    lighting gradient, a soft shadow, blur, sensor noise and JPEG compression."""
    rng = np.random.default_rng(seed)
    w, h = size
    ph, pw = page.shape[:2]
    src = np.array([[0, 0], [pw - 1, 0], [pw - 1, ph - 1], [0, ph - 1]], np.float32)
    M = cv2.getPerspectiveTransform(src, np.array(quad, np.float32))
    warped = cv2.warpPerspective(page, M, (w, h), flags=cv2.INTER_AREA).astype(np.float32)
    mask = cv2.warpPerspective(np.full((ph, pw), 255, np.uint8), M, (w, h), flags=cv2.INTER_AREA)
    a = (mask.astype(np.float32) / 255.0)[..., None]
    img = _background(w, h, bg, rng)
    # drop shadow under the page
    sh = cv2.GaussianBlur(mask, (0, 0), 9).astype(np.float32) / 255.0
    sh = np.roll(np.roll(sh, 7, axis=0), 5, axis=1)
    img *= (1 - 0.35 * sh)[..., None]
    img = img * (1 - a) + warped * a
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    ang = rng.random() * 2 * math.pi
    grad = (np.cos(ang) * (xx / w - .5) + np.sin(ang) * (yy / h - .5))
    img *= (1 + light * grad)[..., None]
    if shadow:  # soft shadow of a hand/phone across part of the page
        cx, cy = rng.uniform(.2, .8) * w, rng.uniform(.2, .8) * h
        blob = np.exp(-(((xx - cx) / (w * .25)) ** 2 + ((yy - cy) / (h * .18)) ** 2))
        img *= (1 - 0.30 * blob)[..., None]
    img = np.clip(img, 0, 255).astype(np.uint8)
    if blur:
        img = cv2.GaussianBlur(img, (0, 0), blur)
    img = np.clip(img.astype(np.int16) + rng.normal(0, 3, img.shape).astype(np.int16), 0, 255).astype(np.uint8)
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, jpeg])
    return cv2.imdecode(buf, cv2.IMREAD_COLOR)


def project_rect(aspect, size=(2400, 1800), f=2100.0, rx=0.0, ry=0.0, rz=0.0, dist=2.2,
                 shift=(0.0, 0.0), height=1.0):
    """Corners (tl,tr,br,bl) of a real w:h=aspect rectangle seen by a pinhole camera.
    Using a physical pose (not an arbitrary quad) means the true aspect ratio is known and
    geometry.true_aspect() can be checked against it."""
    w, h = aspect * height, height
    pts = np.array([[-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2, 0], [-w / 2, h / 2, 0]])
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    P = pts @ (Rx @ Ry @ Rz).T + np.array([shift[0], shift[1], dist])
    u = f * P[:, 0] / P[:, 2] + size[0] / 2
    v = f * P[:, 1] / P[:, 2] + size[1] / 2
    return np.stack([u, v], 1).round(1).tolist()


A4 = 1 / math.sqrt(2)
D = math.radians
# name, page index, pose, background, options
SCENES = [
    ("01_wood_tilted", 0, dict(rx=D(25), rz=D(6), dist=1.65), "wood", {}),
    ("02_desk_perspective", 1, dict(rx=D(40), ry=D(-8), dist=1.75), "desk", {}),
    ("03_fabric_rotated", 2, dict(rx=D(15), ry=D(10), rz=D(35), dist=1.95), "fabric", {}),
    ("04_light_table", 3, dict(rx=D(18), rz=D(-3), dist=1.6), "light", {"light": 0.15}),
    ("05_landscape_shot", 0, dict(rx=D(30), rz=D(-4), dist=1.85), "wood", {"landscape": True}),
    ("06_strong_shadow", 1, dict(rx=D(-22), ry=D(14), dist=1.65, shift=(0.03, 0)), "desk", {"light": 0.5}),
]


def make_samples(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    truth = {}
    pages = [render_page(p) for p in PAGES]
    for i, (name, pi, pose, bg, opt) in enumerate(SCENES):
        page, text = pages[pi]
        opt = dict(opt)
        sideways = opt.pop("landscape", False)
        if sideways:  # page lies sideways: content rotated, rectangle is landscape
            page = cv2.rotate(page, cv2.ROTATE_90_CLOCKWISE)
        quad = project_rect(1 / A4 if sideways else A4, **pose)
        img = photograph(page, quad, bg=bg, seed=i + 1, **opt)
        fn = name + ".jpg"
        cv2.imwrite(os.path.join(out_dir, fn), img, [cv2.IMWRITE_JPEG_QUALITY, 92])
        truth[fn] = {"quad": quad, "page": pi, "text": text, "background": bg,
                     "sideways": sideways}
    for i, (page, text) in enumerate(pages):
        cv2.imwrite(os.path.join(out_dir, "flat_page_%d.png" % (i + 1)), page)
    with open(os.path.join(out_dir, "truth.json"), "w") as f:
        json.dump(truth, f, indent=1)
    return truth


def make_camera_video(path, page_idx=0, seconds=6, fps=10, size=(960, 720)):
    """A fake webcam feed: the page slides into view, holds still, then leaves.
    cv2.VideoCapture reads it exactly like a camera, so the live mode can be tested."""
    page, _ = render_page(PAGES[page_idx])
    w, h = size
    base = np.array(project_rect(A4, size=size, f=900, rx=D(20), dist=1.6), np.float32)
    vw = cv2.VideoWriter(path, cv2.VideoWriter_fourcc(*"MJPG"), fps, (w, h))
    n = seconds * fps
    for i in range(n):
        t = i / (n - 1)
        if t < 0.25:
            off = (0.25 - t) / 0.25 * 900
        elif t < 0.75:
            off = 0
        else:
            off = -(t - 0.75) / 0.25 * 900
        jitter = np.random.default_rng(i).normal(0, 0.6, (4, 2)) if off == 0 else 0
        q = base + np.array([off, 0]) + jitter
        frame = photograph(page, q, size=size, bg="wood", seed=3, shadow=False, blur=1.0)
        vw.write(frame)
    vw.release()
    return path
