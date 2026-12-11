# Puzzle #192: Villa Aurelia, a cinematic Three.js landing page for a luxury developer

**Status: DONE.** The app is in `solution/`. 10 node tests pass, and the headless Chromium run shows 0 JS errors across the desktop, lite, mobile and fallback modes.

Open `solution/index.html` directly (it works from `file://` because three.js r1xx and OrbitControls are vendored as plain scripts in `vendor/`, with no ES-module import map). You can also run `python3 -m http.server` in `solution/`.
Quality overrides: `?quality=high|lite|fallback`.

## The idea: the camera is the website
The page is a normal scrolling document with seven `<section class="chap">` blocks. A fixed WebGL stage sits behind them, and **scroll position is the playhead of one camera path**. Each section is a keyframe `{pos, target, fov, tod}` in `estate.js`. The copy for a section fades in as the camera arrives, and its hotspots appear on the same frame. The house never spins. The camera flies around it, into it and away from it.

| # | Section | Camera | Time of day |
|---|---------|--------|-------------|
| 0 | Hero: *Villa Aurelia* | wide high three-quarter view over the villa, the bay and the setting sun (matches the reference image) | 19:48 golden hour |
| 1 | The Estate (development) | pulls out and high above the sea: the promontory, garden and cove | 19:58 |
| 2 | Architecture | eye level at the cantilever and the stone plinth | 20:08 sunset |
| 3 | Interiors | **inside** the ground-floor salon looking out through the glazing | 20:17 |
| 4 | Pool & Terrace | on the deck along the infinity edge into the sun | 20:29 |
| 5 | Location | lifts over the bay to the headland, the village lights and the marina | 21:23 blue hour |
| 6 | Enquire | back on the lit villa at night, with the enquiry form | 22:27 night |

The scroll is mapped piecewise between section tops. `easedKey()` adds a hold plateau and a cubic ease, so each position settles and the transitions are smooth. The live camera follows that target with a wall-clock exponential (frame-rate independent). On top of that it adds mouse parallax (scaled with distance to the subject; off for touch screens and reduced-motion users). FOV widens on portrait screens (`fitFov`, capped) so the house stays in frame on phones.

## Files
- `estate.js`: UMD **data + pure maths**, shared by the browser and the tests. It covers deterministic noise, the terrain height field (flattened villa platform, stepped limestone cliff, rocky hollow under the infinity edge, headland across the bay), the sun path and 6 sky/lighting palette stops blended by `tod`, the keyframes, `viewAt(p, aspect)`, a camera-path terrain-clearance check, 14 hotspots with the sections they belong to, enquiry validation and reference codes, and the quality tiers and frame-time watchdog.
- `villa.js`: the house, built entirely in code. Procedural canvas textures (board-marked concrete, coursed limestone, oak, marble). The parts:
  - a stone-clad lower floor set into the rock, plus a cantilevered upper slab with a 6.5 m overhang and a roof terrace
  - frameless glazing with physical-material reflections
  - furnished interiors: sofas, a dining table for twelve with pendant lights, a kitchen island
  - the deck, sun loungers and a sunken fire lounge with animated flames
  - an infinity pool with an overflow sheet down the edge, a shader water surface and underwater glow
  - stairs, planters and step lights
- `world.js`: the environment, generated in code:
  - a shader sky with sun disc, glow, moon and stars; the reference scene's sunset is at `tod≈0.5`
  - fbm clouds drifting on a dome
  - an animated sea with sun glitter, fresnel and fog
  - the cliff terrain mesh with slope-based rock and scrub colouring
  - the distant mountains and headland, plus a 360-house instanced village whose windows light up at dusk
  - instanced cypresses, umbrella pines, olives, 850 shrubs and boulders, with a wind sway in the vertex shader
  - 138 garden and path lamps that fade in with the evening, fireflies, and a yacht drifting on the bay
- `app.js`: renderer, quality tiers, scroll→camera, time of day, hotspots, explore mode, enquiry, watchdog, resize and the fallback.
- `index.html` / `style.css`: the luxury editorial UI. Serif display type, glass copy cards, a section pager, a progress bar, a live "evening clock", and a responsive layout that turns into bottom-sheet cards on phones.

## Features vs the brief
- **Recreated scene**: a cliff-top concrete and limestone villa over a sunset Mediterranean bay. It has an infinity pool on a promontory, a fire lounge, cypresses, olives, rocky scrub, a headland with a hill village and marina lights, a yacht, and the sun low over the sea.
- **Realistic materials and lighting**: ACES tone mapping, MeshPhysical glass, a PMREM environment from the sky, a sun shadow map (2048, updated only when the sun moves), warm interior and pool lights.
- **Environmental animation**: wind in the trees and shrubs, waves and glitter on the sea, the shader pool surface and overflow sheet, drifting clouds, flickering fire, fireflies, the yacht, lamps and windows that switch on at dusk.
- **Scroll camera**: 7 distinct positions (the brief asks for at least 3). It starts wide and moves progressively closer, then goes inside the house, out to the location, and back. This is tested.
- **Synced content**: the active section's copy and its hotspots appear as the camera arrives. The nav and pager highlight the section, and clicking them flies the page there.
- **Hotspots**: 14 features, each tied to sections, with world positions projected every frame and hidden when terrain or villa geometry occludes them (raycast). Clicking one opens an info card with a stat line and text.
- **Parallax**: eased mouse parallax on desktop, disabled for touch and `prefers-reduced-motion`.
- **Day/night (bonus)**: `tod` runs from golden hour to night as you scroll, driving sun, sky, fog, sea, exposure, lamps, windows and stars. The Auto/Day/Dusk/Night switch overrides it with a smooth blend.
- **Free camera (bonus)**: *Explore* (or the **E** key) hands over OrbitControls (drag, zoom, pan, clamped above the ground and inside a radius). *Return to the tour* (or **Esc**) eases back to the scroll camera.
- **Enquiry CTA**: validated form (name, email, optional phone, interest, a future date, consent). It produces a reference code and a confirmation message, and stores the enquiry in localStorage. The hero and header CTAs jump to it.
- **Optimisation**:
  - instancing for all vegetation and houses, ~50 draw calls in total
  - the shadow map refreshes only when the light changes
  - the frame rate is capped per tier, and rendering pauses when the tab is hidden
  - a frame-time watchdog drops high → lite → stills
- **Responsive**: phone layout with bottom-sheet copy, a wider FOV and a compact header. `scrollWidth` stays at 390 on a 390 px viewport.
- **Fallback**: no WebGL, a weak device (≤2 cores or ≤2 GB) or a watchdog trip switches to *stills mode*. Pre-rendered cinematic frames (`stills/still-N.jpg`) cross-fade as you scroll, the same copy is shown, hotspot facts are listed under each section, and the form works fully. The header's STILL button lets the visitor opt back in to 3D.

## Verification
- `node --test tests/estate.test.js` → **10/10 pass**. The tests cover: at least 3 distinct positions in page order; the camera moving progressively closer; eased progress that is continuous, monotonic and holds at each section; the path staying above the terrain; tod running from golden hour to night; the terrain shape; hotspots on every section and above the ground or sea; portrait FOV; enquiry validation; tiers and the watchdog.
- `PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/headless_check.py --shots --stills` passes with **0 JS errors**:
  - all 7 sections reach their keyframes with the right copy, hotspots and clock
  - a hotspot card opens and closes
  - the empty form shows 4 errors, and a valid submit is saved
  - the Day override at the terrace works
  - explore drag and zoom moves the camera, and it returns to the tour position
  - lite tier: 231k tris vs 383k on high
  - mobile: scrollW 390
  - fallback shows the stills and the feature lists
- The screenshots are in `solution/screenshots/`.

## Notes
- The previous cycle built the app but didn't write solution.md. This cycle:
  - ran the full headless check (with longer Playwright timeouts, since SwiftShader under load is slow)
  - generated the fallback stills
  - fixed the phone header, where the brand subtitle wrapped into the clock (it's now hidden under 760 px)
  - compressed the screenshots
