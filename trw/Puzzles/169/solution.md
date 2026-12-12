# Puzzle #169: Halden, an immersive scroll-journey landing page

**Status: DONE.** The app is in `solution/`. Open `solution/index.html` directly: it works from `file://` with no server, no build step, no libraries and no image or video assets. Everything is painted in code.

- `npm test` (from `solution/`): **12/12** pass.
- `PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/ui_check.py [--shots]`: **47/47** checks pass in headless Chromium (desktop, mobile and reduced motion), with **0 JS errors**.

## The idea: the scroll wheel is the camera
Halden is an invented company that runs guided hut-to-hut walks. The page is a six-day journey from the rim of a valley to the lodge at the end. Scrolling moves a camera through a procedural 2.5D landscape, from first light to a night with an aurora. Each section's text appears while the camera passes through that scene, then leaves.

| # | Chapter | Camera | Time |
|---|---------|--------|------|
| 00 | Hero: *Beyond the last ridge* | high on a dawn meadow, looking down the valley at snowy ranges, with low mist | 07:04 |
| 01 | The Mist Gate | flies **through** six drifting mist sheets into the forest edge | first light |
| 02 | The Old Forest | drops to eye height on a winding path between about 500 pines and birches, with light shafts | morning |
| 03 | The Mirror Lake | **lateral dolly** along the shore: reeds race past while the mountains barely move; the water reflects the range | noon |
| 04 | Above the Clouds | climbs 70 units onto a sea of clouds, with peaks rising out of it and an eagle circling | golden hour |
| 05 | Valley of Lights | descends through the cloud base (it becomes a ceiling) into a meadow with a lantern path, fireflies and the lit lodge | dusk |
| 06 | The Lodge (CTA) | stops in front of the lodge under stars, a moon and an aurora; shows the booking form | night |

## How it works
- **`journey.js`** (UMD: pure maths and data, shared by the browser and node tests):
  - camera keyframes (`x, y, z, tod, horizon`) and `cameraAt(p)`, which eases between them without ever fully stopping
  - scroll → chapter progress via **anchors** (the middle of each section's sticky hold)
  - `follow()`: a frame-rate-independent exponential chase
  - 8 sky palette stops plus the sun arc, a night factor, stars, lamps and aurora
  - `project()` (pinhole perspective) and `depthAlpha()`
  - `textState()`: fade, position, scale and blur for entering and leaving, with a stagger and a reduced-motion variant
  - a fractal `ridge()` generator with valley notches and tapered ends
  - booking validation and reference codes
  - quality tiers and a frame-time watchdog
- **`world.js`**:
  - **Sprite painters**: ridges (gradients, gullies, sun-facing slope light, a smooth snow line, forest fringe, base fog or cloud skirt), pines with drooping feathered tiers, birches, rocks, grass and flower tufts, reeds and cattails, cumulus, tileable mist strips, the lodge (its window positions become lights), lanterns, a rowing boat and glow sprites.
  - **World layout**: about 1,900 drawables at fixed world positions: 10 ridge layers, 6 ground, water and cloud-sea regions, billboards, 11 mist sheets, 3 bird flocks plus an eagle, 19 lights, 260 water glints, 420 stars and 3D motes.
  - **Renderer**: the camera only moves forward, so the far-to-near order is sorted **once**. Each frame projects, culls and draws only what is visible:
    - the infinite ground plane
    - regions: water with rippled mirror reflections of the ridges and far-shore trees, plus glints; the cloud sea, which becomes a ceiling after you descend through it
    - billboards: three haze levels picked by depth, wind sway done as a shear around the base, drift and bob
    - mist: wrapped horizontal drift, dissolving as the camera passes through
    - birds with flapping wings
    - then a `source-atop` time-of-day grade, followed by additive sun bloom, forest light shafts, flickering lamps and windows, and fireflies, pollen or ice motes that the camera flies through
  - The sky (gradient, twinkling stars, aurora ribbons, sun and moon) is on a **separate half-resolution canvas** behind the world, so the grade never tints it and it costs very little fill rate.
- **`app.js`**:
  - the frame loop; the camera trails the native scroll with a 160 ms time constant (the page is never scroll-jacked, so trackpad and phone momentum keep working)
  - text choreography: headlines are split into masked words that rise in a stagger; other elements fade, rise, scale and un-blur in, then drift up and out
  - HUD (chapter, place, a live altitude, a clock that follows the time of day), the progress bar and the chapter rail
  - the booking form, the watchdog, visibility pause and resize handling (it rebuilds sprites only for big focal changes such as rotation)

## Brief checklist
- **Full-screen hero**: a 100vh sticky stage with the title, lede, two CTAs and an animated scroll cue.
- **Multiple sections that flow into each other**: 7 chapters on one continuous camera path. The time of day, mist, the climb and the descent hide every transition, so there are no cuts.
- **Camera moving deeper**: z goes from 0 to 960 world units through ridges and forests. The ui_check confirms z increases in every chapter.
- **Layered parallax**: real perspective on every layer. Far ranges at z ≈ 1,950 barely move, while grass a few metres away streams past.
- **Foreground and background at different speeds**: the lake chapter is a sideways dolly. In the ui_check, over the same scroll the reeds move **1,963 px** on screen, the mountains 175 px and the far range 30 px. A small legend in that section makes the point.
- **Text entering and leaving**: fade, translate, scale and blur on the way in and on the way out, with per-word masked headline reveals. The ui_check samples mid-enter (opacity between 0 and 1, rising, scaled) and mid-exit (fading, drifting up).
- **Environmental animation**:
  - drifting mist and clouds
  - 3 flocks of birds with flapping wings and an eagle on the pass
  - water ripples and glints, and reflections that ripple
  - wind sway in trees, grass and reeds
  - a bobbing boat
  - pollen and leaf motes, then fireflies at dusk
  - forest light shafts, twinkling stars, an aurora, and flickering lanterns and lodge windows
- **Smooth scrolling**: native scroll plus an eased camera, and no layout reads in the loop (section metrics are cached on resize). Transforms and opacity are written only when they change. Sprites are pre-rendered (8.2 Mpx on desktop, 4.6 on phones) and the sky renders at half resolution. The watchdog lowers render resolution if the median frame time stays above 30 ms. Rendering pauses when the tab is hidden.
- **Desktop and mobile**:
  - Phones get quality tier 2: DPR capped at 1.5, 70% density, fewer motes and smaller sprites.
  - The focal length adapts to the aspect ratio.
  - The copy sits at the bottom of each stage with a soft scrim.
  - The form uses a 2-column grid with 16 px inputs and a 44 px+ button.
  - `scrollWidth` stays at 390 on a 390 px viewport.
  - `prefers-reduced-motion` (or `?still`) freezes ambient motion, makes the camera snap to the scroll and turns text motion into simple fades.
- **Strong final CTA**: the journey ends at night in front of the lit lodge. The booking form (name, email, route, arrival date, number of walkers) has validation and inline errors. A valid booking gives an `HV-XXX-XXX` reference and a summary, and is saved to localStorage. *Walk it again* flies back to the start. The header's *Plan your journey* button and the hero's *Skip to the lodge* button both jump to the end.
- **No loading spinner**: the HTML and a CSS dawn gradient paint at once. The world (built in about 150–500 ms) fades in on the next frame.

## Verification (ui_check, 47 checks)
- Boot: world built and the canvas fades in.
- Hero: full-screen, title visible, headline split into masked words, no spinner.
- For each of the 7 chapters: HUD number, rail dot and body state match, the chapter's copy is fully visible, and the previous chapter's copy has gone.
- Camera z increases and time of day runs from dawn to night.
- Text mid-enter and mid-exit states behave as described above.
- Lake parallax ratios.
- Ambient frames change with no scrolling.
- Birds, mist, glints and lights exist.
- Rail navigation and the header CTA work, and the final scene is night with lamps lit.
- Form: errors shown, then a valid booking gives a reference, is stored, and *Walk it again* resets it.
- Mobile: no overflow, tier 2, every chapter's copy fully on screen, input sizes and tap targets.
- Reduced motion behaves as described.
- 0 JS errors.

The screenshots in `solution/screenshots/` are 8 desktop and 5 mobile views.

## Limits and notes
- The art is stylised: a hand-painted 2.5D look built from billboards and silhouettes, not photoreal 3D. That choice is what keeps it fast on phones without WebGL.
- Headless Chromium here renders on the CPU (no GPU), so the frame times the checks measure (median ≈ 3–4 ms draw, with p95 spikes) are not representative. In that environment the watchdog drops the resolution scale, as designed. On real hardware with GPU-accelerated canvas the scene has far more headroom.
- The booking is client-side only (localStorage). There is no backend or email sending.
