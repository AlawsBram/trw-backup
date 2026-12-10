# Puzzle #209 — Interactive 3D Packaging Designer

**Status:** COMPLETE

## Approach

Single-file HTML/CSS/JS app using Three.js (vendored from npm tarball). The key insight from the clue: **CanvasTexture** — a live 2D canvas is painted with the design and used as the front-face texture. Every design change just repaints the canvas and sets `texture.needsUpdate = true`; no geometry rebuild needed.

## Architecture

```
solution/
  index.html          — full application (Three.js + OrbitControls via import map)
  vendor/
    three.module.min.js   — Three.js r169 (from npm tarball)
    OrbitControls.js      — from three/examples/jsm/controls/
```

### Three.js scene

- `BoxGeometry` with 6-material array (one per face)
- Front face: `MeshStandardMaterial { map: CanvasTexture }` — the design canvas
- Side faces: `MeshStandardMaterial { color }` — solid packaging colour
- Top face: lightened colour; bottom face: darkened colour
- `AmbientLight` + `DirectionalLight` (key) + fill + rim for studio look
- Shadow-caster box + shadow-catcher ground plane
- `OrbitControls` with damping — drag to rotate, scroll to zoom
- Auto-rotation when idle; stops on first user interaction

### CanvasTexture design layer

`drawDesignCanvas()` paints a 1024×1024 2D canvas:
1. Linear gradient fill in the packaging colour (lighter top → darker bottom)
2. Edge highlight + thin border overlay
3. Logo image (if uploaded) — scaled by size %, offset by X/Y sliders
4. Company name text (bold, shadow, chosen font)
5. Tagline text (lighter colour, smaller)

Logo shifts down automatically when text position is "middle" to avoid overlap.

## Features checklist

- [x] 3D product box (BoxGeometry, MeshStandardMaterial)
- [x] Rotate and zoom (OrbitControls with damping)
- [x] Logo upload (FileReader → Image → CanvasTexture)
- [x] Logo displayed on packaging (CanvasTexture front face)
- [x] Change packaging colour (color picker → repaint canvas + update materials)
- [x] Logo size and X/Y position controls (sliders)
- [x] Custom company name + tagline text (font, size, colour, position, family)
- [x] Realistic lighting (key + fill + rim DirectionalLights, shadows)
- [x] Reset button (restores defaults)
- [x] Export PNG (renderer.domElement.toDataURL, preserveDrawingBuffer: true)
- [x] Box shape controls (W/H/D sliders rebuild geometry)
- [x] Responsive layout (flex column on mobile)

## Running

Open `solution/index.html` in a local HTTP server, or via Chromium with
`--allow-file-access-from-files --disable-web-security` (required for ES module
import map to load vendor files from file:// origin).

```bash
python3 -m http.server 8080 --directory solution/
# then open http://localhost:8080
```

## Key tip

`preserveDrawingBuffer: true` on the renderer is essential for the PNG export —
without it the WebGL context is cleared after compositing and `toDataURL()` returns
a blank image.
