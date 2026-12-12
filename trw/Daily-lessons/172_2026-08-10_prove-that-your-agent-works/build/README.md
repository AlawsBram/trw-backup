# Build: Agent Eval Scorecard

A small, free tool that turns "it seems pretty accurate" into real numbers.

## Files
| File | What it is |
|---|---|
| `main.py` | The scorer. Compares agent runs to an answer key, reads the trace, prints a scorecard, flags regressions. Standard-library Python only. |
| `requirements.txt` | Empty on purpose: nothing to install. |
| `success-definition-template.md` | Fill-in sheet to agree "what is success" with a client BEFORE building. |
| `sample/cases.csv` | Example answer key: 12 local-business leads with the correct answers. |
| `sample/runs.jsonl` | Example agent runs (output + trace + human fix + cost). |
| `sample/baseline_v1.json` | Scorecard of the "old" version, used to catch regressions. |
| `sample/report/` | The scorecard the sample produces. |

## Run it
```bash
python3 main.py --cases sample/cases.csv --runs sample/runs.jsonl \
  --baseline sample/baseline_v1.json --label "v2 (new prompt)" --out sample/report
```
Exit code `0` = no regression, `1` = something got worse (an n8n Execute Command node or a cron job can alert on that).

## Format of your own data
`cases.csv` columns: `case_id, company_domain, expected_company, expected_qualified (yes/no), expected_decision_maker, notes`

`runs.jsonl`: one JSON per line:
```json
{"run_id":"r01","case_id":"C01","version":"v2",
 "output":{"company":"...","qualified":"yes","decision_maker":"..."},
 "trace":[{"tool":"web_search","args":"..."},{"tool":"crm_create","args":"..."}],
 "human_corrected":false,"cost_usd":0.14}
```
Tool names in `WRITE_TOOLS` (top of `main.py`) count as CRM writes. Change them to match your agent's tools.

## What the sample shows
v2 raised qualification accuracy from 83.3% to 91.7%, but duplicates, wasted steps, human fixes, false positives and cost per lead all got worse. If you only checked the final answers, you'd ship it. The scorecard stops you.
