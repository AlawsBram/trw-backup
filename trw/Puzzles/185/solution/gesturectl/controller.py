"""Turns accepted gestures into actions with debouncing, cooldowns, pinch click/drag and smoothing."""
from __future__ import annotations

from collections import deque
import math

from .config import KEY_PREFIX, action_kind, mapping_for
from .filters import OneEuro

CURSOR_ACTIONS = ("move_cursor", "click_drag")


class CursorMapper:
    """Normalised frame point -> smoothed screen pixel.

    * active_region: a smaller box of the frame maps to the whole screen, so the corners are
      reachable without the hand leaving the camera's view.
    * One-Euro filter in screen space + a small dead-zone removes landmark jitter.
    * Source offset: switching the tracked point (index tip -> pinch midpoint) never jumps.
    """

    def __init__(self, cfg: dict, screen):
        self.screen = screen
        self.configure(cfg)
        self.offset = (0.0, 0.0)
        self.source = None
        self.last_raw = None  # last normalised point actually used
        self.out = None

    def configure(self, cfg):
        c = cfg["cursor"]
        self.region = c["active_region"]
        self.deadzone = c["deadzone_px"]
        self.filter = OneEuro(min_cutoff=c["min_cutoff"], beta=c["beta"])

    def reset(self):
        self.filter.reset()
        self.source = None
        self.last_raw = None
        self.offset = (0.0, 0.0)

    def to_screen(self, p):
        x0, y0, x1, y1 = self.region
        u = min(1.0, max(0.0, (p[0] - x0) / (x1 - x0)))
        v = min(1.0, max(0.0, (p[1] - y0) / (y1 - y0)))
        return u * (self.screen[0] - 1), v * (self.screen[1] - 1)

    def update(self, source: str, point, now: float, dt: float):
        if self.source is not None and source != self.source and self.last_raw is not None:
            self.offset = (self.last_raw[0] - point[0], self.last_raw[1] - point[1])
        self.source = source
        if self.last_raw is not None:
            moved = math.hypot(point[0] + self.offset[0] - self.last_raw[0], point[1] + self.offset[1] - self.last_raw[1])
            if moved > 0.002:  # bleed the offset away only while the hand is moving (invisible)
                k = math.exp(-dt / 0.8)
                self.offset = (self.offset[0] * k, self.offset[1] * k)
        p = (point[0] + self.offset[0], point[1] + self.offset[1])
        self.last_raw = p
        target = self.to_screen(p)
        sm = self.filter(target, now)
        sm = (float(sm[0]), float(sm[1]))
        if self.out is None or math.hypot(sm[0] - self.out[0], sm[1] - self.out[1]) >= self.deadzone:
            self.out = sm
        return self.out


class HandActions:
    """Per-track action state."""

    def __init__(self):
        self.last_fire: dict = {}
        self.next_repeat = 0.0
        self.pinch_t0 = None
        self.pinch_start_px = None
        self.dragging = False
        self.motion_ref = None  # palm y at last continuous step
        self.scroll_acc = 0.0
        self.hscroll_acc = 0.0
        self.dial_acc = 0.0
        self.last_cursor = -1e9  # last time this hand drove the pointer


class Controller:
    def __init__(self, cfg: dict, backend):
        self.backend = backend
        self.cursor = CursorMapper(cfg, backend.screen)
        self.cfg = cfg
        self.enabled = bool(cfg["start_enabled"])
        self.owner: int | None = None
        self.states: dict[int, HandActions] = {}
        self.events: deque = deque(maxlen=12)  # (t, text) for the HUD
        self.counts: dict = {}
        self.last_t = None

    # ------------------------------------------------------------------ admin
    def reconfigure(self, cfg):
        self.release_all("config reloaded")
        self.cfg = cfg
        self.cursor.configure(cfg)
        self.states.clear()
        self.owner = None

    def set_enabled(self, on: bool, now: float = 0.0):
        if on == self.enabled:
            return
        if not on:
            self.release_all("disabled")
        self.enabled = on
        self._event(now, "ENABLED" if on else "DISABLED")

    def release_all(self, why=""):
        if self.backend.pressed:
            self.backend.safe_release()
            self._event(self.last_t or 0.0, f"drag released ({why})")
        for st in self.states.values():
            st.dragging = False
            st.pinch_t0 = None

    def _event(self, now, text):
        # merge bursts of continuous events into one toast: "scroll +1" x6 -> "scroll +6"
        head, _, rest = text.partition(" ")
        if head in ("scroll", "hscroll") and self.events:
            t0, last = self.events[-1]
            lh, _, lrest = last.partition(" ")
            if lh == head and now - t0 < 1.0 and lrest.split(" ")[1:] == rest.split(" ")[1:]:
                try:
                    n = int(lrest.split(" ")[0]) + int(rest.split(" ")[0])
                    self.events[-1] = (now, f"{head} {n:+d} {' '.join(rest.split(' ')[1:])}")
                    return
                except ValueError:
                    pass
        self.events.append((now, text))
        self.counts[text.split(" ")[0]] = self.counts.get(text.split(" ")[0], 0) + 1

    def spec_for(self, track, gesture):
        if gesture is None:
            return None
        return mapping_for(self.cfg, track.handedness).get(gesture)

    # ------------------------------------------------------------------ main step
    def step(self, tracks, dropped, now: float):
        dt = (now - self.last_t) if self.last_t is not None else 1 / 30
        self.last_t = now
        for tr in dropped:
            st = self.states.pop(tr.id, None)
            if tr.id == self.owner:
                self.owner = None
                if st and (st.dragging or self.backend.pressed):
                    self.backend.safe_release()
                    self._event(now, "drag released (hand lost)")
                self.cursor.reset()
        for tr in tracks:
            st = self.states.setdefault(tr.id, HandActions())
            started, ended = tr.edges
            if ended is not None:
                self._on_end(tr, st, ended, now)
            if started is not None:
                st.motion_ref = None
                st.scroll_acc = st.hscroll_acc = st.dial_acc = 0.0
            g = tr.gesture
            spec = self.spec_for(tr, g)
            if spec is None:
                continue
            self._run(tr, st, g, spec, started is not None, now, dt)

    # ------------------------------------------------------------------ helpers
    def _may_drive_cursor(self, tr, now) -> bool:
        ch = self.cfg["cursor"]["control_hand"]
        if ch != "any" and tr.handedness != ch:
            return False
        own = self.states.get(self.owner) if self.owner is not None else None
        idle = own is None or (now - own.last_cursor > 1.0 and not own.dragging)
        if self.owner == tr.id or idle:
            self.states[tr.id].last_cursor = now
            if self.owner != tr.id:
                self.cursor.reset()
            self.owner = tr.id
            return True
        return False

    def _cooldown_ok(self, st, name, spec, now):
        cd = spec.get("cooldown_ms", self.cfg["timing"]["cooldown_ms"]) / 1000
        last = st.last_fire.get(name)
        return last is None or now - last >= cd

    def _fire(self, tr, st, name, now):
        st.last_fire[name] = now
        b = self.backend
        hand = tr.handedness[0]
        if name.startswith(KEY_PREFIX):
            b.key(name[len(KEY_PREFIX):])
        elif name == "left_click":
            b.click("left")
        elif name == "double_click":
            b.click("left", 2)
        elif name == "right_click":
            b.click("right")
        elif name == "middle_click":
            b.click("middle")
        elif name == "volume_up":
            b.volume("up", self.cfg["volume"]["step"])
        elif name == "volume_down":
            b.volume("down", self.cfg["volume"]["step"])
        elif name == "mute":
            b.volume("mute")
        elif name in ("play_pause", "next_track", "prev_track"):
            b.media(name)
        else:
            return
        self._event(now, f"{name} [{hand}]")

    def _motion(self, tr, st):
        """Palm displacement (dx, dy in frame units, x isotropic) since the last continuous step."""
        pc = tr.feat.palm_center
        if st.motion_ref is None:
            st.motion_ref = pc
            return 0.0, 0.0
        dx, dy = pc[0] - st.motion_ref[0], pc[1] - st.motion_ref[1]
        st.motion_ref = pc
        return dx * tr.obs.aspect, dy

    def _anchor(self, tr, pinching=False):
        if self.cfg["cursor"]["anchor"] == "index_knuckle":
            return "knuckle", tr.feat.index_knuckle
        return ("pinch", tr.feat.pinch_point) if pinching else ("index", tr.feat.index_tip)

    def _run(self, tr, st, g, spec, just_started, now, dt):
        name = spec["action"]
        kind = action_kind(name)
        if not self.enabled:
            return
        # The hand is changing pose (a new candidate is not yet stable): hold continuous actions
        # still, so the motion of the fingers forming the next gesture is never applied.
        transitioning = tr.candidate != g
        if transitioning and kind == "continuous":
            st.motion_ref = None
            return
        if kind == "once":
            if just_started and name != "none" and self._cooldown_ok(st, name, spec, now):
                self._fire(tr, st, name, now)
            return
        if kind == "repeat":
            rep = spec.get("repeat_ms", self.cfg["timing"]["repeat_ms"]) / 1000
            if just_started:
                if self._cooldown_ok(st, name, {"cooldown_ms": spec.get("cooldown_ms", rep * 1000)}, now):
                    self._fire(tr, st, name, now)
                st.next_repeat = now + max(rep, 0.45)  # a little longer before auto-repeat starts
            elif now >= st.next_repeat:
                self._fire(tr, st, name, now)
                st.next_repeat = now + rep
            return
        if name == "move_cursor":
            if self._may_drive_cursor(tr, now):
                x, y = self.cursor.update(*self._anchor(tr), now, dt)
                self.backend.move(x, y)
            return
        if name == "pause_cursor":  # open palm = clutch: pointer holds still, drags are dropped
            if tr.id == self.owner and st.dragging:
                self._end_pinch(tr, st, now)
            return
        if kind == "pinch":
            self._pinch(tr, st, just_started, now, dt)
            return
        dx, dy = self._motion(tr, st)
        if name in ("scroll", "hscroll"):
            sc = self.cfg["scroll"]
            d = dy if name == "scroll" else dx
            if abs(d) < sc["deadzone"]:
                d = 0.0
            sign = -1 if sc["invert"] else 1
            acc_name = "scroll_acc" if name == "scroll" else "hscroll_acc"
            acc = getattr(st, acc_name) + (-d if name == "scroll" else d) * sc["gain"] * sign
            ticks = int(acc)
            if ticks:
                acc -= ticks
                if name == "scroll":
                    self.backend.scroll(dy=ticks)
                else:
                    self.backend.scroll(dx=ticks)
                self._event(now, f"{name} {ticks:+d} [{tr.handedness[0]}]")
            setattr(st, acc_name, acc)
        elif name == "volume_dial":
            vd = self.cfg["volume"]
            st.dial_acc += -dy
            while abs(st.dial_acc) >= vd["dial_distance"]:
                up = st.dial_acc > 0
                st.dial_acc -= vd["dial_distance"] * (1 if up else -1)
                self.backend.volume("up" if up else "down", vd["step"])
                self._event(now, f"volume_dial {'+' if up else '-'}{vd['step']} [{tr.handedness[0]}]")

    # ------------------------------------------------------------------ pinch: tap=click, hold=drag
    def _pinch(self, tr, st, just_started, now, dt):
        if not self._may_drive_cursor(tr, now):
            return
        tm = self.cfg["timing"]
        if just_started or st.pinch_t0 is None:
            st.pinch_t0 = now
            st.pinch_start_px = self.cursor.out or self.backend.pos
            st.dragging = False
        if tr.candidate != "pinch" and not st.dragging:
            return  # fingers are opening again: keep the click exactly where it was aimed
        x, y = self.cursor.update(*self._anchor(tr, True), now, dt)
        sx, sy = st.pinch_start_px
        moved = math.hypot(x - sx, y - sy)
        held_ms = (now - st.pinch_t0) * 1000
        if not st.dragging:
            if held_ms >= tm["drag_hold_ms"] or moved > self.cfg["thresholds"]["click_move_px"]:
                self.backend.move(sx, sy)
                self.backend.press()
                st.dragging = True
                self._event(now, f"drag_start [{tr.handedness[0]}]")
            elif held_ms < self.cfg["cursor"]["pinch_freeze_ms"] or moved <= self.cfg["thresholds"]["click_move_px"]:
                return  # pointer frozen while the fingers close: the click lands where you aimed
        self.backend.move(x, y)

    def _end_pinch(self, tr, st, now):
        if st.pinch_t0 is None:
            return
        if st.dragging:
            self.backend.release()
            self._event(now, f"drag_end [{tr.handedness[0]}]")
        elif self.enabled:
            if self._cooldown_ok(st, "click", {"cooldown_ms": 150}, now):
                self.backend.click("left")
                st.last_fire["click"] = now
                self._event(now, f"click [{tr.handedness[0]}]")
        st.dragging = False
        st.pinch_t0 = None

    def _on_end(self, tr, st, ended, now):
        spec = self.spec_for(tr, ended)
        if spec and action_kind(spec["action"]) == "pinch":
            self._end_pinch(tr, st, now)
