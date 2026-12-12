# Agent scorecard - v2 (new prompt)

Tested on **12 real cases**. Total spend $1.68.

| Metric | Result | Good means |
|---|---|---|
| Qualification accuracy | **91.7%** | high |
| Correct company found | **100.0%** | high |
| Correct decision maker | **87.5%** | high |
| Bad leads marked qualified (false positives) | **25.0%** | low |
| Runs with a duplicate CRM write | **8.3%** | low |
| Wasted (repeated) tool calls | **8.9%** of all steps | low |
| Human correction rate | **25.0%** | low |
| Fully correct runs | **75.0%** | high |
| Avg steps per run | 3.8 | stable |
| **Cost per successful qualified lead** | **$0.28** | low |

## REGRESSIONS vs baseline

- duplicate_write_rate: 0.0 -> 8.3 (worse)
- wasted_step_rate: 3.0 -> 8.9 (worse)
- human_correction_rate: 16.7 -> 25.0 (worse)
- false_positive_rate: 20.0 -> 25.0 (worse)
- cost_per_successful_lead: 0.25 -> 0.28 (worse)

## Runs to inspect (read these traces)

- **r02** (case C02, 5 steps, $0.22): 1 repeated research call(s)
- **r05** (case C05, 2 steps, $0.09): qualified=yes but expected no; wrote an UNQUALIFIED lead into the CRM; never called check_rules (skipped the client's rules); human had to fix it
- **r06** (case C06, 5 steps, $0.19): 1 duplicate CRM write(s); human had to fix it
- **r09** (case C09, 6 steps, $0.31): decision maker 'Rachel Ellis', expected 'Mark Ellis'; 2 repeated research call(s); human had to fix it
