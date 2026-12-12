# System Map Worksheet (fill BEFORE opening n8n or prompting an AI)

Print this or copy it into a notes app. One worksheet per workflow.

## A. The whole system in one sentence
"When ______________________ happens, I want ______________________ to come out."

## B. Start and end
- **Trigger (start box):** ____________ (form / schedule / new row / webhook / message)
- **End boxes (every place data can finally land):**
  1. ____________
  2. ____________
  3. ____________ (always include a "human review" end for things the system can't handle)

## C. Box-by-box (copy this block for every box)

| # | Box name (one job only) | INPUT (exact fields) | OUTPUT (exact fields) | What if input is missing / wrong / duplicate? |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

Rule: if you can't fill INPUT and OUTPUT in one short line each, the box isn't understood yet. Split it or think more.

## D. Branches (if/else)
| Question at the fork | YES goes to | NO goes to |
|---|---|---|
| | | |
| | | |

Every row must have BOTH columns filled.

## E. Loops
| Loop name | What repeats | Exit 1: found it | Exit 2: confidence ≥ ? | Exit 3: max attempts = ? | Where it goes when it gives up |
|---|---|---|---|---|---|
| | | | | | |

A loop with any empty exit column is not finished.

## F. Field birth certificate
List every important field and the box number that CREATES it.
| Field | Created in box # |
|---|---|
| | |

If a field has no box, it's appearing from nowhere: that's a hole.

## G. Finger test (run 3 fake cases through the drawing)
- [ ] Perfect case ends in: ____________
- [ ] Missing-data case ends in: ____________
- [ ] Duplicate case ends in: ____________

## H. Ready to build?
- [ ] I can explain the whole drawing to a friend in 60 seconds
- [ ] Every box has an input and an output
- [ ] Every IF has two arrows
- [ ] Every loop has a numbered exit
- [ ] AI has challenged the map (`challenge-my-map-prompt.md`) and I've made v2
