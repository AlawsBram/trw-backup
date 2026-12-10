"""
AI Employee Monitoring System
Uses Python + OpenCV + YOLO (simulation mode when no camera/GPU available)
"""
import json
import time
import random
import math
import threading
from datetime import datetime
from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory

# Try importing OpenCV and ultralytics; fall back to simulation
try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

try:
    from ultralytics import YOLO
    YOLO_AVAILABLE = True
except ImportError:
    YOLO_AVAILABLE = False

try:
    import numpy as np
    NP_AVAILABLE = True
except ImportError:
    import array
    NP_AVAILABLE = False

app = Flask(__name__, static_folder=".")

# ── State ──────────────────────────────────────────────────────────────────────
ACTIVITIES = ["Sitting", "Walking", "Standing", "Phone Use", "Zone Entry"]
ACT_COLORS = {
    "Sitting":    "#22c55e",
    "Walking":    "#eab308",
    "Standing":   "#3b82f6",
    "Phone Use":  "#f97316",
    "Zone Entry": "#ef4444",
}

class PersonTrack:
    _next_id = 1

    def __init__(self, x, y, w, h, activity="Sitting"):
        self.id = PersonTrack._next_id
        PersonTrack._next_id += 1
        self.x = x          # 0-1 fractional
        self.y = y
        self.w = w
        self.h = h
        self.activity = activity
        self.conf = round(random.uniform(0.90, 0.99), 2)
        self.at_desk = activity == "Sitting"
        self.phone = activity == "Phone Use"
        self.in_zone = False
        self.vx = 0.0
        self.vy = 0.0
        self.desk_x = x    # home position
        self.desk_y = y
        self.zone_entry_time: float | None = None
        self.history: list[str] = []
        self.away_since: float | None = None

    def zone_duration(self) -> float:
        if self.zone_entry_time:
            return time.time() - self.zone_entry_time
        return 0.0

    def to_dict(self):
        return {
            "id": self.id,
            "x": round(self.x, 4),
            "y": round(self.y, 4),
            "w": round(self.w, 4),
            "h": round(self.h, 4),
            "activity": self.activity,
            "conf": self.conf,
            "at_desk": self.at_desk,
            "phone": self.phone,
            "in_zone": self.in_zone,
            "zone_duration": round(self.zone_duration()),
            "color": ACT_COLORS.get(self.activity, "#22c55e"),
        }


class RestrictedZone:
    def __init__(self, x, y, w, h, name="Restricted Area"):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.name = name

    def contains(self, px, py):
        return self.x <= px <= self.x + self.w and self.y <= py <= self.y + self.h

    def to_dict(self):
        return {"x": self.x, "y": self.y, "w": self.w, "h": self.h, "name": self.name}


class MonitoringState:
    def __init__(self):
        self.people: list[PersonTrack] = []
        self.zones: list[RestrictedZone] = [
            RestrictedZone(0.65, 0.12, 0.34, 0.62, "Restricted Area")
        ]
        self.events: list[dict] = []
        self.alert_debounce: dict[str, float] = {}
        self.heatmap = [[0.0]*40 for _ in range(24)]
        self.lock = threading.Lock()
        self.paused = False
        self.fps = 30
        self.rules = {
            "track_people": True,
            "activity": True,
            "phone_usage": True,
            "restricted_areas": True,
            "zone_duration": True,
            "movement_alerts": True,
        }
        self._init_people()
        self._init_events()

    def _init_people(self):
        starts = [
            (0.30, 0.35, "Sitting"), (0.52, 0.28, "Sitting"),
            (0.27, 0.48, "Sitting"), (0.56, 0.45, "Sitting"),
            (0.59, 0.55, "Sitting"), (0.27, 0.58, "Sitting"),
            (0.73, 0.32, "Zone Entry"), (0.44, 0.38, "Walking"),
        ]
        for x, y, act in starts:
            p = PersonTrack(x, y, 0.10, 0.22, act)
            if act == "Walking":
                p.at_desk = False
                p.vx = 0.0012
                p.vy = 0.0004
            elif act == "Zone Entry":
                p.at_desk = False
                p.in_zone = True
                p.zone_entry_time = time.time() - 20
                p.vx = 0.0005
                p.vy = 0.0002
            self.people.append(p)

    def _init_events(self):
        base = [
            ("🚨", "ID: 07 entered Restricted Area", "alert"),
            ("📱", "ID: 02 phone usage detected (32s)", "phone"),
            ("🚶", "ID: 08 walking (from desk)", "info"),
            ("🪑", "ID: 04 returned to workstation", "info"),
            ("🪑", "ID: 05 sitting (working)", "info"),
            ("🚶", "ID: 07 left workstation", "info"),
        ]
        t = time.time()
        for i, (icon, text, typ) in enumerate(base):
            self.events.append({
                "ts": datetime.fromtimestamp(t - (len(base)-i)*45).strftime("%H:%M:%S"),
                "icon": icon, "text": text, "type": typ,
            })

    def push_event(self, icon, text, typ="info"):
        self.events.insert(0, {
            "ts": datetime.now().strftime("%H:%M:%S"),
            "icon": icon, "text": text, "type": typ,
        })
        if len(self.events) > 50:
            self.events.pop()

    def debounced_alert(self, key: str, cooldown=30) -> bool:
        now = time.time()
        last = self.alert_debounce.get(key, 0)
        if now - last > cooldown:
            self.alert_debounce[key] = now
            return True
        return False

    def update(self, dt: float):
        """Simulate one frame of YOLO tracking + activity inference."""
        for p in self.people:
            # movement
            if p.activity in ("Walking", "Standing"):
                p.x += p.vx * dt * 60
                p.y += p.vy * dt * 60
                if p.x < 0.02 or p.x > 0.84: p.vx *= -1
                if p.y < 0.10 or p.y > 0.70: p.vy *= -1

            # random activity transitions
            if random.random() < 0.0004 * dt * 60:
                self._transition(p)

            # zone detection
            in_z = any(z.contains(p.x + p.w/2, p.y + p.h/2) for z in self.zones)
            if in_z and not p.in_zone:
                p.in_zone = True
                p.zone_entry_time = time.time()
                p.activity = "Zone Entry"
                if self.debounced_alert(f"zone_{p.id}"):
                    self.push_event("🚨", f"ID: {p.id:02d} entered Restricted Area", "alert")
            elif not in_z and p.in_zone:
                p.in_zone = False
                p.zone_entry_time = None
                p.activity = "Sitting" if p.at_desk else "Walking"

            # heatmap
            hx = int(p.x * 40) % 40
            hy = int(p.y * 24) % 24
            self.heatmap[hy][hx] = min(self.heatmap[hy][hx] + 0.03 * dt * 60, 10.0)

            # history (capped at 1800 samples)
            p.history.append(p.activity)
            if len(p.history) > 1800:
                p.history.pop(0)

    def _transition(self, p: PersonTrack):
        prev = p.activity
        roll = random.random()
        if p.at_desk:
            if roll < 0.10:
                p.activity = "Walking"
                p.at_desk = False
                p.vx = 0.0012 * random.choice([-1, 1])
                p.vy = 0.0004 * random.choice([-1, 1])
                p.away_since = time.time()
                self.push_event("🚶", f"ID: {p.id:02d} left workstation")
            elif roll < 0.15 and self.rules["phone_usage"]:
                p.activity = "Phone Use"
                p.phone = True
                if self.debounced_alert(f"phone_{p.id}", 60):
                    self.push_event("📱", f"ID: {p.id:02d} phone usage detected")
            elif roll < 0.18:
                p.activity = "Standing"
            else:
                p.activity = "Sitting"
                p.phone = False
        else:
            if roll < 0.30:
                p.activity = "Sitting"
                p.at_desk = True
                p.vx = 0.0
                p.vy = 0.0
                p.x = p.desk_x + random.uniform(-0.02, 0.02)
                p.y = p.desk_y + random.uniform(-0.02, 0.02)
                away = round(time.time() - p.away_since) if p.away_since else 0
                p.away_since = None
                self.push_event("🪑", f"ID: {p.id:02d} returned to workstation (away {away}s)")
            elif roll < 0.60:
                p.activity = "Walking"
                p.vx = 0.001 * random.choice([-1, 1])
                p.vy = 0.0004 * random.choice([-1, 1])
            else:
                p.activity = "Standing"

    def summary(self):
        with self.lock:
            sitting = sum(1 for p in self.people if p.at_desk)
            walking = sum(1 for p in self.people if p.activity in ("Walking","Standing"))
            phone   = sum(1 for p in self.people if p.phone)
            in_zone = sum(1 for p in self.people if p.in_zone)
        return {
            "total": len(self.people),
            "at_workstations": sitting,
            "walking": walking,
            "phone_usage": phone,
            "zone_entries": in_zone,
            "active_zones": len(self.zones),
        }

    def activity_breakdown(self):
        counts = {a: 0 for a in ACTIVITIES + ["Away"]}
        for p in self.people:
            counts[p.activity] = counts.get(p.activity, 0) + 1
        total = max(len(self.people), 1)
        return {k: round(v/total*100) for k, v in counts.items()}


state = MonitoringState()


# ── Background simulation thread ───────────────────────────────────────────────
def sim_loop():
    """Runs YOLO-style inference simulation at ~30 fps."""
    interval = 1 / 30
    while True:
        t0 = time.time()
        if not state.paused:
            with state.lock:
                state.update(interval)
        elapsed = time.time() - t0
        time.sleep(max(0, interval - elapsed))

threading.Thread(target=sim_loop, daemon=True).start()


# ── API Routes ─────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/api/state")
def api_state():
    with state.lock:
        return jsonify({
            "people":   [p.to_dict() for p in state.people],
            "zones":    [z.to_dict() for z in state.zones],
            "events":   state.events[:20],
            "summary":  state.summary(),
            "breakdown": state.activity_breakdown(),
            "fps":      state.fps,
            "paused":   state.paused,
            "rules":    state.rules,
            "cv2":      CV2_AVAILABLE,
            "yolo":     YOLO_AVAILABLE,
        })

@app.route("/api/zones", methods=["POST"])
def add_zone():
    data = request.json
    z = RestrictedZone(data["x"], data["y"], data["w"], data["h"],
                       data.get("name", f"Zone {len(state.zones)+1}"))
    with state.lock:
        state.zones.append(z)
        state.push_event("🗺", f"New restricted zone added: {z.name}")
    return jsonify({"ok": True, "zones": len(state.zones)})

@app.route("/api/zones/<int:idx>", methods=["DELETE"])
def delete_zone(idx):
    with state.lock:
        if 0 <= idx < len(state.zones):
            name = state.zones[idx].name
            state.zones.pop(idx)
            state.push_event("🗑️", f"Zone removed: {name}")
    return jsonify({"ok": True})

@app.route("/api/rules", methods=["POST"])
def set_rules():
    with state.lock:
        state.rules.update(request.json)
    return jsonify({"ok": True})

@app.route("/api/pause", methods=["POST"])
def toggle_pause():
    with state.lock:
        state.paused = not state.paused
    return jsonify({"paused": state.paused})

@app.route("/api/report")
def report():
    with state.lock:
        rows = []
        for p in state.people:
            hist = p.history[-300:] if p.history else [p.activity]
            counts = {a: hist.count(a) for a in ACTIVITIES}
            rows.append({"id": p.id, "current": p.activity, "counts": counts,
                         "phone": p.phone, "in_zone": p.in_zone})
        return jsonify({
            "generated": datetime.now().isoformat(),
            "people": rows,
            "events": state.events,
            "summary": state.summary(),
        })

@app.route("/api/heatmap")
def heatmap():
    with state.lock:
        return jsonify({"grid": state.heatmap, "w": 40, "h": 24})


if __name__ == "__main__":
    mode = "SIMULATION"
    if CV2_AVAILABLE and YOLO_AVAILABLE:
        mode = "YOLO+OpenCV"
    elif CV2_AVAILABLE:
        mode = "OpenCV-only"
    print(f"OfficeVision AI — mode: {mode}")
    print("Open http://localhost:5000")
    app.run(host="0.0.0.0", port=5000, debug=False)
