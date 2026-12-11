"""Desktop window mode (OpenCV HighGUI): python -m docscan window [images...] [--camera 0]

One window, two panes: left = live webcam (or the opened photo) with the detected outline
and draggable red corners, right = the corrected + cleaned scan. Status bar at the bottom.

Keys (same as the web UI):
  O open next image (file dialog if tkinter is available, else cycles the paths you passed)
  W webcam on/off     Space scan / capture   A / D rotate left / right   U auto-upright
  M cycle mode (original/color/gray/B&W)     Enter add page to document
  S save image   T extract text (prints to the terminal + saves .txt)   P save PDF
  C clear all    N / B next / previous page   Q or Esc quit
The key handling is a plain method (handle_key) so it can be scripted and tested.
"""
import os
import time
import numpy as np
import cv2

from .session import Session
from .camera import Camera, draw_overlay
from .enhance import MODES

W, H = 1280, 760
PANE_W, PANE_H = 630, 690
WIN = "Smart Document Scanner"


def _fit(img, w, h):
    if img.ndim == 2:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    ih, iw = img.shape[:2]
    f = min(w / float(iw), h / float(ih))
    out = cv2.resize(img, (max(1, int(iw * f)), max(1, int(ih * f))), interpolation=cv2.INTER_AREA)
    return out, f


class Desktop:
    def __init__(self, session_dir, images=(), camera_source=None, auto=False, log=print):
        self.s = Session(session_dir)
        self.images = list(images)
        self.next_image = 0
        self.camera_source = camera_source
        self.auto = auto
        self.cam = None
        self.sel = self.s.pages[-1].id if self.s.pages else None
        self.msg = "O open image  W webcam  Space scan  A/D rotate  Enter add page  T text  P PDF  Q quit"
        self.log = log
        self.quit = False
        self.drag = None
        self.src_geom = None  # (x0, y0, scale) of the source pane image
        self.last_pdf = None

    # ---------- helpers ----------
    @property
    def page(self):
        try:
            return self.s.get(self.sel) if self.sel else None
        except KeyError:
            return None

    def say(self, m):
        self.msg = m
        self.log(m)

    def open_path(self, path):
        img = cv2.imread(path, cv2.IMREAD_COLOR)
        if img is None:
            return self.say("cannot read %s" % path)
        p = self.s.add_image(img, os.path.basename(path))
        self.sel = p.id
        d = p.detection
        self.say("%s: %s" % (os.path.basename(path), "page detected (%d%%)" % (d["score"] * 100) if d["found"]
                             else "no page edge found - using whole image (drag the corners)"))

    def open_next(self):
        path = None
        try:  # a real file dialog when Tk is around
            import tkinter
            from tkinter import filedialog
            root = tkinter.Tk(); root.withdraw()
            path = filedialog.askopenfilename(filetypes=[("Images", "*.jpg *.jpeg *.png *.bmp *.tif *.tiff *.webp")])
            root.destroy()
        except Exception:
            if self.images:
                path = self.images[self.next_image % len(self.images)]
                self.next_image += 1
        if path:
            self.open_path(path)
        else:
            self.say("no image: pass image paths on the command line (python -m docscan window a.jpg b.jpg)")

    def toggle_cam(self):
        if self.cam:
            self.cam.stop()
            self.cam = None
            return self.say("webcam off")
        src = self.camera_source if self.camera_source is not None else 0
        try:
            self.cam = Camera(src, auto_capture=self.auto, on_capture=self._auto).start()
            self.say("webcam on (%s) - Space to capture%s" % (src, ", auto-capture on" if self.auto else ""))
        except IOError as e:
            self.cam = None
            self.say(str(e))

    def _auto(self, frame, det):
        p = self.s.add_image(frame, "webcam-auto-%s" % time.strftime("%H%M%S"), added=True)
        self.sel = p.id
        self.say("auto-captured page %d" % len(self.s.added_pages()))

    # ---------- keys ----------
    def handle_key(self, k):
        p = self.page
        if k in (ord("q"), 27):
            self.quit = True
        elif k == ord("o"):
            self.open_next()
        elif k == ord("w"):
            self.toggle_cam()
        elif k == 32:  # space
            if self.cam:
                frame, _ = self.cam.snapshot()
                if frame is not None:
                    np_ = self.s.add_image(frame, "webcam-%s" % time.strftime("%H%M%S"))
                    self.sel = np_.id
                    self.say("captured - Enter adds it to the document")
            elif p:
                from .detect import detect_document
                det = detect_document(self.s.original(p))
                self.s.update(p.id, quad=det["quad"])
                p.detection = {k2: det[k2] for k2 in ("found", "score", "method", "refined")}
                self.say("re-detected corners")
            else:
                self.open_next()
        elif p is None:
            if k in (ord("a"), ord("d"), ord("u"), ord("m"), 13, 10, ord("s"), ord("t"), ord("p")):
                self.say("open an image (O) or capture from the webcam (W, Space) first")
        elif k == ord("a"):
            self.s.update(p.id, rotate_by=-90); self.say("rotated left (%d)" % self.page.rotation)
        elif k == ord("d"):
            self.s.update(p.id, rotate_by=90); self.say("rotated right (%d)" % self.page.rotation)
        elif k == ord("u"):
            _, ev = self.s.auto_orient(p.id); self.say("auto-upright -> %d deg" % self.page.rotation)
        elif k == ord("m"):
            m = MODES[(MODES.index(p.mode) + 1) % len(MODES)]
            self.s.update(p.id, mode=m); self.say("mode: " + m)
        elif k in (13, 10):
            if not p.added:
                self.s.set_added(p.id, True)
            self.say("page %d in document" % (self.s.added_pages().index(p) + 1))
        elif k == ord("s"):
            self.say("saved " + self.s.save_image(p.id))
        elif k == ord("t"):
            self.say("reading text...")
            self.s.run_ocr(p.id)
            o = self.page.ocr
            path = os.path.join(self.s.root, "text", "%s.txt" % p.name)
            with open(path, "w", encoding="utf-8") as f:
                f.write(o["text"])
            print("\n----- %s (confidence %.1f%%) -----\n%s\n-----" % (p.name, o["confidence"] * 100, o["text"]), flush=True)
            self.say("text: %d chars, %.1f%% confidence, saved %s" % (o["chars"], o["confidence"] * 100, path))
        elif k == ord("p"):
            if not self.s.added_pages():
                return self.say("no pages yet - press Enter to add the current page")
            self.say("building PDF...")
            w = self.s.export()
            self.last_pdf = w["pdf"]
            self.say("PDF saved: %s (%d pages)" % (w["pdf"], w["pages"]))
        elif k == ord("c"):
            self.s.clear(); self.sel = None; self.say("session cleared")
        elif k in (ord("n"), ord("b")):
            ids = [x.id for x in self.s.pages]
            i = ids.index(p.id) + (1 if k == ord("n") else -1)
            self.sel = ids[max(0, min(len(ids) - 1, i))]

    # ---------- mouse: drag corners ----------
    def on_mouse(self, ev, x, y, flags, _):
        p = self.page
        if self.cam or not p or not self.src_geom:
            return
        x0, y0, f = self.src_geom
        pt = np.array([(x - x0) / f, (y - y0) / f])
        q = np.array(p.quad, float)
        if ev == cv2.EVENT_LBUTTONDOWN:
            d = np.linalg.norm(q - pt, axis=1)
            if d.min() * f < 18:
                self.drag = int(d.argmin())
        elif ev == cv2.EVENT_MOUSEMOVE and self.drag is not None:
            q[self.drag] = pt
            p.quad = q.tolist()
        elif ev == cv2.EVENT_LBUTTONUP and self.drag is not None:
            self.drag = None
            self.s.update(p.id, quad=p.quad)
            self.say("corners updated")

    # ---------- drawing ----------
    def compose(self):
        canvas = np.full((H, W, 3), (20, 15, 11), np.uint8)
        p = self.page
        if self.cam:
            frame, det = self.cam.snapshot()
            if frame is not None:
                src, f = _fit(draw_overlay(frame, det, self.cam.status(), max_w=1280), PANE_W, PANE_H)
                self.src_geom = None
            else:
                src = None
        elif p:
            img = self.s.original(p)
            src, f = _fit(img, PANE_W, PANE_H)
            q = (np.array(p.quad) * f).astype(np.int32)
            cv2.polylines(src, [q], True, (120, 220, 80), 2, cv2.LINE_AA)
            for c in q:
                cv2.circle(src, tuple(int(v) for v in c), 7, (60, 60, 235), -1, cv2.LINE_AA)
        else:
            src = None
        if src is not None:
            x0 = 10 + (PANE_W - src.shape[1]) // 2
            y0 = 10 + (PANE_H - src.shape[0]) // 2
            canvas[y0:y0 + src.shape[0], x0:x0 + src.shape[1]] = src
            if not self.cam and p:
                self.src_geom = (x0, y0, f)
        else:
            cv2.putText(canvas, "O: open image   W: webcam", (150, 360), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (180, 180, 180), 1, cv2.LINE_AA)
        if p:
            sc, _ = _fit(self.s.clean(p), PANE_W, PANE_H)
            x0 = 640 + (PANE_W - sc.shape[1]) // 2
            y0 = 10 + (PANE_H - sc.shape[0]) // 2
            canvas[y0:y0 + sc.shape[0], x0:x0 + sc.shape[1]] = sc
            tag = "%s | %s | %d deg | %s" % (p.name[:28], p.mode, p.rotation, "in document" if p.added else "draft (Enter to add)")
            cv2.putText(canvas, tag, (650, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (40, 200, 240), 1, cv2.LINE_AA)
        cv2.rectangle(canvas, (0, H - 60), (W, H), (30, 24, 20), -1)
        cv2.putText(canvas, self.msg[:150], (14, H - 34), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (235, 235, 235), 1, cv2.LINE_AA)
        info = "pages in document: %d   |   session: %s" % (len(self.s.added_pages()), self.s.root)
        cv2.putText(canvas, info[:150], (14, H - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (150, 160, 170), 1, cv2.LINE_AA)
        return canvas

    def run(self, script=None, snapshot=None):
        """Interactive loop. script = list of keys to play (testing / demos); snapshot =
        save the final frame as PNG."""
        cv2.namedWindow(WIN, cv2.WINDOW_AUTOSIZE)
        cv2.setMouseCallback(WIN, self.on_mouse)
        script = list(script or [])
        try:
            while not self.quit:
                frame = self.compose()
                cv2.imshow(WIN, frame)
                k = cv2.waitKey(30) & 0xFF
                if script:
                    k = script.pop(0)
                    if k == "wait":
                        time.sleep(1.0); continue
                if k != 255:
                    self.handle_key(k)
                if script == [] and snapshot is not None:
                    cv2.imwrite(snapshot, self.compose())
                    snapshot = None
                    self.quit = True
        finally:
            if self.cam:
                self.cam.stop()
            cv2.destroyAllWindows()
