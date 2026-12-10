# Solution — Puzzle #204: Interactive Sound Effects Studio

## Approach

Single-file HTML/CSS/JS app (~1145 lines) using the **Web Audio API** to generate, mix, and export browser-native sound effects. No external libraries, no audio files.

## Architecture

### Sound Engine (`buildSound`)
- Accepts sound params + an `AudioContext` (live or `OfflineAudioContext`)
- Creates one `OscillatorNode` + `GainNode` per enabled layer
- Applies ADSR envelope via `linearRampToValueAtTime` on each gain
- Global pitch shift via semitone → frequency ratio (`2^(st/12)`)
- Playback speed scales both frequency and envelope timing
- Returns master `GainNode` connected to `ctx.destination`

### ADSR Envelope
```js
gain.setValueAtTime(0, t);
gain.linearRampToValueAtTime(vol, t + attack);
gain.linearRampToValueAtTime(vol * sustain, t + attack + decay);
gain.setValueAtTime(vol * sustain, releaseStart);
gain.linearRampToValueAtTime(0, releaseStart + release);
```

### WAV Export
- `OfflineAudioContext` renders the full sound to an `AudioBuffer`
- Custom PCM WAV encoder writes 44-byte header + Int16 samples
- Triggers download via `URL.createObjectURL(blob)`

### Waveform Visualization
- Same `OfflineAudioContext` render, draws min/max envelope per pixel column
- Gradient stroke: purple → cyan → green
- Spectrum view: bar per enabled layer at its frequency position (0–4kHz)
- ADSR canvas: proportional A/D/S/R shape drawn with fill + stroke

### Code Generation
- Generates a self-contained `playSFX(audioCtx)` function
- Includes all enabled layers with their exact parameters
- Handles ADSR timing, frequency, waveform type

## Features Implemented

| Requirement | Implementation |
|---|---|
| 6 presets | Click, Notification, Success, Error, Hover, Alert |
| Waveforms | Sine, Square, Triangle, Sawtooth per layer |
| ADSR controls | Sliders + live canvas visualizer |
| Volume / Duration / Speed | Master control sliders |
| Pitch | Semitone shift (−24 to +24) applied to all layers |
| 3-layer system | Each with waveform, frequency, detune, mix, enable toggle |
| Waveform display | Canvas renders rendered audio buffer |
| Auto-update | Debounced 200ms on any parameter change |
| Randomise | Random params for all controls + layers |
| Save favourites | localStorage persistence |
| Reset | Restores current preset defaults |
| WAV export | OfflineAudioContext → PCM WAV download |
| JS code gen | Copy-pasteable `playSFX()` function |
| Responsive | CSS grid collapses at 1050px and 650px |
| **BONUS** Piano keyboard | C3–C5 (3 octaves), click plays note at scaled layer frequencies |
| **BONUS** Timeline | 5s sequencer, click track to place, dbl-click to remove, play all |
| **BONUS** Live preview | Assign sounds to real UI elements (buttons, bell, input) |

## Key Implementation Tips

- **Frequency override with layers**: scale all layers proportionally from the first enabled layer's frequency so chords stay harmonious when playing piano notes
- **ADSR sustain phase**: `releaseStart = max(a+d, duration-r)` ensures short sounds with long release still work
- **OfflineAudioContext** does NOT require user gesture, so the waveform visualizer renders on page load
- **Spectrum display** uses layer frequency positions on a 0–4kHz axis rather than a real FFT (much simpler, still informative)
- **Canvas DPR scaling**: multiply canvas.width by `window.devicePixelRatio` before drawing for sharp rendering on retina displays
- **Playback speed** scales frequency (pitch up = faster, like tape) and all ADSR timings by the same factor

## Files
- `solution/index.html` — complete app, single file
