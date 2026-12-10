#!/usr/bin/env python3
"""PixelProof capture server (bonus: compare two URLs).

Serves the app on http://localhost:8765/ and adds one endpoint:
    GET /api/capture?url=<http(s) url>&width=1280[&height=800][&full=1][&wait=500]
    -> image/png (full-page screenshot taken by headless Chromium)
    GET /api/ping -> {"ok": true}

Run:  PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 capture_server.py [port]
Binds to 127.0.0.1 only. Needs the `playwright` Python package and a Chromium build.
"""
import json, os, queue, sys, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
NO_ANIM = "*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}"

_jobs = queue.Queue()
_thread = None


def _worker():
    """Owns Playwright: the sync API must stay on the thread that started it, so every capture runs here."""
    pw = browser = None
    while True:
        args, box, done = _jobs.get()
        try:
            if browser is None:
                from playwright.sync_api import sync_playwright
                pw = sync_playwright().start()
                browser = pw.chromium.launch(args=["--disable-gpu", "--hide-scrollbars"])
            url, width, height, full, wait = args
            ctx = browser.new_context(viewport={"width": width, "height": height}, device_scale_factor=1)
            try:
                page = ctx.new_page()
                page.goto(url, wait_until="networkidle", timeout=30000)
                page.add_style_tag(content=NO_ANIM)
                page.wait_for_timeout(wait)
                box["png"] = page.screenshot(full_page=full, type="png")
            finally:
                ctx.close()
        except Exception as e:
            box["error"] = e
        done.set()


def capture(url, width=1280, height=800, full=True, wait=400):
    """Return PNG bytes of `url` rendered at a viewport `width` px wide (safe to call from any thread)."""
    global _thread
    if _thread is None:
        _thread = threading.Thread(target=_worker, daemon=True)
        _thread.start()
    box, done = {}, threading.Event()
    _jobs.put(((url, width, height, full, wait), box, done))
    if not done.wait(90):
        raise TimeoutError("capture timed out")
    if "error" in box:
        raise box["error"]
    return box["png"]


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def log_message(self, fmt, *args):
        sys.stderr.write("[capture] " + (fmt % args) + "\n")

    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/api/ping":
            return self._send(200, b'{"ok":true}', "application/json")
        if u.path == "/api/capture":
            q = parse_qs(u.query)
            target = (q.get("url") or [""])[0]
            if urlparse(target).scheme not in ("http", "https"):
                return self._send(400, json.dumps({"error": "url must be http(s)"}).encode(), "application/json")
            try:
                width = max(240, min(3840, int((q.get("width") or ["1280"])[0])))
                height = max(240, min(4000, int((q.get("height") or ["800"])[0])))
                wait = max(0, min(10000, int((q.get("wait") or ["400"])[0])))
                full = (q.get("full") or ["1"])[0] != "0"
                png = capture(target, width, height, full, wait)
                return self._send(200, png, "image/png")
            except Exception as e:  # report the failure to the app instead of a bare 500
                return self._send(502, json.dumps({"error": str(e)[:400]}).encode(), "application/json")
        return super().do_GET()


if __name__ == "__main__":
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"PixelProof on http://localhost:{PORT}/  (capture API: /api/capture?url=...&width=1280)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
