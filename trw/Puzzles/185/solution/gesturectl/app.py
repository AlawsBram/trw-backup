"""Main loop + CLI."""
from __future__ import annotations

import argparse
import json
import os
import signal
import sys
import time

import cv2

from . import config as C
from .actions import DryRunBackend, SystemBackend, screen_size
from .controller import Controller
from .overlay import draw_hud
from .sources import CameraSource, FpsMeter, SyntheticSource, VideoSource
from .tracker import HandTracker

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WINDOW = "Gesture Control"


class App:
    def __init__(self, cfg, source, backend, detector=None, config_path=None, window=True,
                 log_path=None, save_dir=None, save_every=0, record=None, hotkeys=True):
        self.cfg = cfg
        self.source = source
        self.backend = backend
        self.detector = detector
        self.tracker = HandTracker(cfg)
        self.controller = Controller(cfg, backend)
        self.watcher = C.ConfigWatcher(config_path)
        self.window = window
        self.tracks = []
        self.loop_meter = FpsMeter()
        self.infer_ms = 0.0
        self.show_landmarks = True
        self.show_help = False
        self.paused = False
        self.running = True
        self.config_error = None
        self.last_volume_t = -1e9
        self._log_seen = 0
        self.frames = 0
        self.gesture_frames: dict = {}
        self.log = open(log_path, "w", encoding="utf-8") if log_path else None
        self.save_dir, self.save_every = save_dir, save_every
        self.writer = None
        self._window_made = False
        self.record = record
        self.hotkeys = None
        if hotkeys and window:
            self._start_hotkeys()

    # ------------------------------------------------------------------ properties for the HUD
    @property
    def cam_fps(self):
        return self.source.fps

    @property
    def loop_fps(self):
        return self.loop_meter.fps

    # ------------------------------------------------------------------ hotkeys (work while another app has focus)
    def _start_hotkeys(self):
        hk = self.cfg.get("hotkeys") or {}
        try:
            from pynput import keyboard
            binds = {}
            if hk.get("toggle"):
                binds[hk["toggle"]] = lambda: setattr(self, "_toggle_req", True)
            if hk.get("quit"):
                binds[hk["quit"]] = lambda: setattr(self, "running", False)
            if binds:
                # Listener + HotKey (rather than GlobalHotKeys) so injected key events (remote
                # desktops, accessibility tools, the automated test) are honoured too.
                hks = [keyboard.HotKey(keyboard.HotKey.parse(combo), cb) for combo, cb in binds.items()]

                def on_press(key, *_):
                    for h in hks:
                        h.press(self.hotkeys.canonical(key))

                def on_release(key, *_):
                    for h in hks:
                        h.release(self.hotkeys.canonical(key))
                self.hotkeys = keyboard.Listener(on_press=on_press, on_release=on_release)
                self.hotkeys.daemon = True
                self.hotkeys.start()
        except Exception as e:  # no display server / unsupported platform: window keys still work
            print(f"[gesturectl] global hotkeys unavailable: {e}", file=sys.stderr)

    # ------------------------------------------------------------------ keys
    def handle_key(self, k, now):
        if k < 0:
            return
        k &= 0xFF
        if k in (ord("q"), 27):
            self.running = False
        elif k in (ord(" "), ord("e")):
            self.controller.set_enabled(not self.controller.enabled, now)
        elif k == ord("d"):
            self.controller.set_enabled(False, now)
        elif k == ord("p"):
            self.paused = not self.paused
            if self.paused:
                self.controller.release_all("paused")
        elif k == ord("l"):
            self.show_landmarks = not self.show_landmarks
        elif k == ord("h"):
            self.show_help = not self.show_help
        elif k == ord("m") and hasattr(self.source, "mirror"):
            self.source.mirror = not self.source.mirror
            if self.detector and isinstance(self.source, CameraSource):
                self.detector.mirror = self.source.mirror
            self.tracker.reconfigure(self.cfg)
        elif k == ord("r"):
            self.reload(force=True)

    def reload(self, force=False):
        new = self.watcher.poll(force=force)
        self.config_error = self.watcher.error
        if new is not None:
            new["detection"]["model"] = self.cfg["detection"]["model"]
            self.cfg = new
            self.tracker.reconfigure(new)
            self.controller.reconfigure(new)
            self.controller._event(time.monotonic(), "config reloaded")

    # ------------------------------------------------------------------ loop
    def step(self):
        r = self.source.read()
        if r is None:
            return False
        frame, t, given = r
        if getattr(self, "_toggle_req", False):
            self._toggle_req = False
            self.controller.set_enabled(not self.controller.enabled, t)
        if self.frames % 15 == 0 and self.watcher.path:
            self.reload()
        if not self.paused:
            if given is not None:
                obs = given
                self.infer_ms = 0.0
            else:
                obs = self.detector.detect(frame, t)
                self.infer_ms = self.detector.ms
            self.tracks, dropped = self.tracker.update(obs, t)
            self.controller.step(self.tracks, dropped, t)
        for ent in self.backend.log[self._log_seen:]:
            if ent[1] == "volume":
                self.last_volume_t = t
        self._log_seen = len(self.backend.log)
        for tr in self.tracks:
            if tr.gesture:
                key = f"{tr.handedness}:{tr.gesture}"
                self.gesture_frames[key] = self.gesture_frames.get(key, 0) + 1
        if self.log:
            self.log.write(json.dumps({
                "t": round(t, 4), "enabled": self.controller.enabled,
                "hands": [{"id": tr.id, "hand": tr.handedness, "cand": tr.candidate, "gesture": tr.gesture,
                           "pinch": round(tr.feat.pinch, 3)} for tr in self.tracks],
                "cursor": list(self.backend.pos), "pressed": self.backend.pressed,
                "events": [e for (et, e) in self.controller.events if et == t],
            }) + "\n")
        self.loop_meter.tick()
        self.frames += 1
        need_draw = self.window or self.record or (self.save_dir and self.save_every and self.frames % self.save_every == 0)
        if need_draw:
            vis = frame.copy()
            draw_hud(vis, self, t)
            if self.record:
                if self.writer is None:
                    h, w = vis.shape[:2]
                    self.writer = cv2.VideoWriter(self.record, cv2.VideoWriter_fourcc(*"MJPG"), 30, (w, h))
                self.writer.write(vis)
            if self.save_dir and self.save_every and self.frames % self.save_every == 0:
                os.makedirs(self.save_dir, exist_ok=True)
                cv2.imwrite(os.path.join(self.save_dir, f"frame_{self.frames:05d}.jpg"), vis, [cv2.IMWRITE_JPEG_QUALITY, 88])
            if self.window:
                if not self._window_made:
                    # GUI_NORMAL: no Qt toolbar / right-click context menu. A gesture right-click landing on
                    # the preview would otherwise open a modal menu and freeze the video loop.
                    cv2.namedWindow(WINDOW, cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO | cv2.WINDOW_GUI_NORMAL)
                    cv2.resizeWindow(WINDOW, vis.shape[1], vis.shape[0])
                    cv2.setMouseCallback(WINDOW, lambda *a: None)
                    self._window_made = True
                cv2.imshow(WINDOW, vis)
                self.handle_key(cv2.waitKey(1), t)
                try:
                    if cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
                        self.running = False  # window closed with the X button
                except cv2.error:
                    pass
        return True

    def run(self, max_frames=0):
        try:
            while self.running:
                if not self.step():
                    break
                if max_frames and self.frames >= max_frames:
                    break
        finally:
            self.shutdown()
        return self.summary()

    def shutdown(self):
        """Safe exit: never leave a mouse button pressed, always free the camera."""
        try:
            self.controller.release_all("exit")
            self.backend.close()
        finally:
            self.source.close()
            if self.detector:
                self.detector.close()
            if self.writer:
                self.writer.release()
            if self.log:
                self.log.close()
            if self.hotkeys:
                self.hotkeys.stop()
            if self.window:
                cv2.destroyAllWindows()

    def summary(self):
        b = self.backend
        evs = [e for e in b.log]
        return {
            "frames": self.frames,
            "loop_fps": round(self.loop_fps, 1),
            "gesture_frames": self.gesture_frames,
            "actions": {k: sum(1 for e in evs if e[1] == k) for k in ("press", "release", "click", "scroll", "volume", "key", "media")},
            "scroll_total": sum(e[2][0] for e in evs if e[1] == "scroll"),
            "clicks": [e[2][0] for e in evs if e[1] == "click"],
            "volume_ops": [e[2][0] for e in evs if e[1] == "volume"],
            "cursor": list(b.pos),
            "pressed_at_exit": b.pressed,
        }


def build_parser():
    p = argparse.ArgumentParser(prog="gesturectl", description="Control the computer with hand gestures (webcam, fully local).")
    p.add_argument("--config", default=os.path.join(HERE, "gestures.json"), help="gesture mapping JSON (default: gestures.json)")
    src = p.add_mutually_exclusive_group()
    src.add_argument("--camera", type=int, default=None, help="webcam index (default from config)")
    src.add_argument("--video", help="process a recorded video instead of the webcam")
    src.add_argument("--demo", nargs="?", const="builtin", help="scripted virtual hand (no camera/model); optional script JSON")
    p.add_argument("--dry-run", action="store_true", help="recognise and log, but do not touch the real mouse/volume")
    p.add_argument("--no-window", action="store_true", help="headless (no preview window)")
    p.add_argument("--realtime", action="store_true", help="pace --video/--demo at real speed")
    p.add_argument("--loop", action="store_true", help="loop --video/--demo")
    p.add_argument("--mirror", choices=("on", "off"), help="override camera.mirror")
    p.add_argument("--max-frames", type=int, default=0)
    p.add_argument("--log", help="write per-frame JSONL log")
    p.add_argument("--save-frames", help="directory for annotated JPEG snapshots")
    p.add_argument("--save-every", type=int, default=30)
    p.add_argument("--record", help="write the annotated preview to this .avi")
    p.add_argument("--disabled", action="store_true", help="start with control OFF")
    p.add_argument("--check-config", action="store_true", help="validate the config, print the per-hand mapping and exit")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        cfg = C.load(args.config if os.path.exists(args.config) else None)
    except C.ConfigError as e:
        print(f"config error: {e}", file=sys.stderr)
        return 2
    if args.check_config:
        print(f"config OK: {args.config}")
        for hand in ("Right", "Left"):
            print(f"\n{hand} hand:")
            for g, s in C.mapping_for(cfg, hand).items():
                print(f"  {g:<14} -> {s['action']}  ({C.action_kind(s['action'])})")
        return 0
    if args.disabled:
        cfg["start_enabled"] = False
    mirror = (False if args.video else cfg["camera"]["mirror"]) if args.mirror is None else args.mirror == "on"
    detector = None
    if args.demo:
        source = SyntheticSource(None if args.demo == "builtin" else args.demo, realtime=args.realtime or not args.no_window, loop=args.loop)
    else:
        from .detector import HandDetector
        if args.video:
            source = VideoSource(args.video, mirror=mirror, realtime=args.realtime, loop=args.loop)
        else:
            cam = cfg["camera"]
            source = CameraSource(cam["index"] if args.camera is None else args.camera, cam["width"], cam["height"], cam["fps"], mirror)
        # MediaPipe's Left/Right labels assume a selfie (mirror-image) frame. A flipped webcam feed is one;
        # an un-flipped webcam is not. Video files are assumed to be selfie-oriented recordings.
        detector = HandDetector(cfg, mirror=True if args.video else mirror)
    scr = screen_size(cfg.get("screen")) if not args.dry_run else tuple(cfg.get("screen") or (1920, 1080))
    backend = DryRunBackend(scr) if args.dry_run else SystemBackend(scr, cfg["volume"]["step"])
    app = App(cfg, source, backend, detector, config_path=args.config if os.path.exists(args.config) else None,
              window=not args.no_window, log_path=args.log, save_dir=args.save_frames, save_every=args.save_every,
              record=args.record)

    def _stop(*_):
        app.running = False
    signal.signal(signal.SIGINT, _stop)
    signal.signal(signal.SIGTERM, _stop)
    print(f"[gesturectl] backend={backend.name} screen={scr[0]}x{scr[1]} control={'ON' if app.controller.enabled else 'OFF'}"
          " — keys: space toggle, h help, q quit", file=sys.stderr)
    summary = app.run(args.max_frames)
    print(json.dumps(summary))
    return 0
