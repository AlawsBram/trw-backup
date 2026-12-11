# Puzzle #186: Smart Document Scanner (Python, fully local)

**Status: DONE.** 24 unit/integration tests pass. The headless browser check passes 28/28 with 0 JS errors.
Bench on the 6 sample photos: corners found within **1.2 px** (worst case). OCR word recall goes from
**30.7 %** on the raw photo to **95.9 %** on the scanned page.

Code: `solution/` (package `docscan`). Screenshots: `solution/screenshots/`.

## Run it

```bash
cd solution
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m docscan samples                 # (re)generate demo photos + a recorded "webcam" video
.venv/bin/python -m docscan serve                   # web UI -> http://127.0.0.1:8765  (recommended)
.venv/bin/python -m docscan scan samples/0*.jpg --pdf --steps   # batch: prints text in the terminal
.venv/bin/python -m docscan camera --source 0 --pages 3         # terminal webcam, auto-captures steady pages
.venv/bin/python -m docscan window --camera 0       # OpenCV desktop window with keyboard controls
.venv/bin/python -m docscan bench                   # raw photo vs scanned page: OCR word recall
.venv/bin/python -m unittest tests.test_docscan     # 24 tests (~70 s)
```

Output goes to a session folder (default `output/session/`): `originals/`, `pages/page_NN.png`,
`text/page_NN.txt`, `document.txt`, `document.pdf`, `session.json`. When the app restarts it reloads the session.

## Pipeline (follows the clue: contour → order corners → warp → then OCR)

| Step | File | How |
|---|---|---|
| Input | `camera.py`, `server.py`, `cli.py` | Image upload or drag-drop, `cv2.VideoCapture` for webcam index / video file / stream URL. A background thread detects the page on every frame. Auto-capture fires once the page has been held still, and the page has to leave or move before it can fire again, so there are no duplicates. |
| Edge + contour detection | `detect.py` | Three candidate maps: (1) Canny on a text-erased grey image (a morphological close removes the print), (2) Otsu brightness, (3) "whiteness" = V−S, which finds paper on light tables. Each contour is reduced to a 4-gon (approxPolyDP, then approxPolyN on the hull). Candidates are scored by edge support, fill, size and corner angles, then refined to sub-pixel corners. If no page is found, it falls back to the whole frame. |
| Order 4 corners | `geometry.py:order_points` | TL/TR/BR/BL, robust to any input order and to 45° rotation (tested). |
| Perspective + crop | `geometry.py`, `scanner.py` | Recovers the **true aspect ratio** from the projective geometry (Zhang's method / focal estimate) and snaps it to A4/Letter/Legal. Then `warpPerspective`, with small pages upsampled so OCR sees about 20 px x-heights, and a border trim. |
| Clean | `enhance.py` | Illumination normalisation: estimate the paper background (close + median), then divide it out. This removes shadows and gradients. Modes: **original / color / gray** (CLAHE stretch, best for OCR) / **B&W** (adaptive threshold + speck removal). |
| Rotate | `geometry.rotate90`, `scanner.suggest_rotation` | Manual rotation 90° left/right. **Auto-upright** first compares row and column ink-profile variance, then OCR-probes the two remaining candidates. |
| OCR | `ocr.py` | RapidOCR (PP-OCRv4 ONNX models shipped inside the pip wheel, run on the CPU, no network). `layout()` rebuilds lines **and paragraphs** from the boxes using reading order and the vertical gaps between lines. Optional Tesseract engine if it is installed. |
| Output | `session.py`, `pdf.py` | Clean PNG per page, `.txt` per page plus `document.txt`, text printed in the terminal. The **searchable multi-page PDF** comes from a hand-written PDF writer: JPEG pages, or 1-bit Flate for B&W, with an invisible OCR text layer. |

## Interfaces

- **Web UI** (`web/`, served by a stdlib `http.server`): detected outline with draggable corners and a magnifier loupe
  (dragging switches to manual corners), Re-detect / Use whole image, mode toggle, rotate, auto-upright, extract text
  with confidence, copy and .txt download, multi-page strip (drag to reorder, remove, draft vs added), PDF title,
  export links, live webcam stream with FPS, a steadiness bar and auto-capture, a 6-step progress header, keyboard
  shortcuts (O W Space A D U Enter S P T C 1-4 ←/→), and a mobile layout.
- **CLI**: batch scan. Prints each page's text with its confidence and can write a "steps" strip image
  (capture | detected | corrected | enhanced).
- **Desktop window** (OpenCV HighGUI): live pane + scan pane, same keys.

## Verification (this cycle)

- `unittest`: 24 pass. The tests cover corner ordering, A4 aspect under strong perspective, corners within 3 px on
  all samples, no-document fallback, detection speed, B&W binary, shadow removal, lines/paragraphs, word recall,
  searchable PDF round-trip (pypdf reads the text back), auto-upright, multi-page session + reload, manual corners,
  the recorded webcam auto-capturing exactly once, a bad camera source, and the HTTP API flow and errors.
- `tools/ui_check.py` (Playwright, real server): 28/28 PASS, 0 JS errors. It runs upload → detect → corner drag →
  modes → rotate → OCR → add → demo pages → reorder → remove → PDF download (4 `/Page`) → PNG download →
  live webcam auto-capture + Space → mobile 390 px with no overflow → clear.
- Fixed this cycle: **Save Image downloaded a JPEG**, because `parse_qs` drops bare flags like `?png` and
  `?inline` (this also broke the PDF "view" link). Fixed with `keep_blank_values=True` and added a regression test.
  The scan panel header no longer clips the "Original" mode button. The UI check now blurs a focused button
  before keyboard shortcuts and uses the recorded video as the camera source.

## Limits (honest)

- This VM has no physical webcam. The live path is verified with `samples/webcam_demo.avi`, which goes through the
  same `cv2.VideoCapture` code. The demo photos are synthetic renders with known corners and text, so they can be
  measured. Real photos were not benchmarked.
- OCR still makes character-level slips on small print (e.g. "leam", "Strlngs"). Word recall is 92–100 % per page.
- The OpenCV desktop window mode imports cleanly, but it was not run here because there is no display.
