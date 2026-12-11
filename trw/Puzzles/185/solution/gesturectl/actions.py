"""OS action backends: pointer, buttons, scroll, keys, system volume.

`SystemBackend` drives the real desktop via pynput (Windows / macOS / X11) plus a native volume
helper. `DryRunBackend` only records what would happen (tests, demos, safe first runs).
Volume commands run on a worker thread so a slow `pactl`/`osascript` never stalls the video loop.
"""
from __future__ import annotations

import platform
import queue
import re
import shutil
import subprocess
import threading
import time


# --------------------------------------------------------------------------- screen size
def screen_size(override=None) -> tuple[int, int]:
    if override:
        return int(override[0]), int(override[1])
    sysname = platform.system()
    try:
        if sysname == "Windows":
            import ctypes
            u = ctypes.windll.user32
            u.SetProcessDPIAware()
            return u.GetSystemMetrics(0), u.GetSystemMetrics(1)
        if sysname == "Darwin":
            import ctypes
            import ctypes.util
            cg = ctypes.cdll.LoadLibrary(ctypes.util.find_library("CoreGraphics"))
            cg.CGMainDisplayID.restype = ctypes.c_uint32
            cg.CGDisplayPixelsWide.restype = ctypes.c_size_t
            cg.CGDisplayPixelsHigh.restype = ctypes.c_size_t
            d = cg.CGMainDisplayID()
            return int(cg.CGDisplayPixelsWide(d)), int(cg.CGDisplayPixelsHigh(d))
        from Xlib import display  # installed with pynput on Linux
        scr = display.Display().screen()
        return scr.width_in_pixels, scr.height_in_pixels
    except Exception:
        pass
    try:
        import tkinter
        r = tkinter.Tk()
        r.withdraw()
        w, h = r.winfo_screenwidth(), r.winfo_screenheight()
        r.destroy()
        return w, h
    except Exception:
        return 1920, 1080


# --------------------------------------------------------------------------- volume
class Volume:
    """System output volume. Picks the first working method for this OS."""

    def __init__(self, step: int = 5, runner=None):
        self.step = step
        self.run = runner or self._run
        self.method = self._detect()
        self.level: int | None = None
        self.muted: bool | None = None

    @staticmethod
    def _run(cmd: list[str]) -> str:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=2).stdout

    def _detect(self) -> str:
        s = platform.system()
        if s == "Darwin":
            return "osascript"
        if s == "Windows":
            try:
                import pycaw.pycaw  # noqa: F401
                return "pycaw"
            except Exception:
                return "mediakeys"
        for tool in ("wpctl", "pactl", "amixer"):
            if shutil.which(tool):
                return tool
        return "mediakeys"

    def commands(self, op: str, amount: int = 0) -> list[list[str]]:
        """Shell commands for op in {'up','down','mute','get'} (pure, unit-tested)."""
        a = amount or self.step
        m = self.method
        if m == "wpctl":
            sink = "@DEFAULT_AUDIO_SINK@"
            return {"up": [["wpctl", "set-volume", "-l", "1.0", sink, f"{a}%+"]],
                    "down": [["wpctl", "set-volume", sink, f"{a}%-"]],
                    "mute": [["wpctl", "set-mute", sink, "toggle"]],
                    "get": [["wpctl", "get-volume", sink]]}[op]
        if m == "pactl":
            sink = "@DEFAULT_SINK@"
            return {"up": [["pactl", "set-sink-volume", sink, f"+{a}%"]],
                    "down": [["pactl", "set-sink-volume", sink, f"-{a}%"]],
                    "mute": [["pactl", "set-sink-mute", sink, "toggle"]],
                    "get": [["pactl", "get-sink-volume", sink], ["pactl", "get-sink-mute", sink]]}[op]
        if m == "amixer":
            return {"up": [["amixer", "-q", "sset", "Master", f"{a}%+", "unmute"]],
                    "down": [["amixer", "-q", "sset", "Master", f"{a}%-"]],
                    "mute": [["amixer", "-q", "sset", "Master", "toggle"]],
                    "get": [["amixer", "sget", "Master"]]}[op]
        if m == "osascript":
            cur = "(output volume of (get volume settings))"
            return {"up": [["osascript", "-e", f"set volume output volume ({cur} + {a})"]],
                    "down": [["osascript", "-e", f"set volume output volume ({cur} - {a})"]],
                    "mute": [["osascript", "-e", "set volume output muted not (output muted of (get volume settings))"]],
                    "get": [["osascript", "-e", "get volume settings"]]}[op]
        return []

    def parse(self, text: str) -> tuple[int | None, bool | None]:
        level = muted = None
        m = re.search(r"Volume:\s*([0-9.]+)", text)  # wpctl: "Volume: 0.40 [MUTED]"
        if m and self.method == "wpctl":
            level, muted = round(float(m.group(1)) * 100), "MUTED" in text
        elif self.method == "osascript":
            m1 = re.search(r"output volume:(\d+)", text)
            m2 = re.search(r"output muted:(true|false)", text)
            level = int(m1.group(1)) if m1 else None
            muted = (m2.group(1) == "true") if m2 else None
        else:
            m = re.search(r"(\d+)%", text)
            level = int(m.group(1)) if m else None
            if re.search(r"Mute:\s*yes|\[off\]", text):
                muted = True
            elif re.search(r"Mute:\s*no|\[on\]", text):
                muted = False
        return level, muted

    def apply(self, op: str, amount: int = 0):
        if self.method == "pycaw":
            self._pycaw(op, amount)
            return
        if self.method == "mediakeys":
            from pynput.keyboard import Controller, Key
            k = Controller()
            key = {"up": Key.media_volume_up, "down": Key.media_volume_down, "mute": Key.media_volume_mute}.get(op)
            if key is not None:
                for _ in range(max(1, (amount or self.step) // 2) if op != "mute" else 1):
                    k.press(key)
                    k.release(key)
            return
        for c in self.commands(op, amount):
            self.run(c)
        self.refresh()

    def refresh(self):
        if self.method in ("pycaw", "mediakeys"):
            return
        try:
            out = "".join(self.run(c) for c in self.commands("get"))
            lv, mu = self.parse(out)
            self.level = lv if lv is not None else self.level
            self.muted = mu if mu is not None else self.muted
        except Exception:
            pass

    def _pycaw(self, op, amount):
        from ctypes import POINTER, cast
        from comtypes import CLSCTX_ALL
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
        dev = AudioUtilities.GetSpeakers()
        vol = cast(dev.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None), POINTER(IAudioEndpointVolume))
        cur = vol.GetMasterVolumeLevelScalar()
        if op == "mute":
            vol.SetMute(not vol.GetMute(), None)
        else:
            d = (amount or self.step) / 100 * (1 if op == "up" else -1)
            vol.SetMasterVolumeLevelScalar(max(0.0, min(1.0, cur + d)), None)
        self.level = round(vol.GetMasterVolumeLevelScalar() * 100)
        self.muted = bool(vol.GetMute())


# --------------------------------------------------------------------------- backends
class Backend:
    name = "base"

    def __init__(self, screen):
        self.screen = screen
        self.pos = (screen[0] // 2, screen[1] // 2)
        self.pressed = False
        self.log: list[tuple] = []  # (t, event, args) — used by HUD toasts and tests
        self.volume_level: int | None = None
        self.muted: bool | None = None

    def _record(self, ev, *args):
        self.log.append((time.monotonic(), ev, args))
        if len(self.log) > 500:
            del self.log[:250]

    # pointer
    def move(self, x, y):
        self.pos = (int(x), int(y))

    def press(self):
        self.pressed = True
        self._record("press", self.pos)

    def release(self):
        self.pressed = False
        self._record("release", self.pos)

    def click(self, button="left", count=1):
        self._record("click", button, count, self.pos)

    def scroll(self, dy=0, dx=0):
        self._record("scroll", dy, dx)

    def key(self, combo: str):
        self._record("key", combo)

    def media(self, name: str):
        self._record("media", name)

    def volume(self, op: str, amount: int = 0):
        self._record("volume", op, amount)

    def safe_release(self):
        """Never leave a mouse button held (called on disable, hand loss and exit)."""
        if self.pressed:
            self.release()

    def close(self):
        self.safe_release()


class DryRunBackend(Backend):
    name = "dry-run"

    def __init__(self, screen=(1920, 1080)):
        super().__init__(screen)
        self.volume_level, self.muted = 50, False
        self.moves = 0

    def move(self, x, y):
        super().move(x, y)
        self.moves += 1

    def volume(self, op, amount=0):
        super().volume(op, amount)
        if op == "mute":
            self.muted = not self.muted
        else:
            d = amount or 5
            self.volume_level = max(0, min(100, self.volume_level + (d if op == "up" else -d)))


def parse_combo(combo: str):
    from pynput.keyboard import Key
    keys = []
    for part in combo.lower().split("+"):
        part = part.strip()
        alias = {"ctrl": "ctrl", "control": "ctrl", "cmd": "cmd", "win": "cmd", "super": "cmd",
                 "alt": "alt", "option": "alt", "shift": "shift", "esc": "esc", "escape": "esc",
                 "enter": "enter", "return": "enter", "pgup": "page_up", "pgdn": "page_down"}.get(part, part)
        if len(alias) == 1:
            keys.append(alias)
        elif hasattr(Key, alias):
            keys.append(getattr(Key, alias))
        else:
            raise ValueError(f"unknown key {part!r} in {combo!r}")
    return keys


class SystemBackend(Backend):
    name = "system"

    def __init__(self, screen, volume_step=5):
        super().__init__(screen)
        from pynput import keyboard, mouse
        self._mouse = mouse.Controller()
        self._kb = keyboard.Controller()
        self._Button = mouse.Button
        self._Key = keyboard.Key
        self.vol = Volume(volume_step)
        self._q: queue.Queue = queue.Queue()
        self._worker = threading.Thread(target=self._work, daemon=True)
        self._worker.start()
        self._q.put(("refresh",))

    def _work(self):
        while True:
            job = self._q.get()
            if job is None:
                return
            try:
                if job[0] == "refresh":
                    self.vol.refresh()
                else:
                    self.vol.apply(*job[1:])
                self.volume_level, self.muted = self.vol.level, self.vol.muted
            except Exception as e:  # never kill the worker
                self._record("error", str(e))

    def move(self, x, y):
        super().move(x, y)
        self._mouse.position = (int(x), int(y))

    def press(self):
        super().press()
        self._mouse.press(self._Button.left)

    def release(self):
        super().release()
        self._mouse.release(self._Button.left)

    def click(self, button="left", count=1):
        super().click(button, count)
        self._mouse.click(getattr(self._Button, button), count)

    def scroll(self, dy=0, dx=0):
        super().scroll(dy, dx)
        self._mouse.scroll(dx, dy)

    def key(self, combo):
        super().key(combo)
        keys = parse_combo(combo)
        for k in keys:
            self._kb.press(k)
        for k in reversed(keys):
            self._kb.release(k)

    def media(self, name):
        super().media(name)
        k = {"play_pause": self._Key.media_play_pause, "next_track": self._Key.media_next,
             "prev_track": self._Key.media_previous}[name]
        self._kb.press(k)
        self._kb.release(k)

    def volume(self, op, amount=0):
        super().volume(op, amount)
        self._q.put(("apply", op, amount))

    def close(self):
        super().close()
        self._q.put(None)
