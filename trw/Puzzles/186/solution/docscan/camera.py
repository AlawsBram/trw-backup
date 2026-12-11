"""Live webcam input: a background thread reads frames from cv2.VideoCapture, runs a fast
page detection on each, and decides when the page is held still enough to capture.

Source can be a camera index ("0"), a video file or a stream URL - cv2.VideoCapture
treats them all the same, which is also how the tests feed it a recorded 'webcam'.

Auto-capture rule: the detected quad must be found with score >= 0.6 and move less than
1.2% of the frame diagonal (per corner) for STABLE_FRAMES consecutive frames. After one
auto-capture the page has to leave (or move a lot) before another can fire, so holding a
page still never produces a stack of duplicates.
"""
import threading
import time
import numpy as np
import cv2
from .detect import detect_document

STABLE_FRAMES = 8


def parse_source(src):
    if isinstance(src, int):
        return src
    s = str(src).strip()
    return int(s) if s.isdigit() else s


class Camera:
    def __init__(self, source=0, width=1280, height=720, auto_capture=False, on_capture=None,
                 loop_files=True):
        self.source = parse_source(source)
        self.size = (width, height)
        self.auto_capture = auto_capture
        self.on_capture = on_capture
        self.loop_files = loop_files
        self.cap = None
        self.thread = None
        self.running = False
        self.lock = threading.Lock()
        self.frame = None          # latest full-res BGR frame
        self.det = None            # latest detection on it
        self.frame_id = 0
        self.fps = 0.0
        self.error = None
        self.stable = 0
        self.armed = True          # may auto-capture (re-armed when the page leaves)
        self.captures = 0
        self._last_q = None
        self._cond = threading.Condition(self.lock)

    # ---------- lifecycle ----------
    def start(self):
        cap = cv2.VideoCapture(self.source)
        if isinstance(self.source, int):
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.size[0])
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.size[1])
        if not cap.isOpened():
            self.error = "cannot open camera/video source %r" % (self.source,)
            raise IOError(self.error)
        self.cap = cap
        self.file_fps = cap.get(cv2.CAP_PROP_FPS) if not isinstance(self.source, int) else 0
        self.running = True
        self.thread = threading.Thread(target=self._loop, name="camera", daemon=True)
        self.thread.start()
        return self

    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join(timeout=3)
        if self.cap:
            self.cap.release()
        self.cap = None

    # ---------- loop ----------
    def _loop(self):
        t_prev = time.time()
        while self.running:
            t0 = time.time()
            ok, frame = self.cap.read()
            if not ok:
                if self.file_fps and self.loop_files:
                    self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue
                self.error = "camera stopped delivering frames"
                self.running = False
                break
            det = detect_document(frame, refine=False, work_side=480, min_score=0.45)
            self._update_stability(frame, det)
            now = time.time()
            dt = now - t_prev
            t_prev = now
            if dt > 0:
                self.fps = 0.85 * self.fps + 0.15 * (1.0 / dt) if self.fps else 1.0 / dt
            with self._cond:
                self.frame, self.det = frame, det
                self.frame_id += 1
                self._cond.notify_all()
            if self.file_fps:  # play recorded video at its real speed
                time.sleep(max(0.0, 1.0 / self.file_fps - (time.time() - t0)))

    def _update_stability(self, frame, det):
        h, w = frame.shape[:2]
        diag = (w * w + h * h) ** 0.5
        if det["found"] and det["score"] >= 0.6:
            q = np.array(det["quad"], np.float32)
            if self._last_q is not None and np.max(np.linalg.norm(q - self._last_q, axis=1)) < 0.012 * diag:
                self.stable += 1
            else:
                self.stable = 1 if self._last_q is None else 0
                if self._last_q is not None and np.max(np.linalg.norm(q - self._last_q, axis=1)) > 0.08 * diag:
                    self.armed = True  # page moved a lot: a new page
            self._last_q = q
        else:
            self.stable = 0
            self._last_q = None
            self.armed = True  # page gone: re-arm
        if self.auto_capture and self.armed and self.stable >= STABLE_FRAMES:
            self.armed = False
            self.captures += 1
            if self.on_capture:
                try:
                    self.on_capture(frame.copy(), det)
                except Exception as e:  # never kill the camera thread
                    self.error = "auto-capture failed: %s" % e

    # ---------- access ----------
    def snapshot(self):
        with self.lock:
            if self.frame is None:
                return None, None
            return self.frame.copy(), dict(self.det)

    def wait_frame(self, after_id, timeout=2.0):
        with self._cond:
            self._cond.wait_for(lambda: self.frame_id > after_id or not self.running, timeout)
            return self.frame_id

    def status(self):
        with self.lock:
            fr = self.frame
            d = self.det
            return {"running": self.running, "source": str(self.source), "fps": round(self.fps, 1),
                    "resolution": [int(fr.shape[1]), int(fr.shape[0])] if fr is not None else None,
                    "found": bool(d and d["found"]), "score": d["score"] if d else 0,
                    "stable": self.stable, "stable_needed": STABLE_FRAMES, "auto_capture": self.auto_capture,
                    "armed": self.armed, "captures": self.captures, "error": self.error,
                    "frame_id": self.frame_id}


def draw_overlay(frame, det, status=None, max_w=960):
    """Preview frame with the detected outline, corner dots, and FPS/resolution badge."""
    h, w = frame.shape[:2]
    f = min(1.0, max_w / float(w))
    img = cv2.resize(frame, (int(w * f), int(h * f)), interpolation=cv2.INTER_AREA) if f < 1 else frame.copy()
    if det and det.get("found"):
        q = (np.array(det["quad"], np.float32) * f).astype(np.int32)
        stable = status and status["stable"] >= status["stable_needed"]
        col = (80, 220, 120) if stable else (60, 200, 255)
        overlay = img.copy()
        cv2.fillPoly(overlay, [q], col)
        img = cv2.addWeighted(overlay, 0.12, img, 0.88, 0)
        cv2.polylines(img, [q], True, col, 3, cv2.LINE_AA)
        for p in q:
            cv2.circle(img, tuple(int(v) for v in p), 8, (40, 40, 230), -1, cv2.LINE_AA)
    if status:
        txt = "FPS %.1f  %dx%d" % (status["fps"], w, h)
        cv2.rectangle(img, (10, img.shape[0] - 44), (10 + 12 * len(txt), img.shape[0] - 10), (20, 22, 26), -1)
        cv2.putText(img, txt, (18, img.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (230, 230, 230), 1, cv2.LINE_AA)
        if status.get("stable_needed") and det and det.get("found"):
            frac = min(status["stable"] / float(status["stable_needed"]), 1.0)
            cv2.rectangle(img, (0, 0), (int(img.shape[1] * frac), 5), (80, 220, 120), -1)
    return img
