# Puzzle #184 — Real-Time Collaborative Workspace ("CollabSpace")

Location: `solution/`. Node 22.5+ with **no npm install**. Run `node server.js` and open http://localhost:8184.

## How to run
```bash
cd solution
node server.js                      # SQLite (node:sqlite) store in data/, demo doc "Project Phoenix" + 5 users seeded
# Supabase instead of SQLite: run supabase/schema.sql in the SQL editor, then
SUPABASE_URL=https://<project>.supabase.co SUPABASE_SERVICE_ROLE_KEY=<key> node server.js
npm test                            # 20 node tests (OT fuzz + server integration)
PLAYWRIGHT_BROWSERS_PATH=... python3 tools/check.py   # 54-step multi-browser headless check (run against a fresh server)
```
To try it, open `/?as=Andrei%20N` in one browser and `/?as=Sarah%20Johnson` in another, or open `/` and pick a new unique name.

## Architecture
- **server.js**: static files, REST (`/api/users`, `/api/docs`, `/api/health`) and the WebSocket upgrade.
- **server/ws.js**: a hand-written RFC 6455 WebSocket server. This is the real-time channel.
- **server/hub.js**: one room per document. The server is the single ordering authority (central-server OT, like Google Docs' Jupiter). It also handles presence, cursors and selections, typing, comments, versions, roles, activity, and heartbeat / dead-connection detection (`DEAD_MS` 12 s, then `GRACE_MS` 5 s showing "Reconnecting…").
- **server/store.js + server/db.js**: a single store with two drivers that share one tiny async API:
  - `SqliteDriver` (default, zero install).
  - `PostgrestDriver`, which talks to Supabase over HTTPS with the service-role key. Its tables are in `supabase/schema.sql`, with RLS enabled and no policies.
  - Tables: users, documents, members, ops, versions, comments, replies, activity.
- **public/core.js** (UMD, shared by the server, browser and tests):
  - OT ops (retain / insert / delete), with apply, compose, invert and transform (TP1).
  - Cursor and range transforms, diffOp, authorship runs, permissions, and the client sync state machine (outstanding + buffer).
- **public/editor.js, net.js, app.js**:
  - Editor overlay with remote cursors and selections, comment highlights and authorship tint.
  - Reconnecting socket with backoff and pings.
  - Full UI: documents list, presence, activity feed (with filter), comment threads, version timeline, compare/preview/restore, share dialog, sync status panel, Markdown preview, mobile layout.

## How each requirement is met
| Requirement | Implementation |
|---|---|
| Multiple users on one doc, unique name + session ID | Names must be unique (case-insensitive, with a suggested alternative). Each tab gets its own `S-xxxx` session id, and the server refuses duplicate session ids. |
| Online list, live cursors, selections | Presence list with roles. Remote cursors are labelled with the user's name and selections are tinted in their colour. Cursor positions are transformed through every op. |
| Real-time broadcast without refresh | WebSocket ops are broadcast as soon as they are committed. |
| Store docs/users in Supabase | PostgREST driver plus `supabase/schema.sql`. SQLite is the local default. |
| Autosave + last saved | Every op is persisted (op row + snapshot). The header shows "Saved automatically · Last saved HH:MM". |
| No silent overwrite / conflict strategy | **Operational Transformation**. Each op carries a base rev and an idempotent opId. The server transforms it over every op committed since that base rev. When two edits touch the same passage within a short window, both users get a "merged, nothing was overwritten" notice and a `conflict` activity entry. Title renames are version-checked. |
| Versions, who changed what, timeline, restore | Versions are saved automatically after 20 s of quiet, or manually with a name. Each one records its authors and stats. The timeline offers preview, diff and restore. A restore is applied as a **merged op**, so concurrent typing survives it. The pre-restore state is saved as a version, so a restore can itself be undone. Authorship runs feed the "Authorship" overlay and the document summary percentages. |
| Comments on selected text, replies, resolve/reopen | Comment anchors are transformed with every edit, so they follow the text. Comments are re-attached when a restore brings their text back. |
| Typing indicator | "People are typing… Sarah — Editing near line N". |
| Unexpected disconnect, removal, auto-reconnect | A silent socket goes to "Reconnecting…", is then removed, and the activity feed logs "disconnected unexpectedly". The client reconnects with backoff. |
| Offline edits safely synced | Pending ops plus the server text are cached in localStorage, so they survive a page refresh. On reconnect the client catches up from its last rev and resends with the **same opIds**. The server deduplicates them, so each edit is applied exactly once. |
| Viewer / Editor / Owner | Viewers get a read-only editor and a banner. The server rejects forged ops from viewers. Only owners can open sharing and change roles, and role changes take effect live without a reload. There is also link access. |
| Activity feed | Records joins, leaves, edits (grouped), comments, replies, resolves and reopens, conflicts, versions, restores, renames and role changes. |

## Verification
- `npm test`: **20/20 pass**. Covered:
  - TP1 fuzz.
  - A 3-client random-latency convergence simulation.
  - Alice and Bob editing the same sentence.
  - Viewer enforcement.
  - Offline resend with no duplicates.
  - Dead-socket detection.
  - Comments.
  - Restore merged with concurrent typing.
  - Crash recovery: an op row whose snapshot was never written is replayed on load.
  - The Supabase driver, run against a fake PostgREST.
- `tools/check.py` (separate Chromium contexts acting as separate people): **54/54 PASS, 0 JS errors**. It includes concurrent edits in one sentence, offline edits surviving a refresh, a silent disconnect, viewer lockout, restore and undoing a restore, and mobile with no horizontal overflow.
- Screenshots are in `solution/screenshots/` (00–10).

## Limits
- The Supabase driver was only tested against an in-process fake PostgREST. No live Supabase credentials were available.
- Real-time uses the app's own WebSocket server rather than Supabase Realtime. The Node hub must stay the single ordering authority for OT.
- The editor is a plain textarea with an overlay (Markdown-style), not a rich-text model.
- Login is by name only (no passwords or auth). That is fine for a demo, but use Supabase Auth in production.
