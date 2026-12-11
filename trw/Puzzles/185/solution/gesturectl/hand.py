"""Hand landmark model (MediaPipe's 21-point topology) and geometric features.

Everything in here is pure numpy so it can be unit-tested with synthetic hands.

Landmark indices (see the puzzle diagram):
    0 wrist
    1-4  thumb   CMC MCP IP TIP
    5-8  index   MCP PIP DIP TIP
    9-12 middle  MCP PIP DIP TIP
   13-16 ring    MCP PIP DIP TIP
   17-20 pinky   MCP PIP DIP TIP
"""
from __future__ import annotations

from dataclasses import dataclass, field
import math

import numpy as np

WRIST = 0
THUMB = (1, 2, 3, 4)
INDEX = (5, 6, 7, 8)
MIDDLE = (9, 10, 11, 12)
RING = (13, 14, 15, 16)
PINKY = (17, 18, 19, 20)
FINGERS = {"thumb": THUMB, "index": INDEX, "middle": MIDDLE, "ring": RING, "pinky": PINKY}
FINGER_NAMES = ("thumb", "index", "middle", "ring", "pinky")
TIPS = (4, 8, 12, 16, 20)
PALM = (0, 1, 5, 9, 13, 17)

CONNECTIONS = (
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17),
)


@dataclass
class HandObservation:
    """One detected hand in one frame.

    image: (21,3) normalised image coords (x,y in 0..1 of the *displayed* frame, z relative depth)
    world: (21,3) metric coords in metres centred on the hand (rotation-faithful), or None
    handedness: 'Left' / 'Right' from the user's point of view
    """
    image: np.ndarray
    world: np.ndarray | None
    handedness: str
    score: float = 1.0
    aspect: float = 16 / 9  # frame width / height, to make image-space distances isotropic

    def iso(self) -> np.ndarray:
        """Image landmarks with x scaled by aspect so distances are isotropic (units = frame height)."""
        p = self.image.astype(np.float64).copy()
        p[:, 0] *= self.aspect
        p[:, 2] *= self.aspect  # MediaPipe z uses roughly the same scale as x
        return p

    def space(self) -> np.ndarray:
        """Best 3-D point set for angles/ratios: metric world landmarks when present."""
        return self.world.astype(np.float64) if self.world is not None else self.iso()


def _angle(u: np.ndarray, v: np.ndarray) -> float:
    nu, nv = np.linalg.norm(u), np.linalg.norm(v)
    if nu < 1e-9 or nv < 1e-9:
        return 0.0
    c = float(np.dot(u, v) / (nu * nv))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def smoothstep(e0: float, e1: float, x: float) -> float:
    if e0 == e1:
        return 1.0 if x >= e1 else 0.0
    t = max(0.0, min(1.0, (x - e0) / (e1 - e0)))
    return t * t * (3 - 2 * t)


@dataclass
class HandFeatures:
    bend: dict = field(default_factory=dict)        # degrees of flexion per finger
    extension: dict = field(default_factory=dict)   # 0 (curled) .. 1 (straight), per finger
    palm_size: float = 1.0                          # wrist -> middle MCP (space units)
    pinch: float = 9.9                              # thumb tip <-> index tip / palm
    pinch_middle: float = 9.9                       # thumb tip <-> middle tip / palm
    thumb_out: float = 0.0                          # thumb tip distance from index MCP / palm
    thumb_dir: tuple = (0.0, 0.0)                   # unit vector (image, y down) thumb MCP -> tip
    up_dir: tuple = (0.0, -1.0)                     # unit vector (image) wrist -> middle MCP
    palm_center: tuple = (0.5, 0.5)                 # image coords (normalised)
    index_tip: tuple = (0.5, 0.5)
    index_knuckle: tuple = (0.5, 0.5)               # index MCP: barely moves when the fingers pinch
    pinch_point: tuple = (0.5, 0.5)                 # midpoint thumb tip / index tip (image)
    hand_scale: float = 0.1                         # palm size in frame heights (for motion gains)


def finger_bend(p: np.ndarray, chain: tuple, base: int = WRIST) -> float:
    """Total flexion (deg) along a finger: 0.5*MCP + PIP + DIP (thumb: MCP + IP)."""
    a, b, c, d = (p[i] for i in chain)
    if chain == THUMB:
        return _angle(b - a, c - b) + _angle(c - b, d - c)
    w = p[base]
    return 0.5 * _angle(a - w, b - a) + _angle(b - a, c - b) + _angle(c - b, d - c)


def compute_features(obs: HandObservation) -> HandFeatures:
    sp = obs.space()
    iso = obs.iso()
    img = obs.image
    f = HandFeatures()
    palm = float(np.linalg.norm(sp[9] - sp[0])) or 1e-6
    f.palm_size = palm
    for name, chain in FINGERS.items():
        b = finger_bend(sp, chain)
        f.bend[name] = b
        if name == "thumb":
            # straight thumb AND held away from the palm
            out = float(np.linalg.norm(sp[4] - sp[5])) / palm
            f.thumb_out = out
            straight = smoothstep(80, 35, b)
            away = smoothstep(0.40, 0.65, out)
            f.extension[name] = straight * away
        else:
            # straightness, cross-checked by "tip further from wrist than PIP"
            straight = smoothstep(115, 55, b)
            reach = float(np.linalg.norm(sp[chain[3]] - sp[0])) / max(1e-6, float(np.linalg.norm(sp[chain[1]] - sp[0])))
            far = smoothstep(0.95, 1.25, reach)
            f.extension[name] = 0.65 * straight + 0.35 * far
    f.pinch = float(np.linalg.norm(sp[4] - sp[8])) / palm
    f.pinch_middle = float(np.linalg.norm(sp[4] - sp[12])) / palm
    td = iso[4, :2] - iso[2, :2]
    n = float(np.linalg.norm(td)) or 1e-6
    f.thumb_dir = (float(td[0] / n), float(td[1] / n))
    ud = iso[9, :2] - iso[0, :2]
    n = float(np.linalg.norm(ud)) or 1e-6
    f.up_dir = (float(ud[0] / n), float(ud[1] / n))
    pc = img[list(PALM), :2].mean(axis=0)
    f.palm_center = (float(pc[0]), float(pc[1]))
    f.index_tip = (float(img[8, 0]), float(img[8, 1]))
    f.index_knuckle = (float(img[5, 0]), float(img[5, 1]))
    pp = (img[4, :2] + img[8, :2]) / 2
    f.pinch_point = (float(pp[0]), float(pp[1]))
    f.hand_scale = float(np.linalg.norm(iso[9, :2] - iso[0, :2]))
    return f
