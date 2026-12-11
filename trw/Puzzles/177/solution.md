# Puzzle #177 — AI Website Inspector (Chrome extension)

**Status: DONE.** This is a working Manifest V3 Chrome extension (`solution/extension/`, plain JS, no build step). It audits the **live DOM of whatever page you are on**. It draws a dashed highlight and a numbered marker beside each problem on the page and lists all findings in Chrome's side panel. From there you can preview suggested fixes on the real page, accept or reject each one, compare the page before and after, and export a client-ready report. Every change is held in memory and can be undone: Undo All, closing the panel or reloading the page brings back the exact original page.

> Clue check: there is no dashboard of fake data. The demo site in `solution/site/` exists only so the end-to-end test has known problems to look for. The same test also scans **example.com, python.org and a Wikipedia article live**.

## Install / use
1. Go to `chrome://extensions`, turn on Developer mode, click **Load unpacked** and pick `solution/extension`.
2. On any website, click the toolbar icon or press **Alt+Shift+I**. The side panel opens and scans the active tab straight away. Opening the panel counts as activating the extension; scripts are injected only at that point via `chrome.scripting`, with no always-on content script.
3. Optional AI: in **Settings**, paste an Anthropic API key. Then use **✦ Enhance with Claude**, or turn on auto-enhance after each scan.

Demo site: `npm run site` serves it on http://127.0.0.1:8177/. Tests: `npm test` (unit tests) and `npm run e2e` (the real extension in Chromium).

## How it meets each requirement
| Requirement | Implementation |
|---|---|
| Working Chrome extension, activate on any site | MV3 `manifest.json`, `sidePanel` with `openPanelOnActionClick`, keyboard command. Chrome-internal pages and the Web Store are refused with a message. |
| Scan live structure + visible content | `content/audit.js` reads the real DOM: computed styles, geometry and visibility (display, visibility, opacity, `hidden`, `aria-hidden`, zero size), accessible names, the heading outline and visible text. |
| Missing headings, alt text, labels, metadata, broken links | Rules for missing/multiple H1, skipped levels, **"looks like a heading but isn't"** (≥26px bold text that is not a heading), img alt missing or a file name, form fields without a label or with placeholder only, title/description/canonical/OG/robots-noindex/lang/viewport. **Broken links** are found with real HEAD→GET requests from the panel (host permissions avoid CORS; 6 in parallel, 9 s timeout, cap set in Settings). Also flags `href="#"`/`javascript:` links and in-page anchors that point nowhere. |
| Unclear buttons / links | Lists of vague wording ("click here", "read more", "Submit", …) plus icon-only controls with no accessible name. |
| Weak CTAs, confusing sections | Button-like links and buttons are given a CTA strength score (action verb + benefit + length). Also: no CTA above the fold, 3 or more competing primary buttons in one section, forms with more than 7 fields, sections of 40+ words with no heading, buzzword-heavy copy, paragraphs over 120 words, low Flesch reading ease, placeholder/lorem text, clickable divs that can't be reached by keyboard, tiny tap targets, sideways scrolling, **WCAG contrast** (the effective background is computed by blending the ancestor layers). |
| Highlight on the live page + numbered markers | The overlay is a shadow-DOM layer, so the page's CSS can't affect it and it can't affect the page. It has a dashed box per severity and a numbered marker beside each element. Markers avoid overlapping each other and follow scroll and resize. Fixed items turn green with a "Preview" or "✓ Accepted" tag. |
| Side panel with grouped findings | Tabs: Overview, Issues, AI Suggestions, Report, Settings, following the mock-up (score ring, score breakdown, category chips All/Accessibility/SEO/UX/Content/Conversion with counts, list with severity pills). The Issues tab adds search, a severity filter and sorting. |
| Click a finding → scroll to the element | `scrollIntoView` (smooth, centred), a pulsing marker, and the issue card opens beside the element. It also works the other way: clicking a marker on the page selects the finding in the panel. |
| AI explains why + suggests an improvement | Every finding has a "Why it matters" and a "Suggestion" with a ready-to-use replacement value. **Built-in analyst** (offline): explanations from a catalogue plus element-specific facts (contrast ratio, CTA score, word count, HTTP status). Replacements are built from the page's own content: H1 + brand for the title, intro paragraph for the meta description, nearest heading for link text, form fields for button text, file name/caption for alt text, keywords for section headings, the nearest passing colour for contrast. **Claude** (`lib/ai.js`, the user's own key): `claude-opus-5-5`, structured JSON output, effort `low`, `fallbacks: "default"`. It sends only derived facts (URL, title, outline, a 2,500-character text sample, the findings) and returns a page-specific why/suggestion/replacement per issue plus an executive summary. Each replacement is checked against its fix type (heading 1-6, hex colour, non-empty text) before use. Refusal, max_tokens, 401, 429 and other errors are shown as readable messages. |
| Preview text changes on the page | Preview Fix works from the panel or from the card on the page. Fixes it can apply: text (changes text nodes only, so icons survive), attributes (alt, aria-label, value, `<html lang>`), heading semantics (`role=heading aria-level`), contrast colour (inline style), `<title>`, meta description/viewport, canonical, and an inserted section heading. Suggestions can be edited in a textarea before previewing. **Apply on Page** previews every selected suggestion at once. |
| Accept / reject individual suggestions | Preview → Accept / Reject / Undo, plus Ignore (counted as a false positive and left out of the score) and Reopen. Also: select all/none, accept all previews, Undo All. |
| Overall score | Each category = 100·e^(−penalty/100). Penalties: high 12, medium 6, low 3; each extra instance of the same rule costs half, capped at 2.5× per rule. Overall is a weighted mean (A11y 25%, SEO 20%, UX 20%, Content 15%, Conversion 20%). The score updates live as you ignore issues. |
| Compare before/after | **Compare** runs the audit again on the *modified* live page and matches findings by rule + selector. It shows before → after per category, how many issues were resolved and any new issues the changes **introduced**. It also takes two `captureVisibleTab` screenshots of the same spot (original page vs changed page, overlay hidden) and shows them in a drag slider. |
| Client-ready report | **PDF** built by the extension's own PDF writer: cover with score and category bars, summary boxes, executive summary (Claude's if available), a before/after table with the exact text changes and **both screenshots**, then every finding grouped by category with element, why, recommendation, proposed text and status, plus page numbers. Also a self-contained **HTML** report (printable, screenshots embedded), **CSV** (one row per finding, protected against spreadsheet-formula injection) and **Copy** (Markdown to the clipboard). |
| Never permanently modify the site | Every change records its own undo (original text-node data, the attribute value from the scan, inserted nodes tagged `data-wi-temp`). Undo All, closing the panel (the content script tears down when the port disconnects) or reloading restores the page. Nothing is written to the site or its storage. The e2e test checks the restored DOM is **byte-identical** to the original. |

## Files
- `extension/manifest.json`, `background.js`: MV3 setup and side-panel behaviour.
- `extension/lib/rules.js`: rule catalogue, text heuristics, WCAG colour maths, local suggestion engine, scoring. Pure UMD, so it is shared by the page, the panel and Node.
- `extension/content/audit.js`: the live DOM audit (read-only).
- `extension/content/content.js`: state owner in the page; shadow-DOM overlay, markers and cards; reversible fixes; compare; screenshot staging; teardown.
- `extension/panel/*`: side panel UI, link checker, Claude calls, screenshots, exports.
- `extension/lib/ai.js`, `report.js`, `pdf.js`: Claude request/response handling, report formats, dependency-free PDF writer (adapted from #179).
- `site/`: "BrightGrowth" demo agency page with planted problems (modelled on the puzzle image).
- `tests/unit.test.js`: 10 node tests (contrast maths, heuristics, suggestions, scoring, Claude request shape and response validation, error mapping, CSV/HTML escaping, PDF xref validity and JPEG embedding).
- `tools/ext_check.py`: Playwright end-to-end test of the real unpacked extension. `tools/serve.py`: demo site server plus a fake `/v1/messages` endpoint.
- `screenshots/`: page with markers, issue card, panel overview/compare/AI/light theme, real-site scans, `sample-report.pdf`.

## Verification (2026-12-11)
- `npm test`: **10/10 pass**.
- `python3 tools/ext_check.py` (Chromium 1255 with `--load-extension`, panel opened as `panel.html?tab=<id>` in its own window): **46/46 pass**, with 0 JS errors in the panel and pages. What it covers:
  - On the demo page the scan finds all 26 planted rule types across all 5 groups. Broken links are found by real requests (404s plus an unresolvable domain) and working links are not flagged. "Book a Free Strategy Call" is correctly *not* flagged as a weak CTA.
  - A marker is drawn for every element finding (52/52) and the numbers match the panel.
  - Clicking a finding scrolls the page to it (scrollY 1609) and opens the card. Clicking a marker selects the finding in the panel.
  - Preview, Reject, edited Accept, and on-page-card Accept all change the real element. Apply on Page previews 33 fixes, and the DOM checks confirm title/meta/lang/alt/contrast/label/inserted heading.
  - Compare raises the score **63 → 84**, resolves 31 issues and introduces 0 new ones. The two screenshots differ.
  - PDF (about 205 KB with 2 images, valid xref), CSV, HTML and Markdown exports all checked.
  - Claude path against the fake endpoint: request uses model/`json_schema`/browser-access header/fallbacks; AI text is merged in and the AI replacement becomes the preview value. A bad key shows "Invalid API key".
  - **Undo All and closing the panel both give a byte-identical original DOM**, and reload is clean.
  - The panel does not scroll sideways at 340 px.
  - Real sites, live:

    | Site | Score | Findings | Scan time |
    |---|---|---|---|
    | example.com | 91 | 9 | 11 ms |
    | python.org | 87 | 43 (24 low-contrast, 6 dead `#` links, 4 weak CTAs) | 116 ms |
    | en.wikipedia.org/wiki/Web_accessibility | 91 | 7 (no viewport meta on desktop Wikipedia) | 35 ms |

    Preview-all followed by close removes the overlay on each.

Bug fixed during verification: 2 of 5 early runs left an empty `style=""` on the eyebrow after Undo All. Undo now restores the attribute value recorded at scan time ("first touch wins") instead of the value just before the latest re-apply. After that change, 4 consecutive runs were byte-identical. A separate trap that is not an extension bug: Playwright's `page.screenshot()` writes `style` on `<input>`s while hiding the caret, so the tests pass `caret='initial'`.

## Limits / honest notes
- **Claude was not called for real**: there is no API key on this VM. The request and response code is tested against a fake endpoint that matches the documented Messages API shape, and against unit tests. The "AI" without a key is the built-in analyst, which uses rules and templates filled from the page's own content. The panel labels it as such.
- Chrome won't let automation click the toolbar button, so the e2e test opens the same `panel.html` bound to a tab (`?tab=`). The side-panel tab tracking (`tabs.onActivated`) was not covered by the automated run.
- Single-page view: the scan covers the current page and viewport layout. Content that only appears on interaction (closed menus, modals) is skipped because it is hidden. It is not a site crawler.
- Heuristics can produce false positives (e.g. contrast over complex backgrounds is skipped, and decorative large text may be flagged as a fake heading). Ignore exists for this and is left out of the score.
- Links are checked from the browser without cookies. Sites that block bots may answer 403/429/999; these are treated as "reachable", not broken.
