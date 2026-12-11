#!/usr/bin/env python3
"""RedactAI - local PDF redaction server.

    python server.py [--port 8190] [--host 127.0.0.1]

Serves the web UI from ./web and a JSON API. The original PDF is never sent to
the browser: the UI only ever receives rendered page images (masked for
confidential documents), detection metadata, and the final sanitised export.
"""
import argparse
import json
import mimetypes
import os
import re
import signal
import sys
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, urlparse

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from redactor import core, sample  # noqa: E402

WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")
MAX_UPLOAD = 50 * 1024 * 1024


class Handler(BaseHTTPRequestHandler):
    server_version = "RedactAI"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        if os.environ.get("REDACT_LOG"):
            sys.stderr.write("%s\n" % (fmt % args))

    # ------------------------------------------------------------ responses
    def send(self, code, body, ctype="application/json", extra=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body).encode()
        elif isinstance(body, str):
            body = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        if ctype.startswith("text/html"):
            self.send_header("Content-Security-Policy", "default-src 'self'; img-src 'self' blob: data:; style-src 'self' 'unsafe-inline'")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def err(self, code, msg):
        self.send(code, {"error": msg})

    def body(self, limit=1_000_000):
        n = int(self.headers.get("Content-Length") or 0)
        if n > limit:
            raise ValueError("body too large")
        return self.rfile.read(n) if n else b""

    def jbody(self):
        b = self.body()
        return json.loads(b) if b else {}

    # ------------------------------------------------------------ routing
    def do_GET(self):
        self.route("GET")

    def do_POST(self):
        self.route("POST")

    def do_DELETE(self):
        self.route("DELETE")

    def route(self, method):
        u = urlparse(self.path)
        p = u.path
        q = parse_qs(u.query)
        try:
            if p.startswith("/api/"):
                return self.api(method, p[5:].strip("/").split("/"), q)
            if method != "GET":
                return self.err(405, "method not allowed")
            return self.static(p)
        except PermissionError as e:
            return self.err(410, str(e))
        except (ValueError, KeyError, json.JSONDecodeError) as e:
            return self.err(400, str(e))
        except Exception as e:  # pragma: no cover
            traceback.print_exc()
            return self.err(500, type(e).__name__)

    def static(self, p):
        if p == "/":
            p = "/index.html"
        fp = os.path.normpath(os.path.join(WEB, p.lstrip("/")))
        if not fp.startswith(WEB) or not os.path.isfile(fp):
            return self.err(404, "not found")
        ctype = mimetypes.guess_type(fp)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype.endswith("javascript"):
            ctype += "; charset=utf-8"
        with open(fp, "rb") as f:
            self.send(200, f.read(), ctype)

    def api(self, method, parts, q):
        if parts == ["health"]:
            return self.send(200, {"ok": True, "sessions": len(core.SESSIONS), "tmp": core.TMP_ROOT})
        if parts == ["upload"] and method == "POST":
            n = int(self.headers.get("Content-Length") or 0)
            if n <= 0 or n > MAX_UPLOAD:
                return self.err(413, "PDF must be between 1 byte and 50 MB")
            data = self.rfile.read(n)
            return self.upload(data, self.headers.get("X-Filename") or "document.pdf",
                               self.headers.get("X-Confidential") == "1", self.headers.get("X-Cloud-AI") == "1")
        if parts == ["sample"] and method == "POST":
            b = self.jbody()
            return self.upload(sample.build(), "Client_Contract.pdf", bool(b.get("confidential")), bool(b.get("cloud_ai")))
        if parts[0] == "download" and len(parts) == 2 and method == "GET":
            d = core.take_download(parts[1])  # single use
            if not d:
                return self.err(404, "download expired or already used")
            path, fname, sid = d
            with open(path, "rb") as f:
                data = f.read()
            core.secure_delete(path)
            s = core.get(sid)
            if s:
                s.log("Export downloaded", "temporary export file deleted after transfer")
                if s.settings.get("auto_delete"):
                    s.destroy_original("auto-delete after export")
            return self.send(200, data, "application/pdf",
                             {"Content-Disposition": "attachment; filename=\"%s\"; filename*=UTF-8''%s" % (re.sub(r'[^\w.\-]', '_', fname), quote(fname))})
        if parts[0] != "doc" or len(parts) < 2:
            return self.err(404, "unknown endpoint")
        s = core.get(parts[1])
        if not s:
            return self.err(404, "no such document (expired or deleted)")
        with s.lock:
            return self.doc_api(method, s, parts[2:], q)

    def doc_api(self, method, s, rest, q):
        if not rest:
            if method == "GET":
                return self.send(200, s.state())
            if method == "DELETE":
                core.remove(s.id, "deleted by user")
                return self.send(200, {"ok": True, "deleted": True})
        r0 = rest[0]
        if r0 == "page" and method == "GET":
            pno = int(rest[1])
            if not 0 <= pno < len(s.pages):
                return self.err(404, "no such page")
            mode = q.get("mode", ["before"])[0]
            scale = max(0.5, min(3.0, float(q.get("scale", ["1.5"])[0])))
            return self.send(200, s.page_png(pno, "after" if mode == "after" else "before", scale), "image/png")
        if r0 == "original":
            # deliberately not available: the source PDF never leaves the server
            return self.err(403, "the original document is never sent to the browser")
        if r0 == "audit.json" and method == "GET":
            return self.send(200, {"document": s.name, "audit": s.audit, "summary": s.summary()["text"],
                                   "items": [s.item_view(i) for i in s.items.values()]},
                             extra={"Content-Disposition": "attachment; filename=\"audit.json\""})
        if r0 == "audit.pdf" and method == "GET":
            return self.send(200, s.audit_pdf(), "application/pdf",
                             {"Content-Disposition": "attachment; filename=\"Audit_Report.pdf\""})
        if method != "POST":
            return self.err(405, "method not allowed")
        if s.closed and r0 not in ("settings",):
            return self.err(410, "original destroyed - upload the document again to make changes")
        b = self.jbody()
        if r0 == "status":
            n = s.set_status(b.get("ids") or [], b.get("status"))
            return self.send(200, {"changed": n, "state": s.state()})
        if r0 == "category":
            s.set_category(b["id"], b["category"])
            return self.send(200, {"state": s.state()})
        if r0 == "delete-item":
            s.delete_item(b["id"])
            return self.send(200, {"state": s.state()})
        if r0 == "search":
            res = s.search(b.get("query", ""), bool(b.get("regex")), bool(b.get("case")), bool(b.get("whole")))
            return self.send(200, {"results": res[:200], "count": len(res)})
        if r0 == "search-add":
            n = s.add_search(b.get("query", ""), bool(b.get("regex")), bool(b.get("case")), bool(b.get("whole")),
                             b.get("category") or "Custom")
            return self.send(200, {"added": n, "state": s.state()})
        if r0 == "select":
            made = s.add_text_select(int(b["page"]), [float(v) for v in b["rect"]], b.get("category") or "Custom")
            return self.send(200, {"added": len(made), "state": s.state()})
        if r0 == "area":
            s.add_area(int(b["page"]), [float(v) for v in b["rect"]], b.get("category") or "Custom")
            return self.send(200, {"state": s.state()})
        if r0 == "freehand":
            s.add_freehand(int(b["page"]), b["points"], float(b.get("width", 10)), b.get("category") or "Custom")
            return self.send(200, {"state": s.state()})
        if r0 == "settings":
            st = b.get("settings") or {}
            for k in ("style", "rasterize", "auto_delete", "threshold"):
                if k in st:
                    s.settings[k] = st[k]
            if s.settings["style"] not in ("black", "label", "white"):
                s.settings["style"] = "black"
            s.preview_cache.clear()
            s.log("Settings changed", ", ".join("%s=%s" % kv for kv in st.items() if kv[0] != "cloud_ai"), "user")
            return self.send(200, {"state": s.state()})
        if r0 == "export":
            info = s.export()
            return self.send(200, {"export": info, "state": s.state()})
        if r0 == "destroy":
            s.destroy_original("destroyed by user")
            return self.send(200, {"state": s.state()})
        return self.err(404, "unknown action")

    def upload(self, data, name, confidential, cloud_ai):
        if not data.lstrip()[:5].startswith(b"%PDF"):
            return self.err(415, "not a PDF file")
        try:
            doc = pymupdf.open(stream=data, filetype="pdf")
        except Exception:
            return self.err(415, "the PDF could not be parsed")
        if doc.needs_pass:
            return self.err(422, "password-protected PDFs are not supported - remove the password first")
        if doc.page_count > 500:
            return self.err(413, "max 500 pages")
        doc.close()
        s = core.create(data, name, confidential, {"cloud_ai": cloud_ai})
        return self.send(200, s.state())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=int(os.environ.get("PORT", 8190)))
    ap.add_argument("--host", default="127.0.0.1")
    a = ap.parse_args()
    signal.signal(signal.SIGTERM, lambda *a: sys.exit(0))  # run atexit cleanup on kill
    n = core.purge_stale()
    if n:
        print("removed %d temp dir(s) left by a previous crashed run" % n)
    core.start_sweeper()
    srv = ThreadingHTTPServer((a.host, a.port), Handler)
    print("RedactAI on http://%s:%d  (temp dir %s, idle TTL %ds)" % (a.host, a.port, core.TMP_ROOT, core.TTL))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        core._cleanup()


if __name__ == "__main__":
    main()
