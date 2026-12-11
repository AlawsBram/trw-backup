# Puzzle #188 — Real-time collaborative workspace: CollabBoard

**Status: DONE.** The app is in `solution/`. Run `node server.js` (Node 22.5+). There is nothing to install: it uses the built-in `node:sqlite` and a small hand-written WebSocket server. Then open `http://localhost:8188/`.
**Stack:** Node (HTTP + RFC 6455 WebSocket + SQLite) and a vanilla JS client. The sync rules live in `public/core.js`, a UMD module shared by the server, the browser and the tests.

## How it stays in sync (the clue)

- **The server is the authority. Clients are optimistic.** Each client keeps two things:
  - `confirmed`: the last state the server acknowledged
  - `pending`: its own ops not yet acknowledged
  
  The screen shows `confirmed` with `pending` replayed on top, so every action appears at once. When the server accepts an op, it broadcasts the resulting note; the sender treats that as its ack. When the server rejects an op, the client drops it and rebuilds the view, which is the rollback. `apply()` bumps versions exactly as the server does, so the client predicts the correct base version even for a burst of queued ops.
- **Who wins, field by field.** Each note has three separate version counters:
  - `pos` (x/y/w/h)
  - `text`
  - `style` (colour)
  
  This means a move never conflicts with a text edit.
- **Leases (soft locks) handle "humans dragging the same note in opposite directions".**
  - Pressing on a note starts the drag locally right away and asks the server for a drag lease. Opening the editor asks for an edit lease.
  - The first request wins. The other person's moves, edits and deletes come back as `locked`: their note snaps back and a toast says "Taylor grabbed this note first". Everyone sees a badge on the note, such as "Sam moving…" or "Taylor editing…", plus an outline in that user's colour.
  - Leases are renewed while in use and expire after 8 s (drag) or 20 s (edit) of silence.
  - Releases are kind-specific, so a late "drag" release can't drop the edit lease taken by a double-click. The tests caught this race.
- **No silent overwrites.** Without a lease, a move or text change is only accepted if its base version is still current. An edit queued offline against an older version comes back as a `conflict`, carrying the winning text. The user gets a resolver showing *Theirs* vs *Yours* with three choices:
  - Keep theirs
  - Keep mine
  - Merge both (line-level: their text plus your new lines; a ticked or unticked checkbox counts as the same item, so it isn't duplicated)
  
  Colour and bring-to-front are last-writer-wins. Ops on a note someone deleted come back as `gone` ("Sam deleted a note you were changing"), with a **Restore my copy** button.
- **Idempotent ops.** Every op has an `opId`, and the server records applied ids in SQLite. After a reconnect, the client re-sends everything unacknowledged. Ops that were already applied are just acknowledged, even across a server restart.

## Requirements → implementation

| Requirement | How |
|---|---|
| Shared workspace, opened by many users at once | Rooms keyed by workspace ID, URL `/w/WSP-XXXX-XXXX`. Join by link, by the **Share** button (copies the link) or by typing the ID in the sidebar. |
| Unique workspace ID | `WSP-` + 8 characters from a 31-character alphabet with no 0/O/1/I/L, made with `crypto.randomBytes` and checked against the DB. Opening `/` creates one. Offline, the client can mint a valid ID, and the server creates the room on first connect. Input is normalised (`wsp 7g9k2d4m` → `WSP-7G9K-2D4M`). |
| Who is online | "Online (n)" list and an avatar stack in the top bar. Each person shows a live status: Viewing, Editing, Moving note, or Reconnecting… The sidebar lists boards used on this device with live "n online" counts. |
| Live cursors | Board-space coordinates, so they line up at any zoom, pan or screen size. Sent at most every 40 ms, smoothed with a CSS transition, with a name label (plus "· editing" or "· moving"). Clicking a person jumps to their cursor. |
| Create / move / edit / delete sticky notes | Create with N, a double-click on empty board, or the note tool. Drag to move, use the corner handle to resize, double-click (or double-tap on touch) to edit, Delete/Backspace or the bin to delete, arrow keys to nudge. 6 colours. Note text supports a first-line title, `- ` bullets and `[ ]`/`[x]` checkboxes you can click. Pan by dragging empty space, zoom with Ctrl+scroll or the buttons, fit with F. |
| Sync instantly | WebSocket op broadcast. Drags stream at 20 Hz and typing at about 7 Hz, so others see notes slide and text appear live. |
| Supabase Realtime or WebSockets | WebSockets: a zero-dependency RFC 6455 server (`server/ws.js`) and the browser's native `WebSocket`. |
| Temporary name and avatar | Per tab: a random "Adjective Animal" name, a colour, and a generated SVG face avatar (no image downloads). Stored in `sessionStorage`, so it survives a refresh but a new window is a new user. Click your name to rename. A duplicated tab copies `sessionStorage`; the server detects the clash and the copy takes a fresh identity. |
| Show when someone is editing a note | Coloured outline, an "Alex editing…" badge, the editor blocked with a toast, and "Editing" in the online list. |
| Prevent overwriting each other | Leases, per-field version checks, the conflict resolver and `gone` handling (above). |
| Disconnect / reconnect | Exponential backoff with jitter, plus dead-socket detection (no pong for 10 s) and browser online/offline events. The server keeps a dropped user's presence and leases for a 6 s grace period, during which others see "Reconnecting…". A quick reconnect keeps their locks. A page refresh releases its old editors. |
| Restore after refresh | The server snapshot arrives in `welcome`. A `localStorage` cache also paints the board immediately and keeps queued offline edits across a refresh: they are re-sent with their opIds. |
| Optimistic updates | Confirmed + pending replay. Unsynced notes show a small dot. The **Test network conditions** panel adds +700 ms latency or forces offline in one window, to show it working. |
| Connection status | A card with signal bars and the states Connecting / Connected / Reconnecting (attempt n, retry in s) / Offline. A sub-line shows "All changes saved", "Saving 2 changes…" or "3 changes queued — will sync when back online". There is also a Live pill, a sidebar latency readout in ms, a status prefix in the tab title, and a Retry now button. |
| Save final state to the database | SQLite (`data/collab.db`, WAL) with tables for workspaces, notes, activity and applied ops. Every accepted op is committed in a transaction **before** it is broadcast or acknowledged, so "All changes saved" means it is on disk. **Export Board** downloads the JSON, and `GET /api/workspaces/:id` returns a snapshot. |
| Two windows or devices | Binds to 0.0.0.0 and prints the LAN URL. The layout is responsive: on phones the sidebar and panel become drawers, the toolbar moves to the bottom, and touch drag and double-tap work. |

Also included: an editable board title (synced), an activity feed ("Sam moved “Key Features”", where a drag or edit is summarised once when the lock is released), Workspace Info (created by, created, last updated, notes, storage) and empty-board hints.

## Verification (done this cycle)

- **`npm test`: 15/15 node tests pass.**
  - Unit tests (8): ID format, uniqueness and normalisation; identity and avatar escaping; field-group versioning and clamping; lease rules; the `check()` decision table (locked / conflict / force / gone / invalid); optimistic reconcile with predicted bases matching the server, and rollback; note text format; merge.
  - Integration tests (7), against a real server with Node WebSocket clients:
    - presence, cursors and op sync
    - two users dragging the same note in opposite directions: only the lease holder's moves land, the other gets 5× `locked`
    - a stale drag release doesn't drop an edit lease
    - an offline text conflict, then force-resolve, then a resend that is idempotent
    - the edit lock blocks delete; disconnect → "away" → leave → lease freed; `gone` names who deleted
    - reconnect within the grace period keeps the lease; the server restarts and the state, title, activity and applied opIds all survive
    - duplicate-tab detection
- **`tools/check.py`: 50/50 pass, 0 JS errors.** It uses headless Chromium with two separate browser contexts (two users) plus a phone context, against the live server, which it kills and restarts mid-run. It covers:
  - workspace creation
  - presence and avatars
  - a cursor matching in board coordinates
  - live typing seen by the other user, with the "editing…" badge and a blocked double-click
  - drag sync, a blocked opposing drag, and convergence to the same position
  - simultaneous grabs, where exactly one lease is granted
  - colour, delete and activity
  - with +700 ms latency, the note appears at once and is acknowledged later
  - offline queue → reconnect → conflict resolver → merged text on both screens
  - after a refresh, the same notes and identity
  - server down → Reconnecting → a note made during the outage syncs → back up
  - the DB snapshot matching both browsers
  - export
  - mobile: no overflow, the toolbar fits, double-tap edit seen by the desktop user
- Screenshots are in `solution/screenshots/`:
  - `b-sees-a-editing.png`
  - `b-sees-a-moving.png`
  - `b-conflict-resolver.png`
  - `a-reconnecting.png`
  - `a-two-users.png`, `a-final.png`, `b-final.png`
  - `mobile.png`, `mobile-panel.png`

## Notes and limits

- It uses WebSockets, not Supabase. The protocol (hello/welcome, op/ack/nack, lease, cursor) could run over a Supabase Realtime channel, but there is no adapter for it.
- Text conflicts resolve at note level (with a line merge), not character-level CRDT/OT. That works because the edit lease makes simultaneous typing in one note impossible while online; conflicts only arise from offline edits or expired leases.
- There is one server process with in-memory rooms. Horizontal scaling would need a shared pub/sub. There are no accounts or authentication: anyone with the ID can join.
- No undo/redo and no pinch-zoom (use the zoom buttons on phones).
- `node:sqlite` is marked experimental in Node 22; its one-time warning is suppressed.
