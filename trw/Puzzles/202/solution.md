# Puzzle #202 — Interactive Website Heatmap Generator

## Solution

Single-file `solution/index.html` — no dependencies, no build step.

### Architecture

**Tracking layer** — event listeners on `mousemove` (50ms throttle), `click`, and `scroll` (passive). All coordinates normalised to `{x: % of viewport width, y: % of document height}` so data from different screen sizes combines cleanly. Session ID is `Date.now()` per page load. Data persists to `localStorage` and merges across sessions.

**Heatmap algorithm** — proper Gaussian kernel accumulation:
1. For each data point, splat a Gaussian over a grid of `Float32Array` pixels.
2. Normalise by global max, apply intensity multiplier.
3. Map 0–1 value to a 5-stop colour gradient: blue → cyan → green → yellow → red.
4. Write directly to `ImageData` and `putImageData` on a full-page-height `<canvas>` fixed overlay.

This is a real intensity map, not just coloured circles.

**Scroll heatmap** — builds per-session max-scroll-depth buckets, then paints horizontal bands across the full page height. Labels show "X% → Y% viewed" at each decile.

**Dead click detector** — on every click, checks if the target has an interactive tag/role/handler. Dead clicks get a floating badge and a crosshair marker on the click canvas.

**Section time tracking** — `IntersectionObserver`-style scroll tracking via `getBoundingClientRect()` per `[data-section]` element. Accumulates time-in-viewport per section, persists on `beforeunload`.

**Export** — draws the visible viewport slice of the heatmap canvas onto a new `<canvas>` with a stats overlay, then triggers a PNG download.

**A/B Compare** — snapshots the full data object to `localStorage` under a version key (A or B). Load either to compare heatmaps from different recording sessions.

**AI Suggestions** — rule-based analysis: dead click ratio > 10% → affordance warning; scroll depth < 40% → move CTA above fold; long pricing dwell → add trust signals. Renders as an inline panel.

### Features Implemented

- [x] Sample landing page (HeatTrack SaaS — hero, features, pricing, testimonials, FAQ, footer)
- [x] Click heatmap with Gaussian intensity algorithm
- [x] Mouse movement heatmap (throttled to 20fps)
- [x] Scroll depth heatmap (% of page reached, per-session bucketing)
- [x] Overlay directly on the original page (fixed canvas, mix-blend-mode:screen)
- [x] Mode switcher (Live / Click / Move / Scroll)
- [x] Intensity slider (adjusts Gaussian radius and normalisation scale)
- [x] localStorage persistence across sessions — session counter increments each load
- [x] Screen-size independence — coordinates stored as percentages
- [x] Dead click detector — non-interactive elements flagged + crosshair on canvas
- [x] Button click tracking — identifies most-clicked CTA
- [x] Stats panel — clicks, moves, sessions, avg scroll depth, section dwell time bars
- [x] A/B comparison — save/load named snapshots
- [x] AI suggestions panel — rule-based insights from behavioural data
- [x] Export as PNG (viewport slice with stats overlay)
- [x] Reset / clear data button
- [x] Consent banner — tracking only enabled after explicit opt-in
- [x] Sections highlighted by low attention (section time bars)
