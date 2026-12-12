# Success definition + scorecard - fill this in BEFORE you build

Client: ______________________   Agent: ______________________   Date: __________

## 1. What does ONE successful run look like? (tick each, must all be true)
- [ ] Found the **correct company** (name + domain match)
- [ ] Applied the **client's qualification rules** correctly (list them below)
- [ ] Found the **right decision maker** (the person who actually buys, not just the CEO)
- [ ] Called the **right tools**, in a sensible order, with no repeated research
- [ ] Wrote to the CRM **exactly once** (no duplicates, no unqualified leads)
- [ ] **No human** had to fix anything

Client's qualification rules (write them as yes/no checks):
1. ______________________________________
2. ______________________________________
3. ______________________________________

## 2. The test set (the "answer key")
- Source of real cases: ______________ (old leads the client already judged by hand)
- Size now: ____ (start 30-50, grow to 100 -> 200 -> 500 as the system matures)
- Mix: at least 1/3 should be leads that SHOULD be rejected

## 3. Targets agreed with the client
| Metric | Target | Current | Baseline (last version) |
|---|---|---|---|
| Qualification accuracy | >= 90% | | |
| Correct decision maker | >= 80% | | |
| False positive rate (bad leads let in) | <= 5% | | |
| Duplicate CRM write rate | <= 1% | | |
| Human correction rate | <= 10% | | |
| Cost per successful qualified lead | <= $____ | | |

## 4. When we re-run the full test set
- [ ] Any prompt change   - [ ] Model change   - [ ] New/changed tool   - [ ] Workflow change
- [ ] Monthly anyway (websites change, the agent can drift)

## 5. The one-line answer for "does it actually work?"
"On ___ real cases from your own pipeline, it qualified ___% correctly, found the right
decision maker ___% of the time, needed a human fix ___% of the time, and each good
lead cost $___."
