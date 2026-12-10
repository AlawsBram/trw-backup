# Puzzle #196 — Visual Website Version Comparator ("PixelProof")

**Status: DONE.** All required features and all 3 bonuses are built. 15 node tests pass (`node --test solution/tests/engine.test.js`). A headless Chromium run (`tests/headless_check.py`) drives every view, the inspector, approvals, sensitivity, devices, report/JSON export and history, with 0 JS errors. The URL bonus is checked with `tests/url_check.py` against the bundled capture server.

## Run it
- Open `solution/index.html` in a browser. It works from `file://`, with no build step and no libraries. A demo loads on first open: the "Velora" page, v1 vs v2, on 3 devices.
- URL capture (bonus): `PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 solution/capture_server.py`, then open http://localhost:8765/. The URL tab is pre-filled with the two demo pages.
- Tests: `node --test solution/tests/engine.test.js` · `python3 solution/tests/headless_check.py` · `python3 solution/tests/url_check.py` (needs the server running)

## Files
| File | What it is |
|---|---|
| `solution/engine.js` | **The algorithm.** A pure UMD module with no DOM, so the browser and the node tests run the same code. It covers alignment, per-pixel compare, region finding, classification, diff renderings, summary, explanation, AI prompt and the HTML report. |
| `solution/app.js` | UI: loading (drop, click, paste), the viewer with 4 modes and shared zoom/pan, panels, inspector, approvals, export, URL capture, snapshots |
| `solution/history.js` | IndexedDB store for comparisons (images kept as Blobs) and URL snapshots, with an in-memory fallback |
| `solution/capture_server.py` | Bonus. Static server plus `/api/capture?url=&width=`, which renders the page in headless Chromium (Playwright) at 1280/820/390 px. It binds to localhost only and accepts only http(s) URLs. |
| `solution/demo/` | The demo site (`site-v1.html`, `site-v2.html`, `site.css`, `site.js`) with **10 planted changes plus 1 invisible noise change**, listed at the end of `site.js` |
| `solution/demo-data.js` | The demo screenshots as base64. `tools/make_demo.py` regenerates them. They are embedded because file:// images would taint the canvas. |
| `solution/tests/` | `engine.test.js` (15 tests), `png.js` (a tiny PNG decoder so the tests use the real demo screenshots), `headless_check.py`, `url_check.py` |
| `solution/sample-report.html` | A real exported report |
| `solution/screenshot-*.png` | side, slider, diff, overlay, inspector, mobile-diff, history, url, phone |

## Answer to the clue: the code proves where pixels changed
No AI looks at the images. The pipeline in `engine.js` is:
1. **Align** (`align`). If the widths differ by more than 1.5% (for example a retina capture), the after image is scaled to the before width using an area-average filter, which is exact for 2x. Next comes a coarse-to-fine search (1/4 resolution, then full resolution) for a global shift of up to 12 px, using mean luminance error. The shift is accepted only if it cuts the error by at least 20%. The shared canvas crops the thin bands created by the shift, but keeps the extra length of a taller page so added content counts as change.
2. **Compare** (`compare`). Every pixel gets the YIQ perceptual colour distance. It counts as changed when the distance exceeds a threshold set by the **Sensitivity** slider (0–100 → threshold 0.351 … 0.001). **Ignore AA** (1–2 px) marks a pixel as *tolerated* when both images have a matching pixel nearby, which absorbs anti-aliasing and 1 px rendering jitter. Pixels that exist on only one side are *missing* and count as changed. The percentage is changed ÷ compared pixels, and is exact (a test checks that 100 px on 100×100 gives 1%).
3. **Regions** (`findRegions`). Changed pixels are counted per 8 px cell, then dilated by the **Merge gap**. Connected components follow, then a tight bounding box is computed from the real pixels. Boxes that overlap are merged, and boxes smaller than **Min region** are dropped.
4. **Classify** (`classifyRegion`). Each box is measured on both sides: uniformity, edge density, luminance bimodality, distinct colours (photo score), dominant fill, and the changed-pixel dominant colour. Then:
   - one side is missing → **layout / page extended or shortened**
   - both sides are flat → **colour** (dominant colour before → after, with ΔE)
   - one side is flat → **added / removed**. The content decides the type: text, image, or *layout* when it is a filled block such as a banner or button.
   - shape match (1 px-tolerant edge maps) above 82%, the colour changed, and at least 5% of the box changed → **colour** ("same shapes, new colour")
   - a translation found by template search explains the box (error below 30% of the in-place error) → **layout / moved**, with the measured dx/dy. A removed box and an added box with the same content far apart are **paired into one move**.
   - otherwise → **text** (high edge density with bimodal luminance) or **image** (many colours, smooth gradients)

   Every decision keeps its numbers in `evidence`, and the inspector shows them, so each label can be checked.

Result on the demo (desktop): 20.4% changed across 9 regions. The run finds nav text ×2, the removed promo banner, the hero photo (image), the hero copy, the badge "moved 126 px left", the 340→350 stat, the footer "#111111 → #1A2433", and the page "38 px longer". The near-invisible card-text colour drift (#e5e7eb→#e4e6ea) is ignored at the default sensitivity and only shows up at sensitivity 100, which the tests check. Known limit: the hero button recolour sits next to the rewritten headline, so it is merged into that text region rather than reported as a separate colour change.

## Requirement → where
| Requirement | How |
|---|---|
| Two screenshots | Drop zones (or click, or drop both at once, or paste from the clipboard), Swap, page name |
| Side by side | Default view. Both panes share one zoom/pan transform and show date, file name and size. |
| Before/After slider | **Slider** view. Drag the round handle. Panning still works anywhere else. |
| Align different sizes | Step 1 above. The summary shows the method used, the height difference and the timing. |
| Pixel-by-pixel compare | Step 2. The full mask and per-pixel magnitude are kept. |
| Difference map | Panel with 3 styles: red changes on a dimmed page, changed pixels only, heatmap. Clicking it jumps the viewer. |
| Highlight changed areas | Boxes on every view, coloured by type, labelled with the change number |
| % changed | Donut plus "N of M pixels" |
| Text / image / layout / colour | Step 4. Counts are in the summary and there are filter chips. |
| Bounding boxes | Major regions only, controlled by Min region and Merge gap |
| Click to inspect | Click a box in any view (or ⌕ in the list) to open the inspector: before/after/changed-pixel crops at 1–8× (pixelated), with or without context, the evidence table, prev/next (← →), and "Show in viewer" |
| Overlay mode | **Overlay**: fade (opacity slider), blink, or difference blend |
| Difference mode | **Difference**: only the changed pixels |
| Zoom & pan | − / + / Fit / 1:1, Ctrl+wheel zooms at the cursor, wheel scrolls, drag pans, plus fullscreen. Keys: + − 0, j/k for next/prev change. |
| Sensitivity | Sensitivity slider plus Ignore-AA radius, min region, merge gap and alignment mode. Re-analysis is live, settings persist, and decisions survive re-analysis when a region stays in place. |
| Summary | Donut, per-type counts, decision counts, and a plain-English explanation generated from the numbers. "Copy AI prompt" hands the measured facts to any LLM for a friendlier write-up. |
| Approve / reject | ✓ / ✗ in the list and the inspector, with a note, "Approve all", and keys a/r. Box style follows the status. |
| Export report | **Export report** produces a self-contained HTML file: KPIs, explanation, before, after, a diff map with numbered boxes, and a table of every change with before/after/diff crops, decision and note, plus the method and settings. **Export JSON** gives the raw regions and evidence. |
| Bonus: URLs | URL tab plus `capture_server.py`: captures both URLs at each selected device width, then compares |
| Bonus: Desktop/Tablet/Mobile | Device switch in the toolbar. Each device has its own pair, result and decisions. The demo and URL capture fill all 3. |
| Bonus: history / over time | **Save to history** stores the images in IndexedDB. The History tab shows a timeline chart of % changed per device, plus Open (restores images and decisions) and Delete. **Snapshot & compare with last** captures a URL now, compares it with that URL's previous snapshot, and auto-saves, so repeated snapshots track a page over time. |
