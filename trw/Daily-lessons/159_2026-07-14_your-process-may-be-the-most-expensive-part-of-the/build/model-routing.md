# Model routing - which model for which job

Rule of thumb: **if a mistake could cost money, leak a secret, or corrupt data, use the strongest model AND run the auditor.** Everything else goes to the fast/cheap model.

| Task | Model | Auditor? |
|---|---|---|
| Change text, log messages, README, comments | Fast (e.g. Haiku / small model) | No |
| Rename a variable/component, move a file | Fast | No (run tests) |
| Simple form, new CLI flag, simple config key | Fast | Optional |
| New research script / one-off data pull | Fast or mid | No |
| New strategy or exit rule (logic, no new infra) | Strongest | Yes |
| Order execution, position sizing, risk limits | **Strongest** | **Yes, always** |
| Auth, API keys, wallet/private-key handling | **Strongest** | **Yes, always** |
| Database / schema changes, data migrations | **Strongest** | **Yes, always** |
| Architecture changes, refactors across many files | **Strongest** | Yes |
| Complex debugging (intermittent, concurrency, "works sometimes") | **Strongest** | Yes |
| Payments (TitanStudy Stripe etc.), user permissions | **Strongest** | **Yes, always** |

In Claude Code: switch with `/model`. Set the cheap model as default and switch up on purpose, not the other way round.
