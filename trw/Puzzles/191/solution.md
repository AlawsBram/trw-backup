# Puzzle #191: StockVision, an AI visual inventory counter

**Status: DONE.** The app is in `solution/`. 12 node tests pass. The headless Chromium end-to-end check (`tests/headless_check.py`) passes 28/28 with 0 JS errors. A separate run over HTTP confirmed that COCO-SSD loads and runs: 18.8 s under SwiftShader, 6 model boxes fused with 28 shelf boxes, 0 errors.

**Run:** open `solution/index.html` directly. It works from `file://` because TensorFlow.js, COCO-SSD and the model weights are vendored in `vendor/`, and on `file://` the weights load from an embedded `weights.js`. You can also run `python3 -m http.server` in `solution/`. Nothing is sent to a server.
URL flags: `?nococo` uses only the shelf detector (fast), and `?empty` boots without the demo scan.

## The point of the clue: structured detections, not a caption
Every detection is a record:
`{id, label, instance, score, box:[x,y,w,h] in original image pixels, source: shelf|coco|fused|manual|live-track, review, verified}`.
Counts, the inventory summary, stock flags, scan diffs and exports are all computed from that list. There is no free text in between. The "AI summary" is generated from the same numbers, so every sentence can be checked against them, e.g. *"Stock went down for Paint can (4 → 3) and Tape roll (5 → 4)… Suggested action: restock 2 Paint cans and 1 Tape roll."*

## How detection works (`engine.js`, pure UMD shared with the tests)
1. **Classical shelf detector** (`detectShelfItems`):
   - It finds shelf boards: thin, uniformly coloured, full-width strips bounded by long horizontal Sobel edges.
   - It estimates the back-wall colour per band and measures column occupancy.
   - It splits runs of touching items at continuous full-height vertical edges, using the typical item width as a guide.
   - It trims each item vertically from the board upward.
   - The output is one box per physical item, even for products COCO has no class for.
2. **Appearance grouping:** each box gets a feature (colour histogram, 8×8 thumbnail, mean colour, aspect, size). Average-linkage clustering groups identical products. Each group is matched against the **taught product library**. Untaught groups get generic names (`Item A`, `Item B`…) and a lower score.
3. **COCO-SSD (TensorFlow.js)** runs on the full image plus 4 overlapping tiles (SAHI-style, so small items on a large photo are found), followed by NMS.
4. **Fusion** (`fuseDetections`): a taught product name beats the model's generic class, and the model supplies names for unknown groups. Model boxes with low scores are kept but flagged. `finalize` orders items in reading order (row, then left to right), numbers the instances, and marks everything below the review threshold (Settings slider) as **⚠ review**.
5. **Learning from corrections:** relabelling, adding or verifying an item teaches that product's appearance, so the next scan names it automatically. In the tests, the hammer stays `Item A` until a user names it. After that, scans recognise it.

## Requirements → where
| Requirement | Implementation |
|---|---|
| Upload / camera | **Upload Image** (file input). **Use Camera** opens a `getUserMedia` preview (rear camera) with **Capture**, plus a "Use phone camera app" fallback (`capture="environment"`) |
| Detect multiple objects, draw boxes, name + confidence | Canvas overlay with colour-coded boxes labelled `Name n · 0.87`. Labels toggle. Zoom/fit controls |
| Count per object | Inventory Summary table: item / count / expected / status |
| Correct wrong labels | Click a box or table row → popover with a label datalist; also relabel inline in the detections table |
| Add missed objects | **Add box**: drag a rectangle → label popover. Manual items have source `manual` and score 1.0 |
| Remove false detections | Delete in the popover/table (or the Delete key) |
| Coordinates | Every row shows `x, y, w, h` in original image pixels. Boxes can be dragged to fix their position (logged as a `move`) |
| Inventory summary | Counts per label + chips for OK / missing / excess / unexpected / to review |
| Compare with expected stock | Each location (Locations page) has an editable expected-quantity list. Status per line: ✓ OK, ▲ −n missing, ↑ +n excess, ? unexpected |
| Highlight low confidence | Dashed amber boxes with a `?` prefix, a ⚠ marker in the table, a **Review only** filter, and a **Verify** action |
| Save image, detections, corrections, final count | Each scan in IndexedDB stores the original image (dataURL), the *original* detections, the complete **corrections log** (add/remove/relabel/move/verify, replayable via `replayCorrections`), the final detections, counts and verified status |
| History | Scan History: thumbnails, location filter, and global search (by scan, location or item name) |
| Compare two scans of a location | Comparisons: pick location + Before/After. Shows both images side by side with *gone* (red dashed) / *new* (green) / *still there* boxes, matched object by object (same label, greedy IoU on resolution-normalised boxes) |
| Appeared / disappeared / changed | Quantity-changes table (`appeared +1`, `−1`, `same`…) plus a "Comparison with previous scan" card on the scan page |
| AI summary of differences | `summarizeDiff`: totals, new/gone items, ups and downs, unchanged count, position against expected stock, suggested restock action, and a caveat for detections still unverified |
| Export CSV / JSON | Buttons on the scan page and on each history row. The CSV has a summary section (item, count, expected, delta, status) followed by one row per object (id, item, instance, confidence, x, y, w, h, source, verified, corrected). The JSON holds the scan, detections, corrections, summary and flags. **Export diff JSON** on the Comparisons page |
| **Bonus: live camera mode** | Live Camera: **Device camera** or **Simulated walk: Aisle 2** (a long procedural aisle panned with hand shake). Detection runs every frame (~8 fps under SwiftShader). Optionally COCO-SSD runs every 4th frame |
| **Bonus: no double counting** | Camera motion is measured from the pixels (`trackShift`: coarse-to-fine grey-image block matching with a sub-pixel refinement). Boxes are mapped into a **world frame** by the accumulated offset, so `createTracker` matches them to existing tracks by IoU and centre distance in world space. Labels are majority-voted, and a track counts only after 3 hits. An item that scrolls out and back in is re-identified, not counted again. The side table compares **counted once** with **naive frame sum** and the ground truth. In the test sweep: 69 unique vs 69 actual, against 2,725 if every frame were added up. **Save as scan** turns the session into a mosaic scan that you can then correct, compare and export |

## Demo data
`scenes.js` draws procedural shelf photos with ground truth: Warehouse A Shelf 3 on Monday and Friday, plus the long aisle. On first boot the app seeds the Monday scan (verified), 9 taught products and expected stock, then scans Friday. That sets up planted differences to find:
- Paint can 3 vs 5 expected
- WD-40 excess
- a new untaught hammer (`Item A`, unexpected)
- Gloves/Screw box changes

## Files
- `index.html`, `style.css`: dark dashboard UI, 7 views, responsive (mobile check: no horizontal overflow at 390 px).
- `app.js`: views, canvas editor, corrections, history, compare, locations/products/settings, live mode.
- `engine.js`: detection, fusion, summary, diff, summaries, CSV/JSON, correction replay, motion estimation, tracker.
- `ai.js`: COCO-SSD loader (WebGL → CPU fallback, embedded weights on `file://`) and tiled inference.
- `store.js`: IndexedDB wrapper (scans, locations, products, settings).
- `scenes.js`: demo scenes and their ground truth.
- `tests/engine.test.js`: `node --test tests/engine.test.js`. The 12 tests cover:
  - geometry/NMS
  - the shelf detector finding every item exactly once on each scene
  - taught vs untaught naming, and fusion rules
  - stock flags
  - correction replay
  - scan diff and summary
  - CSV/JSON export
  - shift estimation
  - a live pan counting every item once
- `tests/headless_check.py`: full UI run (boot, flags, relabel/remove/add/move, IndexedDB persistence, exports, history, compare, search, live sweep, mobile). Use `--shots` to regenerate the screenshots and `--coco URL` to include the COCO path.
- `screenshots/`: 01 scan, 02 corrections, 03 history, 04 compare, 05 locations, 06 products, 07–09 live, 10 mobile.

## Honest limits
- The classical detector assumes shelf-like layouts (horizontal boards with items standing on them). For free-form scenes, COCO-SSD provides the boxes, but only for its 80 classes. Anything else has to be added by hand once and is then learned by appearance.
- The "AI summary" is deterministic and template-based, built from the structured diff. No LLM call is made. That keeps it grounded, and it would be easy to swap in an LLM prompt that is fed the same diff JSON.
- `parseCSV` exists in the engine, but there is no expected-stock CSV import in the UI yet. Expected quantities are edited on the Locations page.
