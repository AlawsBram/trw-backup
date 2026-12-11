"""Gesture recognition over time.

Per frame:   features -> hysteresis latches (finger up/down, pinch on/off) -> candidate pose
Over frames: GestureStabilizer only *accepts* a candidate after it has been seen continuously
             for stable_ms AND stable_frames, and only *releases* it after it has been absent for
             release_ms. Single-frame flickers never reach the action layer.
"""
from __future__ import annotations

from .filters import Latch
from .hand import FINGER_NAMES, HandFeatures


class PoseLatches:
    """Finger-state and pinch latches for one tracked hand."""

    def __init__(self, th: dict):
        self.th = th
        self.fingers = {n: Latch(th["extended_on"], th["extended_off"]) for n in FINGER_NAMES}
        self.pinch = Latch(th["pinch_on"], th["pinch_off"])
        self.pinch_mid = Latch(th["pinch_on"], th["pinch_off"])

    def update(self, f: HandFeatures) -> dict:
        up = {n: self.fingers[n].update(f.extension[n]) for n in FINGER_NAMES}
        # A pinch needs the pinching finger to be at most partly bent: in a fist the thumb also
        # touches a curled index, and that must not click.
        idx_ok = f.bend["index"] < 150
        mid_ok = f.bend["middle"] < 150
        pinch = self.pinch.update(f.pinch if idx_ok else 9.9)
        pinch_mid = self.pinch_mid.update(f.pinch_middle if mid_ok else 9.9)
        return {"up": up, "pinch": pinch, "pinch_mid": pinch_mid and not pinch}


def classify(state: dict, f: HandFeatures, th: dict) -> str | None:
    """Map latched finger states to one of the named gestures (or None = unrecognised)."""
    up = state["up"]
    t, i, m, r, p = (up[n] for n in FINGER_NAMES)
    if state["pinch"]:
        return "pinch"
    if state["pinch_mid"] and i:
        return "middle_pinch"
    if i and not m and not r and not p:
        return "point"
    if i and m and not r and not p:
        return "two_fingers"
    if i and m and r and not p:
        return "three_fingers"
    if i and m and r and p:
        return "open_palm"
    if not i and not m and not r:
        if t and p:
            return "call"
        if t and not p:
            dy = f.thumb_dir[1]
            if dy <= -th["thumb_vertical"]:
                return "thumbs_up"
            if dy >= th["thumb_vertical"]:
                return "thumbs_down"
            return None  # sideways thumb: deliberately not a gesture
        if not t and not p:
            return "fist"
    return None


class GestureStabilizer:
    """Debounces a stream of per-frame candidates into accepted gestures."""

    def __init__(self, stable_ms: float, stable_frames: int, release_ms: float, per_gesture_ms: dict | None = None):
        self.stable_ms = stable_ms
        self.stable_frames = stable_frames
        self.release_ms = release_ms
        self.per_gesture_ms = per_gesture_ms or {}
        self.active: str | None = None
        self.candidate: str | None = None
        self.cand_since = 0.0
        self.cand_frames = 0
        self.absent_since: float | None = None
        self.active_since = 0.0

    def need_ms(self, g):
        return self.per_gesture_ms.get(g, self.stable_ms)

    def progress(self, now: float) -> float:
        """0..1 how close the current candidate is to being accepted (for the HUD ring)."""
        if self.candidate is None or self.candidate == self.active:
            return 1.0 if self.active else 0.0
        need = self.need_ms(self.candidate)
        return min(1.0, (now - self.cand_since) * 1000 / need) if need > 0 else 1.0

    def update(self, cand: str | None, now: float) -> tuple[str | None, str | None]:
        """Feed a candidate; returns (accepted_now, released_now) edges."""
        if cand != self.candidate:
            self.candidate, self.cand_since, self.cand_frames = cand, now, 0
        self.cand_frames += 1
        started = ended = None
        if self.active is not None:
            if cand == self.active:
                self.absent_since = None
            else:
                if self.absent_since is None:
                    self.absent_since = now
                if (now - self.absent_since) * 1000 >= self.release_ms:
                    ended, self.active, self.absent_since = self.active, None, None
        if self.active is None and cand is not None:
            held = (now - self.cand_since) * 1000
            if held >= self.need_ms(cand) and self.cand_frames >= self.stable_frames:
                self.active, self.active_since, started = cand, now, cand
        return started, ended
