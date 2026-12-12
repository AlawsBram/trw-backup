# Harness Audit Checklist (5-minute pass before you blame the model)

Use this on ANY system prompt: TitanStudy tutor, n8n AI Agent node, trading-bot research prompt, client chatbot.
Tick every box before switching to a "smarter" model.

## Pass 1 - Wording (micro-wordings)
- [ ] No weak verbs: *try, attempt, maybe, perhaps, if possible, if you can, should, could, feel free, ideally, do your best*.
- [ ] Every real rule uses **must / always / never / ensure**.
- [ ] Every rule is checkable by a stranger (a number, a format, a yes/no condition) - not "be good", "be helpful".

## Pass 2 - Contradictions (conflicting logic)
- [ ] Read every pair of rules: does any pair pull opposite ways? (short vs detailed, never X vs always X, friendly vs strict, plain vs technical)
- [ ] For each conflict: delete one side, OR add the exact condition ("If the student has failed twice, then ...").
- [ ] There is exactly ONE goal line at the top. Every rule serves it.

## Pass 3 - Bloat
- [ ] No flattery or emotional pleading ("you are amazing", "VERY important!!", "my job depends on this").
- [ ] No repeated rules. No backstory the model doesn't need.
- [ ] Delete-test: remove each sentence one at a time in your head. If the output wouldn't change, the sentence goes.
- [ ] Under ~600 words unless you can justify every line.

## Pass 4 - Finish line
- [ ] Output format is stated (length limit, structure, e.g. JSON keys or "max 3 numbered steps").
- [ ] There is a self-check: "Before answering, ensure ... If not, rewrite."

## Pass 5 - Prove it
- [ ] Run `python3 prompt_lint.py your_prompt.txt` until it says CLEAN.
- [ ] Run the same 5 real test inputs through the OLD and NEW prompt. Score each output pass/fail against your rules.
- [ ] Only if the NEW prompt still fails on clean rules -> consider a different model.
