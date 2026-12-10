# Puzzle #206 — Interactive 3D Travel Globe

**Status:** COMPLETE

## Approach

Single-file HTML/CSS/JS app using Three.js (vendored from npm tarball). All textures are **procedurally generated** via Canvas 2D API — no external image downloads required. The earth texture, night-lights layer, cloud layer, bump map, and atmospheric glow are all painted at runtime.

## Architecture

```
solution/
  index.html           — full application (Three.js + OrbitControls via import map)
  vendor/
    three.module.min.js  — Three.js r169
    OrbitControls.js     — from three/examples/jsm/controls/
```

## Key Techniques

### Lat/Lng → 3D position
```js
function latLngToVec3(lat, lng, r=1) {
  const phi   = (90 - lat) * Math.PI / 180;
  const theta = (lng + 180) * Math.PI / 180;
  return new THREE.Vector3(
    -r * Math.sin(phi) * Math.cos(theta),
     r * Math.cos(phi),
     r * Math.sin(phi) * Math.sin(theta)
  );
}
```

### Globe layers
- **Earth sphere** — `MeshPhongMaterial` with procedural day texture + bump map
- **Night sphere** — `MeshBasicMaterial` with city-lights canvas, `MultiplyBlending`
- **Cloud sphere** at r=1.012 — slow independent rotation
- **Atmosphere** at r=1.1 — `AdditiveBlending` glow ring via radial gradient texture
- **Starfield** — `THREE.Points` with 8000 random vertices at r=80–100

### Markers
Each destination gets a pin (cylinder + sphere dot + pulse ring). Markers parented to `markerGroup` which mirrors globe rotation so they stay fixed to their lat/lng coordinates. The pulse ring scales via `Math.sin(time)` per marker with a random phase offset.

### Globe rotation to destination
On destination select, compute target quaternion that rotates the destination's lat/lng position to face the camera:
```js
const q = new THREE.Quaternion();
q.setFromUnitVectors(destPos.normalize(), new THREE.Vector3(0,0,1));
// then slerp earth.quaternion → q each frame
```

### Flight paths
`TubeGeometry` following a `CatmullRomCurve3` of arc-lifted interpolated points between pairs of destinations. A small white sphere (aircraft) animates along the curve via `curve.getPoint(t)`.

### Auto-rotation
`OrbitControls.autoRotate = true` as default; paused on user drag, resumed after 3s idle. Rotation delta also applied to `markerGroup` and `flightGroup` so markers track correctly.

## Features Implemented

- [x] Modern travel agency landing page (GlobeWander)
- [x] Realistic 3D Earth — procedural day texture with continents, oceans, deserts
- [x] Bump map for terrain relief
- [x] Atmospheric glow (additive blending sphere)
- [x] Mouse rotate + scroll zoom via OrbitControls with damping
- [x] Auto-rotation when idle; pauses on interaction
- [x] 10 destination markers with real lat/lng coordinates
- [x] Click marker → smooth globe rotation to show destination
- [x] Destination card: emoji image, name, country, description, price
- [x] Book Holiday button with animated toast notification
- [x] Search bar filtering the destination list
- [x] Destination list with category color-coded dots
- [x] Highlight selected marker (1.4× scale)
- [x] Animated flight paths between all destinations (arc curves)
- [x] Animated aircraft dot travelling along flight paths
- [x] Flight path toggle button
- [x] Responsive layout (mobile: sidebar moves to bottom)

## Bonus Features

- [x] Night-side city lights (second sphere with `MultiplyBlending`)
- [x] Cloud layer rotating independently
- [x] Starfield background (8000 points)
- [x] Day/night ambient light adapts to sun/camera angle
