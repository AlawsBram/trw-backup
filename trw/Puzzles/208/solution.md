# Puzzle #208 — Interactive Image Hotspot

## Approach

Single-file HTML/CSS/JS solution. No external dependencies or build tools required.

**Component layout:**
- `<div class="hotspot-container">` wraps a responsive `<img>` and 6 absolutely-positioned hotspot elements
- Each hotspot uses `position: absolute; transform: translate(-50%, -50%)` with `left`/`top` expressed as **percentages** — so they stick to their image region at any viewport width
- Each hotspot contains its own `.info-card` child div; opening/closing is a simple class toggle

**Pulsing ring animation:**
- Two-layer effect: the `.hotspot-ring` scales slightly via `@keyframes pulse` while a `::before` pseudo-element expands outward via `@keyframes ripple` — giving a "radar ping" appearance
- Each hotspot has a staggered `animation-delay` so they don't all pulse in unison

**Info card reveal:**
- Cards default to `opacity:0; transform: scale(0.88); pointer-events:none`
- Adding `.visible` transitions to `opacity:1; transform: scale(1); pointer-events:auto` with `cubic-bezier(.34,1.56,.64,1)` for a subtle spring overshoot
- Cards are positioned with `.left`, `.right`, `.above`, or `.below` classes to avoid running off-screen

**Single-open logic:**
- JS tracks `activeId`; when a new hotspot is clicked, `closeById(activeId)` runs first, then the new one opens
- Clicking the document root closes any open card
- The `+` icon rotates 45° (→ `×`) on the active hotspot via CSS transition

## Files

```
solution/
  index.html   — complete component (HTML + CSS + JS)
  product.png  — headphone product image
```

## Hotspots

| # | Label | Position (left, top) |
|---|-------|----------------------|
| 1 | Premium Headband | 44.5%, 11% |
| 2 | Active Noise Cancellation | 68%, 30% |
| 3 | Memory Foam Cushions | 35%, 43% |
| 4 | Premium Drivers | 63%, 50% |
| 5 | Long Battery Life | 43%, 68% |
| 6 | Touch Controls | 75%, 50% |

## Checklist

- [x] High-quality product image displayed
- [x] 6 interactive hotspots (≥5 required)
- [x] Pulsing animation on each hotspot (staggered delays)
- [x] Title + description revealed on click
- [x] Previous hotspot closes when new one opens
- [x] Smooth CSS open/close animations (spring easing)
- [x] Percentage-based coordinates — fully responsive
- [x] Works on desktop and mobile (clamp font sizes, smaller rings on mobile)
