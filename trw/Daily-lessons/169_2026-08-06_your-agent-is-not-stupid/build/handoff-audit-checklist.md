# Handoff audit checklist - run this BEFORE upgrading a model or growing a prompt

Draw your system as boxes (agents/steps) and arrows (handoffs). For EACH arrow, tick:

| # | Check | Yes/No |
|---|-------|--------|
| 1 | Does the arrow carry the **raw tool results** (or key excerpts), not just a summary? | |
| 2 | Does it carry **every error**, including ones that were worked around? | |
| 3 | Does every claim carry **evidence** (source + exact quote/number)? | |
| 4 | Can the next step see **which paths were already tried** and what happened? | |
| 5 | Is **uncertainty** written down (confidence + open questions)? | |
| 6 | Is all of this saved in **shared state** (a DB row, Google Sheet, n8n static data, a JSON file) - not only inside one chat? | |
| 7 | If this step fails or is "partial", is there a **plan B arrow** (loop back, retry other source, ask a human)? | |
| 8 | Is the receiving agent's prompt **lean**: only relevant context, no stale rules/examples written for older models? | |

Scoring: any "No" on 1-5 -> fix the handoff first (use main.py to check). Any "No" on 6-7 -> fix the graph. Only when all are "Yes" and the step still fails -> try a stronger model or rewrite that one prompt.

Prompt diet (for #8): for each rule/example in the prompt ask "did this rule fix a real failure I saw in the last month?" If no, delete it and re-test on the same 5 inputs. Keep it out if results stay the same or improve.
