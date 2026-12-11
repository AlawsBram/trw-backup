# Puzzle #179 — InspectPro: Offline-First Field Inspection App

**Code:** `solution/`. It has no npm dependencies and needs Node ≥ 22.5. Data is stored in SQLite by default, or in Supabase (Postgres + Storage) if you set the env vars.

```bash
cd solution
npm start                       # http://localhost:8179  (SQLite in data/)
# Supabase: paste supabase/schema.sql into the SQL editor, create a private bucket "inspection-photos", then
SUPABASE_URL=https://<proj>.supabase.co SUPABASE_SERVICE_KEY=<service_role key> npm start
npm test                        # 25 tests (core + store contract + e2e); 33 when SUPABASE_* is set
PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/ui_check.py   # 54 headless browser checks (server must run with FAULTS=1)
```

To try two devices editing the same inspection, open `/?device=phone` and `/?device=tablet` in two windows. Each device name gets its own local database. **Simulate no signal** (on the Sync or Settings screen) is a per-device airplane mode. You can also just turn the network off: the service worker still serves the app.

## How it meets the clue: "the device is the source of truth until the server acknowledges"

| Concern | How it is handled |
|---|---|
| App opens with no signal | A service worker precaches the app shell (`public/sw.js`), so a reload while offline still works. This is tested with Playwright `set_offline(True)` followed by a reload. |
| Nothing lives only in memory | Every tap is its own IndexedDB transaction (`LDB.update`). Text fields are debounced by 250 ms and flushed on blur, on navigation, on `pagehide` and when the tab is hidden. There is no "save" step needed to keep data. The app also asks for persistent storage so the browser won't evict it. |
| Photos | Each photo is compressed on the device (1600 px JPEG), and its sha256 hash becomes its id. The bytes are written to IndexedDB **before** the inspection references the photo. Uploads are content-addressed: the server re-hashes the body and rejects a truncated upload with 400. Uploading the same photo again is a no-op. |
| Clear status | Each inspection shows **Saved locally / Syncing (n/m photos) / Synced / Failed / Conflict** on cards, the queue, the detail screens and the header pill ("Offline · n", "n to sync", "Online · synced"). An offline banner says that work is being kept on the device. |
| Automatic sync | Sync runs on app start, on every save (1.2 s debounce), on the `online` event, on Background Sync (service worker), when the tab becomes visible, and on a 10 s heartbeat. Failed items back off exponentially per item. Web Locks ensure only one tab per device syncs at a time. |
| Never uploaded twice | Inspection ids are client UUIDs. Every local version gets one **mutation id**, reused on every retry. The server records mutation ids in the same transaction as the write: a seen id returns `duplicate` with the existing revision, and identical content returns `noop`. If the server committed but the reply was lost, the device's next push gets a 409 whose `since` list contains only its own mutation ids. The device recognises this as a lost reply rather than a conflict and silently rebases. |
| Missing evidence | The server refuses (412) any inspection that references a photo it doesn't have. A synced inspection therefore never points at missing evidence, and the client re-uploads the photo. |
| Conflicts | Every push carries `base_rev`. If the server has moved on, the push is rejected with 409 and the current server copy. The device keeps its version and marks the inspection **Conflict**. The resolve screen offers **Keep this device's version**, **Keep other device's version**, or a **field-by-field three-way merge**: changes made on only one side merge automatically, and only fields that both devices changed differently are listed with radio buttons. The resolved document is based on the server revision, so it then applies cleanly. |
| Locked reports | When an inspection is completed it is locked in three places: the UI disables editing, the local store refuses content changes, and the server answers 423 (SQLite via `decidePush`, Postgres inside `fi_push`). Unlocking requires a reason, which is appended to `reopens[]` and printed in the report. If the other device locked the inspection during a conflict, keeping your own edits also requires a reason. |

## Features (all from the brief)
- Mobile-first dark UI modelled on the mock-up: bottom tabs with a FAB, and a sidebar dashboard from 900 px wide.
- **New inspection:** site, inspector (remembered), date + time, location (typed or 📍 GPS with accuracy), type, and checklist template. The form draft itself is also kept.
- **Reusable checklists:** 4 built-in templates (Site Safety has 12 items, with critical flags and hints). You can create, duplicate, edit and delete custom checklists, and "Save as checklist" from any inspection. Custom checklists sync with last-write-wins. Each inspection copies its checklist, so editing a template never changes existing reports.
- Each item has Pass / Fail / N/A (quick segmented buttons, or large buttons on the item screen), a note (500 characters, with a counter) and multiple evidence photos (camera capture, zoom, remove). Previous/next buttons move between items. You can add items to a single inspection.
- **Overall result:** any failed item makes the result FAIL, with critical failures listed first. All items answered and none failed gives PASS. Otherwise the result is INCOMPLETE (shown as "provisional" until completed). Completing requires every item to be answered and every failed item to have a note; the validation errors link to the offending items.
- **Summary:** a donut chart, Pass/Fail/N/A/Total counts, a generated summary sentence, top issues, and the unlock history.
- **Export / share (works offline):** a PDF generated on the device (a hand-written PDF writer that embeds the JPEG evidence and marks DRAFT vs locked, with a content fingerprint), the Web Share API with the PDF file (falling back to a download), copy text summary, print, and a server-rendered web link `/r/<id>` once synced.
- **Previous inspections:** search, plus filter chips for All / Drafts / Completed / Not synced / Synced / Failed. A sync queue shows per-photo upload progress, errors, attempt count and next retry time, with Retry / Sync all buttons and a sync log.
- Server: `node:http` with stores behind one interface. SQLite uses `BEGIN IMMEDIATE`. Supabase uses one plpgsql function per operation with an advisory lock, plus Storage bucket `inspection-photos`; RLS is enabled with no policies, and the service key stays on the server. An `/api/inspections?since=` change feed is used for pulls, and there is an optional `API_TOKEN`.

## Verification
- `npm test`: **25/25** on SQLite. With `tools/pg-local.sh` (real Postgres 17 + PostgREST running `supabase/schema.sql`) and `tools/fake-storage.js` (a stand-in for the Storage API), **33/33**. Covered:
  - core rules
  - PDF xref and JPEG embedding
  - store contract on both drivers, including 8 parallel pushes from the same base giving exactly 1 applied and 7 conflicts, and 6 parallel first uploads of one mutation giving 1 revision
  - e2e against two real server processes: response dropped after commit followed by a retry gives a duplicate (1 revision); 503 followed by a retry; 412 for a missing photo; 409 with merge; 423 lock; pull cursor; share report
- `tools/ui_check.py`: **54/54 PASS, 0 JS errors, on both SQLite and the Supabase driver.** It runs headless Chromium on a 390 px mobile viewport through these steps:
  1. Reload with the network off and create an inspection offline (GPS, 12-item template).
  2. Answer items, add a note and 3 photos, then reload while offline: everything is still there and the server has nothing.
  3. Reconnect: the inspection auto-syncs to **Synced** with all 3 photos stored once.
  4. Inject 503s: the badge shows **Failed** with the data kept. Retry with the reply dropped after commit: exactly one new revision.
  5. Completion is blocked until valid, then the result is FAIL; export a valid PDF with embedded photos.
  6. Check the lock in the UI and the local store, the server copy and the `/r/` report, then unlock with a reason.
  7. Tablet and phone edit the same item while the phone is offline: on reconnect the phone shows **Conflict**, only the clashing answer is listed, site and notes auto-merge, and the merged result reaches the server and the tablet.
  8. Lists, search, filters, sync log and a custom checklist synced to the server.
  9. No horizontal overflow on mobile; desktop sidebar layout.
- Screenshots are in `solution/screenshots/`, plus `sample-report.pdf`.

## Limits / notes
- Supabase was tested against real Postgres + PostgREST with the exact schema, but Storage was tested against a local stand-in, because there are no Supabase credentials on this VM.
- Deleting an inspection is only offered for drafts that were never uploaded; synced deletions and tombstones are not implemented.
- Background Sync is Chromium-only. Elsewhere, sync relies on the `online` event, the app being opened, and the 10 s heartbeat.
- Device identity is a name (`?device=`); there are no user accounts or auth beyond the optional shared `API_TOKEN`.
