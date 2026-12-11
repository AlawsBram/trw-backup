# Puzzle #190 — AI Document Redaction Tool: RedactAI

**Status: DONE.** The app is in `solution/`. Run it with `solution/run.sh` and open http://127.0.0.1:8190.
**Stack:** Python 3.12 standard-library HTTP server + PyMuPDF 1.26.5 (pinned) + a vanilla JS front-end with no CDN. The `anthropic` SDK is optional.

The clue says: *"If I can open your exported PDF, press Ctrl+A, copy it, and discover the supposedly hidden
information underneath, you have built a censor bar."* The redaction here is done with MuPDF's redaction engine, which
deletes the glyphs from the page content stream, blanks image pixels and removes covered vector art. Only after that is
the box painted. Then every export is reopened and verified. The verifier runs a select-all/copy check that extracts
the full text, scans the raw decompressed objects, and looks for hidden text. **If any check fails, the export is
refused.** A test draws black rectangles over the sample (the classic fake) and confirms the verifier rejects it.

## Requirements → implementation

| Requirement | Where / how |
|---|---|
| Upload PDF | Upload button or drag-and-drop → `POST /api/upload`. Checks for a PDF signature, password protection, 50 MB and 500 pages. |
| Extract text and keep its position | `redactor/textmap.py` keeps a box per character; a match becomes one rectangle per line it touches. |
| Detect names, addresses, emails, phones, DOB, account numbers, IDs | `redactor/detect.py`: `rule_matches` (code) + `ai_matches` (local model) + `find_traps`. |
| Code **and** AI | Code: regex plus validators (IBAN mod-97, Luhn, NI prefixes, label windows). AI: a local entity model that scores names, organisations, addresses and labelled IDs with a logistic over hand-set weights, plus a sentence classifier for confidential, legal and health clauses. Optional **Claude** pass (`redactor/llm.py`, `claude-opus-5-5`, JSON-schema structured output). Results are merged per span with noisy-OR confidence; sources are shown as `ai+code`. |
| Highlight every item on the document | Coloured boxes on the Before view (dashed = pending, solid = approved, dotted = rejected), and margin tags joined to each box by a line showing label and %. |
| Confidence score | Every item has `conf` plus a list of reasons (e.g. "local NER: title, known first name"). |
| Approve / reject / add manually | Per-item ✓ / ✕ (click again to reset), bulk select, double-click a box, keyboard J/K/A/R. |
| Select whole areas | **Draw Rectangle** (also removes image pixels), **Draw Freehand** (brush strokes), **Select Text** (snaps to the characters). |
| Categories | Personal Information, Financial, Confidential, Legal, Custom. You can filter by category in the sidebar, change an item's category, and choose the category for new redactions. |
| Before/after preview | After = the server applies the approved redactions to a copy and renders it, so it shows the real result. The two viewers scroll together and share page and zoom controls. |
| Remove approved information permanently | `redact.apply_to_doc` uses `apply_redactions(text=REMOVE, images=PIXELS, graphics=REMOVE_IF_COVERED)`. |
| Hidden text cannot be copied | Hidden-text traps are auto-approved, and `scrub(hidden_text=True)`, a rewrite with `garbage=4` and the `copy`/`raw`/`hidden` checks back this up. An optional rasterised export leaves no text layer at all. |
| Remove sensitive metadata | Info dict and XMP cleared, plus attachments, annotations, links, JavaScript, form fields, thumbnails and bookmarks. Fonts are subset. The output has a single revision. |
| Search for more to remove | Plain text or regex, whole word, match case, presets → result list with masked snippets → **Redact all N**. |
| Audit log | Every action is logged with a UTC time and actor. Values are stored only as salted SHA-256 prefixes. Downloadable as a PDF report or JSON. |
| AI summary without exposing values | Built only from counts, types and pages, with a risk level. The optional Claude rewrite receives aggregates only. |
| Export sanitised PDF | `Redacted_<name>.pdf` through a single-use download token. A dialog shows the SHA-256 and all 7 checks. |
| Never send the original to the frontend when confidential | No endpoint ever serves the original (`/original` returns 403). In confidential mode, values in JSON and search snippets are masked, and the Before image is rendered from a copy with every detection removed. The Claude pass is disabled. |
| Delete temp files automatically | The export file is wiped after it is sent. By default the original is wiped after download. Also wiped on Delete, after 15 idle minutes, and on exit or SIGTERM. Leftovers from a crashed run are removed at the next start. Files are overwritten with zeros before unlinking. |

## Verification (done this cycle)

- **22 unit/integration tests pass** (`.venv/bin/python -m unittest discover -s tests`). They cover:
  - detection of 16 expected PII items (15 types) on the sample, and no false names such as "Both Parties" or "High Court"
  - the 3 hidden-text traps
  - the select-all/copy check finds nothing approved; rejected items are kept
  - censor-bar text is really gone, including from the raw bytes
  - metadata, XMP, attachments, annotations and bookmarks are removed, and the file has one `%%EOF`
  - **a fake black-box redaction fails verification**
  - text after a redaction does not move
  - area redaction removes text and image pixels
  - text-select, search and freehand
  - rasterised, labelled and white-out exports
  - an unapproved hidden trap blocks the export
  - the Claude adapter, using a fake client, places each entity at the exact substring
  - confidential mode never calls the LLM
  - HTTP flow: confidential JSON contains no values, `/original` returns 403, snippets are masked, the download works once, the temp dir is gone after download, edits return 410 after the original is destroyed, the audit PDF contains no values, DELETE works
  - non-PDF uploads are rejected
  - the idle-TTL sweep
- **Headless Chromium: 13/13 pass, 0 JS errors.** It loads the sample, checks highlights and tags, approves an item, uses search → Redact all, the rectangle, freehand and select-text tools, then exports. The downloaded PDF has no "Walsh" and no "john.smith" and still contains the body text. The original is destroyed after download. Confidential mode shows no values in the DOM. At 390 px mobile width there is no horizontal overflow.
- Screenshots are in `solution/screenshots/`: review, tools, hidden traps, export dialog with all checks, after export, confidential, mobile.

## Notes and limits

- **Found and avoided a MuPDF bug.** In PyMuPDF 2.2 / MuPDF 1.28.6, `apply_redactions` makes the text after a removed run on the same line move left by one glyph width (`[(AAAA )-2000(CCCC)]` where 2667 is correct). It is a layout bug, not a data leak, but the following glyphs end up under the box. Pinned to 1.26.5; a regression test covers it.
- The "AI" layer that always runs is a local feature-scored entity model (hand-set logistic weights, name lists, cue words). It is not a trained network. Claude adds a second opinion when enabled and credentials exist (`ant auth login` or `ANTHROPIC_API_KEY`). **The live Claude call was not run here** because there are no credentials on this VM; only the request shape and the substring matching were tested.
- There is no OCR. Scanned pages without a text layer are flagged with a warning; use area redaction or rasterised export for them.
- Name detection is tuned for English and UK/US documents. Anything uncertain stays pending for a person to review.
