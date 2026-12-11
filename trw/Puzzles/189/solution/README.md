# Relay hero — rotating headline word

Open `index.html` in a browser (works from file://). Try `index.html?words=leads,reviews,quotes&interval=3000`.

- `rotator.js` — word list validation + setInterval rotator (pause reasons, goTo), UMD.
- `app.js` — DOM wiring: swap animation, width tween, demo card, dots, pause, hover/visibility pause.
- Tests: `node --test tests/rotator.test.js`
- Headless check: `PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/check.py`
