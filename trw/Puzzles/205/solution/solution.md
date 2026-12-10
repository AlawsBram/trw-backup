# Puzzle #205 — Interactive Particle Effects Studio

## Solution

Single-file HTML app (`index.html`) — no dependencies, no external requests.

### Architecture

**Three rendering systems in one file:**
- `ParticleSystem` (2D Canvas) — main engine used by all presets except fireworks rockets
- `FireworksSystem` — manages rockets; each rocket triggers `ps.burst()` at apex
- `ParticleSystem3D` — bonus 3D mode using perspective projection (fov/(fov+z) scale)

**Particle pooling:** Dead particles go to `pool[]` and are reused via `ps._get()`, avoiding GC pressure. With 1500 max particles, the pool stabilises quickly.

### Presets

| Preset    | Key technique |
|-----------|---------------|
| Fire      | `blendMode:'screen'`, trail mode (alpha=0.12 black overlay each frame), upward direction |
| Smoke     | Large particles (15-45px), `initAlpha:0.4`, slow upward drift |
| Snow      | `spawnAtTop:true` (random x, y=-15), very low gravity, wide canvas spawn |
| Rain      | `spawnAtTop:true`, shape='line' (moveTo/lineTo at angle), very high speed |
| Sparks    | Spread=π (half-circle), trail mode, screen blend |
| Confetti  | `emissionPattern:'burst'` (100 particles every 2.5s), square shape + rotation |
| Fireworks | Two-phase: rocket trail + burst; `isFireworks:true` flag bypasses normal emission |

### Key Controls
- **Emission patterns:** Point (default), Circle (orbit spawn), Burst (periodic explosion)
- **Mouse modes:** Follow (emit from cursor), Click (emit on click/drag), Attract (pull particles)
- **Blend modes:** Normal, Screen, Lighter (Add), Multiply, Overlay
- **Trail toggle:** When on, each frame draws `rgba(0,0,0,trailAlpha)` instead of `clearRect`

### Bonus Features

**3D Mode:** `ParticleSystem3D` emits particles in a sphere using spherical coordinates (theta/phi). Each frame, particles are sorted back-to-front, then projected with `scale = fov/(fov+z)`. Canvas 2D renders depth via size scaling.

**Logo Mode:** FileReader → offscreen canvas → `getImageData` → sample every 2nd non-transparent pixel → store as `{x, y, color}` targets. Particles use spring physics (`vx += dx*0.1*dt*60; vx *= 0.85`) to converge on targets. `maxAge` set to 9999 to keep them permanent.

**Timeline:** Array of `{start, dur, cfg}` items. Playback accumulates `tlTime` and switches cfg when `tlTime` enters an item's window. Items added with "Add to Timeline" button in canvas footer.

**Code Generator:** Generates a ~100-line self-contained IIFE that any page can embed with a `<canvas id="psCanvas">`.

**Custom Presets:** Serialised to `localStorage` as `ps205_presets` JSON array.

### Performance Notes
- Particle pool prevents GC spikes
- Max particles capped per preset (600 for fire, 1500 for fireworks)
- Trail fade avoids `clearRect` on fire/sparks — allows glow accumulation
- `ctx.globalCompositeOperation` set once per frame, not per particle
