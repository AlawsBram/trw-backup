"""Real MediaPipe model on real hand photos + the full app on a real-photo video, offline."""
import os
import socket
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

import cv2  # noqa: E402

from gesturectl import config as C  # noqa: E402
from gesturectl.actions import DryRunBackend  # noqa: E402
from gesturectl.app import App  # noqa: E402
from gesturectl.sources import VideoSource  # noqa: E402

try:
    from gesturectl.detector import HandDetector
    _det = HandDetector(C.load(os.path.join(ROOT, "gestures.json")))
    _det.close()
    HAVE_MP = True
except Exception as e:  # pragma: no cover
    HAVE_MP, WHY = False, str(e)


def photo(name, flip=False, rot=False):
    im = cv2.imread(os.path.join(ROOT, "samples", "hands", name))
    if flip:
        im = cv2.flip(im, 1)
    if rot:
        im = cv2.rotate(im, cv2.ROTATE_180)
    return im


class NoNetwork:
    """Any socket creation fails: proves the pipeline never touches the network."""

    def __enter__(self):
        self.orig = socket.socket

        def deny(*a, **k):
            raise AssertionError("network access attempted")
        socket.socket = deny
        return self

    def __exit__(self, *exc):
        socket.socket = self.orig


@unittest.skipUnless(HAVE_MP, "mediapipe not available")
class TestRealPhotos(unittest.TestCase):
    EXPECT = [
        ("pointing_up.jpg", False, False, "point"),
        ("victory.jpg", False, False, "two_fingers"),
        ("fist.jpg", False, False, "fist"),
        ("thumb_up.jpg", False, False, "thumbs_up"),
        ("thumb_up.jpg", False, True, "thumbs_down"),
    ]

    def test_photos_classify_for_both_hands(self):
        from gesturectl.tracker import HandTracker
        cfg = C.load(os.path.join(ROOT, "gestures.json"))
        with NoNetwork():
            for name, flip0, rot, want in self.EXPECT:
                for flip in (False, True):
                    det = HandDetector(cfg)
                    tr = HandTracker(cfg)
                    im = photo(name, flip ^ flip0, rot)
                    for i in range(8):  # a still hand held for 8 frames
                        tracks, _ = tr.update(det.detect(im, i / 30), i / 30)
                    det.close()
                    self.assertEqual(len(tracks), 1, name)
                    t = tracks[0]
                    self.assertEqual(t.gesture, want, f"{name} flip={flip}")
                    # flipping the photo turns it into the other hand
                    base = "Right"
                    self.assertEqual(t.handedness, base if not flip else "Left", f"{name} flip={flip}")

    def test_two_hands_in_one_frame(self):
        cfg = C.load(os.path.join(ROOT, "gestures.json"))
        det = HandDetector(cfg)
        obs = det.detect(photo("right_hands.jpg"), 0.0)
        det.close()
        self.assertEqual(len(obs), 2)
        self.assertEqual(len(obs[0].image), 21)


@unittest.skipUnless(HAVE_MP, "mediapipe not available")
class TestRealVideo(unittest.TestCase):
    def test_gesture_tour_video_end_to_end_offline(self):
        path = os.path.join(ROOT, "samples", "gesture_tour.mp4")
        cfg = C.load(os.path.join(ROOT, "gestures.json"))
        with NoNetwork():
            det = HandDetector(cfg, mirror=True)
            be = DryRunBackend((1920, 1080))
            app = App(cfg, VideoSource(path), be, det, window=False, hotkeys=False)
            s = app.run()
        g = s["gesture_frames"]
        for key in ("Right:point", "Right:two_fingers", "Right:fist", "Right:thumbs_up", "Right:thumbs_down", "Left:point"):
            self.assertGreater(g.get(key, 0), 10, key)
        self.assertGreater(s["scroll_total"], 5)              # victory sign moved up -> scroll up
        self.assertIn("up", s["volume_ops"])
        self.assertIn("down", s["volume_ops"])
        self.assertGreater(be.moves, 50)                      # pointer followed the index finger
        self.assertEqual(s["clicks"], [])                     # no accidental clicks in the whole clip
        self.assertEqual(s["actions"]["press"], 0)
        self.assertFalse(s["pressed_at_exit"])


if __name__ == "__main__":
    unittest.main()
