# Build - Gate Check

This is an IDEA lesson ("The Hypodermic Needle", Pope, 19/11), so the build is a reusable asset rather than an automation.

| File | What it is | How to use it |
|------|------------|---------------|
| `index.html` | **Gate Check**, an offline tool. You enter a trade idea or bot change and answer 7 questions (source, repetition, false picture, proof, wrong-if, 24h-feeds-off, "real life feels wrong"). It gives a **LET IN / RESEARCH / BLOCK** verdict and keeps a log with weekly served-vs-chosen stats. | Double-click to open it in a browser. The data stays in your browser's local storage. Use **Export CSV** to keep a copy. |
| `gate-checklist.md` | The same 7 checks on paper, plus the 5-minute weekly review. | Print it or keep it next to your trading screen. |

**Scoring:** 0-1 red flags = LET IN, 2-3 = RESEARCH, 4+ = BLOCK.

**Next step (optional):** add `source` (`chosen`/`served`) and `seen_count` fields to every signal your Polymarket research script saves, then split weekly profit and loss by `source`. That turns this lesson into numbers. See HOW-TO.md section 5.
