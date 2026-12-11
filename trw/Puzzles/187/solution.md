# Puzzle #187 — Call Queue view for a cold-calling tracker

**Status: DONE.** The app is in `solution/`.

- **Run it:** `cd solution && node server.js` (Node 22.5+). There is nothing to install: it uses the built-in `node:sqlite`. Then open `http://localhost:8187/`. On first start the server seeds 320 demo leads.
- **No server?** Open `solution/public/index.html` directly (file://). It runs the same two layers against a localStorage copy of the demo data.
- **Tests:** `node --test tests/core.test.js tests/server.test.js` (10 tests). The browser check is `python3 tools/headless_check.py` (Playwright), 27/27 PASS with 0 JS errors. That covers desktop and mobile, the live API and SSE, and draining all 103 due leads to the caught-up screen. A separate run checked file:// mode: the badge drops when a lead is worked and the change persists after a reload.

## The clue: two layers, data vs display

| Layer | Where | What it does | What it does NOT do |
|---|---|---|---|
| **1. Query** — "who qualifies?" | `CQ.DUE_SQL` (run by the server against SQLite) and the identical predicate `CQ.selectDue()` (offline mode) | `WHERE status = 'active' AND date(next_attempt) <= date(:today)` | No `GROUP BY`, no `ORDER BY`, no overdue flag, no CASE styling. The API returns raw rows. |
| **2. Presentation** — "how to show them" | `CQ.buildQueue(rows, today, {day})` in the browser | Buckets rows into Day 1 / Day 3 / Day 5 / Day 7 (plus "Other" for bad data, so nothing silently vanishes). Computes `overdueDays = today − due` in whole days. Sorts overdue first (most overdue first), then fewest attempts, then name. Produces per-group counts, overdue counts and the total, and applies the single-day filter. | Never decides whether a lead qualifies. |

A test checks that the SQL and the JS predicate return exactly the same lead IDs for the 320 seeded leads. Another checks that `/api/queue` rows carry no presentation fields.

**Date-only comparison.** Every date is a `YYYY-MM-DD` string.
- `toDateOnly()` strips any time part a source might send (`2026-12-11T23:59:00Z` → `2026-12-11`), and SQL wraps both sides in `date()`.
- So a lead due today is **due, not overdue**: `overdueDays = 0` → blue "Due today". Only `due < today` is overdue → red row.
- "Today" is the user's *local* calendar day (`localISO()`), not `toISOString()`, which is UTC and would flip to tomorrow in the evening in the Americas. The browser sends its own date to the server.
- Day maths is done on UTC day numbers, so DST changes never produce a 0.96-day difference.
- At local midnight the page rolls over by itself, and yesterday's "due today" leads turn overdue.

## Requirements → implementation

| Requirement | How |
|---|---|
| Only active leads whose next attempt is today or earlier | Layer 1 above. Paused, won, lost, exhausted and future leads are excluded. Tests cover a paused lead with a past date, a null date, and a timestamp later on the same day. |
| Group by day-in-sequence | Sections Day 1 → 3 → 5 → 7, each with a sticky header: "42 leads due · 9 overdue" or "all on time". |
| Overdue ahead of on-time, visibly marked | Overdue rows have a red left bar, a pink background and a "⚠ 3 days overdue" tag with "was due Mon 8 Dec". Due-today rows have a blue bar and "Due today". The legend explains both. |
| Live total count | The nav badge, tab title `(128) Call Queue`, "due now" / "overdue" stats and the per-tab counts all come from the same `buildQueue` result. Logging a call removes the lead optimistically, so **the badge drops on the click**, before the server replies (the badge pulses). If the save fails, the lead comes back with an error toast. Calls logged by other reps or tabs arrive over Server-Sent Events and drop out live. |
| Filter to one day-group without reload | Tabs All / Day 1 / Day 3 / Day 5 / Day 7, each with a count and a red overdue count. Filtering only re-runs layer 2 and updates `#day=3` with `history.pushState`, so the back button and deep links work. The headless check sets a JS marker and verifies it survives. |
| Zero leads = "caught up" | A green tick and "You're all caught up". It says how many calls were logged today and "Next up: 14 leads due tomorrow (Sat 12 Dec)", with the next 5 days as chips. With no leads at all it reads "No further calls are scheduled". A filtered group that empties reads "Day 7 is clear — 23 leads still due in other groups" with a **Show all** button. |

## Working the queue (so it actually drains)

- **Log call ▾** opens a menu with 7 outcomes, each with a number key:
  1. No answer
  2. Left voicemail
  3. Call back tomorrow
  4. Connected
  5. Meeting booked
  6. Not interested
  7. Wrong number
- `applyOutcome()` (shared by server and offline store) guarantees that a worked lead is never due again today:
  - **No answer / voicemail** advance the cadence Day 1→3→5→7. Day N is anchored to the sequence start (`start + N − 1`). If the rep is running late, the next date is pushed to at least tomorrow. After Day 7 the lead is `exhausted`.
  - **Call back tomorrow** snoozes the lead by one day.
  - **Connected / meeting / not interested / wrong number** end the sequence.
- A test loops over every outcome × day × lateness and checks this.
- After each call a toast confirms it, e.g. "Ava Patel — No answer · next: Day 3 on Sun 13 Dec", with an **Undo** button (also the `u` key). The server stores the previous row in an `actions` table, and undo restores it in a transaction.
- **Two reps, one lead.** The server re-checks `isDue` inside the same transaction. The second rep gets a 409, and their UI shows "already worked elsewhere" and removes the row.
- **Keyboard flow:** `j`/`k` (or arrow keys) move the selection, `1`–`7` log an outcome, `Enter` opens the menu, `Esc` closes it. The selection moves to the next lead after each call, so a rep can work the whole list from the keyboard.
- **Each row shows:**
  - name, title and company
  - click-to-call `tel:` phone
  - the lead's local time and city (from their timezone)
  - attempt number and last outcome
  - source list (Apollo export, Webinar sign-ups, …) as a pill, not as a grouping
- **Demo menu (⋯):**
  - reset the 320 demo leads
  - load a "caught-up day"
  - load an empty database
  - pick a queue date (shown with a SIMULATED chip) to see leads turn overdue the next day
  - go back to real today
- **Mobile:** rows collapse to two lines (name + due / phone + button). The header shortens the date and the brand. Measured scrollWidth is 390 at a 390 px viewport, so there is no horizontal overflow.

## Files

```
solution/
  server.js            node:http + node:sqlite. GET /api/queue (layer 1 rows only), GET /api/summary (next due days, worked today),
                       POST /api/leads/:id/work, POST /api/actions/:id/undo, POST /api/demo/reset, GET /api/events (SSE), static files
  public/core.js       UMD, shared by server, browser and tests: date-only helpers, DUE_SQL + selectDue (layer 1),
                       buildQueue (layer 2), applyOutcome (cadence), seeded demo data
  public/app.js        UI: server or localStorage source, optimistic work + undo, filters, keyboard, SSE, midnight rollover
  public/index.html, public/app.css
  tests/core.test.js   9 tests: dates, query, grouping/sort/overdue, filter, caught-up, cadence, demo data
  tests/server.test.js SQL == JS predicate, HTTP work/409/undo/400s, caught-up scenario
  tools/headless_check.py   Playwright end-to-end check (desktop + mobile)
  screenshots/         01-queue, 02-filter-day3, 03-log-call, 04-worked-toast, 05-group-clear, 06-caught-up, 07-mobile
```

## Limits

- Leads are seeded demo data. There is no CSV import or lead editor, because this puzzle is only the queue view.
- There are no user accounts. "Other reps" means other browser tabs or clients on the same server.
- Offline (file://) mode syncs between tabs of the same browser only.
