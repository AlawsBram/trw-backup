# Puzzle #194: Interactive 3D sofa product page (Three.js)

**Build: "The Arlo Sofa" by Oakmere Studio, a premium e-commerce product page with a 3D configurator.**
Location: `solution/`. Open `solution/index.html` directly. It runs from `file://` with no server, no build step and no network.

![home](solution/screenshot-home.png)

## Requirements checklist

| Requirement | How |
|---|---|
| Three.js | three r169 + OrbitControls, vendored as classic scripts (`vendor/`, converted by `tools/make_vendor.js`) |
| 3D sofa | Built entirely in code (`sofa.js`), with no model download: plinth, 5 tapered legs, sprung base, 2 arms, backrest, 2 seat cushions, 2 back cushions and 2 scatter cushions. All sizes come from the product dims (230 × 98 × 80 cm), so the model matches the spec table |
| Rotate with mouse / zoom | Damped OrbitControls (drag, wheel, pinch) with polar and distance limits so the camera can't go under the floor. Also has + / − buttons |
| Smooth auto-rotate when idle | Starts after 3.5 s idle and ramps its speed up gently. It stops the moment you touch the model or pick a view. The ⟳ toggle turns it off |
| ≥3 fabric colours | 6 colours: Oat, Stone grey, Olive, Ink blue, Cocoa, Rust. Changing colour blends smoothly (420 ms) instead of snapping |
| ≥2 materials | Bouclé fabric (MeshPhysical with sheen + procedural loop bump map) and semi-aniline leather (pebble grain, clearcoat, lower roughness, +£450). Each colour has its own leather tone |
| Front / Side / Back buttons + smooth camera | The tween interpolates azimuth, polar angle and distance (shortest way round, eased) and swings out slightly mid-flight, so the camera arcs around the sofa instead of passing through it |
| Lighting + shadows | Warm key light with 2048² PCF soft shadows, a cool fill, a rim light and a hemisphere light, plus image-based lighting from a tiny procedural softbox studio (PMREM). Leather and metal legs get real reflections. A contact-shadow blob grounds the sofa |
| Studio environment | Seamless cyclorama (floor → curved cove → wall), concrete texture, a rug, and fog to soften the horizon |
| Name, price, specs | Collection, title, price (animated count, 10-month split), description and a 7-row spec list. Price includes material, leg and cushion options |
| Add to Cart | Quantity stepper. Identical configurations merge into one line. Cart badge bump, toast, slide-in cart drawer with remove + subtotal, saved in localStorage |
| Responsive | Desktop: viewer + 440 px panel. ≤860 px: stacked, viewer 62 vh, thumbnails hidden, touch rotate/pinch. The camera distance adapts to the viewport aspect so the whole sofa always fits |
| Lightweight | ~11k triangles, 21 draw calls, 11 small canvas textures, 0 downloads. Renders **only when something changes**, pauses when the viewer is off-screen or the tab is hidden, and the shadow map only updates when the sofa changes |

**Bonus**
- **Leg finish**: natural oak, walnut, black ash (wood grain texture) plus brushed brass and chrome (metallic, reflect the studio environment).
- **Explode / Assemble**: the 9 components separate in a staggered 1.6 s animation. Labels appear on each part (Solid legs, Oak plinth, Sprung base, Removable arm, Backrest frame, Seat/Back/Scatter cushions), and Assemble puts them back in reverse order.
- Extras: dimension overlay (W/D/H lines + labels), close-up "Detail" view, live thumbnails rendered from the current configuration, scatter-cushion toggle, shareable URL hash (`index.html#ink-leather-brass-p1`), keyboard (1/2/3 views, E explode, D dimensions), reduced-motion support.

![exploded](solution/screenshot-exploded.png)
![leather](solution/screenshot-leather.png)

## Files

```
solution/
  index.html   page: header, viewer + overlays, product panel, feature strip, cart drawer
  style.css    warm studio theme, desktop/tablet/mobile layouts
  catalog.js   product DATA + pure helpers (UMD): colours/materials/legs, price, hash, cart, views, explode offsets,
               camera tween maths (lerpView, angleDelta), rounded-box grid maths
  sofa.js      roundedBox() geometry (analytic normals, puff bulge, metre UVs), procedural textures, buildSofa, buildStudio
  app.js       renderer, render-on-demand loop, controls, view tweens, colour blends, explode, labels, thumbnails, cart UI
  vendor/      three.min.js + OrbitControls.js
  tests/catalog.test.js     9 node tests (npm test / node --test tests/catalog.test.js)
  tests/headless_check.py   Playwright: drives views, drag, wheel, idle spin, config, explode, dims, cart, mobile
```

## How it works

1. **Soft shapes from one function.** `roundedBox(w,h,d,r,{puff})` takes a BoxGeometry grid, places k vertices round each quarter-arc and one segment across the flat part, then projects every vertex onto the rounded surface. Normals are exact. "Puff" bulges a cushion along its thin axis, and its normals are corrected through the Jacobian, so the cushions shade like soft foam. UVs are box-projected in metres, so the weave is the same scale on every part.
2. **Materials are swapped, not rebuilt.** Fabric and leather are two shared materials. Changing material reassigns them to the upholstery meshes, starting from the colour currently on screen, then blends to the new colour.
3. **Explode** = each part group moves along an offset vector from `CATALOG.PARTS`, staggered by `order`. It runs on wall-clock time, so it takes 1.6 s even on slow devices.
4. **Performance.** The loop only calls `render()` when the tween, controls, colour blends, explode or auto-spin report a change. Shadows are re-baked only when the sofa changes.

## Verification
- `node --test tests/catalog.test.js`: **9/9 pass**.
- `PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/headless_check.py --shots`: **0 JS errors**. Front/Side/Back reach az 0/π/2/π; drag changes azimuth; wheel zooms in; idle auto-rotate kicks in; leather + ink + brass gives hash `#ink-leather-brass-p1`, £2,430, metal legs; explode reaches t=1 with 8 labels and assembles back to 0; dims show 3 labels; cart = 2 items £3,900; mobile 390 px has no horizontal overflow.
