"""Headless UI check: python3 tools/ui_check.py http://127.0.0.1:8786  (system python + playwright)"""
import os, sys, time, json
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8786"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.join(HERE, "screenshots")
res, errors = [], []
def check(name, ok, info=""):
    res.append((name, bool(ok))); print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info else ""), flush=True)

with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--disable-gpu"])
    ctx = b.new_context(viewport={"width": 1600, "height": 1000}, accept_downloads=True)
    pg = ctx.new_page(); pg.set_default_timeout(120000)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
    pg.goto(BASE); pg.wait_for_selector("#btnDemo")
    check("empty state shown", pg.is_visible("#emptySrc"))
    # open one image via the file input
    pg.set_input_files("#file", os.path.join(HERE, "samples", "06_strong_shadow.jpg"))
    pg.wait_for_function("window.__scanner.pages.length===1")
    pg.wait_for_function("document.querySelector('#scanImg').complete && document.querySelector('#scanImg').naturalWidth>0")
    st = pg.evaluate("window.__scanner.pages[0]")
    check("upload detected the page", st["detection"]["found"], st["detection"])
    check("draft badge visible", pg.is_visible("#draftBadge"))
    pg.wait_for_function("document.querySelectorAll('#quadSvg circle.h').length===4")
    check("4 corner handles", pg.locator("#quadSvg circle.h").count() == 4)
    check("scan is A4", (st["warp"] or {}).get("paper") == "A4 portrait", st["warp"])
    pg.screenshot(path=os.path.join(SHOTS, "01_detected.png"))
    # drag a corner -> manual
    pg.wait_for_function("document.querySelector('#srcImg').complete")
    h = pg.locator("#quadSvg circle.hit").first.bounding_box()
    v0 = st["version"]
    pg.mouse.move(h["x"] + h["width"] / 2, h["y"] + h["height"] / 2); pg.mouse.down()
    pg.mouse.move(h["x"] + h["width"] / 2 - 30, h["y"] + h["height"] / 2 - 20, steps=5)
    loupe = pg.is_visible("#loupe")
    pg.mouse.up()
    pg.wait_for_function("window.__scanner.pages[0].version>%d" % v0)
    st2 = pg.evaluate("window.__scanner.pages[0]")
    check("corner drag shows loupe + re-renders as manual", loupe and st2["detection"]["method"] == "manual", st2["quad"][0])
    pg.click("#btnRedetect"); pg.wait_for_function("window.__scanner.pages[0].detection.method!=='manual'")
    check("re-detect restores auto corners", True)
    # modes
    for m in ("bw", "color", "gray"):
        pg.click("#modes button[data-mode=%s]" % m)
        pg.wait_for_function("window.__scanner.pages[0].mode==='%s'" % m)
    check("mode buttons", pg.get_attribute("#modes button[data-mode=gray]", "aria-checked") == "true")
    # rotate via keys (blur the clicked button: Enter/Space on a focused button activate the button itself)
    pg.evaluate("document.activeElement && document.activeElement.blur()")
    pg.keyboard.press("d"); pg.wait_for_function("window.__scanner.pages[0].rotation===90")
    r = pg.evaluate("[document.querySelector('#scanImg').naturalWidth, document.querySelector('#scanImg').naturalHeight]")
    pg.wait_for_function("document.querySelector('#scanImg').complete && document.querySelector('#scanImg').naturalWidth>document.querySelector('#scanImg').naturalHeight")
    check("rotate right (D) -> landscape preview", True)
    pg.keyboard.press("a"); pg.wait_for_function("window.__scanner.pages[0].rotation===0")
    check("rotate left (A)", True)
    # OCR
    pg.keyboard.press("t"); pg.wait_for_function("window.__scanner.pages[0].ocr && window.__scanner.pages[0].ocr.text")
    txt = pg.inner_text("#ocrText")
    check("extract text (T)", "Variables" in txt and "Python" in txt, pg.inner_text("#ocrConf"))
    check("multi-line text kept", txt.count("\n") > 6)
    pg.screenshot(path=os.path.join(SHOTS, "02_text.png"))
    # add page
    pg.keyboard.press("Enter"); pg.wait_for_function("window.__scanner.pages[0].added")
    check("add page (Enter)", pg.is_hidden("#draftBadge") and pg.locator("#strip li:not(.add)").count() == 1)
    # demo pages
    pg.click("#btnDemo") if pg.is_visible("#btnDemo") else pg.evaluate("document.querySelector('#btnDemo').click()")
    pg.wait_for_function("window.__scanner.pages.length===5")
    check("demo loads 4 more pages", pg.locator("#strip li:not(.add)").count() == 5)
    # reorder: drag first page thumb onto the third
    ids0 = pg.evaluate("window.__scanner.pages.map(p=>p.id)")
    pg.drag_and_drop("#strip li:nth-child(1)", "#strip li:nth-child(3)")
    pg.wait_for_function("window.__scanner.pages[0].id!=='%s'" % ids0[0])
    ids1 = pg.evaluate("window.__scanner.pages.map(p=>p.id)")
    check("drag to reorder", ids1.index(ids0[0]) == 2, ids1)
    # remove one
    pg.hover("#strip li:nth-child(5)"); pg.click("#strip li:nth-child(5) .x")
    pg.wait_for_function("window.__scanner.pages.length===4")
    check("remove page", True)
    # export PDF
    pg.keyboard.press("p")
    pg.wait_for_function("!document.querySelector('#outLinks').hidden", timeout=240000)
    status = pg.inner_text("#outStatus")
    check("save PDF (P)", "4 pages" in status, status)
    with pg.expect_download() as dl:
        pg.click("#lnkPdf")
    d = dl.value; p = d.path()
    data = open(p, "rb").read()
    check("PDF download", data.startswith(b"%PDF") and data.count(b"/Type /Page ") == 4, len(data))
    st = pg.evaluate("window.__scanner.pages.map(p=>!!p.ocr)")
    check("all pages OCR'd for PDF", all(st))
    check("all steps done", pg.locator("#steps li.done").count() == 6)
    pg.screenshot(path=os.path.join(SHOTS, "03_session_pdf.png"))
    # save image
    with pg.expect_download() as dl:
        pg.keyboard.press("s")
    check("save image (S) downloads PNG", open(dl.value.path(), "rb").read()[:4] == b"\x89PNG")
    # webcam (recorded feed)
    pg.check("#camAuto")
    pg.fill("#camSource", os.path.join(HERE, "samples", "webcam_demo.avi"))   # VM has no webcam: recorded feed
    pg.evaluate("document.activeElement && document.activeElement.blur()")
    pg.keyboard.press("w")
    pg.wait_for_function("window.__scanner.cam.running")
    pg.wait_for_function("window.__scanner.cam.found && window.__scanner.cam.fps>0", timeout=60000)
    time.sleep(1.5)
    check("live webcam stream visible", pg.is_visible("#live") and pg.evaluate("document.querySelector('#live').naturalWidth") > 0,
          pg.inner_text("#camStat").replace("\n", " "))
    pg.screenshot(path=os.path.join(SHOTS, "04_webcam_live.png"))
    pg.wait_for_function("window.__scanner.pages.length>=5", timeout=60000)
    check("auto-capture added a page", pg.evaluate("window.__scanner.pages.filter(p=>p.added).length") >= 5)
    pg.keyboard.press(" ")
    pg.wait_for_function("window.__scanner.pages.some(p=>!p.added)", timeout=60000)
    check("space captures a draft", True)
    pg.keyboard.press("w"); pg.wait_for_function("!window.__scanner.cam.running")
    check("webcam stops", True)
    # mobile layout
    m = b.new_page(viewport={"width": 390, "height": 844}, is_mobile=True)
    m.on("pageerror", lambda e: errors.append(str(e)))
    m.goto(BASE); m.wait_for_function("window.__scanner && window.__scanner.pages.length>0")
    sw = m.evaluate("document.documentElement.scrollWidth")
    check("mobile no horizontal overflow", sw <= 390, sw)
    m.screenshot(path=os.path.join(SHOTS, "05_mobile.png"))
    # clear all
    pg.on("dialog", lambda d: d.accept())
    pg.keyboard.press("c"); pg.wait_for_function("window.__scanner.pages.length===0")
    check("clear all (C)", pg.is_visible("#emptySrc"))
    errs = [e for e in errors if "favicon" not in e]
    check("no JS errors", not errs, errs[:3])
    b.close()
print("%d/%d PASS" % (sum(ok for _, ok in res), len(res)))
