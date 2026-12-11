# Puzzle #185 — Gesture-Controlled Computer Interface (Python)

**Status: DONE**. Code is in `solution/`. It is a Python package, `gesturectl`.

It uses a webcam and MediaPipe Hand Landmarker, running on the CPU from a bundled `.task` model, to drive the real mouse, scroll wheel and system volume with hand gestures. Following the clue, decisions are made over time, not frame by frame. Each hand is tracked across frames and gets its own smoothing, hysteresis latches, debouncer and cooldowns. Nothing leaves the machine: there are no network calls and the model is a local file.

## Run it

```bash
cd solution
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python -m gesturectl                      # webcam 0, preview window, real mouse + volume
python -m gesturectl --dry-run            # recognise + show, but don't touch the mouse
python -m gesturectl --check-config       # validate gestures.json, print per-hand mapping
python -m gesturectl --demo               # scripted virtual hand (no camera / model needed)
python -m gesturectl --video samples/gesture_tour.mp4 --dry-run   # real detector on a recording
python -m unittest discover -s tests      # 33 tests
```

Other flags: `--camera N`, `--mirror on|off`, `--disabled` (start with control OFF), `--no-window`, `--log frames.jsonl`, `--record out.avi`, `--save-frames dir`, `--realtime`, `--loop`, `--max-frames`.

## Pipeline

| Stage | File | What it does |
|---|---|---|
| Capture | `sources.py` | OpenCV capture runs on its own thread and keeps only the latest frame, so the loop never processes stale frames. Optional mirroring and a camera FPS meter. There are also video-file and synthetic sources. |
| Detect | `detector.py` | MediaPipe `HandLandmarker` in VIDEO mode with up to 2 hands. It returns 21 image landmarks, 21 world landmarks (metric 3D) and handedness. Detection runs on a downscaled copy (`inference_width`). |
| Track | `tracker.py` | Detections are matched to existing tracks by palm-centre distance (greedy and gated), so each physical hand keeps one identity. Landmarks are smoothed with a One-Euro filter. Left/Right comes from a majority vote over the last 15 frames, because the detector's label sometimes flips. A brief dropout is bridged (`lost_hand_ms`). |
| Features | `hand.py` | Per-finger flexion angles (MCP/PIP/DIP) are cross-checked against "tip is further from the wrist than PIP". Other features: the thumb must be straight *and* away from the palm; thumb→index and thumb→middle distances normalised by palm size; thumb direction; palm centre; index tip and knuckle. The 3D world landmarks make this independent of rotation and scale. |
| Pose | `gestures.py` | Finger-up and pinch states use **hysteresis latches** (separate on and off thresholds), so values near a threshold don't chatter. A pinch only counts if the index finger isn't curled, so a fist never clicks. |
| Debounce | `gestures.py` `GestureStabilizer` | A gesture is accepted only after it has been seen continuously for `stable_ms` **and** `stable_frames`. It is released only after it has been gone for `release_ms`. Thresholds can be set per gesture. The HUD shows a progress ring while a gesture is being confirmed. |
| Act | `controller.py` | Maps accepted gestures to actions. Repeated firing is prevented with cooldowns, rate-limited auto-repeat, and freezing continuous actions while the hand changes pose. Pinch: a quick tap is a click, a sustained pinch is a drag. The cursor uses a One-Euro filter plus a dead-zone. |
| Output | `actions.py` | `SystemBackend` drives the mouse and keys with pynput. Volume uses wpctl, pactl or amixer on Linux, osascript on macOS, pycaw on Windows, and falls back to media keys. Volume commands run on a worker thread so they never stall the video loop. `DryRunBackend` records actions without performing them. |
| HUD | `overlay.py` | Colour-coded skeleton per finger with fingertip rings, plus a big label for the current gesture. Each hand gets a label "Right / gesture → action". Also shown: a DRAGGING badge, ON/OFF state, camera FPS, loop FPS, inference time, the active-region box, an action log and a help panel (`h`). |
| Config | `config.py` + `gestures.json` | Validated JSON with clear error messages. Edits are **hot-reloaded** while the app runs; if the new file is broken, the last good config is kept. |

## Gestures (10 distinct; default mapping)

| Gesture | Detected as | Default action |
|---|---|---|
| point | index up only | **move cursor** (follows the index finger) |
| pinch | thumb tip touches index tip | **tap = left click, hold or move = click-and-drag** |
| middle_pinch | thumb touches middle tip | right click |
| two_fingers | index + middle up | **scroll** (move the hand up or down) |
| three_fingers | index + middle + ring up | **volume dial** (move the hand up or down) |
| thumbs_up / thumbs_down | only the thumb out, pointing up / down | **volume up / down**, with rate-limited auto-repeat |
| call | thumb + pinky out | mute toggle |
| open_palm | all fingers up | clutch: cursor holds still so you can reposition your hand; also ends a drag |
| fist | nothing up | idle (`none`) |

Available actions: `move_cursor pause_cursor click_drag left_click double_click right_click middle_click scroll hscroll volume_dial volume_up volume_down mute play_pause next_track prev_track none key:<combo>`. Mappings go under `hands.default`, and per-hand overrides under `hands.Left` / `hands.Right`. A gesture can map to a plain action name or to `{"action", "stable_ms", "cooldown_ms", "repeat_ms"}`.

### Details that make it usable
- **Cursor.** A smaller "active region" of the frame maps to the whole screen, so the corners are reachable without the hand leaving the camera's view. The pointer is driven by a One-Euro filter in screen space (smooth when still, little lag when moving fast) plus a 1.5 px dead-zone. By default it follows the **index knuckle** (`cursor.anchor`), because the knuckle barely moves when the fingers pinch. Set `"index_tip"` to follow the fingertip instead. Switching the point being tracked never makes the cursor jump.
- **Click accuracy.** The pointer freezes for `pinch_freeze_ms` while the fingers close, so the click lands where you aimed. A drag starts only after `drag_hold_ms`, or if the pinch moves more than `click_move_px`.
- **Two hands.** Both hands are tracked and both can perform gestures. Only one hand (the "owner") drives the pointer at a time. `cursor.control_hand` can restrict this to `Left` or `Right`. Scrolling with one hand while the other points works.
- **Safety.** Disabling control, pausing, losing the hand, quitting, Ctrl+C or SIGTERM always release a held mouse button. The preview window has no right-click context menu, so a gesture right-click landing on it can't open a modal menu and freeze the loop.

## Keyboard controls

The preview window: `space`/`e` enable or disable · `d` disable · `p` pause processing · `l` landmarks · `m` mirror · `r` reload config · `h` help · `q`/`Esc` quit (closing the window with X also quits).

Global hotkeys (work while another app has focus, set in `hotkeys` in the JSON): **Ctrl+Alt+G** toggles control, **Ctrl+Alt+Q** quits safely.

## Verification (this VM has no webcam)

- **33 unit tests pass** (`tests/test_gestures.py`, `tests/test_detector.py`). They cover:
  - every pose for both hands under rotation, scale and noise; at least 6 distinct gestures
  - a fist or relaxed hand never pinches; a sideways thumb is not a thumbs-up
  - pinch hysteresis; a one-frame flicker is ignored; the stable and release timings
  - One-Euro jitter suppression; a pinch tap is exactly one click with no drift; a sustained pinch drags and releases
  - scroll direction and invert; a still two-finger pose doesn't scroll; volume repeat is rate-limited; once-actions respect their cooldown; the volume dial
  - disabling, losing the hand and quitting all release a drag
  - two-hand cursor ownership; per-hand JSON mappings; config error messages; hot-reload keeps the last good config; volume command building and parsing
  - **the real MediaPipe model on real hand photos** (both hands, and two hands in one frame), plus the end-to-end gesture-tour video
- **Real X display** (`xvfb-run -s "-screen 0 1600x900x24" python tools/xvfb_check.py`): **7/7 PASS**.
  - The real X pointer tracks the gesture cursor (0/452 frames off).
  - The real left button is held during the pinch-drag.
  - A left click and a right click are sent.
  - Ctrl+Alt+G toggles control and Ctrl+Alt+Q quits.
  - No mouse button is left pressed after exit.
- **Real detector on video** (`samples/gesture_tour.mp4`, built by `tools/make_test_video.py` from MediaPipe's sample hand photos):
  - 372 frames, about 25 fps loop on CPU, about 35 ms inference.
  - Recognised point (both hands), two_fingers, fist, thumbs_up, thumbs_down and open_palm.
  - Fired 11 scroll ticks and volume up×4 / down×3.
- Screenshots: `solution/screenshots/xvfb/` (scripted hand: pinch → DRAGGING, scroll, volume) and `solution/screenshots/video/` (real photos with landmarks).

## Limits / notes
- I have not tried it with a physical webcam; the capture path is plain `cv2.VideoCapture`. Thresholds in `gestures.json` (`thresholds`, `timing`) may need small tweaks for your camera and lighting.
- `libmediapipe` needs libEGL/libGLESv2. Normal desktops have them. On a minimal server, point `GESTURECTL_LIBDIR` at a folder holding copies.
- On Wayland, pynput can't move the global pointer. Use an X11 session (or XWayland apps), Windows or macOS. macOS needs Camera and Accessibility permission for the terminal.
- `.venv/` was deleted after testing. Recreate it with the commands above. The model (`models/hand_landmarker.task`, 7.8 MB) is included.
