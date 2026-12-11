"""Drive a REAL X display (run under xvfb-run): pynput moves the actual pointer, presses the real
button during a drag, and the global hotkeys (Ctrl+Alt+G / Ctrl+Alt+Q) work while the preview
window is open.   usage: xvfb-run -s "-screen 0 1600x900x24" python tools/xvfb_check.py
"""
import os
import sys
import threading
import time
import faulthandler
faulthandler.dump_traceback_later(int(os.environ.get("XV_DUMP", "0")) or 10**6, exit=True)

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cv2  # noqa: E402
from Xlib import X, display  # noqa: E402
from pynput.keyboard import Controller, Key  # noqa: E402

from gesturectl import config as C  # noqa: E402
from gesturectl.actions import SystemBackend, screen_size  # noqa: E402
from gesturectl.app import App  # noqa: E402
from gesturectl.sources import SyntheticSource  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
results = []


def check(name, ok, info=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + (f"  ({info})" if info else ""))


cfg = C.load(os.path.join(ROOT, "gestures.json"))
scr = screen_size(None)
check("screen size from X", scr == (1600, 900), scr)
be = SystemBackend(scr)
app = App(cfg, SyntheticSource(None, realtime=False, loop=True), be, window=True, hotkeys=True,
          save_dir=os.path.join(ROOT, "screenshots", "xvfb"), save_every=40)
d = display.Display()
root = d.screen().root
mism, button_seen, samples = 0, False, 0
time.sleep(0.5)
for _ in range(int(app.source.total * 30)):  # one pass of the scripted tour, every frame processed
    app.step()
    q = root.query_pointer()
    samples += 1
    if abs(q.root_x - be.pos[0]) > 1 or abs(q.root_y - be.pos[1]) > 1:
        mism += 1
    if be.pressed and (q.mask & X.Button1Mask):
        button_seen = True
check("real X pointer tracks the gesture cursor", mism <= 2, f"{mism}/{samples} frames off")
check("real left button held during the pinch-drag", button_seen)
check("a click and a right click were sent", sum(1 for e in be.log if e[1] == "click") >= 2,
      [e[2][0] for e in be.log if e[1] == "click"])

kb = Controller()


def combo(*keys):
    for k in keys:
        kb.press(k)
    for k in reversed(keys):
        kb.release(k)


was = app.controller.enabled
time.sleep(0.3)
combo(Key.ctrl, Key.alt, "g")
for _ in range(60):
    time.sleep(0.02)
    app.step()
    if app.controller.enabled != was:
        break
check("global hotkey Ctrl+Alt+G toggles control", app.controller.enabled != was)
cv2.destroyAllWindows()  # make sure 'q' cannot reach the preview window: only the global hotkey may quit
app.window = False
combo(Key.ctrl, Key.alt, "q")
n = 0
while app.running and n < 60:
    time.sleep(0.02)
    app.step()
    n += 1
check("global hotkey Ctrl+Alt+Q quits", not app.running)
app.shutdown()
q = root.query_pointer()
check("no mouse button left pressed after exit", not (q.mask & (X.Button1Mask | X.Button3Mask)))
print(f"{sum(results)}/{len(results)} PASS")
sys.exit(0 if all(results) else 1)
