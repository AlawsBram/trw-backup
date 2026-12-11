"""Local JSON configuration: defaults, deep-merge, validation, hot reload."""
from __future__ import annotations

import copy
import json
import os

GESTURES = (
    "point", "pinch", "middle_pinch", "two_fingers", "three_fingers",
    "open_palm", "fist", "thumbs_up", "thumbs_down", "call",
)

# action name -> trigger kind
#   continuous: runs every frame while the gesture is active
#   once:       fires once when the gesture becomes active, re-arms after release + cooldown
#   repeat:     fires on activation, then every repeat_ms while held
#   pinch:      tap = click, sustained = press/drag/release
ACTIONS = {
    "none": "once",
    "move_cursor": "continuous",
    "pause_cursor": "continuous",
    "click_drag": "pinch",
    "left_click": "once",
    "double_click": "once",
    "right_click": "once",
    "middle_click": "once",
    "scroll": "continuous",
    "hscroll": "continuous",
    "volume_dial": "continuous",
    "volume_up": "repeat",
    "volume_down": "repeat",
    "mute": "once",
    "play_pause": "once",
    "next_track": "once",
    "prev_track": "once",
}
KEY_PREFIX = "key:"  # e.g. "key:ctrl+c", "key:alt+tab" (kind = once)

DEFAULTS = {
    "camera": {"index": 0, "width": 1280, "height": 720, "fps": 30, "mirror": True},
    "detection": {
        "model": "models/hand_landmarker.task",
        "max_hands": 2,
        "min_detection_confidence": 0.6,
        "min_presence_confidence": 0.5,
        "min_tracking_confidence": 0.5,
        "inference_width": 640,
    },
    "start_enabled": True,
    "screen": None,  # [w, h] to override auto-detection
    "cursor": {
        "anchor": "index_knuckle",    # pointer follows the index knuckle (steady while pinching) or "index_tip"
        "control_hand": "any",        # "any", "Right" or "Left": which hand may drive the pointer
        "active_region": [0.18, 0.15, 0.82, 0.72],  # x0,y0,x1,y1 of the frame mapped to the full screen
        "min_cutoff": 1.2,            # One-Euro: lower = smoother at rest
        "beta": 0.012,                # One-Euro: higher = less lag on fast moves (per px/s)
        "deadzone_px": 1.5,
        "pinch_freeze_ms": 220,       # hold the pointer still while a pinch closes (no click drift)
    },
    "timing": {
        "stable_ms": 120,             # a gesture must hold this long before it is accepted
        "stable_frames": 2,           # ...and for at least this many frames
        "release_ms": 140,            # it must be gone this long before it counts as released
        "cooldown_ms": 600,           # minimum gap between two firings of a 'once' action
        "repeat_ms": 350,             # interval for 'repeat' actions
        "drag_hold_ms": 380,          # pinch longer than this (or moved) becomes a drag
        "lost_hand_ms": 250,          # keep a track alive this long without detections
    },
    "thresholds": {
        "extended_on": 0.62, "extended_off": 0.40,
        "pinch_on": 0.25, "pinch_off": 0.42,
        "click_move_px": 30,          # pinch moving further than this becomes a drag
        "thumb_vertical": 0.55,       # |thumb_dir.y| needed for thumbs up/down
    },
    "scroll": {"gain": 40.0, "invert": False, "deadzone": 0.004},
    "volume": {"step": 5, "dial_distance": 0.045},
    "hands": {
        "default": {
            "point": "move_cursor",
            "pinch": "click_drag",
            "middle_pinch": "right_click",
            "two_fingers": "scroll",
            "three_fingers": "volume_dial",
            "open_palm": "pause_cursor",
            "fist": "none",
            "thumbs_up": "volume_up",
            "thumbs_down": "volume_down",
            "call": "mute",
        },
        "Left": {},
        "Right": {},
    },
    "hotkeys": {"toggle": "<ctrl>+<alt>+g", "quit": "<ctrl>+<alt>+q"},
}


class ConfigError(ValueError):
    pass


def deep_merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _check_action(where: str, spec) -> dict:
    if isinstance(spec, str):
        spec = {"action": spec}
    if not isinstance(spec, dict) or "action" not in spec:
        raise ConfigError(f"{where}: expected an action name or {{\"action\": ...}}, got {spec!r}")
    name = spec["action"]
    if not isinstance(name, str) or not (name in ACTIONS or (name.startswith(KEY_PREFIX) and len(name) > len(KEY_PREFIX))):
        raise ConfigError(f"{where}: unknown action {name!r} (valid: {', '.join(ACTIONS)}, or key:<combo>)")
    for k in spec:
        if k not in ("action", "stable_ms", "cooldown_ms", "repeat_ms"):
            raise ConfigError(f"{where}: unknown option {k!r}")
        if k != "action" and (not isinstance(spec[k], (int, float)) or spec[k] < 0):
            raise ConfigError(f"{where}.{k}: must be a non-negative number")
    return dict(spec)


def validate(cfg: dict) -> dict:
    hands = cfg.get("hands")
    if not isinstance(hands, dict):
        raise ConfigError("hands: must be an object")
    for hk, mapping in hands.items():
        if hk not in ("default", "Left", "Right"):
            raise ConfigError(f"hands: unknown key {hk!r} (use default/Left/Right)")
        if not isinstance(mapping, dict):
            raise ConfigError(f"hands.{hk}: must be an object")
        for g, spec in mapping.items():
            if g not in GESTURES:
                raise ConfigError(f"hands.{hk}: unknown gesture {g!r} (valid: {', '.join(GESTURES)})")
            _check_action(f"hands.{hk}.{g}", spec)
    ch = cfg["cursor"]["control_hand"]
    if ch not in ("any", "Left", "Right"):
        raise ConfigError("cursor.control_hand: must be any/Left/Right")
    if cfg["cursor"]["anchor"] not in ("index_knuckle", "index_tip"):
        raise ConfigError("cursor.anchor: must be index_knuckle or index_tip")
    r = cfg["cursor"]["active_region"]
    if not (isinstance(r, list) and len(r) == 4 and 0 <= r[0] < r[2] <= 1 and 0 <= r[1] < r[3] <= 1):
        raise ConfigError("cursor.active_region: must be [x0,y0,x1,y1] with 0<=x0<x1<=1, 0<=y0<y1<=1")
    t = cfg["thresholds"]
    if not t["pinch_on"] < t["pinch_off"]:
        raise ConfigError("thresholds: pinch_on must be < pinch_off (hysteresis)")
    if not t["extended_off"] < t["extended_on"]:
        raise ConfigError("thresholds: extended_off must be < extended_on (hysteresis)")
    for k, v in cfg["timing"].items():
        if not isinstance(v, (int, float)) or v < 0:
            raise ConfigError(f"timing.{k}: must be a non-negative number")
    if cfg.get("screen") is not None:
        s = cfg["screen"]
        if not (isinstance(s, list) and len(s) == 2 and all(isinstance(x, int) and x > 0 for x in s)):
            raise ConfigError("screen: must be null or [width, height]")
    return cfg


def mapping_for(cfg: dict, hand: str) -> dict:
    """Effective gesture->action spec for one hand ('Left'/'Right'): default overlaid with the hand's own map."""
    m = dict(cfg["hands"].get("default", {}))
    m.update(cfg["hands"].get(hand, {}) or {})
    return {g: _check_action(g, s) for g, s in m.items()}


def action_kind(name: str) -> str:
    return "once" if name.startswith(KEY_PREFIX) else ACTIONS[name]


def load(path: str | None) -> dict:
    user = {}
    if path:
        try:
            with open(path, encoding="utf-8") as fh:
                user = json.load(fh)
        except json.JSONDecodeError as e:
            raise ConfigError(f"{path}: invalid JSON at line {e.lineno} col {e.colno}: {e.msg}") from e
        if not isinstance(user, dict):
            raise ConfigError(f"{path}: top level must be an object")
        user.pop("_comment", None)
        for k in user:
            if k not in DEFAULTS:
                raise ConfigError(f"{path}: unknown top-level key {k!r}")
    cfg = validate(deep_merge(DEFAULTS, user))
    if path:
        base = os.path.dirname(os.path.abspath(path))
        m = cfg["detection"]["model"]
        if not os.path.isabs(m) and os.path.exists(os.path.join(base, m)):
            cfg["detection"]["model"] = os.path.join(base, m)
    return cfg


class ConfigWatcher:
    """Reloads the JSON file when its mtime changes; keeps the last good config on error."""

    def __init__(self, path: str | None):
        self.path = path
        self.mtime = self._mtime()
        self.error: str | None = None

    def _mtime(self):
        try:
            return os.path.getmtime(self.path) if self.path else None
        except OSError:
            return None

    def poll(self, force: bool = False):
        m = self._mtime()
        if not force and m == self.mtime:
            return None
        self.mtime = m
        try:
            cfg = load(self.path)
            self.error = None
            return cfg
        except (ConfigError, OSError) as e:
            self.error = str(e)
            return None
