# Puzzle #170 — AI Website Critic

A self-hosted tool for web agencies. You paste a company's homepage URL. It loads the site in a real Chromium at desktop, tablet and phone sizes and takes 6 screenshots. It runs 80+ measured checks. An AI review panel studies the screenshots plus the measurements. The result is a scored, evidence-backed audit that you can send to the business owner: a PDF, a share link, a Notion page and/or a Google Sheets row, and an email.

Code: `solution/`. Zero npm dependencies. Needs Node 22 (`node:http`, `node:sqlite`, global `WebSocket` for CDP) and a Chromium binary.

```bash
cd solution
npm start                      # http://localhost:8170  (password: demo, set ADMIN_PASSWORD)
ANTHROPIC_API_KEY=sk-... npm start   # enables the Claude expert panel (claude-opus-5-5; CLAUDE_MODEL to change)
npm test                       # 27 tests: unit + critic + integrations + e2e (real server, real Chromium, fake Claude/Notion/Google/SMTP)
python3 tools/ui_check.py      # headless UI check against a running server (59 checks)
```

Env: `PORT`, `DATA_DIR`, `ADMIN_PASSWORD`, `SESSION_SECRET`, `PUBLIC_BASE_URL`, `CHROME_PATH`, `AUDIT_CONCURRENCY`, `DEMO_SITES=0`, `SEED=0`, `ALLOW_HOSTS`. The first start brings up 3 local demo company websites (ports 8270-8272) and seeds an audit of each.

## How it covers the brief

| Requirement | Implementation |
|---|---|
| Accept a URL | Dashboard URL bar plus the New Audit form (business type, owner email, AI/email/Notion/Sheets toggles). URL is normalised. **SSRF guard:** private, loopback and link-local addresses are rejected, and so is every sub-request and redirect the browser makes. |
| Capture screenshots | `lib/cdp.js` is a tiny CDP client (no Puppeteer). `lib/capture.js` takes 6 JPEGs: desktop hero, desktop full page, tablet hero, phone hero, phone full page, and phone menu opened (or the phone's 2nd screen). It also records every network response (bytes, type, compression, caching, protocol), the raw HTML headers, robots.txt and sitemap.xml. |
| Send screenshots to AI | `lib/critic.js` sends the 6 labelled image blocks, a fact sheet and every rubric check to Claude, using `output_config.format` JSON schema. |
| Review design, UX, mobile, accessibility, performance, trust, branding, CTAs | 10 categories: Design, UX/Usability, Mobile, Performance, SEO, Accessibility, Trust Signals, Content, CTA Effectiveness, Branding. Measured facts come from `lib/probe.js` (computed styles, contrast, tap targets, alt text, headings, CTAs, palette, logo, trust markers, Web Vitals, SEO tags, consent). `lib/rubric.js` turns them into checks: pass / warn / fail with evidence, weights and a fix. |
| ≥10 actionable improvements | Each one has a title, priority, impact, effort, problem, why it matters, recommendation and expected outcome, plus **evidence** (`check:<id>` or `<screenshot>: <visible element>`). Ranked by impact vs effort. The rule-based library also always yields ≥10 (tested on every demo site). |
| Score each category /10, overall score | Category score = the panel's score blended with the measured score. Categories that can be measured lean on the measurements; visual ones lean on the panel. Overall score = weighted mean using business-type template weights. Bands run Excellent → Poor. |
| Professional report | `lib/report.js` + own PDF writer `lib/pdf.js`: cover with score ring and category bars, screenshots, executive summary, category reviews, prioritised improvements, measured-checks appendix and methodology. There is also a standalone HTML version behind a tamper-proof HMAC share link `/r/<id>.<sig>` (noindex). |
| Save to Google Sheets or Notion | **Both.** Notion: finds database properties by type/name and writes the page plus report blocks. Google Sheets: service-account JWT (RS256) → token → header row written once, then rows appended, with formula-injection guarded. Retries with backoff (permanent errors stop early) and a "Test connection" button. |
| Email the owner automatically | The owner's address comes from mailto links and email text on the homepage (desktop and phone). If nothing usable is there, up to 2 linked contact pages are fetched (with the SSRF guard). Addresses are ranked so the site's own domain and role inboxes win. Own SMTP client (STARTTLS/465, AUTH, MIME with the PDF attached) or **outbox** mode (.eml saved, nothing leaves the server). Safeguards: an address that is not on the site's own domain is held for approval; do-not-contact list (email or @domain); cool-down per address; opt-out line; re-audits never auto-email. |

## The clue: the prompt

`lib/prompt.js` is the prompt sent to Claude (viewable in-app: Measured checks → "View the exact prompt", and on the Templates page). It sets up a **4-person panel** that must agree on one report:

1. Senior UX/UI designer (heuristics, hierarchy, WCAG).
2. CRO expert (LIFT model, 5-second test).
3. Technical SEO consultant (only uses measured numbers).
4. Web agency owner (business impact, impact-vs-effort, a report you'd send without embarrassment).

Rules the prompt enforces:

- Infer the business context first.
- **Evidence rule**: every weakness or fix cites a check id or a visible element in a named screenshot. Generic advice is banned.
- Never contradict the measurements, and never invent numbers.
- Propose actual copy, sizes, colours and placement.
- Be balanced (include strengths).
- Score against calibrated anchors.

Six business-type templates (general, local service, e-commerce, SaaS, hospitality, restaurant) add industry focus and category weights. "Auto" detects the type from page text.

After the answer comes back, **grounding** (`critic.js`) rejects items that cite unknown checks, contradict passed checks, or contain numbers that aren't in the facts. Near-duplicates are merged. If fewer than 5 grounded items survive, or the API fails, the rule-based critic writes the audit instead, and the UI says so.

## App (like the mock-up)

- **Dashboard**:
  - URL bar with Run New Audit.
  - Website Preview with desktop/tablet/phone toggle, thumbnails and a lightbox.
  - Overall score ring with band, plus 10 category tiles.
  - AI Audit Report: summary, then tabs for Top Improvements (priority filter, expandable details), Category review, Measured checks and Business context.
  - Delivery card (approve & send, retry).
  - Next Steps: download PDF, share with client, track improvements.
- **Sidebar**: Recent Audits with thumbnails and scores, plus engine status.
- **Live progress** over SSE while an audit runs (stage list + bar).
- **Other pages**:
  - History: search, status filter, PDF, re-audit, compare, delete, CSV.
  - Compare: before/after per category, fixed and new problems.
  - Reports: PDFs, every delivery, .eml download, approvals.
  - Templates: business types, editable email template, panel prompt.
  - Settings: agency/sender, SMTP/outbox, Notion, Sheets, AI, automatic re-audit days, do-not-contact list. Secrets are masked and kept on save.
- **Security**: login with an HttpOnly SameSite=Strict HMAC session, cross-site POSTs blocked, strict CSP, rate limits, and audits stay queued across restarts.

## Verification (this cycle)

- `npm test`: **27/27**, run 3 times. Covered:
  - Capture gives 6 real JPEGs.
  - The rubric finds the planted problems and strengths on the 3 demo sites.
  - The Claude path sends screenshots, panel prompt and schema; grounding rejects bad items; bad or ungrounded answers fall back to the rule-based critic.
  - Notion property mapping, Sheets JWT verified by a fake Google, and SMTP AUTH + attachment against a fake server.
  - PDF structure, SSRF guard, robots.txt, MIME, owner-email ranking.
  - Full e2e: Claude panel audit → Notion (503 then retried) + Sheets + email held for approval → approve → SMTP; share link plus tamper → 404; missing owner email → skipped → manual send; suppression; outbox; re-audit + compare; CSV; delete.
- `tools/ui_check.py`: **59/59 PASS, 0 JS errors.** Covered: login, mock-up layout, device toggle, lightbox, priority filter, expand, tabs, prompt modal, PDF download, share email, public link, running a real audit through the UI with SSE progress, compare, history search/filter/delete, reports .eml, templates save, settings save-defaults/persist/validation, Notion test message, do-not-contact, and a 390px phone layout.
- Real-world run: auditing `https://www.python.org` (no AI key) worked: 6 screenshots, 84 checks, score 8.0 "Good", 12 evidence-backed improvements.

Fixed this cycle:

- A Notion database pasted as a URL with a non-hex id was rejected.
- The delivery API returned `result` as a JSON string.
- A Node keep-alive race caused intermittent `fetch failed` in tests.
- The history table overflowed on phones.
- Lower-case brand names ("python's website") were not capitalised.

## Limits

- Live Claude, Notion, Google Sheets and SMTP were tested only against local fakes that implement each API contract (no credentials on this VM). The request formats follow the public APIs.
- Performance numbers come from one lab load in headless Chromium, not real-user (CrUX) data.
- The owner email is only what the website publishes. With no address found, the email is skipped and you can enter one manually.
- Only the homepage is audited, plus robots.txt, the sitemap and up to 2 contact pages used for email discovery.
