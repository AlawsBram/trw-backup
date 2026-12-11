"""Local web UI: python -m docscan serve  ->  http://127.0.0.1:8765

Python stdlib HTTP server (no framework). Binds to 127.0.0.1 only: images and text never
leave the computer, the browser is just the display. The webcam is opened by *Python*
(cv2.VideoCapture) and streamed to the page as MJPEG with the live detection overlay.
"""
import json
import mimetypes
import os
import re
import threading
import time
import traceback
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs, unquote
import numpy as np
import cv2

from .session import Session
from .camera import Camera, draw_overlay
from .detect import detect_document
from .enhance import MODES
from . import __version__

WEB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web")
MAX_UPLOAD = 40 * 1024 * 1024


class App:
    def __init__(self, session_dir, camera_source=None):
        self.session = Session(session_dir)
        self.camera = None
        self.cam_lock = threading.Lock()
        self.default_source = camera_source if camera_source is not None else "0"
        self.events = 0  # bumps on any change so the UI can poll cheaply

    def bump(self):
        self.events += 1

    def start_camera(self, source=None, auto=False):
        with self.cam_lock:
            if self.camera:
                self.camera.stop()
            cam = Camera(source if source not in (None, "") else self.default_source,
                         auto_capture=auto, on_capture=self._auto_captured)
            try:
                cam.start()
            except IOError:
                self.camera = None
                raise
            self.camera = cam
            self.bump()
            return cam

    def stop_camera(self):
        with self.cam_lock:
            if self.camera:
                self.camera.stop()
            self.camera = None
            self.bump()

    def _auto_captured(self, frame, det):
        # full-resolution detection with sub-pixel refinement for the actual scan
        p = self.session.add_image(frame, "webcam-auto-%s" % time.strftime("%H%M%S"), added=True)
        self.bump()
        return p

    def capture(self):
        if not self.camera:
            raise ValueError("webcam is not running")
        frame, _ = self.camera.snapshot()
        if frame is None:
            raise ValueError("no frame yet")
        p = self.session.add_image(frame, "webcam-%s" % time.strftime("%H%M%S"))
        self.bump()
        return p

    def state(self):
        s = self.session
        return {"version": __version__, "events": self.events, "session_dir": s.root, "modes": MODES,
                "pages": [p.to_json() for p in s.pages],
                "camera": self.camera.status() if self.camera else {"running": False},
                "exports": {fn: os.path.exists(os.path.join(s.root, fn)) for fn in ("document.pdf", "document.txt")}}


def _jpeg(img, w=None, q=85):
    if w and img.shape[1] > w:
        f = w / float(img.shape[1])
        img = cv2.resize(img, (int(w), max(1, int(img.shape[0] * f))), interpolation=cv2.INTER_AREA)
    return cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, q])[1].tobytes()


class Handler(BaseHTTPRequestHandler):
    app = None
    protocol_version = "HTTP/1.1"
    server_version = "docscan/" + __version__

    def log_message(self, fmt, *args):
        if os.environ.get("DOCSCAN_LOG"):
            super().log_message(fmt, *args)

    # ---------- helpers ----------
    def send(self, code, body=b"", ctype="application/json", headers=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body).encode()
        elif isinstance(body, str):
            body = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def err(self, code, msg):
        self.send(code, {"error": msg})

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_UPLOAD:
            raise ValueError("upload too large (max 40 MB)")
        return self.rfile.read(n) if n else b""

    def json_body(self):
        b = self.body()
        return json.loads(b) if b else {}

    # ---------- routing ----------
    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        self._route("GET")

    def do_POST(self):
        self._route("POST")

    def do_DELETE(self):
        self._route("DELETE")

    def _route(self, method):
        u = urlparse(self.path)
        path, qs = unquote(u.path), parse_qs(u.query, keep_blank_values=True)
        try:
            for m, pat, fn in ROUTES:
                if m == method:
                    mt = re.fullmatch(pat, path)
                    if mt:
                        return fn(self, qs, *mt.groups())
            self.err(404, "not found")
        except KeyError as e:
            self.err(404, "no such page %s" % e)
        except (ValueError, IOError) as e:
            self.err(400, str(e))
        except BrokenPipeError:
            pass
        except Exception as e:  # pragma: no cover
            traceback.print_exc()
            self.err(500, "%s: %s" % (type(e).__name__, e))

    # ---------- static ----------
    def static(self, qs, name="index.html"):
        name = name or "index.html"
        full = os.path.normpath(os.path.join(WEB, name))
        if not full.startswith(WEB + os.sep) or not os.path.isfile(full):
            return self.err(404, "not found")
        ctype = mimetypes.guess_type(full)[0] or "application/octet-stream"
        with open(full, "rb") as f:
            self.send(200, f.read(), ctype + ("; charset=utf-8" if ctype.startswith("text/") or ctype.endswith("javascript") else ""))

    # ---------- api ----------
    def api_state(self, qs):
        self.send(200, self.app.state())

    def api_upload(self, qs):
        data = self.body()
        img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR) if data else None
        if img is None:
            raise ValueError("could not decode the image (use JPG, PNG, BMP, TIFF or WEBP)")
        name = (qs.get("name") or ["upload"])[0]
        mode = (qs.get("mode") or ["gray"])[0]
        if mode not in MODES:
            mode = "gray"
        p = self.app.session.add_image(img, name, mode=mode)
        self.app.bump()
        self.send(200, p.to_json())

    def api_page(self, qs, pid):
        self.send(200, self.app.session.get(pid).to_json(full="full" in qs))

    def api_page_update(self, qs, pid):
        b = self.json_body()
        s = self.app.session
        if "added" in b:
            s.set_added(pid, bool(b["added"]))
        if "name" in b:
            s.get(pid).name = str(b["name"])[:60]
            s.save()
        quad = b.get("quad")
        if b.get("redetect"):
            det = detect_document(s.original(s.get(pid)))
            quad = det["quad"]
        p = s.update(pid, quad=quad, rotation=b.get("rotation"), mode=b.get("mode"), rotate_by=b.get("rotate_by"))
        if b.get("redetect"):
            p.detection = {k: det[k] for k in ("found", "score", "method", "refined")}
            s.save()
        self.app.bump()
        self.send(200, p.to_json())

    def api_page_ocr(self, qs, pid):
        p = self.app.session.run_ocr(pid, force="force" in qs)
        self.app.bump()
        self.send(200, p.to_json(full=True))

    def api_page_orient(self, qs, pid):
        p, ev = self.app.session.auto_orient(pid)
        self.app.bump()
        self.send(200, dict(p.to_json(), evidence=ev))

    def api_page_save(self, qs, pid):
        path = self.app.session.save_image(pid)
        self.send(200, {"path": path})

    def api_page_delete(self, qs, pid):
        self.app.session.remove(pid)
        self.app.bump()
        self.send(200, {"ok": True})

    def api_reorder(self, qs):
        self.app.session.reorder(self.json_body().get("ids", []))
        self.app.bump()
        self.send(200, {"ok": True})

    def api_export(self, qs):
        b = self.json_body()
        w = self.app.session.export(title=str(b.get("title") or "Scanned document")[:120])
        self.app.bump()
        w["urls"] = {"pdf": "/download/document.pdf", "txt": "/download/document.txt"}
        self.send(200, w)

    def api_demo(self, qs):
        """Load the bundled demo photos (4 pages photographed on different surfaces)."""
        d = os.path.join(os.path.dirname(WEB), "samples")
        names = ["01_wood_tilted.jpg", "02_desk_perspective.jpg", "03_fabric_rotated.jpg", "04_light_table.jpg"]
        if not all(os.path.exists(os.path.join(d, n)) for n in names):
            from .samples import make_samples
            make_samples(d)
        out = [self.app.session.add_image(cv2.imread(os.path.join(d, n)), n, added=True).to_json() for n in names]
        self.app.bump()
        self.send(200, out)

    def api_clear(self, qs):
        self.app.session.clear()
        self.app.bump()
        self.send(200, {"ok": True})

    def api_cam_start(self, qs):
        b = self.json_body()
        cam = self.app.start_camera(b.get("source"), bool(b.get("auto")))
        self.send(200, cam.status())

    def api_cam_stop(self, qs):
        self.app.stop_camera()
        self.send(200, {"running": False})

    def api_cam_auto(self, qs):
        cam = self.app.camera
        if not cam:
            raise ValueError("webcam is not running")
        cam.auto_capture = bool(self.json_body().get("on"))
        cam.armed = True
        self.send(200, cam.status())

    def api_cam_capture(self, qs):
        self.send(200, self.app.capture().to_json())

    def mjpeg(self, qs):
        cam = self.app.camera
        if not cam:
            return self.err(409, "webcam is not running")
        self.send_response(200)
        self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "close")
        self.end_headers()
        last = 0
        try:
            while cam.running and self.app.camera is cam:
                last = cam.wait_frame(last, timeout=2.0)
                frame, det = cam.snapshot()
                if frame is None:
                    continue
                jpg = _jpeg(draw_overlay(frame, det, cam.status()), q=75)
                self.wfile.write(b"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: %d\r\n\r\n" % len(jpg))
                self.wfile.write(jpg + b"\r\n")
        except (BrokenPipeError, ConnectionResetError):
            pass
        self.close_connection = True

    def image(self, qs, pid, kind):
        s = self.app.session
        p = s.get(pid)
        w = int((qs.get("w") or [0])[0]) or None
        if kind == "original":
            img = s.original(p)
        elif kind == "flat":
            img = s.flat(p)
        elif kind == "scan":
            img = s.clean(p)
        else:
            return self.err(404, "unknown image kind")
        if "png" in qs:
            return self.send(200, cv2.imencode(".png", img)[1].tobytes(), "image/png",
                             {"Content-Disposition": 'attachment; filename="%s-scan.png"' % re.sub(r"[^\w.-]", "_", p.name)})
        self.send(200, _jpeg(img, w), "image/jpeg")

    def download(self, qs, name):
        if name not in ("document.pdf", "document.txt"):
            return self.err(404, "not found")
        full = os.path.join(self.app.session.root, name)
        if not os.path.exists(full):
            return self.err(404, "export the document first")
        with open(full, "rb") as f:
            data = f.read()
        ctype = "application/pdf" if name.endswith(".pdf") else "text/plain; charset=utf-8"
        disp = "inline" if "inline" in qs else 'attachment; filename="%s"' % name
        self.send(200, data, ctype, {"Content-Disposition": disp})

    def page_text(self, qs, pid):
        p = self.app.session.get(pid)
        self.send(200, (p.ocr or {}).get("text", ""), "text/plain; charset=utf-8",
                  {"Content-Disposition": 'attachment; filename="%s.txt"' % re.sub(r"[^\w.-]", "_", p.name)})


PID = r"([0-9a-f]{8})"
ROUTES = [
    ("GET", r"/", Handler.static),
    ("GET", r"/static/([\w.-]+)", Handler.static),
    ("GET", r"/api/state", Handler.api_state),
    ("POST", r"/api/upload", Handler.api_upload),
    ("GET", r"/api/page/" + PID, Handler.api_page),
    ("POST", r"/api/page/" + PID, Handler.api_page_update),
    ("DELETE", r"/api/page/" + PID, Handler.api_page_delete),
    ("POST", r"/api/page/" + PID + r"/ocr", Handler.api_page_ocr),
    ("POST", r"/api/page/" + PID + r"/orient", Handler.api_page_orient),
    ("POST", r"/api/page/" + PID + r"/save-image", Handler.api_page_save),
    ("GET", r"/api/page/" + PID + r"/text", Handler.page_text),
    ("POST", r"/api/reorder", Handler.api_reorder),
    ("POST", r"/api/export", Handler.api_export),
    ("POST", r"/api/clear", Handler.api_clear),
    ("POST", r"/api/demo", Handler.api_demo),
    ("POST", r"/api/camera/start", Handler.api_cam_start),
    ("POST", r"/api/camera/stop", Handler.api_cam_stop),
    ("POST", r"/api/camera/auto", Handler.api_cam_auto),
    ("POST", r"/api/camera/capture", Handler.api_cam_capture),
    ("GET", r"/camera\.mjpg", Handler.mjpeg),
    ("GET", r"/img/" + PID + r"/(original|flat|scan)", Handler.image),
    ("GET", r"/download/([\w.-]+)", Handler.download),
]


def serve(session_dir, host="127.0.0.1", port=8765, camera_source=None, open_browser=False, warm=True):
    app = App(session_dir, camera_source)
    Handler.app = app
    httpd = ThreadingHTTPServer((host, port), Handler)
    httpd.daemon_threads = True
    url = "http://%s:%d/" % (host, httpd.server_address[1])
    print("docscan %s - web UI on %s  (session folder: %s)" % (__version__, url, app.session.root), flush=True)
    if warm:  # load the OCR models in the background so the first 'Extract Text' is fast
        def _warm():
            from . import ocr
            try:
                ocr._rapid()
            except Exception as e:
                print("OCR engine unavailable:", e, flush=True)
        threading.Thread(target=_warm, daemon=True).start()
    if open_browser:
        import webbrowser
        webbrowser.open(url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        app.stop_camera()
        httpd.server_close()
