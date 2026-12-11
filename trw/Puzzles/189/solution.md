# Puzzle #189 — Hero text with a swapping word: Relay

**Status: DONE.** The app is in `solution/`. Open `solution/index.html` directly (file://) — no build, server or CDN.
**Stack:** HTML + CSS + vanilla JavaScript. The word-swapping logic lives in `rotator.js` (a UMD module, so the browser and `node --test` share it). `app.js` connects it to the page.

The hero belongs to "Relay", a fictional AI automation studio. The sentence is

> **Let AI handle your** ***emails / bookings / invoices / follow-ups / support tickets*****.**

Each of the 5 words completes the same grammatical sentence ("Let AI handle your bookings.", "Let AI handle your support tickets.", …).
The changing word is drawn in its own gradient colour (solid `color` fallback), while the rest of the sentence is near-white.

## Requirements → implementation

| Requirement | Where / how |
|---|---|
| Build a hero section | `index.html`: nav, eyebrow, H1, lede, two CTAs, animation controls, a live "example automation" card, logo strip. Dark theme with background glows that pick up the current word's colour. |
| Sentence still makes sense when the last word swaps 3–5 times | 5 plural nouns after "Let AI handle your". `validateWords` enforces 3–5 distinct words. A test builds every sentence and checks each one has a content entry. |
| Changing word in a different colour | `.rotator` holds a `.word` span with a per-word gradient (`--c1/--c2`, `background-clip:text`). The headless check compares the word's computed colour with the sentence's. |
| Swap from an array with `setInterval()` | `createRotator()` calls `setInterval(tick, interval)`, and `tick` advances the index through the `words` array (wrapping). The headless check spies on `window.setInterval` and confirms it was called with the interval. |

## Extras

- **Smooth swap:** the old word slides up and blurs out while the new one rises in. The rotator's width tweens to the new word's measured width, so the full stop glides instead of jumping. Clipping uses `clip-path`, not `overflow`, so the baseline doesn't move. Descenders (g, p) are not clipped.
- **Stable layout:** the changing word always sits on its own line (`.tail` is nowrap), so a long word never re-wraps the sentence mid-animation. The demo card has fixed columns and a minimum height, so nothing beside the headline moves. Both are checked.
- **Everything follows the word:** the CTA ("Automate my invoices →"), the lede ("so the *accounts inbox* runs itself"), the demo card (title, stats, 3-line activity feed, automation bar) and the accent colours of the logo, glows and buttons.
- **Pausing:** a pause/play button (`aria-pressed`, meets WCAG 2.2.2 for auto-updating content). The animation also pauses while the pointer is over the headline and while the tab is hidden. Pause reasons stack, so it resumes only when none is active. A progress bar shows the time until the next swap and freezes while paused.
- **Dots:** one per word. Click one, or use ←/→, to jump to that word. This restarts the interval and keeps a user pause.
- **Accessibility:** screen readers get one static sentence ("Let AI handle your emails, bookings, invoices, follow-ups and support tickets."). The animated copy is `aria-hidden`, so nothing is announced every 2.6 s.
- **Reduced motion:** the words still swap (that is the feature), but instantly: no slide, blur or width tween.
- **Configurable from the URL:** `index.html?words=leads,reviews,quotes&interval=3000`. Words are trimmed and de-duplicated and must number 3–5. The interval is clamped to 1.2–8 s. Invalid input falls back to the defaults and shows a note. Custom words get palette colours and a generic card.
- **Responsive:** at 390 px wide the headline stacks with the word on its own line, the CTAs go full width, and no word overflows.

## Verification (done this cycle)

- **6 node tests pass** (`node --test tests/rotator.test.js`). They cover:
  - word validation (3–5, trim, de-duplication)
  - setInterval-driven swapping with wrap-around, and that `start` never creates two intervals (fake timers)
  - stacked pause reasons and toggle
  - goTo/next/prev wrap and restart the timer
  - interval clamping, and `parseConfig` fallbacks
  - every word makes the hero sentence, and the screen-reader sentence is correct
- **Headless Chromium (`tools/check.py`): 25/25 pass, 0 JS errors.** It checks:
  - the initial word and the colour difference
  - the word and full stop share a baseline, and the stop hugs the word before and after swaps
  - all 5 words cycle and wrap at a 1.2 s interval, and `setInterval(…, 1200)` was called
  - the rotator width matches the word
  - the CTA and card follow the word, and no leaving copies are left behind
  - pause button, dots, and hover pause/resume
  - every word fits its column at 1440/1180/960/760 px
  - the demo card's box is identical for all 5 words
  - custom `?words=`, and the fallback for invalid input
  - reduced motion still swaps instantly
  - no overflow at 390 px mobile for any word
- Screenshots are in `solution/screenshots/`: `desktop-1..5-*.png` (one per word), `mid-swap.png` (during a transition), `mobile-emails.png`, `mobile-support-tickets.png`.

## Notes and limits

- The page uses the system font stack (no web-font download), so it looks slightly different on each OS. Word widths are re-measured after `document.fonts.ready` and on resize.
- The demo card's numbers and feed lines are illustrative copy, not live data.
- One check (rotator width equals word width) can be flaky under heavy CPU load because the width transition lags under SwiftShader, so it polls for up to 5 s.
