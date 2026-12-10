# Puzzle #193 — NOCTIS Meridian GT: cinematic 3D car showroom

**Status: DONE** (2026-12-10). App in `solution/`. Open `solution/index.html` directly (file:// works, nothing to install), or run `python3 -m http.server` inside `solution/`.

## What it is
A one-page website for a made-up luxury grand tourer, the *NOCTIS Meridian GT*. The page has six scroll chapters: **Hero → Design (front 3/4) → Profile (side) → Interior (cockpit) → Performance (rear) → Configure**. Scrolling moves the camera between hand-placed camera positions, and the text for each chapter fades in once the camera arrives. The car, the showroom and the reflections are all built in code, so the page downloads no 3D models or HDR images.

## Files
| File | Role |
|---|---|
| `index.html` | Page structure: nav, chapter copy, pager, hotspot card, configurator panel, film bar, booking modal, no-WebGL poster |
| `style.css` | Dark luxury styling. Mobile layout puts the car in the top half and the copy in a bottom sheet. Supports reduced motion |
| `showroom.js` | UMD **data + pure maths**, shared by the browser and the node tests: camera keyframes, eased scroll progress, view lerp the short way round, portrait adaptation, paints/calipers/ambient/prices/URL hash, hotspots + facing test, film shots, booking validation, quality tiers + downgrade watchdog, wheel-roll maths |
| `car.js` | Car generated in code. The body is a loft of super-elliptic cross-sections with wheel arches cut out and a recessed cabin tub. The doors are a patch of the same surface, so the shut lines are flush and the doors can open. Also builds wheels/tyres/brakes, glass, lamps, interior (seats, wheel, curved display, ambient light blade) and materials (clearcoat paint, physical glass, carbon, chrome, rubber, emissive lamps) |
| `env.js` | Showroom: procedural dusk/day panorama, polished stone floor, ceiling slab with LED strips, pillars, lights, contact shadow, and **PMREM reflection environments** (sky dome + strip softboxes) |
| `app.js` | Renderer and render-on-demand loop, scroll-driven camera, mirror floor, mouse parallax, drag-to-rotate with inertia, hotspots, configurator, headlights, day/night, doors, wheel roll, cinematic film, booking/enquiry modal, quality tiers |
| `vendor/three.min.js` | three.js converted to a classic script (`tools/make_vendor.js`) so the page runs on file:// |
| `fallback.jpg` | Still render used as the poster when WebGL isn't available |
| `tests/showroom.test.js` | 11 node tests |
| `tests/headless_check.py` | Playwright script that clicks through every feature and saves `screenshot-*.png` |

## Requirement checklist
- **Three.js, premium showroom, car as the centrepiece:** a dusk showroom with a mirror-polished floor, a lit ring, pillars with LED strips and a city-lights panorama.
- **Realistic materials:** clearcoat metallic paint (MeshPhysical), tinted glass whose opacity fades as the camera moves inside, brushed and chrome metal, rubber tyres, and emissive DRL/headlights/tail light blade.
- **HDR-style lighting:** PMREM environment built from a procedural sky plus softbox strips, ACES tone mapping. The floor reflection draws the scene again mirrored (`scale.y=-1`) under a semi-transparent floor.
- **Scroll camera:** Hero wide shot → front 3/4 → side profile → cockpit (camera goes inside and the doors open on their own) → rear → configure. Progress is eased so the camera holds at each chapter, the follow is smoothed by wall-clock time, and the camera is moved back and the car centred on portrait screens.
- **Text synced to the camera:** the active chapter's copy and spec line reveal when the camera arrives. The side pager and nav links jump to a chapter.
- **Hotspots:** 2–3 per chapter (lights, aero, brakes, intake, cockpit, ambient, engine, tail) are projected from 3D. A marker is hidden when its feature faces away from the camera. Clicking one opens a feature card (a bottom sheet on mobile).
- **Mouse parallax:** a small, smoothed camera offset follows the mouse. It is turned off on touch screens and for reduced motion.
- **Manual rotation:** drag with inertia in the Configure chapter (shows a "Drag to rotate" hint). In other chapters the view drifts back to the chapter framing.
- **Headlight / ambient controls:** Off/DRL/On (nav button, `L` key, configurator), a showroom light-level slider, and Amber/Ice/Rose ambient light inside the cabin.
- **Colour configurator:** 6 paints (black, graphite, silver, blue, red, pearl) blended smoothly in colour, metalness and roughness, plus 3 caliper colours. A live price and a shareable URL hash (`#rosso-red-amber`) restore the build on reload.
- **Smooth transitions:** all colour and number changes tween, day/night crossfades through a short exposure dip, and the camera eases between states.
- **Performance:** renders only when something changes (0 renders while idle), shadow map rendered once, ~105 draw calls / 72k tris. `high`/`lite` tiers (lite = no mirror pass, standard materials, lower pixel ratio). A frame-time watchdog drops to lite if the median frame time goes over 45 ms.
- **Responsive:** desktop layout plus a mobile bottom-sheet layout with no horizontal overflow at 390 px, and touch-friendly hotspots.
- **Weak-device fallback:** no WebGL (or `?quality=fallback`) shows `fallback.jpg` as a poster, and the configurator, prices and booking still work. Save-Data, ≤2 cores or ≤2 GB devices start in lite. The quality toggle is saved.
- **CTA:** "Book a test drive" / "Enquire" modal with validation (name, email, showroom, weekday date in the future), a reference number and requests saved to localStorage. "Configure yours" sits in the hero.

**Bonus:** day/night switch (`N`), doors that swing up and out (button + automatic in the cockpit chapter), wheels that roll as the camera orbits, and a ~25 s automated **film** with 6 shots and captions, lights and doors (`F`/Watch film, Esc to skip).

## Verification
- `node --test tests/showroom.test.js` → **11/11 pass**. Covers keyframe order, monotonic eased progress, view round-trip/short-way lerp, portrait adaptation, prices/hash, hotspot facing, film coverage, booking validation, quality tiers/watchdog, a closed symmetric body with arches clearing the tyres, and a flush door shut line.
- `PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/headless_check.py --shots` → **0 JS errors**. Checked: every chapter reaches its camera state with the right hotspots, the hotspot card opens, paint/caliper/lights update price and hash, drag rotates, doors open, day mode works, booking validates and saves, the film plays its captions with doors, the quality toggle works, mobile has no overflow (scrollWidth 390), and the no-WebGL poster appears.
- This cycle's fix: on mobile the header tools and paint swatches overflowed 390 px (scrollWidth 425). Fixed with tighter mobile sizes and `html{overflow-x:clip}`.

Screenshots: `solution/screenshot-{hero,front,side,hotspot,interior,rear,config,config-rosso,doors,day,film,booking,mobile,mobile-config,mobile-interior,fallback}.png`.
