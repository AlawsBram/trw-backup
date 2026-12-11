# RedactAI — AI Document Redaction Tool

A local web app that finds private information in a PDF and **removes** it, not just covers it.

```bash
./run.sh                      # makes a venv, installs PyMuPDF, serves http://127.0.0.1:8190
.venv/bin/python -m unittest discover -s tests -v    # 22 tests
```

Click **or load the sample contract** to try it without a file. The sample has traps built in: text under a drawn
black box, white text, invisible (render-mode-3) text, an author in the metadata and XMP, a sticky note, an attached
file and bookmarks that name people.

## How it works

| Stage | What happens |
|---|---|
| Upload | The PDF is written to a private temp dir (`/tmp/redactai-*/doc-*`, mode 700). Non-PDFs, password-protected files and files over 50 MB or 500 pages are rejected. |
| Extract | `textmap.PageText` keeps a box for **every character**, so any match maps back to exact rectangles, one per line it touches. |
| Detect (code) | Regex plus validators: email, phone, IBAN (mod-97), card (Luhn), UK sort code/account number with a nearby label, NI, SSN, passport, DOB vs. other dates, money, postcodes, IP, VAT, case numbers, credentials. |
| Detect (AI) | A local feature-scored entity model (a logistic over hand-set weights, not a trained network): names (first-name/surname lists, titles, cue words, stop-word and company-suffix penalties), organisations, multi-line addresses, labelled IDs, and a sentence classifier for confidential, legal and health clauses. **Optional Claude pass** (`claude-opus-5-5`, structured JSON output). It is off by default, needs credentials, and is never used for confidential documents. |
| Detect (traps) | Text whose glyphs sit under an opaque dark box, invisible text, white text, tiny text and text outside the page. These are auto-approved because a "censor bar" tool would leak them. |
| Merge | Overlapping findings are merged and their confidences combined (noisy-OR), so you get, e.g., `ai+code 98%`. Each item gets a category, a confidence and the reasons behind it. Items at or above the threshold (90% by default) of an auto-approvable type start out approved; the rest are pending. |
| Review | Approve, reject or reset items one at a time or in bulk. Change an item's category. Draw a rectangle, draw freehand, or select text. Search with plain text or regex (whole word / match case, presets) and **Redact all** matches. |
| Preview | *Before*: the server renders the page as a PNG. For confidential documents every detection is really removed and colour-filled before rendering. *After*: the server applies the approved redactions to a copy and renders that. |
| Export | MuPDF's redaction engine **deletes the glyphs** from the content stream, blanks image pixels and removes covered vector art. Then `scrub()` removes metadata, XMP, attachments, annotations, links, JavaScript, form fields, thumbnails and hidden text. Bookmarks are removed, fonts are subset, and the file is rewritten from scratch with `garbage=4`, so it has one revision. Optional: rasterise the pages so no text layer remains. |
| Verify | The exported bytes are reopened and checked: no text left inside any approved rectangle; a select-all/copy check that the extracted text contains none of the approved values; a scan of the raw decompressed objects; no text under boxes and no invisible text; empty metadata; no attachments, annotations, links, scripts or bookmarks; a single `%%EOF`. **If any check fails, the export is refused.** |
| Clean-up | The download link works once, and the export file is wiped once it has been sent. By default the original is wiped after the download too. Originals are also wiped on Delete, after 15 idle minutes (`REDACT_TTL`), and on server exit or SIGTERM. Temp dirs left by a crashed run are removed at the next start. |

**Confidential mode:** the browser never receives the original document. Detection values are masked as
`Email ••••• (20 chars)`, search snippets are masked, the "before" view is rendered from a copy with every detection
removed, `/api/doc/<id>/original` returns 403, and the Claude pass is disabled.

The **audit log** records uploads, scans, approvals, rejections, manual redactions, exports and deletions, with UTC
timestamps and the actor. Values appear only as salted SHA-256 prefixes. The log can be downloaded as a PDF report, or as JSON from
`/api/doc/<id>/audit.json`.

## Why PyMuPDF 1.26.5 (pinned)

PyMuPDF 2.2 (MuPDF 1.28.6) has a bug in redaction. After glyphs are removed, the text that follows on the same line
moves left by one glyph width, so it can end up under the black box. 1.26.5 does not have this bug.
`test_layout_of_remaining_text_unchanged` checks for it.
