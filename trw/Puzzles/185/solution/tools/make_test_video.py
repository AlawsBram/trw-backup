"""Build samples/gesture_tour.mp4: real hand photos (MediaPipe test assets) moved around a canvas,
so the whole pipeline (detector -> tracker -> gestures -> actions) can be run without a webcam.

usage: python tools/make_test_video.py [out.mp4]
"""
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1280, 720, 30


def load(name, flip=False, rot180=False, height=360):
    im = cv2.imread(os.path.join(HERE, "samples", "hands", name))
    if flip:
        im = cv2.flip(im, 1)
    if rot180:
        im = cv2.rotate(im, cv2.ROTATE_180)
    s = height / im.shape[0]
    return cv2.resize(im, (int(im.shape[1] * s), height), interpolation=cv2.INTER_AREA)


def canvas():
    g = np.linspace(70, 40, H, dtype=np.float32)[:, None, None]
    return np.repeat(np.repeat(g, W, 1), 3, 2).astype(np.uint8)


def paste(bg, im, cx, cy):
    h, w = im.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xa, ya = max(0, x0), max(0, y0)
    xb, yb = min(W, x0 + w), min(H, y0 + h)
    bg[ya:yb, xa:xb] = im[ya - y0:yb - y0, xa - x0:xb - x0]
    return bg


SCRIPT = [  # (image kwargs, seconds, (cx0, cy0), (cx1, cy1))
    (dict(name="pointing_up.jpg"), 2.5, (330, 360), (950, 400)),       # Right: point -> cursor sweep
    (dict(name="victory.jpg"), 2.0, (640, 470), (640, 250)),           # Right: two fingers moving up -> scroll
    (dict(name="fist.jpg"), 1.0, (640, 360), None),                    # fist (no action)
    (dict(name="thumb_up.jpg"), 1.5, (640, 360), None),                # thumbs up -> volume +
    (dict(name="fist.jpg"), 0.6, (640, 360), None),
    (dict(name="thumb_up.jpg", rot180=True), 1.0, (640, 360), None),   # thumbs down -> volume -
    (dict(name="pointing_up.jpg", flip=True), 2.0, (900, 360), (350, 330)),  # Left hand: point
    (dict(name="right_hands.jpg", height=330), 1.2, (640, 360), None), # two hands at once
    (None, 0.6, None, None),
]


def main(out):
    vw = cv2.VideoWriter(out, cv2.VideoWriter_fourcc(*"mp4v"), FPS, (W, H))
    n = 0
    for kw, secs, a, b in SCRIPT:
        im = load(**kw) if kw else None
        frames = int(secs * FPS)
        for i in range(frames):
            f = canvas()
            if im is not None:
                u = i / max(1, frames - 1)
                c = a if b is None else (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
                paste(f, im, *c)
            vw.write(f)
            n += 1
    vw.release()
    print(f"wrote {out}: {n} frames")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "samples", "gesture_tour.mp4"))
