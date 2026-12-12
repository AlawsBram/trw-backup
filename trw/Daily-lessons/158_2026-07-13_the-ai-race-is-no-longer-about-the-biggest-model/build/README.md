# Build folder - cost-per-outcome tools

This lesson is an IDEA lesson, so the build is a set of reusable tools, not an app.

| File | What it is | Use it when |
|---|---|---|
| `main.py` | Cost-per-outcome calculator (no installs, no API key) | You want a number: what does ONE finished task cost, before vs after routing? |
| `titanstudy_tutor.json` | Worked example: TitanStudy AI tutor, one big model vs routed | Copy it as a template for any workflow |
| `router_prompt.md` | System prompt for the cheap "router" model in the tutor workflow | Building the routed version in n8n |
| `cost-audit-checklist.md` | 20-minute checklist to find waste in any AI workflow | Auditing your own or a client's workflow |
| `requirements.txt` | Empty on purpose (standard library only) | - |

## Run it
```bash
python3 main.py                              # the TitanStudy example
python3 main.py titanstudy_tutor.json --outcomes 50000   # what if you had 50k messages a month?
python3 main.py my_client_workflow.json      # your own copy
```

## Important honesty notes
- The **prices** in `titanstudy_tutor.json` are EXAMPLE numbers for a "small" and a "big"
  model tier, chosen to show the gap. Replace them with today's prices from your provider's
  pricing page before you quote anything to a client.
- The **token counts, shares and retry rates** are reasonable guesses. Replace them with real
  numbers from your n8n executions or your provider's usage dashboard.
- `value_per_outcome` (2 cents) is an assumed figure for what one answered message is worth
  to TitanStudy. Set your own.
