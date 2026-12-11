# CallQueue (Puzzle #187)

    node server.js            # Node 22.5+, no npm install; http://localhost:8187/
    node --test tests/core.test.js tests/server.test.js
    python3 tools/headless_check.py   # needs server running + playwright

Environment variables: `PORT` (default 8187) and `DB` (default `data/callqueue.db`). Open `public/index.html` directly for offline mode, which uses localStorage. The full write-up is in `../solution.md`.
