# Agent scorecard - judge the process, not the hype

Fill one row per task after merging. After ~10 rows, read the averages before you ever decide to switch models.

- **Reqs missed** = brief items the first attempt got wrong or skipped
- **Correction rounds** = times you had to send it back before the auditor/you approved
- **Survival %** = rough share of the first attempt's code still in the merged version
- **Brief quality (1-5)** = be honest: how specific was YOUR instruction?

| Date | Task | Model | Brief quality (1-5) | Reqs missed | Correction rounds | Auditor findings (crit/high) | Survival % | Notes |
|---|---|---|---|---|---|---|---|---|
| 2026-07-14 | Example: stop-loss exit | strongest | 5 | 0 | 1 | 0/1 (double-sell race) | ~90% | caught before live |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |

## How to read it
- **Low brief quality + many corrections** → it's your process. Fix the brief, not the model.
- **High brief quality (4-5) + still many corrections on the same kind of task** → real evidence. Now a model comparison is worth testing: run the same brief through the other agent and compare these same columns.
- **Fast model scoring as well as the strongest on a task type** → move that task type to the fast model in `model-routing.md` and save money.
