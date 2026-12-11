# CollabBoard — real-time collaborative sticky-note workspace

```
node server.js          # Node 22.5+; no npm install (built-in node:sqlite + hand-written WebSocket server)
open http://localhost:8188/      -> creates a workspace and redirects to /w/WSP-XXXX-XXXX
```
Open the same link in a second window, another browser, or another device on the LAN (the server prints a network URL).
Env: `PORT` (8188), `HOST` (0.0.0.0), `DB` (./data/collab.db), `GRACE_MS` (6000).

Tests: `npm test` (node --test, 15 tests) · Browser check: start the server, then `python3 tools/check.py` (Playwright, two users + mobile).
