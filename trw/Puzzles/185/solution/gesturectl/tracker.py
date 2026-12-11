"""Multi-frame hand tracking.

Detections are matched to existing tracks by palm-centre distance (greedy nearest, gated), so each
physical hand keeps one identity, one landmark smoother, one set of latches and one stabiliser
across frames. Handedness is a majority vote over the track's recent frames because the
detector's per-frame label occasionally flips.
"""
from __future__ import annotations

from collections import Counter, deque
import itertools

import numpy as np

from .filters import OneEuro
from .config import mapping_for
from .gestures import GestureStabilizer, PoseLatches, classify
from .hand import HandFeatures, HandObservation, compute_features

_ids = itertools.count(1)


class Track:
    def __init__(self, obs: HandObservation, now: float, cfg: dict):
        self.id = next(_ids)
        self.cfg = cfg
        self.votes: deque = deque(maxlen=15)
        self.smooth_img = OneEuro(min_cutoff=3.0, beta=8.0)
        self.smooth_world = OneEuro(min_cutoff=3.0, beta=60.0)
        self.latches = PoseLatches(cfg["thresholds"])
        t = cfg["timing"]
        self.stab = GestureStabilizer(t["stable_ms"], int(t["stable_frames"]), t["release_ms"])
        self.history: deque = deque(maxlen=90)  # (t, palm_center, index_tip, pinch_point)
        self.first_seen = now
        self.last_seen = now
        self.frames = 0
        self.obs: HandObservation | None = None
        self.feat: HandFeatures | None = None
        self.pose: dict | None = None
        self.candidate: str | None = None
        self.edges: tuple = (None, None)
        self.update(obs, now)

    @property
    def handedness(self) -> str:
        return Counter(self.votes).most_common(1)[0][0] if self.votes else "Right"

    @property
    def gesture(self) -> str | None:
        return self.stab.active

    def palm(self):
        return self.feat.palm_center if self.feat else (0.5, 0.5)

    def _sync_timing(self):
        """Per-gesture stable_ms overrides from this hand's mapping (re-read if handedness flips)."""
        hd = self.handedness
        if getattr(self, "_timing_for", None) != hd:
            self._timing_for = hd
            self.stab.per_gesture_ms = {g: s["stable_ms"] for g, s in mapping_for(self.cfg, hd).items() if "stable_ms" in s}

    def update(self, obs: HandObservation, now: float):
        self.votes.append(obs.handedness)
        self._sync_timing()
        img = self.smooth_img(obs.image, now)
        world = self.smooth_world(obs.world, now) if obs.world is not None else None
        self.obs = HandObservation(img, world, self.handedness, obs.score, obs.aspect)
        self.feat = compute_features(self.obs)
        self.pose = self.latches.update(self.feat)
        self.candidate = classify(self.pose, self.feat, self.cfg["thresholds"])
        self.edges = self.stab.update(self.candidate, now)
        self.history.append((now, self.feat.palm_center, self.feat.index_tip, self.feat.pinch_point))
        self.last_seen = now
        self.frames += 1

    def coast(self, now: float):
        """No detection this frame: count it as 'no gesture' for the stabiliser."""
        self.candidate = None
        self.edges = self.stab.update(None, now)


class HandTracker:
    def __init__(self, cfg: dict):
        self.cfg = cfg
        self.tracks: list[Track] = []

    def reconfigure(self, cfg: dict):
        self.cfg = cfg
        self.tracks = []

    def update(self, observations: list[HandObservation], now: float) -> tuple[list[Track], list[Track]]:
        """Returns (live tracks, tracks that were dropped this frame)."""
        gate = 0.25  # max palm jump between frames (frame heights)
        pairs = []
        for ti, tr in enumerate(self.tracks):
            for oi, ob in enumerate(observations):
                pc = ob.image[[0, 1, 5, 9, 13, 17], :2].mean(axis=0)
                d = float(np.hypot((pc[0] - tr.palm()[0]) * ob.aspect, pc[1] - tr.palm()[1]))
                if ob.handedness != tr.handedness:
                    d += 0.05  # prefer same label, but distance wins
                pairs.append((d, ti, oi))
        pairs.sort()
        used_t, used_o = set(), set()
        for d, ti, oi in pairs:
            if d > gate or ti in used_t or oi in used_o:
                continue
            used_t.add(ti)
            used_o.add(oi)
            self.tracks[ti].update(observations[oi], now)
        for ti, tr in enumerate(self.tracks):
            if ti not in used_t:
                tr.coast(now)
        for oi, ob in enumerate(observations):
            if oi not in used_o:
                self.tracks.append(Track(ob, now, self.cfg))
        lost_ms = self.cfg["timing"]["lost_hand_ms"]
        dropped = [t for t in self.tracks if (now - t.last_seen) * 1000 > lost_ms]
        self.tracks = [t for t in self.tracks if t not in dropped]
        return self.tracks, dropped
