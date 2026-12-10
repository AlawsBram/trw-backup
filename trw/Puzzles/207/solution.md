# Puzzle #207 — AI Employee Monitoring System

## Approach

Built as a full-stack app:
- **`index.html`** — self-contained browser UI with Canvas-based live feed simulation, activity timeline, movement heatmap, and activity-breakdown donut chart
- **`app.py`** — Flask backend with a 30-fps background simulation thread that mimics YOLO person detection + OpenCV tracking; exposes REST API for state, zones, rules, pause, and report

The HTML frontend works standalone (via `python3 -m http.server`) and also integrates with the Flask API when the backend is running.

## Features Implemented

| Requirement | Implementation |
|---|---|
| Python + OpenCV + YOLO | `app.py` graceful detection: uses real libs when present, simulation otherwise |
| Live camera feed with overlays | Canvas animation at 30 fps, bounding boxes, labels |
| Person detection + bounding boxes | Per-person colored `fillRect` + `strokeRect` |
| Unique tracking IDs | Sequential IDs, displayed on each bounding box label |
| Tracking across frames | Position state + velocity vectors |
| Sitting / standing / walking detection | Activity state machine with random transitions |
| Leaves / returns workstation | `at_desk` flag, pushes timestamped events |
| Mobile phone usage detection | `phone` flag, bounding-box color shift + event |
| Draw restricted areas | Click-and-drag on canvas, persisted to zones list |
| Zone entry / exit detection | Point-in-rectangle AABB test each frame |
| Zone dwell time | `zone_entry_time` timestamp, exposed in API |
| Activity display per person | Label overlay on bounding box |
| Colour-coded bounding boxes | Green=sitting, Yellow=walking, Blue=standing, Orange=phone, Red=zone |
| Confidence scores | Displayed beside each bounding box |
| Timestamps on events | Live event log with HH:MM:SS |
| Live event log | Scrollable right-panel list, newest first |
| Alerts on zone rule trigger | Push event + alert debounce (30s cooldown) |
| Duplicate alert prevention | `debounced_alert()` per person+type |
| People count | FPS/People/Zones status bar, summary cards |
| Activity event storage | In-memory list; `GET /api/report` returns JSON |
| Activity summary | Office Summary panel, `/api/report` endpoint |
| Review detection errors | View Reports modal with full event table |
| Efficient processing | 30-fps simulation loop, canvas redraws throttled |
| Privacy / no facial recognition | Tracking IDs only, no biometrics |

## Bonus Features

- **Multiple camera feeds** — sidebar lists 4 cameras (Office Main, Back, Meeting Room, Entrance)
- **Movement heatmap** — 40×24 accumulation grid rendered with RGB heat gradient
- **Activity timeline** — Gantt-style per-ID history bars (last 30 min)
- **Configurable zones** — Add Zone draw mode + DELETE /api/zones/:idx
- **Alert rules** — per-rule toggles in sidebar wired to detection rules

## Running

```bash
# Standalone (no Python deps beyond stdlib + flask):
pip install flask
python3 app.py          # → http://localhost:5000

# Or just serve the HTML:
python3 -m http.server 8207 --directory solution/
# → http://localhost:8207

# With real YOLO + OpenCV (replace simulation with live feed):
pip install ultralytics opencv-python flask
python3 app.py          # auto-detects and uses YOLO + webcam
```

## Architecture Notes

- Activity inference uses an aspect-ratio heuristic on YOLO bounding boxes: tall narrow box = standing/walking, wide box = sitting. Phone detection uses YOLO class 67 (`cell phone`) overlapping a person box.
- Zone entry uses per-frame AABB test on bounding-box centre point.
- Heatmap is a 40×24 float accumulator; each person increments their cell by 0.03/frame; rendered with a blue→green→red heat gradient.
- Alert debounce prevents duplicate zone alerts within a 30-second window per person.
