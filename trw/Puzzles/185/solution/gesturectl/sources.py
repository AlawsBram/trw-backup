"""Frame sources: live webcam (threaded, always newest frame), video file, scripted synthetic hands."""
from __future__ import annotations

import json
import threading
import time
from collections import deque

import cv2
import numpy as np


class FpsMeter:
    def __init__(self, n=30):
        self.ts = deque(maxlen=n)

    def tick(self, t=None):
        self.ts.append(time.perf_counter() if t is None else t)

    @property
    def fps(self):
        if len(self.ts) < 2:
            return 0.0
        span = self.ts[-1] - self.ts[0]
        return (len(self.ts) - 1) / span if span > 0 else 0.0


class CameraSource:
    """Grabs on a background thread and keeps only the newest frame, so a slow inference step
    never builds up latency (stale frames are dropped, not queued)."""

    realtime = True

    def __init__(self, index=0, width=1280, height=720, fps=30, mirror=True):
        api = cv2.CAP_DSHOW if hasattr(cv2, "CAP_DSHOW") and __import__("platform").system() == "Windows" else cv2.CAP_ANY
        self.cap = cv2.VideoCapture(index, api)
        if not self.cap.isOpened():
            raise RuntimeError(f"cannot open webcam #{index}")
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        self.cap.set(cv2.CAP_PROP_FPS, fps)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        self.mirror = mirror
        self.meter = FpsMeter()
        self._lock = threading.Lock()
        self._frame = None
        self._seq = 0
        self._last_seq = 0
        self._stop = False
        self.dropped = 0
        self._th = threading.Thread(target=self._loop, daemon=True)
        self._th.start()

    def _loop(self):
        while not self._stop:
            ok, f = self.cap.read()
            if not ok:
                time.sleep(0.01)
                continue
            if self.mirror:
                f = cv2.flip(f, 1)
            t = time.monotonic()
            with self._lock:
                if self._seq != self._last_seq:
                    self.dropped += 1
                self._frame, self._seq = (f, t), self._seq + 1
            self.meter.tick()

    @property
    def fps(self):
        return self.meter.fps

    def read(self, timeout=1.0):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            with self._lock:
                if self._frame is not None and self._seq != self._last_seq:
                    self._last_seq = self._seq
                    f, t = self._frame
                    return f, t, None
            time.sleep(0.002)
        return None

    def close(self):
        self._stop = True
        self._th.join(timeout=1)
        self.cap.release()


class VideoSource:
    """Plays a recorded clip. Timestamps come from the file's FPS (deterministic tests);
    with realtime=True it is paced like a camera instead."""

    def __init__(self, path, mirror=False, realtime=False, loop=False):
        self.cap = cv2.VideoCapture(path)
        if not self.cap.isOpened():
            raise RuntimeError(f"cannot open video {path}")
        self.vfps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0
        self.mirror, self.realtime, self.loop = mirror, realtime, loop
        self.i = 0
        self.t0 = time.monotonic()
        self.meter = FpsMeter()

    @property
    def fps(self):
        return self.meter.fps if self.realtime else self.vfps

    def read(self, timeout=1.0):
        ok, f = self.cap.read()
        if not ok and self.loop:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ok, f = self.cap.read()
        if not ok:
            return None
        if self.mirror:
            f = cv2.flip(f, 1)
        t = self.i / self.vfps
        self.i += 1
        if self.realtime:
            delay = self.t0 + t - time.monotonic()
            if delay > 0:
                time.sleep(delay)
            t = time.monotonic()
        self.meter.tick()
        return f, t, None

    def close(self):
        self.cap.release()


# ----------------------------------------------------------------------------- synthetic
DEMO_SCRIPT = [
    {"hand": "Right", "pose": "open_palm", "dur": 0.8, "from": [0.5, 0.6]},
    {"hand": "Right", "pose": "point", "dur": 2.0, "from": [0.30, 0.35], "to": [0.70, 0.62]},
    {"hand": "Right", "pose": "point", "dur": 0.5, "from": [0.70, 0.62]},
    {"hand": "Right", "pose": "pinch", "dur": 0.28, "from": [0.70, 0.62]},
    {"hand": "Right", "pose": "point", "dur": 0.6, "from": [0.70, 0.62]},
    {"hand": "Right", "pose": "pinch", "dur": 1.6, "from": [0.70, 0.62], "to": [0.42, 0.45]},
    {"hand": "Right", "pose": "point", "dur": 0.6, "from": [0.42, 0.45]},
    {"hand": "Right", "pose": "middle_pinch", "dur": 0.5, "from": [0.42, 0.45]},
    {"hand": "Right", "pose": "point", "dur": 0.5, "from": [0.42, 0.45]},
    {"hand": "Right", "pose": "two_fingers", "dur": 1.6, "from": [0.5, 0.75], "to": [0.5, 0.40]},
    {"hand": "Right", "pose": "fist", "dur": 0.6, "from": [0.5, 0.5]},
    {"hand": "Left", "pose": "thumbs_up", "dur": 1.3, "from": [0.35, 0.5]},
    {"hand": "Left", "pose": "fist", "dur": 0.5, "from": [0.35, 0.5]},
    {"hand": "Left", "pose": "thumbs_down", "dur": 0.6, "from": [0.35, 0.5]},
    {"hand": "Left", "pose": "three_fingers", "dur": 1.4, "from": [0.35, 0.70], "to": [0.35, 0.45]},
    {"hand": "Left", "pose": "call", "dur": 0.6, "from": [0.35, 0.5]},
    {"hand": "Left", "pose": "open_palm", "dur": 0.6, "from": [0.35, 0.5]},
    {"hand": None, "dur": 0.5},
]


class SyntheticSource:
    """Scripted virtual hands (no camera, no model): exercises the full tracking/gesture/action
    pipeline. Used by `demo` mode and the end-to-end tests.

    Script: list of {"hand": "Right"|"Left"|None, "pose": ..., "dur": s, "from": [x,y], "to": [x,y]}
    A segment may hold "hands": [seg, seg] for two simultaneous hands.
    """

    def __init__(self, script=None, fps=30.0, size=(1280, 720), noise=0.0012, seed=1, realtime=False, loop=False):
        from .synth import make_hand
        self.make_hand = make_hand
        if isinstance(script, str):
            with open(script, encoding="utf-8") as fh:
                script = json.load(fh)
        self.script = script or DEMO_SCRIPT
        self.vfps, self.size, self.noise = fps, size, noise
        self.rng = np.random.default_rng(seed)
        self.realtime, self.loop = realtime, loop
        self.total = sum(s["dur"] for s in self.script)
        self.i = 0
        self.t0 = time.monotonic()
        self.meter = FpsMeter()

    @property
    def fps(self):
        return self.meter.fps if self.realtime else self.vfps

    def segment_at(self, t):
        acc = 0.0
        for s in self.script:
            if t < acc + s["dur"]:
                return s, (t - acc) / s["dur"]
            acc += s["dur"]
        return None, 0.0

    def _obs(self, s, u):
        a = s.get("from", [0.5, 0.55])
        b = s.get("to", a)
        e = u * u * (3 - 2 * u)
        c = (a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e)
        return self.make_hand(s["pose"], s["hand"], center=c, size=self.size, noise=self.noise, rng=self.rng,
                              roll=s.get("roll"), yaw=s.get("yaw", 0.0), scale=s.get("scale", 1.0))

    def read(self, timeout=1.0):
        if self.realtime:  # follow the wall clock (drops frames if rendering is slow, like a camera)
            if self.i:
                time.sleep(max(0.0, self.t0 + self.i / self.vfps - time.monotonic()))
            self.i = max(self.i, int((time.monotonic() - self.t0) * self.vfps))
            if self.loop and self.i / self.vfps >= self.total:
                self.t0 = time.monotonic()
                self.i = 0
        t = self.i / self.vfps
        if t >= self.total:
            if not self.loop:
                return None
            self.i, t = 0, 0.0
        seg, u = self.segment_at(t)
        self.i += 1
        obs = []
        if seg is not None:
            for s in seg.get("hands", [seg]):
                if s.get("hand"):
                    obs.append(self._obs(s, u))
        W, H = self.size
        frame = np.full((H, W, 3), (46, 40, 36), np.uint8)
        from .synth import draw_hand
        for o in obs:
            draw_hand(frame, o)
        if self.realtime:
            t = self.t0 + t  # monotonic timeline across loops
        self.meter.tick()
        return frame, t, obs

    def close(self):
        pass
