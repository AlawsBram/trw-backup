# Model Routing Card - "Strategist or Worker?"

Print this or keep it open next to n8n. Use it every time you add an AI step.

## Part A - Before you even pick a model (the anti-shiny-object check)
Answer honestly. If any answer is "yes", fix THAT first - a new model won't.
- [ ] Am I waiting for a new model / subscription before I start building? -> Start today with what you have.
- [ ] Is my instruction vague (no example, no exact output format)? -> Rewrite the prompt.
- [ ] Is the AI missing context (the data, the audience, the goal)? -> Add it to the prompt.
- [ ] Do I lack a written plan of 5-10 small tasks? -> That's the strategist's first job.
- [ ] Is the input data itself wrong or messy? -> Clean the data.

## Part B - Label each AI step
| Question about the step | If YES |
|---|---|
| Does it decide the plan, structure or architecture? | STRATEGIST |
| Would a mistake here ruin every step after it? | STRATEGIST |
| Is it debugging something that already failed twice? | STRATEGIST |
| Does it judge whether something is correct (final review)? | STRATEGIST |
| Does it involve real money or safety (trades, grades, legal)? | STRATEGIST |
| Is it following a clear spec the strategist already wrote? | WORKER |
| Is it repetitive (same job x 10, x 100)? | WORKER |
| Is it formatting, extracting, summarising, translating, classifying into fixed labels? | WORKER |

Rule of thumb: **usually 1 strategist call at the start (plan) and optionally 1 at the end (review); everything in the middle is worker.**

## Part C - Which model goes where
- **Strategist:** the strongest model you already have access to.
- **Worker:** the cheapest model that passes your test (try a free/cheap one first: DeepSeek, Z.ai GLM, an OpenRouter `:free` model, or a "mini/flash/haiku"-class model).
- **Upgrade rule:** only move a worker step up a tier after **two** prompt rewrites failed to fix it.
- **Prices change constantly** - check https://openrouter.ai/models (or your provider's pricing page) when you set it up; don't memorise numbers.

## Part D - Strategist prompt template
```
You are the lead planner for <PROJECT>. Your job is to THINK, not to do the work.
Goal: <what the finished output must achieve>
Audience / constraints: <who it's for, limits, rules>
Context: <data, examples, what already exists>

Break the job into small, independent tasks that a cheaper assistant can each do
on its own without seeing the other tasks. Each task must be specific enough that
there is only one reasonable way to do it.
Also list any assumptions you're making that might be wrong.

Return ONLY valid JSON:
{"tasks":[{"n":1,"task":"...","inputs":"...","output_format":"...","success_check":"..."}],
 "assumptions":["..."]}
```

## Part E - Worker prompt template
```
You do ONE small task. Follow the spec exactly. Do not add anything extra.
Task: <task>
Inputs: <inputs>
Output format: <output_format>
Example of a good output: <one example>
Return ONLY the output in the format above.
```

## Part F - Review prompt (optional, strategist)
```
Here is the plan and the finished pieces. Check each piece against its success_check.
List any piece that fails and say exactly what is wrong. Return JSON:
{"pass":[n,...],"fail":[{"n":..,"reason":".."}]}
```

## Part G - Weekly 2-minute check
1. What did I ship this week? (If nothing: what model/tool distraction got in the way?)
2. Which workflow costs the most? Which of its steps is "worker" work on a "strategist" model?
3. Did I switch models to fix a problem that was really a prompt problem?
