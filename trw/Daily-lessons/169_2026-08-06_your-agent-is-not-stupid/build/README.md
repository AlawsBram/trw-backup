# Build - Handoff Auditor ("Your Agent Is Not Stupid")

Reusable kit for checking the information passed between AI agents, applied to the Polymarket research pipeline (Researcher -> Analyst -> Decider).

| File | What it is |
|------|-----------|
| `main.py` | Scores a handoff JSON 0-100 and lists exactly what the next agent is missing. Standard library only. |
| `requirements.txt` | Empty on purpose - nothing to install. |
| `handoff_schema.json` | The "baton" format: findings + evidence, tool results, errors, paths tried, open questions, status, plan B. |
| `handoff-prompt.md` | Paste-in prompt block that makes any agent output that format, plus the opener for the next agent. |
| `handoff-audit-checklist.md` | 8-question check to run on every arrow of your system before blaming the model. |
| `example_bad.json` / `example_good.json` | A vague "looks bullish, probably YES" handoff vs. a full one. |

## Run it
```bash
python3 main.py example_bad.json    # Score 0/100 -> FAIL, lists 9 problems
python3 main.py example_good.json   # Score 100/100 -> PASS
python3 main.py your_handoff.json --json   # JSON output for pipelines
```
Exit code 0 = PASS (score >= 70), 1 = FAIL, 2 = could not read file. So you can drop it into a script: `python3 main.py h.json || echo "fix handoff"`.

## Use inside the bot
1. Add `handoff-prompt.md` to the end of the researcher agent's system prompt.
2. Save each handoff to `handoffs/<market-slug>-<timestamp>.json` (this is your shared state).
3. Before the analyst runs, call `audit()` from `main.py` (`from main import audit`). If score < 70, send the researcher back once with the problem list instead of passing a weak baton forward.
