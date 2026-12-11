"""python -m unittest discover -s tests -v   (from the solution folder, inside the venv)"""
import json
import math
import os
import shutil
import sys
import tempfile
import threading
import time
import unittest
import urllib.request
import numpy as np
import cv2

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
from docscan import geometry, detect, enhance, ocr, pdf, scanner, samples  # noqa: E402
from docscan.session import Session  # noqa: E402

SAMPLES = os.path.join(HERE, "samples")


def setUpModule():
    if not os.path.exists(os.path.join(SAMPLES, "truth.json")):
        samples.make_samples(SAMPLES)


def truth():
    with open(os.path.join(SAMPLES, "truth.json")) as f:
        return json.load(f)


class TestGeometry(unittest.TestCase):
    def test_order_points_any_input_order_and_rotation(self):
        base = np.array([[100, 50], [400, 70], [380, 500], [90, 480]], float)
        for perm in ([0, 1, 2, 3], [2, 0, 3, 1], [3, 2, 1, 0], [1, 3, 0, 2]):
            np.testing.assert_allclose(geometry.order_points(base[perm]), base)

    def test_order_points_45_degrees(self):
        # a diamond: the sum/diff trick ties here; angle sorting must stay consistent
        c, r = np.array([300.0, 300.0]), 200
        pts = [c + r * np.array([math.cos(a), math.sin(a)]) for a in np.radians([-80, 10, 100, 190])]
        o = geometry.order_points(np.array(pts)[[3, 1, 0, 2]])
        self.assertTrue(geometry.is_convex(o))
        # clockwise on screen: signed area (y down) positive
        x, y = o[:, 0], o[:, 1]
        self.assertGreater(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)), 0)
        self.assertEqual(int(np.argmin(o.sum(axis=1))), 0)

    def test_true_aspect_recovers_a4_under_strong_perspective(self):
        for pose in (dict(rx=0.6), dict(rx=0.3, ry=-0.4, rz=0.5), dict(ry=0.7, dist=1.5)):
            q = samples.project_rect(samples.A4, **pose)
            est = geometry.true_aspect(geometry.order_points(q), (2400, 1800))
            self.assertAlmostEqual(est, samples.A4, delta=0.01, msg=str(pose))
            naive_w, naive_h = geometry.edge_size(geometry.order_points(q))
        # the naive edge ratio is visibly wrong for a steep tilt - that is why we estimate
        q = geometry.order_points(samples.project_rect(samples.A4, rx=0.8))
        w, h = geometry.edge_size(q)
        self.assertGreater(abs(w / h - samples.A4), 0.05)

    def test_warp_maps_corners_to_output_corners(self):
        img = np.zeros((600, 800, 3), np.uint8)
        q = np.array([[200, 100], [600, 120], [640, 520], [180, 500]], np.float32)
        cv2.fillPoly(img, [q.astype(np.int32)], (255, 255, 255))
        out, info = geometry.warp(img, q)
        self.assertGreater(out.mean(), 245)  # only page pixels survive - background cropped
        M = np.array(info["matrix"])
        p = cv2.perspectiveTransform(q.reshape(1, 4, 2), M).reshape(4, 2)
        np.testing.assert_allclose(p, [[0, 0], [info["width"] - 1, 0], [info["width"] - 1, info["height"] - 1],
                                       [0, info["height"] - 1]], atol=1e-3)

    def test_rotate90(self):
        a = np.arange(6, dtype=np.uint8).reshape(2, 3)
        self.assertEqual(geometry.rotate90(a, 1).shape, (3, 2))
        np.testing.assert_array_equal(geometry.rotate90(a, 4), a)
        np.testing.assert_array_equal(geometry.rotate90(geometry.rotate90(a, 1), -1), a)


class TestDetection(unittest.TestCase):
    def test_all_samples_corners_within_3px(self):
        for fn, t in truth().items():
            img = cv2.imread(os.path.join(SAMPLES, fn))
            d = detect.detect_document(img)
            self.assertTrue(d["found"], fn)
            err = np.linalg.norm(d.quad - geometry.order_points(t["quad"]), axis=1).max()
            self.assertLess(err, 3.0, "%s corner error %.1fpx" % (fn, err))

    def test_scan_has_true_a4_shape(self):
        for fn, t in truth().items():
            img = cv2.imread(os.path.join(SAMPLES, fn))
            out, meta = scanner.scan(img, mode="original")
            r = meta["warp"]["ratio"]
            want = 1 / samples.A4 if t["sideways"] else samples.A4
            self.assertAlmostEqual(r, want, delta=0.01, msg=fn)
            self.assertTrue((meta["warp"]["paper"] or "").startswith("A4"), fn)

    def test_no_document_falls_back_to_full_frame(self):
        rng = np.random.default_rng(1)
        noise = (rng.random((480, 640, 3)) * 255).astype(np.uint8)
        noise = cv2.GaussianBlur(noise, (0, 0), 3)
        d = detect.detect_document(noise)
        self.assertFalse(d["found"])
        self.assertEqual(d["method"], "full-frame")
        self.assertEqual(d["quad"][2], [639, 479])

    def test_detection_is_fast(self):
        img = cv2.imread(os.path.join(SAMPLES, "02_desk_perspective.jpg"))
        detect.detect_document(img)
        t = time.time()
        for _ in range(3):
            detect.detect_document(img, refine=False, work_side=480)
        self.assertLess((time.time() - t) / 3, 0.25)  # live-preview budget per frame


class TestEnhance(unittest.TestCase):
    def setUp(self):
        img = cv2.imread(os.path.join(SAMPLES, "06_strong_shadow.jpg"))
        self.flat, _ = scanner.flatten(img, detect.detect_document(img)["quad"])

    def test_bw_is_binary_with_white_paper(self):
        bw = enhance.enhance(self.flat, "bw")
        self.assertEqual(bw.ndim, 2)
        self.assertLessEqual(set(np.unique(bw).tolist()), {0, 255})
        self.assertGreater((bw == 255).mean(), 0.9)

    def test_shadow_removed(self):
        g = enhance.to_gray(self.flat)
        out = enhance.enhance(self.flat, "gray")
        # paper brightness spread across a coarse grid: large before, tiny after
        def spread(im):
            h, w = im.shape
            cells = [np.percentile(im[y:y + h // 4, x:x + w // 4], 90) for y in range(0, h - h // 4 + 1, h // 4)
                     for x in range(0, w - w // 4 + 1, w // 4)]
            return max(cells) - min(cells)
        self.assertGreater(spread(g), 25)
        self.assertLess(spread(out), 6)

    def test_modes(self):
        self.assertEqual(enhance.enhance(self.flat, "color").ndim, 3)
        self.assertIs(enhance.enhance(self.flat, "original"), self.flat)
        with self.assertRaises(ValueError):
            enhance.enhance(self.flat, "sepia")


class TestLayout(unittest.TestCase):
    def box(self, x, y, w, h, text, conf=0.9):
        return {"box": [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], "text": text, "conf": conf}

    def test_lines_paragraphs_and_order(self):
        boxes = [self.box(300, 100, 200, 20, "world"), self.box(100, 102, 180, 20, "hello"),
                 self.box(100, 130, 300, 20, "second line"),
                 self.box(100, 200, 300, 20, "new paragraph"),
                 self.box(100, 230, 20, 20, "·"), self.box(100, 260, 300, 20, ". bullet item")]
        text, lines = ocr.layout(boxes)
        self.assertEqual(text.split("\n")[:4], ["hello world", "second line", "", "new paragraph"])
        self.assertIn("• bullet item", text)
        self.assertEqual(len(lines), 5)

    def test_word_recall(self):
        self.assertEqual(ocr.word_recall("a b c d", "a b c d"), 1.0)
        self.assertEqual(ocr.word_recall("a b c d", "a b"), 0.5)


class TestPDF(unittest.TestCase):
    def test_searchable_pdf_roundtrip(self):
        from pypdf import PdfReader
        g = np.full((1400, 1000), 255, np.uint8)
        cv2.putText(g, "Hello", (100, 200), cv2.FONT_HERSHEY_SIMPLEX, 3, 0, 6)
        bw = (g > 127).astype(np.uint8) * 255
        col = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)
        lines = [{"text": "Hello (scan) \\ test", "bbox": [100, 130, 400, 210],
                  "parts": [{"text": "Hello (scan) \\ test", "bbox": [100, 130, 400, 210]}]}]
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "x.pdf")
            n = pdf.write_pdf(path, [{"image": bw, "lines": lines, "paper": "A4 portrait"},
                                     {"image": col, "lines": [{"text": "Second • page", "bbox": [10, 10, 300, 60]}]},
                                     {"image": cv2.rotate(col, cv2.ROTATE_90_CLOCKWISE)}], title="Unit (test)")
            self.assertGreater(n, 1000)
            r = PdfReader(path)
            self.assertEqual(len(r.pages), 3)
            self.assertIn("Hello (scan) \\ test", r.pages[0].extract_text())
            self.assertIn("Second", r.pages[1].extract_text())
            self.assertAlmostEqual(float(r.pages[0].mediabox.height), 841.89, places=1)
            self.assertGreater(float(r.pages[2].mediabox.width), float(r.pages[2].mediabox.height))
            self.assertEqual(r.metadata.title, "Unit (test)")
            imgs = list(r.pages[0].images)
            self.assertEqual(len(imgs), 1)
            self.assertEqual(imgs[0].image.size, (1000, 1400))


class TestOCRAndSession(unittest.TestCase):
    """End-to-end with the real OCR engine (slowest tests: ~3-10 s per page on CPU)."""

    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.mkdtemp(prefix="docscan-test-")
        cls.T = truth()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dir, ignore_errors=True)

    def test_scanning_beats_raw_photo_and_reads_paragraphs(self):
        fn = "02_desk_perspective.jpg"
        img = cv2.imread(os.path.join(SAMPLES, fn))
        raw = ocr.recognize(img)
        s = Session(os.path.join(self.dir, "a"))
        p = s.add_image(img, fn, added=True)
        s.run_ocr(p.id)
        got = s.get(p.id).ocr
        r_raw = ocr.word_recall(self.T[fn]["text"], raw["text"])
        r_scan = ocr.word_recall(self.T[fn]["text"], got["text"])
        self.assertGreater(r_scan, 0.85)
        self.assertGreater(r_scan, r_raw + 0.2)
        self.assertIn("\n\n", got["text"])  # paragraphs kept
        self.assertGreater(len(got["text"].splitlines()), 8)  # multi-line
        self.assertGreater(got["confidence"], 0.9)

    def test_auto_upright_sideways_page(self):
        fn = "05_landscape_shot.jpg"
        s = Session(os.path.join(self.dir, "b"))
        p = s.add_image(cv2.imread(os.path.join(SAMPLES, fn)), fn)
        s.auto_orient(p.id)
        self.assertEqual(s.get(p.id).rotation, 270)
        self.assertGreater(s.clean(s.get(p.id)).shape[0], s.clean(s.get(p.id)).shape[1])  # now portrait

    def test_session_multi_page_export_and_reload(self):
        from pypdf import PdfReader
        root = os.path.join(self.dir, "c")
        s = Session(root)
        ids = []
        for fn in ("01_wood_tilted.jpg", "03_fabric_rotated.jpg", "04_light_table.jpg"):
            ids.append(s.add_image(cv2.imread(os.path.join(SAMPLES, fn)), fn, added=True, mode="bw").id)
        draft = s.add_image(cv2.imread(os.path.join(SAMPLES, "06_strong_shadow.jpg")), "draft").id
        s.update(ids[1], rotate_by=90)
        s.update(ids[1], rotate_by=-90)
        s.reorder([ids[2], ids[0], ids[1]])
        w = s.export(title="Test doc")
        self.assertEqual(w["pages"], 3)  # the draft is not part of the document
        self.assertEqual(len(os.listdir(os.path.join(root, "pages"))), 3)
        txt = open(w["text"], encoding="utf-8").read()
        self.assertLess(txt.index("Functions"), txt.index("Python Programming"))  # reorder respected
        r = PdfReader(w["pdf"])
        self.assertEqual(len(r.pages), 3)
        self.assertIn("Control", r.pages[2].extract_text())
        # rotating changes pixels -> stale OCR dropped
        s.update(ids[0], rotate_by=180)
        self.assertIsNone(s.get(ids[0]).ocr)
        # reload from disk
        s2 = Session(root)
        self.assertEqual([p.id for p in s2.pages], [ids[2], ids[0], ids[1], draft])
        self.assertEqual(s2.get(ids[0]).rotation, 180)
        self.assertIsNotNone(s2.get(ids[2]).ocr)
        s2.clear()
        self.assertEqual(Session(root).pages, [])

    def test_manual_corners(self):
        img = cv2.imread(os.path.join(SAMPLES, "01_wood_tilted.jpg"))
        s = Session(os.path.join(self.dir, "d"))
        q = self.T["01_wood_tilted.jpg"]["quad"]
        p = s.add_image(img, "m", quad=[q[2], q[0], q[3], q[1]])  # shuffled order
        np.testing.assert_allclose(p.quad, geometry.order_points(q), atol=0.01)
        self.assertEqual(p.detection["method"], "manual")


class TestCamera(unittest.TestCase):
    def test_recorded_webcam_auto_captures_once(self):
        from docscan.camera import Camera
        vid = os.path.join(SAMPLES, "webcam_demo.avi")
        if not os.path.exists(vid):
            samples.make_camera_video(vid)
        caps = []
        cam = Camera(vid, auto_capture=True, on_capture=lambda f, d: caps.append(d), loop_files=False)
        cam.start()
        t = time.time()
        while cam.running and time.time() - t < 20:
            time.sleep(0.1)
        cam.stop()
        self.assertEqual(len(caps), 1, "one steady page -> exactly one capture")
        self.assertGreater(caps[0]["score"], 0.8)

    def test_bad_source(self):
        from docscan.camera import Camera
        with self.assertRaises(IOError):
            Camera("/nonexistent/video.avi").start()


class TestServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from http.server import ThreadingHTTPServer
        from docscan import server
        cls.dir = tempfile.mkdtemp(prefix="docscan-srv-")
        server.Handler.app = server.App(cls.dir, camera_source=os.path.join(SAMPLES, "webcam_demo.avi"))
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.base = "http://127.0.0.1:%d" % cls.httpd.server_address[1]
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        from docscan import server
        server.Handler.app.stop_camera()
        cls.httpd.shutdown()
        shutil.rmtree(cls.dir, ignore_errors=True)

    def req(self, method, path, body=None, raw=False):
        data = body if raw else (json.dumps(body).encode() if body is not None else None)
        r = urllib.request.Request(self.base + path, data=data, method=method)
        try:
            with urllib.request.urlopen(r, timeout=120) as resp:
                b = resp.read()
                return resp.status, (json.loads(b) if "json" in resp.headers.get("Content-Type", "") else b)
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def test_flow_upload_edit_ocr_export(self):
        with open(os.path.join(SAMPLES, "04_light_table.jpg"), "rb") as f:
            code, p = self.req("POST", "/api/upload?name=light.jpg", f.read(), raw=True)
        self.assertEqual(code, 200)
        self.assertTrue(p["detection"]["found"])
        self.assertFalse(p["added"])
        pid = p["id"]
        code, p2 = self.req("POST", "/api/page/" + pid, {"mode": "bw", "rotate_by": 90})
        self.assertEqual((p2["mode"], p2["rotation"]), ("bw", 90))
        self.assertGreater(p2["version"], p["version"])
        code, p3 = self.req("POST", "/api/page/" + pid, {"rotate_by": -90, "added": True})
        self.assertTrue(p3["added"])
        code, img = self.req("GET", "/img/%s/scan?w=300" % pid)
        self.assertEqual(code, 200)
        self.assertEqual(img[:2], b"\xff\xd8")
        code, png = self.req("GET", "/img/%s/scan?png" % pid)   # bare flag (blank value) must count
        self.assertEqual(png[:4], b"\x89PNG")
        code, o = self.req("POST", "/api/page/%s/ocr" % pid)
        self.assertIn("Functions", o["ocr"]["text"])
        self.assertTrue(o["ocr"]["lines"])
        code, ex = self.req("POST", "/api/export", {"title": "API test"})
        self.assertEqual(ex["pages"], 1)
        code, b = self.req("GET", "/download/document.pdf")
        self.assertTrue(b.startswith(b"%PDF-1.5"))

    def test_errors(self):
        self.assertEqual(self.req("POST", "/api/upload", b"not an image", raw=True)[0], 400)
        self.assertEqual(self.req("GET", "/api/page/deadbeef")[0], 404)
        self.assertEqual(self.req("GET", "/static/../docscan/server.py")[0], 404)
        self.assertEqual(self.req("POST", "/api/camera/capture")[0], 400)

    def test_camera_capture_via_api(self):
        code, st = self.req("POST", "/api/camera/start", {})
        self.assertEqual(code, 200)
        t = time.time()
        while time.time() - t < 10:
            code, st = self.req("GET", "/api/state")
            if st["camera"].get("found") and st["camera"]["stable"] > 2:
                break
            time.sleep(0.2)
        code, p = self.req("POST", "/api/camera/capture")
        self.assertEqual(code, 200)
        self.assertTrue(p["detection"]["found"])
        self.req("POST", "/api/camera/stop")


if __name__ == "__main__":
    unittest.main()
