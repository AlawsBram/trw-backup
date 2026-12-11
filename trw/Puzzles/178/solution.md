# Puzzle #178: ReplayLab, a session replay tool built on structured events (no video)

**Location:** `solution/`. Zero dependencies, Node ≥ 22.5 (`node:http` + `node:sqlite`). Supabase is optional.

```bash
cd solution && npm start          # http://localhost:8178/app/  (dashboard)   ·   http://localhost:8178/site/  (sample site "Lumio")
npm test                          # 16 tests (core, e2e over a real server, store contract on sqlite)
# optional Supabase: tools/pg-local.sh start  -> export the printed SUPABASE_* vars -> npm test (19) / npm start
python3 tools/ui_check.py [url]   # headless Playwright check, 37 checks
python3 tools/visitors.py [url]   # drive real headless visitors (personas) through the site to record sessions
```
On first start the server loads 12 demo sessions (`data/demo-sessions.json`). Real headless Chromium visitors recorded these through the real recorder. None of the data is synthesised.

## How it works
| Part | File | What it does |
|---|---|---|
| Sample website | `site/*.html`, `site/site.js` | "Lumio" SaaS site: Home (hero, tour button, features, testimonials, FAQ accordion), Features (tabs), Pricing (monthly/yearly toggle, plans, compare table, coupon field, billing FAQ), Sign-up (name/email/company/password/card fields with validation). It includes planted UX traps for testing: a "Watch the tour" button that does nothing, a coupon "Apply" button with no feedback, and a whitepaper link that only looks clickable. |
| Recorder | `public/rec.js` (~12.9 KB unminified) | Records structured events only: `nav` (with section map), throttled `mv`/`scr`, `clk` (selector, safe label, interactive?), `nofx` (click with no visible effect: no DOM mutation, navigation or focus change within the window), `inp` (text fields store **only their length**; select/checkbox values are kept), `fc`, `sub` (ok / error count), `sec` (dwell per `[data-section]` via IntersectionObserver), `vis`, `rsz`, `end`. Every event has a timestamp and a per-session sequence number `q`. Passive listeners; batches go out every 3 s or 40 events, with `sendBeacon` on pagehide. The anonymous session ID is a random ID in sessionStorage (no cookies) and rotates after 30 minutes idle. It honours GPC/DNT, stays off inside the replay iframe, and exposes `window.__rl.stats` for overhead checks. |
| Privacy | `lib/core.js` `scrubEvent`, `isSensitiveField` | Password, payment, ID and OTP fields (detected by name, id, label or `autocomplete` `cc-*`/`*-password`) are recorded as "edited" with **no length and no value**. `[data-rr-block]` subtrees record no text. Emails and long digit runs are redacted from labels. The **server scrubs every event again** against a field whitelist, so a modified recorder cannot store raw values. Settings cover pausing recording, sampling %, excluded paths, retention purge and the event cap per session. |
| Store | `lib/store-sqlite.js`, `lib/store-supabase.js`, `supabase/schema.sql` | Both drivers share the same async API. Ingest is idempotent on `(session, q)` with exact counters even under concurrent batches. Supabase runs through `rr_*` plpgsql RPCs called via PostgREST with the service key, with RLS on and no policies. |
| Analysis | `lib/core.js` `analyze` / `summarize` | **Rage clicks**: ≥3 clicks within 700 ms gaps inside a 40 px radius. **Repeated clicks**: the same element within 4 s. **Dead clicks**: `nofx`, flagged when the element *looks* interactive. Also detects scroll thrash (up/down flips), long pauses, section dwell times, per-visit max scroll and the **section where scrolling stopped**, engagement drops, form abandonment (last field touched), conversion and a 0–10 frustration score. The summary and **usability suggestions** are grounded templates that only use measured facts. |
| AI summary (optional) | `lib/llm.js` | Runs only if `ANTHROPIC_API_KEY` is set **and** Settings → AI = Claude. It sends only derived facts (pages, counts, findings with element labels), never raw events or values, uses a structured-output schema, and falls back to the local summary on any error. **I did not test it live (no key).** |
| Player | `public/player.js` | Rebuilds the journey; there is no video. It loads the recorded page live in an iframe (`?rr=replay`: recorder off, navigation and submit suppressed), sized to the visitor's viewport and scaled to fit. During playback it eases scroll between samples, interpolates a **visible cursor**, re-dispatches recorded clicks (so tabs, accordions and toggles rebuild their state), writes masked placeholders back into inputs (sensitive fields show `[protected]`), draws click ripples (red for rage clicks, grey for dead clicks) with tags, and follows page navigation. Seeking reloads the visit and fast-applies events up to the target time. |
| Dashboard | `public/app.js`, `style.css` | **Dashboard**: KPIs, recent sessions, top problems, load-demo. **Sessions**: searchable, filterable list (device, rage/dead/converted/abandoned) with pagination; replay with play/pause, ±10 s, restart, speed 0.5–8×, skip idle, fullscreen; a scrubber with coloured event markers; position/duration display; header with **duration + event count**, pages and frustration score; an **event stream** with filters (All/Clicks/Scroll/Input/Navigation/Issues) where clicking a row seeks the replay; the **AI summary** with observations and suggestions; behaviour insights; an event histogram; a Markdown report download; delete. **Heatmaps**: click heatmap over the live page plus scroll-reach bands. **Analytics**: where visitors stop scrolling, per section and per page. **Settings**. Light/dark theme, mobile layout. |

## Verification (2026-12-11)
- `npm test`: **16/16** on sqlite and **19/19** with the Supabase driver against a real Postgres 17 + PostgREST (`tools/pg-local.sh`). The tests cover scrubbing, detection rules, player timeline maths, the demo sessions being detected as designed with no secrets stored, ingest validation and idempotency, privacy controls (DNT/GPC, paused, sampling, excluded paths), purge and path traversal.
- `tools/ui_check.py`: **37/37 PASS, 0 JS errors** on both sqlite and Supabase. Highlights:
  - A real visitor types a name, password and card number, and none of the values are stored.
  - Recorder handler cost: p50 0.00 ms, p95 0.40 ms. The script is 12.9 KB.
  - During replay the cursor moves, scrolling and Home → Pricing navigation are recreated, and rage and dead clicks are highlighted.
  - Pause, restart, speed and seek-from-stream all work.
  - The summary and suggestions render, the report downloads, other sessions can be selected and replayed, and the heatmaps and scroll-stop analytics render.
  - Mobile has no overflow (390 px).
- Fixed this cycle: `ui_check` picked the first rage session, which on a shared Postgres was a synthetic store-test session with no scrolling or navigation. It now picks a recorded multi-page journey.

Screenshots: `solution/screenshots/{dashboard,replay,heatmap,analytics,mobile}.png`.

## Limits
- The replay loads the *current* page, not a DOM snapshot, so if the page changes after a session was recorded, the replay can drift. This is a deliberate trade-off for privacy and size.
- The Claude summary path was not tested against the live API. The Supabase driver was tested against local Postgres + PostgREST, not a hosted project.
