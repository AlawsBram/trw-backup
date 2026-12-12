# Which model for which issue? (token-management rubric)

Score the issue. Add up the points.

| Question | 0 pts | 1 pt | 2 pts |
|---|---|---|---|
| How many files change? | 1 | 2-3 | 4+ |
| Does it touch money, orders, payments or student data? | No | Indirectly | Directly |
| How much judgement is needed? | None, rules are exact | Some choices | Design decisions |
| How much context must the model hold? | Just the issue | Issue + 2-3 files | Large parts of the codebase |
| If it's wrong, how bad? | Cosmetic | Annoying bug | Lost money / broken live site |

- **0-2 points -> small model (Haiku class / smallest GPT tier).**
- **3-6 points -> mid model (Sonnet class).**
- **7-10 points -> top model (Opus class).**

Rules of thumb
- Never use the top model for renames, typo fixes, config keys or README edits.
- Never use the small model on the live order path of the trading bot, payment code, or auth on TitanStudy.
- If a worker fails the same issue twice, the issue is probably vague - send it back to the planner before upgrading the model.
- Planning itself always uses the top model; it's short and it's where mistakes are cheapest to catch.
