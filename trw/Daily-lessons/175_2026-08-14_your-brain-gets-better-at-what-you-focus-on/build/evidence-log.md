# Evidence Log: reps that rewrite "I can't"

The lesson: beliefs are conclusions you repeated until they felt like facts. You don't change them by arguing with yourself. You change them with **real data, repeated**. One win your brain calls "luck". Twenty wins in writing it can't argue with.

**Rule:** every bug you fix and every "scary" thing you do (a client call, a new bot, a deploy) gets one row. Small ones count. Read the whole log back every Sunday.

## Part A: Bugs dissected
| Date | Project / workflow | First panic thought | Real cause (exact node/step) | Fix (one change) | Minutes |
|---|---|---|---|---|---|
| 2026-12-12 | TitanStudy Generate quiz (n8n) | "Model got worse / prompt bad" | `Set` node read `$json.topic`, data was in `$json.body.topic` | Fixed both field paths | 12 |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |

*(The first row is the worked example from HOW-TO.md. Replace it with your own first real fix.)*

## Part B: Beliefs under test
Write the "I can't..." sentence, then count the reps that prove otherwise.

| Belief I've been repeating | Rep that disproves it | Rep count | Date of latest rep |
|---|---|---|---|
| "I can't debug n8n without help" | Fixed a workflow myself using the checklist | 1 | 2026-12-12 |
| "I'm not good enough to sell AI systems to businesses" | Sent one personalised outreach message / booked a call | 0 | |
| "My bots always break and I don't know why" | Traced one bot error to its exact cause from the logs | 0 | |
| | | | |

## Part C: Weekly read-back (2 minutes)
- Rows added this week: `___`
- Fastest fix this week: `___`
- Pattern I keep seeing (e.g. "it's almost always data paths / expired keys"): `___`
- One belief that feels less true than last week: `___`
- **Warning check:** am I repeating something that keeps failing the same way? If yes, dissect it before the next rep. Otherwise I'm training the wrong habit.
