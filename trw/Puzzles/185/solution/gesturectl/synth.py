"""Synthetic 21-landmark hands (forward kinematics) for tests, demos and replay.

Hand-local frame: X = image right, Y = up (towards the fingers), Z = towards the camera.
A Right hand faces the (mirrored) camera palm-first with the thumb on the image left;
a Left hand is the X-mirror. Curl bends fingers towards +Z (into the palm).
"""
from __future__ import annotations

import math

import numpy as np

from .hand import HandObservation

MCP = {"index": (-0.026, 0.086, 0.0), "middle": (-0.004, 0.090, 0.0), "ring": (0.017, 0.084, 0.0), "pinky": (0.035, 0.073, 0.0)}
BONES = {"index": (0.039, 0.024, 0.021), "middle": (0.044, 0.028, 0.023), "ring": (0.041, 0.027, 0.023), "pinky": (0.032, 0.019, 0.020)}
SPLAY = {"index": -0.08, "middle": 0.0, "ring": 0.07, "pinky": 0.16}
START = {"index": 5, "middle": 9, "ring": 13, "pinky": 17}

POSES = {  # curl per finger thumb..pinky (0 straight, 1 fully curled)
    "point": (1, 0, 1, 1, 1),
    "two_fingers": (1, 0, 0, 1, 1),
    "three_fingers": (1, 0, 0, 0, 1),
    "open_palm": (0, 0, 0, 0, 0),
    "fist": (1, 1, 1, 1, 1),
    "thumbs_up": (0, 1, 1, 1, 1),
    "thumbs_down": (0, 1, 1, 1, 1),
    "call": (0, 1, 1, 1, 0),
    "pinch": (0.45, 0.35, 0.2, 0.2, 0.2),
    "middle_pinch": (0.45, 0.0, 0.35, 0.2, 0.2),
    "relaxed": (0.5, 0.5, 0.55, 0.6, 0.6),
}


def _norm(v):
    v = np.asarray(v, dtype=np.float64)
    return v / (np.linalg.norm(v) or 1.0)


def _slerp(a, b, t):
    a, b = _norm(a), _norm(b)
    om = math.acos(max(-1.0, min(1.0, float(np.dot(a, b)))))
    if om < 1e-6:
        return a
    return (math.sin((1 - t) * om) * a + math.sin(t * om) * b) / math.sin(om)


def local_hand(curls, pinch: float = 0.0, pinch_finger: str = "index") -> np.ndarray:
    p = np.zeros((21, 3))
    tc = curls[0]
    for k, name in enumerate(("index", "middle", "ring", "pinky")):
        c = curls[k + 1]
        s = START[name]
        p[s] = MCP[name]
        th = 0.0
        pt = np.array(MCP[name])
        for j, (L, ang) in enumerate(zip(BONES[name], (80, 100, 70))):
            th += math.radians(ang * c)
            d = np.array([SPLAY[name] * (1 - c), math.cos(th), math.sin(th)])
            pt = pt + _norm(d) * L
            p[s + 1 + j] = pt
    # thumb
    p[1] = (-0.020, 0.024, 0.006)
    out = _norm((-0.72, 0.68, 0.12))
    tucked = _norm(np.array((0.0, 0.055, 0.035)) - np.array((-0.046, 0.046, 0.012)))
    d0 = _slerp(out, tucked, 0.15 * tc)
    p[2] = p[1] + d0 * 0.034
    d1 = _slerp(out, tucked, 0.75 * tc)
    p[3] = p[2] + d1 * 0.031
    d2 = _slerp(out, _norm(tucked + np.array((0.25, -0.6, 0.3))), 1.0 * tc)
    p[4] = p[3] + d2 * 0.027
    if pinch > 0:
        f = 8 if pinch_finger == "index" else 12
        m = (p[4] + p[f]) / 2
        for i, w in ((4, 1.0), (3, 0.45), (f, 1.0), (f - 1, 0.45)):
            p[i] = p[i] + (m - p[i]) * w * pinch
    return p


def _rot(roll=0.0, yaw=0.0, pitch=0.0):
    r, y, q = (math.radians(a) for a in (roll, yaw, pitch))
    Rz = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
    Ry = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(q), -math.sin(q)], [0, math.sin(q), math.cos(q)]])
    return Rz @ Ry @ Rx


def make_hand(pose="open_palm", hand="Right", center=(0.5, 0.55), roll=None, yaw=0.0, pitch=0.0,
              scale=1.0, size=(1280, 720), noise=0.0, rng=None, curls=None, pinch=None) -> HandObservation:
    """Build a HandObservation. `center` is the palm centre in normalised image coords."""
    if curls is None:
        curls = POSES[pose]
    if pinch is None:
        pinch = 1.0 if pose in ("pinch", "middle_pinch") else 0.0
    loc = local_hand(curls, pinch, "middle" if pose == "middle_pinch" else "index")
    if hand == "Left":
        loc[:, 0] *= -1
    if roll is None:
        roll = 0.0
        if pose == "thumbs_up":
            roll = -90.0 if hand == "Right" else 90.0
        elif pose == "thumbs_down":
            roll = 90.0 if hand == "Right" else -90.0
    world = loc @ _rot(roll, yaw, pitch).T
    world = world - world[[0, 1, 5, 9, 13, 17]].mean(axis=0)
    if noise and rng is not None:
        world = world + rng.normal(0, noise * 0.1, world.shape)
    W, H = size
    ppm = 1500.0 * scale
    img = np.zeros((21, 3))
    img[:, 0] = center[0] + world[:, 0] * ppm / W
    img[:, 1] = center[1] - world[:, 1] * ppm / H
    img[:, 2] = -world[:, 2] * ppm / W
    if noise and rng is not None:
        img[:, :2] += rng.normal(0, noise, (21, 2)) * np.array([1.0, W / H]) * 0.001 * 1.0
    return HandObservation(img, world, hand, 0.98, W / H)


def draw_hand(frame, obs: HandObservation, color=(205, 180, 150)):
    """Paint a crude skin-coloured hand silhouette (just so demo frames are not empty)."""
    import cv2
    h, w = frame.shape[:2]
    pts = (obs.image[:, :2] * (w, h)).astype(int)
    palm = pts[[0, 1, 2, 5, 9, 13, 17]]
    cv2.fillConvexPoly(frame, cv2.convexHull(palm), color, cv2.LINE_AA)
    for chain in ((1, 2, 3, 4), (5, 6, 7, 8), (9, 10, 11, 12), (13, 14, 15, 16), (17, 18, 19, 20)):
        for a, b in zip(chain, chain[1:]):
            cv2.line(frame, tuple(pts[a]), tuple(pts[b]), color, 16, cv2.LINE_AA)
    return frame
