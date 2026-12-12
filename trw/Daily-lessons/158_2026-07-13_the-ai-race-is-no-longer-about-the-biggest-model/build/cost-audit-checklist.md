# Cost-per-outcome audit checklist

Use this on ANY AI workflow (yours or a client's) before you add a bigger model or a new agent.
Takes about 20 minutes with your logs open.

## A. Define the outcome
- [ ] One sentence: "One outcome = ______" (e.g. "one student question answered correctly").
- [ ] What is one outcome worth? (money earned, time saved, or what the client pays) $______
- [ ] Maximum I will spend per outcome (say 10-30% of its value): $______

## B. List every step
For each step write: what it does | who does it now (code / small model / big model) |
how often it runs per outcome | tokens in / out | retries.

## C. Hunt the waste (tick each one you find)
- [ ] A big model doing an easy job (classify, extract, summarise, format) -> try the small model.
- [ ] Any AI doing a predictable job (same input -> same action) -> replace with an IF / Switch / Code node.
- [ ] The same question paid for again and again -> cache the answer.
- [ ] Huge prompts (full chat history, whole documents) -> send only the last few turns / retrieve only the relevant chunk.
- [ ] Retries or loops (agent "tries again") -> fix the cause, cap retries at 1.
- [ ] Tool calls that usually return nothing useful -> remove the tool or call it only on one branch.
- [ ] One giant agent with 10 tools -> split into small steps with one job each.

## D. Re-design and price it
- [ ] Write the BEFORE and AFTER designs into a JSON file (copy titanstudy_tutor.json).
- [ ] Run `python3 main.py yourfile.json` and note both cost-per-outcome numbers.
- [ ] Is the AFTER cost below your limit from step A?

## E. Check quality did not drop
- [ ] Run 20-50 real past inputs through the AFTER design.
- [ ] Count how many were handled as well as before. Aim for at least 95%.
- [ ] Anything the small model gets wrong -> route that type to the big model, don't upgrade everything.

## F. For clients (agency pitch line)
"Your current setup costs about $X per finished task. My version does the same job for about $Y,
with the big model only used where it actually matters."
