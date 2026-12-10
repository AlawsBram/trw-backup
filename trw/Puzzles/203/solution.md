# Puzzle #203 — Solution

## Approach

Built an interactive 3D luxury watch configurator entirely with procedural Three.js geometry — no external model download required. All watch parts are constructed from primitives (CylinderGeometry, CircleGeometry, BoxGeometry, TorusGeometry) composed inside a watchGroup.

## Key Implementation Details

### Watch Geometry (all procedural)
- **Case body**: CylinderGeometry sides (open-ended band) + front/back CircleGeometry caps; face points toward camera (+Z)
- **Bezel**: RingGeometry (flat ring facing camera) + CylinderGeometry chamfer band; sits slightly elevated in front of case
- **Crystal**: Transparent CircleGeometry with low-opacity MeshStandardMaterial and high envMapIntensity
- **Dial**: CircleGeometry with 1024×1024 canvas texture (radial gradient, hour markers, sub-dials, brand text, date window)
- **Hands**: BoxGeometry with pivot translated (geometry.translate) so the rotation origin is at the center of the watch face
- **Second hand**: Two BoxGeometry merged — upper shaft + lower counterweight tail, in red MeshStandardMaterial
- **Strap**: BoxGeometry for top/bottom straps with angled lug connectors and spring bar pins
- **Crown + pushers**: CylinderGeometry rotated 90° with knurling ring (TorusGeometry)

### Dial Canvas Texture
`createDialTexture(hexColor)` draws on a 1024×1024 canvas:
- Radial gradient background (slightly lighter center)
- 60 minute tick marks in two sizes
- 12 baton index markers (triplet at 12, suppressed at 3/6/9 for sub-dials)
- 3 chronograph sub-dials at 9/3/6 o'clock positions with tick marks and labels
- Brand text: AURORA / CHRONOGRAPH / AUTOMATIC in serif italic
- Date window (rounded rect) at ~4:30 position with today's date
- White-dial variant inverts all marker colors

### Materials & Configurator
- **Case colors** (Silver/Gold/Black): MeshStandardMaterial with metalness=1.0, different roughness/envMapIntensity
- **Strap types** (Rubber/Leather/Steel/Nylon/Blue): different color + roughness + optional canvas texture
- **Dial colors** (Black/Blue/Green/White): regenerate CanvasTexture on demand; invert hand color for white dial
- **Environment**: PMREMGenerator from a custom envScene with 4 colored PointLights for metallic reflections
- **Tone mapping**: ACESFilmicToneMapping at exposure 1.25

### Camera & Animation
- **4 views**: Front (0,0,2.6), Side (2.6,0,0.3), Back (0,0,-2.6), Exploded (0,0.5,3.2)
- Camera transitions via lerp each frame (dampingFactor ~0.06)
- **Exploded view**: 20 parts each have `userData.origPos` and `userData.explPos`; positions lerp via `easeInOut(explodedT)` where `explodedT` advances 0.025/frame
- **Watch hands**: Rotation from `new Date()` — `rotation.z = -(h/12)*2π` for hours, etc.
- **Auto-rotate**: watchGroup.rotation.y += 0.004/frame; pauses on OrbitControls 'start', resumes 2.5s after 'end'
- **Entrance animation**: scale 0.3→1 + camera swoop from y=2,z=4 → y=0,z=2.6 over 1.8s

### UI
- Dark luxury aesthetic: #09090d background, #c8a060 gold accent, Georgia serif headings
- Left panel: 4 view buttons (Front/Side/Back/Exploded) with icons
- Right panel: AURORA A1 product details, 3 configurator sections (Case/Strap/Dial), Add to Cart with toast notification + cart counter
- Features section: 3-column grid (Precision / Craftsmanship / Premium Materials)
- Fully responsive: collapses panels at 900px, stacks vertically at 650px

## Files
- `solution/index.html` — complete self-contained app (~1140 lines)
- `solution/vendor/three.module.min.js` — Three.js r160 (from puzzle 206)
- `solution/vendor/OrbitControls.js` — from puzzle 206
