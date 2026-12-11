"""Unit + end-to-end tests on synthetic hands (no camera, no model needed)."""
import copy
import json
import os
import sys
import tempfile
import time
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gesturectl import config as C  # noqa: E402
from gesturectl.actions import DryRunBackend, Volume  # noqa: E402
from gesturectl.app import App  # noqa: E402
from gesturectl.filters import Latch, OneEuro  # noqa: E402
from gesturectl.gestures import GestureStabilizer, PoseLatches, classify  # noqa: E402
from gesturectl.hand import compute_features  # noqa: E402
from gesturectl.sources import SyntheticSource  # noqa: E402
from gesturectl.synth import POSES, make_hand  # noqa: E402

TH = C.DEFAULTS["thresholds"]
NAMED = [p for p in POSES if p != "relaxed"]


def classify_once(obs):
    f = compute_features(obs)
    return classify(PoseLatches(TH).update(f), f, TH)


def run(script, cfg=None, **kw):
    """Run the whole app loop headless on a synthetic script; returns (app, summary)."""
    cfg = cfg or C.load(None)
    be = DryRunBackend((1920, 1080))
    app = App(cfg, SyntheticSource(script, **kw), be, window=False, hotkeys=False)
    return app, app.run()


def seg(pose, dur, a=(0.5, 0.55), b=None, hand="Right", **kw):
    d = {"hand": hand, "pose": pose, "dur": dur, "from": list(a)}
    if b:
        d["to"] = list(b)
    d.update(kw)
    return d


class TestClassifier(unittest.TestCase):
    def test_all_poses_both_hands_under_rotation_scale_noise(self):
        rng = np.random.default_rng(7)
        bad = []
        for hand in ("Right", "Left"):
            for pose in NAMED:
                for roll in (-25, 0, 25):
                    for yaw in (-30, 0, 30):
                        for scale in (0.6, 1.0, 1.4):
                            r = None if pose.startswith("thumbs") else roll
                            o = make_hand(pose, hand, roll=r, yaw=yaw, scale=scale, noise=0.001, rng=rng)
                            got = classify_once(o)
                            if got != pose:
                                bad.append((hand, pose, roll, yaw, scale, got))
        self.assertEqual(bad, [], f"{len(bad)} misclassified, e.g. {bad[:5]}")

    def test_at_least_six_distinct_gestures(self):
        self.assertGreaterEqual(len(set(C.GESTURES)), 6)
        self.assertEqual(len(C.GESTURES), 10)

    def test_fist_and_relaxed_hand_never_pinch(self):
        for hand in ("Right", "Left"):
            self.assertEqual(classify_once(make_hand("fist", hand)), "fist")
            self.assertNotEqual(classify_once(make_hand("relaxed", hand)), "pinch")

    def test_sideways_thumb_is_not_thumbs_up(self):
        self.assertIsNone(classify_once(make_hand("thumbs_up", "Right", roll=45)))

    def test_pinch_hysteresis(self):
        lat = Latch(TH["pinch_on"], TH["pinch_off"])
        self.assertTrue(lat.update(0.10))
        # wobbling between on and off thresholds must not toggle
        for v in (0.30, 0.38, 0.33, 0.40, 0.29):
            self.assertTrue(lat.update(v))
        self.assertFalse(lat.update(0.50))
        for v in (0.30, 0.38, 0.27):
            self.assertFalse(lat.update(v))


class TestStabilizer(unittest.TestCase):
    def feed(self, seq, dt=1 / 30, **kw):
        s = GestureStabilizer(kw.get("stable_ms", 120), kw.get("frames", 3), kw.get("release_ms", 140))
        acc, out = [], []
        for i, c in enumerate(seq):
            st, en = s.update(c, i * dt)
            if st:
                acc.append((i, st))
            if en:
                out.append((i, en))
        return s, acc, out

    def test_single_frame_flicker_is_ignored(self):
        seq = ["fist"] * 10 + ["call"] + ["fist"] * 10 + [None, "call", "call", None]
        s, acc, out = self.feed(seq)
        self.assertEqual([g for _, g in acc], ["fist"])
        self.assertEqual(out, [])

    def test_needs_stable_time_and_release_time(self):
        s, acc, out = self.feed(["point"] * 20 + [None] * 10 + ["pinch"] * 10)
        self.assertEqual(acc[0], (4, "point"))           # 120 ms at 30 fps -> frame 4
        self.assertEqual(out[0][1], "point")
        self.assertGreaterEqual(out[0][0] - 20, 4)       # released only after >=140 ms absence
        self.assertEqual(acc[1][1], "pinch")


class TestFilters(unittest.TestCase):
    def test_one_euro_kills_jitter_but_follows_motion(self):
        rng = np.random.default_rng(1)
        f = OneEuro(min_cutoff=1.2, beta=0.012)
        raw, out = [], []
        for i in range(300):
            p = np.array([960.0, 540.0]) + rng.normal(0, 6, 2)
            raw.append(p)
            out.append(f(p, i / 30))
        jit_raw = np.std(np.diff(np.array(raw[60:]), axis=0))
        jit_out = np.std(np.diff(np.array(out[60:]), axis=0))
        self.assertLess(jit_out, jit_raw / 3)
        # fast sweep: 1500 px in 0.5 s -> lag stays small
        for i in range(15):
            last = f(np.array([960.0 + 100 * (i + 1), 540.0]), 10 + i / 30)
        self.assertLess(abs(last[0] - 2460), 160)


class TestEndToEnd(unittest.TestCase):
    def test_pinch_tap_is_one_click_without_drift(self):
        app, s = run([seg("point", 1.0, (0.4, 0.5), (0.6, 0.5)), seg("point", 0.4, (0.6, 0.5)),
                      seg("pinch", 0.25, (0.6, 0.5)), seg("point", 0.6, (0.6, 0.5))])
        self.assertEqual(s["clicks"], ["left"])
        self.assertEqual(s["actions"]["press"], 0)
        click = [e for e in app.backend.log if e[1] == "click"][0]
        cx, cy = click[2][2]
        self.assertTrue(abs(cx - s["cursor"][0]) < 25 and abs(cy - s["cursor"][1]) < 25)

    def test_cursor_follows_index_and_spans_screen(self):
        app, s = run([seg("point", 2.0, (0.25, 0.25), (0.75, 0.65))])
        self.assertGreater(app.backend.moves, 30)
        self.assertGreater(s["cursor"][0], 1500)
        self.assertGreater(s["cursor"][1], 800)

    def test_sustained_pinch_drags_and_releases(self):
        app, s = run([seg("point", 0.6, (0.4, 0.5)), seg("pinch", 1.5, (0.4, 0.5), (0.6, 0.4)),
                      seg("point", 0.6, (0.6, 0.4))])
        self.assertEqual(s["actions"]["press"], 1)
        self.assertEqual(s["actions"]["release"], 1)
        self.assertEqual(s["clicks"], [])
        press = [e for e in app.backend.log if e[1] == "press"][0][2][0]
        rel = [e for e in app.backend.log if e[1] == "release"][0][2][0]
        self.assertGreater(rel[0] - press[0], 400)    # dragged right
        self.assertLess(rel[1] - press[1], -150)      # and up
        self.assertFalse(s["pressed_at_exit"])

    def test_scroll_direction_and_invert(self):
        _, up = run([seg("two_fingers", 1.5, (0.5, 0.75), (0.5, 0.35))])
        _, down = run([seg("two_fingers", 1.5, (0.5, 0.35), (0.5, 0.75))])
        self.assertGreater(up["scroll_total"], 8)
        self.assertLess(down["scroll_total"], -8)
        cfg = C.load(None)
        cfg["scroll"]["invert"] = True
        _, inv = run([seg("two_fingers", 1.5, (0.5, 0.75), (0.5, 0.35))], cfg)
        self.assertLess(inv["scroll_total"], -8)

    def test_still_two_fingers_does_not_scroll(self):
        _, s = run([seg("two_fingers", 2.0, (0.5, 0.5))])
        self.assertEqual(s["scroll_total"], 0)

    def test_volume_repeat_is_rate_limited(self):
        _, s = run([seg("thumbs_up", 2.0)])
        n = s["volume_ops"].count("up")
        self.assertTrue(3 <= n <= 6, n)  # ~1 + (2.0-0.12-0.45)/0.35, never once per frame (60 frames)
        _, s = run([seg("thumbs_down", 0.6)])
        self.assertEqual(s["volume_ops"], ["down"] * len(s["volume_ops"]))

    def test_once_action_fires_once_and_respects_cooldown(self):
        _, s = run([seg("call", 2.0)])
        self.assertEqual(s["volume_ops"], ["mute"])
        # release + re-show inside the 600 ms cooldown -> still one; after it -> two
        _, s = run([seg("call", 0.3), seg("fist", 0.17), seg("call", 0.4)])
        self.assertEqual(s["volume_ops"], ["mute"])
        _, s = run([seg("call", 0.3), seg("fist", 0.7), seg("call", 0.4)])
        self.assertEqual(s["volume_ops"], ["mute", "mute"])

    def test_volume_dial(self):
        _, s = run([seg("three_fingers", 1.5, (0.5, 0.75), (0.5, 0.40))])
        self.assertGreaterEqual(s["volume_ops"].count("up"), 5)
        self.assertEqual(s["volume_ops"].count("down"), 0)

    def test_right_click_gesture(self):
        _, s = run([seg("point", 0.5), seg("middle_pinch", 0.6), seg("point", 0.4)])
        self.assertEqual(s["clicks"], ["right"])

    def test_disabled_does_nothing(self):
        cfg = C.load(None)
        cfg["start_enabled"] = False
        app, s = run([seg("point", 1, (0.3, 0.3), (0.7, 0.6)), seg("pinch", 1.0), seg("thumbs_up", 1), seg("call", 1)], cfg)
        self.assertEqual(app.backend.moves, 0)
        self.assertEqual(app.backend.log, [])
        self.assertGreater(sum(s["gesture_frames"].values()), 60)  # still recognised + shown

    def test_disable_and_hand_loss_release_a_drag(self):
        cfg = C.load(None)
        be = DryRunBackend((1920, 1080))
        app = App(cfg, SyntheticSource([seg("pinch", 1.0, (0.4, 0.5), (0.5, 0.5)), seg("pinch", 1.0, (0.5, 0.5))]), be, window=False, hotkeys=False)
        while app.step() and not be.pressed:
            pass
        self.assertTrue(be.pressed)
        app.handle_key(ord(" "), 0)          # space -> disable
        self.assertFalse(be.pressed)
        app.run()
        self.assertFalse(be.pressed)
        _, s = run([seg("pinch", 1.0, (0.4, 0.5), (0.5, 0.5)), {"hand": None, "dur": 0.6}])
        self.assertEqual(s["actions"]["press"], s["actions"]["release"])
        self.assertFalse(s["pressed_at_exit"])

    def test_quit_key_releases_mouse(self):
        be = DryRunBackend((1920, 1080))
        app = App(C.load(None), SyntheticSource([seg("pinch", 3.0, (0.4, 0.5), (0.6, 0.5))]), be, window=False, hotkeys=False)
        while app.step() and not be.pressed:
            pass
        app.handle_key(ord("q"), 0)
        self.assertFalse(app.running)
        app.shutdown()
        self.assertFalse(be.pressed)

    def test_two_hands_cursor_owner_and_parallel_scroll(self):
        both = {"dur": 2.0, "hands": [
            {"hand": "Right", "pose": "point", "from": [0.65, 0.3], "to": [0.75, 0.6]},
            {"hand": "Left", "pose": "two_fingers", "from": [0.25, 0.75], "to": [0.25, 0.35]}]}
        app, s = run([both])
        self.assertGreater(s["scroll_total"], 5)
        self.assertGreater(s["cursor"][0], 1100)  # cursor followed the right hand only
        both2 = {"dur": 1.5, "hands": [
            {"hand": "Right", "pose": "point", "from": [0.7, 0.5]},
            {"hand": "Left", "pose": "point", "from": [0.25, 0.3], "to": [0.3, 0.6]}]}
        app, s = run([both2])
        self.assertGreater(s["cursor"][0], 1100)  # the left hand could not steal the pointer

    def test_control_hand_setting(self):
        cfg = C.load(None)
        cfg["cursor"]["control_hand"] = "Left"
        app, s = run([seg("point", 1.0, (0.3, 0.3), (0.7, 0.6), hand="Right")], cfg)
        self.assertEqual(app.backend.moves, 0)
        app, s = run([seg("point", 1.0, (0.3, 0.3), (0.7, 0.6), hand="Left")], cfg)
        self.assertGreater(app.backend.moves, 10)

    def test_per_hand_mapping_from_json(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "g.json")
            with open(p, "w") as fh:
                json.dump({"hands": {"Left": {"call": "key:ctrl+c", "fist": {"action": "play_pause", "stable_ms": 300}}}}, fh)
            cfg = C.load(p)
        gap = {"hand": None, "dur": 0.4}
        app, _ = run([seg("call", 0.6, hand="Left"), gap, seg("call", 0.6, hand="Right"), gap, seg("fist", 0.6, hand="Left")], cfg)
        kinds = [(e[1], e[2][0]) for e in app.backend.log]
        self.assertIn(("key", "ctrl+c"), kinds)
        self.assertIn(("volume", "mute"), kinds)   # right hand keeps the default
        self.assertIn(("media", "play_pause"), kinds)

    def test_per_gesture_stable_ms(self):
        cfg = C.load(None)
        cfg["hands"]["default"]["call"] = {"action": "mute", "stable_ms": 500}
        _, s = run([seg("call", 0.4)], cfg)
        self.assertEqual(s["volume_ops"], [])
        _, s = run([seg("call", 0.7)], cfg)
        self.assertEqual(s["volume_ops"], ["mute"])

    def test_builtin_demo_covers_everything(self):
        _, s = run(None)
        seen = {k.split(":")[1] for k in s["gesture_frames"]}
        self.assertTrue(set(C.GESTURES) <= seen, set(C.GESTURES) - seen)
        self.assertEqual({k.split(":")[0] for k in s["gesture_frames"]}, {"Left", "Right"})
        self.assertEqual(sorted(s["clicks"]), ["left", "right"])
        self.assertEqual((s["actions"]["press"], s["actions"]["release"]), (1, 1))
        self.assertIn("mute", s["volume_ops"])


class TestConfig(unittest.TestCase):
    def test_shipped_config_is_valid(self):
        p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gestures.json")
        cfg = C.load(p)
        self.assertTrue(os.path.isabs(cfg["detection"]["model"]))
        self.assertEqual(C.mapping_for(cfg, "Left")["two_fingers"]["stable_ms"], 100)

    def test_errors_are_clear(self):
        cases = [
            ({"hands": {"default": {"wave": "scroll"}}}, "unknown gesture"),
            ({"hands": {"Right": {"fist": "explode"}}}, "unknown action"),
            ({"hands": {"Middle": {}}}, "unknown key"),
            ({"thresholds": {"pinch_on": 0.5, "pinch_off": 0.4}}, "hysteresis"),
            ({"cursor": {"active_region": [0.5, 0.1, 0.4, 0.9]}}, "active_region"),
            ({"bogus": 1}, "unknown top-level"),
            ({"hands": {"Left": {"fist": {"action": "mute", "speed": 2}}}}, "unknown option"),
        ]
        with tempfile.TemporaryDirectory() as d:
            for i, (doc, msg) in enumerate(cases):
                p = os.path.join(d, f"c{i}.json")
                with open(p, "w") as fh:
                    json.dump(doc, fh)
                with self.assertRaises(C.ConfigError) as cm:
                    C.load(p)
                self.assertIn(msg, str(cm.exception))
            p = os.path.join(d, "broken.json")
            with open(p, "w") as fh:
                fh.write('{"hands": {,}')
            with self.assertRaises(C.ConfigError) as cm:
                C.load(p)
            self.assertIn("line 1", str(cm.exception))

    def test_hot_reload_keeps_last_good(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "g.json")
            with open(p, "w") as fh:
                json.dump({"scroll": {"gain": 10}}, fh)
            w = C.ConfigWatcher(p)
            with open(p, "w") as fh:
                json.dump({"scroll": {"gain": 99}}, fh)
            os.utime(p, (time.time() + 5, time.time() + 5))
            self.assertEqual(w.poll()["scroll"]["gain"], 99)
            with open(p, "w") as fh:
                fh.write("{oops")
            os.utime(p, (time.time() + 9, time.time() + 9))
            self.assertIsNone(w.poll())
            self.assertIn("invalid JSON", w.error)


class TestVolume(unittest.TestCase):
    def test_commands_and_parsing(self):
        v = Volume(5, runner=lambda c: "")
        v.method = "wpctl"
        self.assertEqual(v.commands("up")[0][-1], "5%+")
        self.assertEqual(v.parse("Volume: 0.40 [MUTED]"), (40, True))
        v.method = "pactl"
        self.assertEqual(v.commands("down", 10)[0], ["pactl", "set-sink-volume", "@DEFAULT_SINK@", "-10%"])
        self.assertEqual(v.parse("Volume: front-left: 32768 /  50% / -18.06 dB\nMute: no"), (50, False))
        v.method = "amixer"
        self.assertEqual(v.parse("Front Left: Playback 39321 [60%] [on]"), (60, False))
        v.method = "osascript"
        self.assertIn("output volume", v.commands("up")[0][2])
        self.assertEqual(v.parse("output volume:35, input volume:50, alert volume:100, output muted:true"), (35, True))

    def test_runner_receives_commands(self):
        calls = []
        v = Volume(5, runner=lambda c: calls.append(c) or "Volume: 0.55")
        v.method = "wpctl"
        v.apply("up")
        self.assertEqual(calls[0][:2], ["wpctl", "set-volume"])
        self.assertEqual(v.level, 55)


if __name__ == "__main__":
    unittest.main()
