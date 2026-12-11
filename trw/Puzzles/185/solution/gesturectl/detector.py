"""MediaPipe Hand Landmarker (Tasks API), run fully on-device from a local .task model file."""
from __future__ import annotations

import ctypes
import glob
import os
import time

import numpy as np


def _preload_gl():
    """libmediapipe.so links libEGL/libGLESv2. Desktops have them; minimal servers may not.
    If GESTURECTL_LIBDIR (or .venv/egl) holds copies, load them globally first."""
    dirs = [os.environ.get("GESTURECTL_LIBDIR", "")]
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    dirs.append(os.path.join(here, ".venv", "egl"))
    for d in dirs:
        if d and os.path.isdir(d):
            for name in ("libGLdispatch.so.0", "libEGL.so.1", "libGLESv2.so.2"):
                for f in glob.glob(os.path.join(d, name)):
                    try:
                        ctypes.CDLL(f, mode=ctypes.RTLD_GLOBAL)
                    except OSError:
                        pass


class HandDetector:
    def __init__(self, cfg: dict, mirror: bool = True):
        _preload_gl()
        os.environ.setdefault("GLOG_minloglevel", "2")
        try:  # mediapipe imports matplotlib, which wants a writable config dir
            os.makedirs(os.path.expanduser("~/.config/matplotlib"), exist_ok=True)
        except OSError:
            os.environ.setdefault("MPLCONFIGDIR", os.path.join(__import__("tempfile").gettempdir(), "gesturectl-mpl"))
        import mediapipe as mp
        from mediapipe.tasks.python import BaseOptions, vision
        self.mp = mp
        d = cfg["detection"]
        model = d["model"]
        if not os.path.exists(model):
            raise FileNotFoundError(f"hand model not found: {model} (see README: models/hand_landmarker.task)")
        opts = vision.HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=model),
            running_mode=vision.RunningMode.VIDEO,
            num_hands=int(d["max_hands"]),
            min_hand_detection_confidence=float(d["min_detection_confidence"]),
            min_hand_presence_confidence=float(d["min_presence_confidence"]),
            min_tracking_confidence=float(d["min_tracking_confidence"]),
        )
        self.landmarker = vision.HandLandmarker.create_from_options(opts)
        self.inference_width = int(d.get("inference_width") or 0)
        self.mirror = mirror
        self.last_ts = -1
        self.ms = 0.0

    def detect(self, frame_bgr: np.ndarray, t: float):
        """frame_bgr is the frame as displayed (already mirrored if mirror=True)."""
        import cv2
        from .hand import HandObservation
        h, w = frame_bgr.shape[:2]
        img = frame_bgr
        if self.inference_width and w > self.inference_width:
            s = self.inference_width / w
            img = cv2.resize(frame_bgr, (self.inference_width, int(round(h * s))), interpolation=cv2.INTER_AREA)
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        ts = int(t * 1000)
        if ts <= self.last_ts:
            ts = self.last_ts + 1
        self.last_ts = ts
        t0 = time.perf_counter()
        res = self.landmarker.detect_for_video(self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=rgb), ts)
        self.ms = (time.perf_counter() - t0) * 1000
        out = []
        for lm, wl, hd in zip(res.hand_landmarks, res.hand_world_landmarks, res.handedness):
            label = hd[0].category_name
            # MediaPipe assumes a mirrored (selfie) image; un-mirrored frames swap the labels.
            if not self.mirror:
                label = "Left" if label == "Right" else "Right"
            out.append(HandObservation(
                np.array([[p.x, p.y, p.z] for p in lm], dtype=np.float64),
                np.array([[p.x, p.y, p.z] for p in wl], dtype=np.float64),
                label, float(hd[0].score), w / h))
        return out

    def close(self):
        try:
            self.landmarker.close()
        except Exception:
            pass
