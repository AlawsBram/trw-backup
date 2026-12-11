"""HUD drawn over the webcam frame with OpenCV."""
from __future__ import annotations

import math

import cv2

from .config import mapping_for
from .hand import CONNECTIONS, TIPS

FINGER_COL = {  # BGR
    "palm": (200, 200, 200), "thumb": (80, 180, 255), "index": (90, 230, 120),
    "middle": (255, 200, 80), "ring": (240, 120, 200), "pinky": (120, 120, 255),
}
FONT = cv2.FONT_HERSHEY_SIMPLEX
HAND_COL = {"Right": (255, 190, 60), "Left": (60, 200, 255)}


def _finger_of(a, b):
    i = max(a, b)
    if a == 0 and b in (5, 17) or (a, b) in ((5, 9), (9, 13), (13, 17)):
        return "palm"
    return ("thumb", "index", "middle", "ring", "pinky")[(i - 1) // 4]


def text(img, s, org, scale=0.55, col=(255, 255, 255), th=1, bg=None, pad=4):
    (w, h), base = cv2.getTextSize(s, FONT, scale, th)
    x, y = org
    if bg is not None:
        ov = img.copy()
        cv2.rectangle(ov, (x - pad, y - h - pad), (x + w + pad, y + base + pad), bg, -1)
        cv2.addWeighted(ov, 0.6, img, 0.4, 0, img)
    cv2.putText(img, s, (x, y), FONT, scale, col, th, cv2.LINE_AA)
    return w


def panel(img, x0, y0, x1, y1, alpha=0.55, col=(20, 20, 20)):
    x0, y0 = max(0, x0), max(0, y0)
    roi = img[y0:y1, x0:x1]
    if roi.size:
        blk = roi.copy()
        blk[:] = col
        cv2.addWeighted(blk, alpha, roi, 1 - alpha, 0, roi)


def draw_hand(img, tr, cfg, now, owner=False, show_landmarks=True):
    h, w = img.shape[:2]
    pts = [(int(p[0] * w), int(p[1] * h)) for p in tr.obs.image[:, :2]]
    hc = HAND_COL.get(tr.handedness, (255, 255, 255))
    if show_landmarks:
        for a, b in CONNECTIONS:
            cv2.line(img, pts[a], pts[b], FINGER_COL[_finger_of(a, b)], 3, cv2.LINE_AA)
        for i, p in enumerate(pts):
            r = 7 if i in TIPS else 4
            cv2.circle(img, p, r, (255, 255, 255), -1, cv2.LINE_AA)
            cv2.circle(img, p, r, (40, 40, 40), 1, cv2.LINE_AA)
        # finger-state dots on each tip: filled = extended
        for name, tip in zip(("thumb", "index", "middle", "ring", "pinky"), TIPS):
            if tr.pose["up"][name]:
                cv2.circle(img, pts[tip], 11, FINGER_COL[name], 2, cv2.LINE_AA)
        # pinch meter between thumb and index tips
        pv = tr.feat.pinch
        th = cfg["thresholds"]
        pc = (0, 230, 0) if tr.pose["pinch"] else ((0, 200, 255) if pv < th["pinch_off"] else (150, 150, 150))
        cv2.line(img, pts[4], pts[8], pc, 2 if not tr.pose["pinch"] else 4, cv2.LINE_AA)
        mid = ((pts[4][0] + pts[8][0]) // 2, (pts[4][1] + pts[8][1]) // 2)
        text(img, f"{pv:.2f}", (mid[0] + 8, mid[1] - 8), 0.45, pc)
    # palm centre + stability ring + label
    pcn = tr.feat.palm_center
    c = (int(pcn[0] * w), int(pcn[1] * h))
    cv2.circle(img, c, 6, hc, -1, cv2.LINE_AA)
    prog = tr.stab.progress(now)
    cv2.ellipse(img, c, (22, 22), -90, 0, 360, (70, 70, 70), 3, cv2.LINE_AA)
    cv2.ellipse(img, c, (22, 22), -90, 0, int(360 * prog), hc, 3, cv2.LINE_AA)
    g = tr.gesture
    spec = mapping_for(cfg, tr.handedness).get(g) if g else None
    act = spec["action"] if spec else ""
    label = f"{tr.handedness}{'*' if owner else ''} | {g or (tr.candidate or '-') + '?'}"
    if act and act != "none":
        label += f" -> {act}"
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    org = (max(4, min(xs)), max(22, min(ys) - 14))
    text(img, label, org, 0.6, hc, 2, bg=(20, 20, 20))


def draw_hud(img, app, now):
    h, w = img.shape[:2]
    cfg = app.cfg
    ctl = app.controller
    # active region the pointer is mapped from
    x0, y0, x1, y1 = cfg["cursor"]["active_region"]
    cv2.rectangle(img, (int(x0 * w), int(y0 * h)), (int(x1 * w), int(y1 * h)), (120, 120, 120), 1, cv2.LINE_AA)
    owner = ctl.owner
    for tr in app.tracks:
        draw_hand(img, tr, cfg, now, owner == tr.id, app.show_landmarks)
    # status panel
    panel(img, 0, 0, 330, 112)
    on = ctl.enabled
    text(img, "CONTROL ON" if on else "CONTROL OFF", (12, 30), 0.8, (80, 230, 80) if on else (80, 80, 255), 2)
    text(img, f"camera {app.cam_fps:5.1f} fps   loop {app.loop_fps:5.1f} fps", (12, 56), 0.5)
    text(img, f"inference {app.infer_ms:5.1f} ms   hands {len(app.tracks)}", (12, 78), 0.5)
    gs = ", ".join(f"{t.handedness[0]}:{t.gesture or '-'}" for t in app.tracks) or "no hand"
    text(img, f"gesture {gs}", (12, 100), 0.5, (200, 255, 200))
    # big current gesture banner
    if app.tracks:
        tr = next((t for t in app.tracks if t.id == owner), app.tracks[0])
        g = tr.gesture
        if g:
            s = g.replace("_", " ").upper()
            (tw, _), _ = cv2.getTextSize(s, FONT, 1.1, 3)
            text(img, s, ((w - tw) // 2, 46), 1.1, HAND_COL.get(tr.handedness), 3, bg=(20, 20, 20), pad=8)
    if app.backend.pressed:
        text(img, "DRAGGING", (w // 2 - 60, 90), 0.8, (0, 0, 255), 2, bg=(255, 255, 255))
    # volume bar (shown for a few seconds after a volume action)
    vol = app.backend.volume_level
    if vol is not None and now - app.last_volume_t < 3.0:
        bx, by, bh = w - 46, 140, 260
        panel(img, bx - 10, by - 30, bx + 36, by + bh + 34)
        cv2.rectangle(img, (bx, by), (bx + 24, by + bh), (90, 90, 90), 1)
        fill = int(bh * max(0, min(100, vol)) / 100)
        cv2.rectangle(img, (bx + 2, by + bh - fill), (bx + 22, by + bh - 1), (60, 60, 230) if app.backend.muted else (80, 220, 80), -1)
        text(img, "MUTE" if app.backend.muted else f"{vol}%", (bx - 6, by + bh + 24), 0.5)
    # recent action toasts
    y = h - 14
    for t, s in reversed(list(ctl.events)[-6:]):
        age = now - t
        if age > 4:
            continue
        a = max(0.3, 1 - age / 4)
        text(img, s, (12, y), 0.55, tuple(int(255 * a) for _ in range(3)), 1, bg=(30, 30, 30))
        y -= 26
    if app.config_error:
        text(img, "config error: " + app.config_error[:110], (12, 136), 0.5, (80, 80, 255), 1, bg=(0, 0, 0))
    if app.paused:
        text(img, "PAUSED (p)", (w - 160, 30), 0.7, (0, 200, 255), 2, bg=(0, 0, 0))
    text(img, "[space] on/off  [h] help  [q/esc] quit", (w - 330, h - 14), 0.5, (220, 220, 220), 1, bg=(20, 20, 20))
    if app.show_help:
        draw_help(img, cfg)


def draw_help(img, cfg):
    h, w = img.shape[:2]
    lines = [
        "KEYS", "space / e   enable / disable control", "p           pause video processing",
        "l           landmarks on/off", "m           mirror on/off", "r           reload gestures.json",
        "h           this help", "q / esc     quit (releases the mouse)", "",
        "GESTURES (Right hand mapping)",
    ]
    for g, spec in mapping_for(cfg, "Right").items():
        lines.append(f"{g:<14} {spec['action']}")
    hk = cfg.get("hotkeys") or {}
    if hk:
        lines += ["", f"global: {hk.get('toggle','')} toggle, {hk.get('quit','')} quit"]
    x0, y0 = w // 2 - 230, 70
    panel(img, x0 - 14, y0 - 30, x0 + 470, y0 + 22 * len(lines) + 4, 0.8)
    for i, s in enumerate(lines):
        bold = s.isupper() or s.startswith("GESTURES")
        text(img, s, (x0, y0 + i * 22), 0.55, (120, 220, 255) if bold else (240, 240, 240), 1)
