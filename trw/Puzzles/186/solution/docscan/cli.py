"""Command line:  python -m docscan <command>

  scan IMAGE... [--out DIR] [--mode gray|bw|color|original] [--rotate 0|90|180|270|auto]
                [--pdf] [--no-ocr] [--steps]       batch-scan photos, print text, save outputs
  camera [--source 0] [--pages N]                  terminal webcam: auto-captures steady pages
  window [IMAGE...] [--camera 0]                   desktop window (OpenCV) with keyboard controls
  serve [--port 8765]                              local web UI (browser) - recommended
  samples [DIR]                                    generate the synthetic demo photos + webcam video
  bench [DIR]                                      OCR on raw photo vs scanned page (word recall)
"""
import argparse
import glob
import json
import os
import sys
import time
import numpy as np
import cv2

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SESSION = os.path.join(HERE, "output", "session")


def _print_text(name, o):
    bar = "=" * 70
    print("%s\n%s   (OCR confidence %.1f%%, %d chars, %.1fs)\n%s" % (bar, name, o["confidence"] * 100, o["chars"], o["seconds"], bar))
    print(o["text"] or "(no text found)")
    print()


def steps_image(img, page, sess):
    """One strip showing every pipeline stage (capture | detected | corrected | enhanced)."""
    h = 520
    det = img.copy()
    q = np.array(page.quad, np.int32)
    t = max(2, img.shape[1] // 400)
    cv2.polylines(det, [q], True, (80, 220, 120), t, cv2.LINE_AA)
    for c in q:
        cv2.circle(det, tuple(int(v) for v in c), t * 4, (40, 40, 230), -1, cv2.LINE_AA)
    flat = sess.flat(page)
    clean = sess.clean(page)
    if clean.ndim == 2:
        clean = cv2.cvtColor(clean, cv2.COLOR_GRAY2BGR)
    tiles = []
    for im, label in ((img, "CAPTURE"), (det, "DETECTED"), (flat, "CORRECTED"), (clean, "ENHANCED")):
        f = h / float(im.shape[0])
        r = cv2.resize(im, (int(im.shape[1] * f), h), interpolation=cv2.INTER_AREA)
        cv2.rectangle(r, (0, 0), (150, 34), (24, 20, 18), -1)
        cv2.putText(r, label, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (240, 240, 240), 1, cv2.LINE_AA)
        tiles.append(r)
        tiles.append(np.full((h, 8, 3), 18, np.uint8))
    return np.hstack(tiles[:-1])


def cmd_scan(a):
    from .session import Session
    paths = []
    for p in a.images:
        paths += sorted(glob.glob(os.path.join(p, "*"))) if os.path.isdir(p) else [p]
    paths = [p for p in paths if os.path.splitext(p)[1].lower() in (".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp")]
    if not paths:
        print("no images given", file=sys.stderr)
        return 2
    sess = Session(a.out)
    if not a.append:
        sess.clear()
    for path in paths:
        img = cv2.imread(path, cv2.IMREAD_COLOR)
        if img is None:
            print("! cannot read %s - skipped" % path, file=sys.stderr)
            continue
        t = time.time()
        quad = None
        if a.quad:
            quad = [[float(v) for v in xy.split(",")] for xy in a.quad.split()]
        p = sess.add_image(img, os.path.basename(path), mode=a.mode, added=True, quad=quad)
        d = p.detection
        print("* %s: %s -> %dx%d %s(%.1fs)" % (os.path.basename(path),
              ("page found (%s, score %.0f%%)" % (d["method"], d["score"] * 100)) if d["found"] else
              ("manual corners" if d["method"] == "manual" else "NO page edge found - used whole image"),
              p.warp["width"], p.warp["height"], (p.warp["paper"] + " ") if p.warp.get("paper") else "", time.time() - t))
        if a.rotate == "auto":
            _, ev = sess.auto_orient(p.id)
            print("  auto-upright: rotated %d deg %s" % (sess.get(p.id).rotation, ev["scores"]))
        elif int(a.rotate):
            sess.update(p.id, rotation=int(a.rotate))
        if a.steps:
            sp = os.path.join(sess.root, "steps_%s.jpg" % p.name)
            cv2.imwrite(sp, steps_image(img, sess.get(p.id), sess), [cv2.IMWRITE_JPEG_QUALITY, 85])
            print("  pipeline steps image: %s" % sp)
        if not a.no_ocr:
            sess.run_ocr(p.id)
            _print_text(p.name, sess.get(p.id).ocr)
    w = sess.export(title=a.title, ocr=not a.no_ocr)
    print("Saved %d cleaned page image(s) to %s" % (len(w["images"]), os.path.dirname(w["images"][0])))
    if not a.no_ocr:
        print("Text: %s" % w["text"])
    print("PDF (%d pages, %.0f KB%s): %s" % (w["pages"], w["pdf_bytes"] / 1024.0, ", searchable" if not a.no_ocr else "", w["pdf"]))
    return 0


def cmd_camera(a):
    """Terminal webcam mode: no window needed. Hold each page still in front of the camera;
    every steady page is captured once. Ctrl+C (or --pages N) finishes and builds the PDF."""
    from .session import Session
    from .camera import Camera
    sess = Session(a.out)
    if not a.append:
        sess.clear()
    got = []

    def on_cap(frame, det):
        p = sess.add_image(frame, "webcam-%02d" % (len(got) + 1), mode=a.mode, added=True)
        got.append(p.id)
        print("\n* captured page %d (score %.0f%%)" % (len(got), det["score"] * 100), flush=True)

    cam = Camera(a.source, auto_capture=True, on_capture=on_cap)
    try:
        cam.start()
    except IOError as e:
        print(e, file=sys.stderr)
        return 2
    print("Webcam %s open. Hold a page still to capture it (%s). Ctrl+C to finish." %
          (a.source, "%d pages" % a.pages if a.pages else "no limit"), flush=True)
    t0 = time.time()
    try:
        while (not a.pages or len(got) < a.pages) and (not a.seconds or time.time() - t0 < a.seconds):
            s = cam.status()
            if not s["running"]:
                print("\ncamera stopped:", s["error"])
                break
            sys.stdout.write("\r  %4.1f fps  %s  steady %d/%d  captured %d   " % (
                s["fps"], "page found %3.0f%%" % (s["score"] * 100) if s["found"] else "no page        ",
                min(s["stable"], s["stable_needed"]), s["stable_needed"], len(got)))
            sys.stdout.flush()
            time.sleep(0.2)
    except KeyboardInterrupt:
        pass
    finally:
        cam.stop()
    print()
    if not got:
        print("no pages captured")
        return 1
    for pid in got:
        sess.run_ocr(pid)
        _print_text(sess.get(pid).name, sess.get(pid).ocr)
    w = sess.export(title=a.title)
    print("PDF (%d pages): %s\nText: %s" % (w["pages"], w["pdf"], w["text"]))
    return 0


def cmd_window(a):
    from .desktop import Desktop
    d = Desktop(a.out, images=a.images, camera_source=a.camera, auto=a.auto)
    for p in a.images[:1]:
        d.open_path(p)
    keys = []
    for k in (a.keys.split(",") if a.keys else []):
        k = k.strip()
        keys.append("wait" if k == "wait" else {"space": 32, "enter": 13, "esc": 27}.get(k, ord(k[0]) if k else 255))
    d.run(script=keys, snapshot=a.snapshot)
    return 0


def cmd_serve(a):
    from .server import serve
    serve(a.out, host=a.host, port=a.port, camera_source=a.camera, open_browser=a.open)
    return 0


def cmd_samples(a):
    from .samples import make_samples, make_camera_video
    t = make_samples(a.dir)
    v = make_camera_video(os.path.join(a.dir, "webcam_demo.avi"))
    print("wrote %d photos + truth.json + %s to %s" % (len(t), os.path.basename(v), a.dir))
    return 0


def cmd_bench(a):
    from . import ocr, scanner
    from .session import Session
    truth = json.load(open(os.path.join(a.dir, "truth.json")))
    rows = []
    for fn, t in truth.items():
        img = cv2.imread(os.path.join(a.dir, fn))
        raw = ocr.recognize(img)
        import tempfile
        s = Session(tempfile.mkdtemp(prefix="docscan-bench-"))
        p = s.add_image(img, fn, added=True)
        if t.get("sideways"):
            s.auto_orient(p.id)
        s.run_ocr(p.id)
        o = s.get(p.id).ocr
        q = scanner.order_points(t["quad"])
        err = float(np.max(np.linalg.norm(np.array(p.quad) - q, axis=1)))
        rows.append((fn, err, ocr.word_recall(t["text"], raw["text"]), ocr.word_recall(t["text"], o["text"]), o["confidence"]))
        print("%-26s corner err %5.1f px   word recall: raw photo %5.1f%%  ->  scanned %5.1f%%  (conf %.1f%%)" %
              (fn, err, rows[-1][2] * 100, rows[-1][3] * 100, o["confidence"] * 100), flush=True)
    print("%-26s max corner err %5.1f px   mean recall: raw %5.1f%%  ->  scanned %5.1f%%" % (
        "ALL", max(r[1] for r in rows), np.mean([r[2] for r in rows]) * 100, np.mean([r[3] for r in rows]) * 100))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="docscan", description="Local Smart Document Scanner (OpenCV + on-device OCR)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("--out", default=DEFAULT_SESSION, help="session folder (default: output/session)")
        p.add_argument("--mode", default="gray", choices=["original", "color", "gray", "bw"])
        p.add_argument("--title", default="Scanned document")
        p.add_argument("--append", action="store_true", help="keep pages already in the session folder")

    s = sub.add_parser("scan", help="scan image files (batch)")
    s.add_argument("images", nargs="+")
    common(s)
    s.add_argument("--rotate", default="0", choices=["0", "90", "180", "270", "auto"])
    s.add_argument("--quad", help='manual corners "x,y x,y x,y x,y" (any order)')
    s.add_argument("--no-ocr", action="store_true")
    s.add_argument("--pdf", action="store_true", help="(always on) combine pages into document.pdf")
    s.add_argument("--steps", action="store_true", help="also save a capture/detected/corrected/enhanced strip")
    s.set_defaults(fn=cmd_scan)

    c = sub.add_parser("camera", help="webcam in the terminal, auto-capture steady pages")
    c.add_argument("--source", default="0", help="camera index, video file or stream URL")
    c.add_argument("--pages", type=int, default=0)
    c.add_argument("--seconds", type=float, default=0)
    common(c)
    c.set_defaults(fn=cmd_camera)

    w = sub.add_parser("window", help="desktop window with keyboard controls")
    w.add_argument("images", nargs="*")
    w.add_argument("--camera", default=None)
    w.add_argument("--auto", action="store_true")
    w.add_argument("--out", default=DEFAULT_SESSION)
    w.add_argument("--keys", help="scripted keys, e.g. 'enter,t,p,q' (demo/testing)")
    w.add_argument("--snapshot", help="save the final window frame to this PNG and exit")
    w.set_defaults(fn=cmd_window)

    v = sub.add_parser("serve", help="local web UI")
    v.add_argument("--host", default="127.0.0.1")
    v.add_argument("--port", type=int, default=8765)
    v.add_argument("--camera", default=None, help="default webcam source")
    v.add_argument("--open", action="store_true", help="open the browser")
    v.add_argument("--out", default=DEFAULT_SESSION)
    v.set_defaults(fn=cmd_serve)

    m = sub.add_parser("samples", help="generate demo photos")
    m.add_argument("dir", nargs="?", default=os.path.join(HERE, "samples"))
    m.set_defaults(fn=cmd_samples)

    b = sub.add_parser("bench", help="raw-photo vs scanned OCR accuracy")
    b.add_argument("dir", nargs="?", default=os.path.join(HERE, "samples"))
    b.set_defaults(fn=cmd_bench)

    a = ap.parse_args(argv)
    if getattr(a, "out", None):
        a.out = os.path.abspath(a.out)
    return a.fn(a)
