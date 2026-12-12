# Graph Map Template - draw the system before the prompt

Copy this file for every new automation (TitanStudy, n8n, trading bot, or a client build).

## A. The one-sentence job
> When ______ happens, the system should ______, and it must never ______.

## B. The map (fill in, then draw it)
| Part | What to list | Yours |
|---|---|---|
| **Inputs** | What starts it? (form, webhook, schedule, new row, price alert) | |
| **Actions** | Each single job, as a verb (classify, look up, draft, send, log) | |
| **Conditions** | Every "it depends", as a yes/no question | |
| **Loops** | Anything repeated (for each lead, retry 3 times, every 5 min) | |
| **Verification** | Where output gets checked before it counts | |
| **Approval points** | Where a human must say yes (money, refunds, safety, can't-undo actions) | |
| **Outputs** | Every way it can end (sent, held, rejected, logged, error) | |

## C. Node card (one per box)
```
NODE: ______________________
Job (one sentence): ______________________
Goes in:  ______________________   (exact fields)
Comes out: ______________________  (exact fields)
Tool: AI prompt / code / API / human
If it fails:  [ ] retry __ times  [ ] stop + alert me  [ ] use other tool: ____  [ ] send to human
How I'll know it worked: ______________________
```

## D. Red-flag checklist (tick each before building)
- [ ] No single node does more than one job.
- [ ] Every node has an answer for "if it fails".
- [ ] Anything an AI writes passes through a verification node.
- [ ] Sensitive cases have a visible human-approval box.
- [ ] Every hidden "decision" is drawn as a fork, not buried in a prompt.
- [ ] I could hand this map to a client or an AI coding agent and they'd get it without me talking.
- [ ] Prompts are written LAST, one small prompt per AI node.

## E. Handing it to an AI coding agent
> Here is my system map. Build it exactly as drawn, one function/node per box, with the failure behaviour on each node card. Don't merge boxes. Ask me before adding any step that isn't on the map.
> [paste section B + all node cards]
