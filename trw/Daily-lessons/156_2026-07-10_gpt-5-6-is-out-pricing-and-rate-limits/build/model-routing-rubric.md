# Model Routing Rubric - "Which model is smart enough for THIS task?"

Use this for every AI node in n8n, every bot call and every agent task. Score the task, then pick the tier. Prices are per 1 million tokens (input / output), as quoted in the lesson on 2026-07-10. Check the official pricing pages before relying on them.

| Tier | Models (from lesson) | Price in / out |
|---|---|---|
| 1 - Cheap | GPT-5.6 Luna; Z.AI GLM 5.2 | $1 / $6; $1.40 / $4.40 |
| 2 - Mid | GPT-5.6 Terra; Claude Sonnet 5 (→ $3/$15 from Sept); GPT-5.5 | $2.50 / $15; $2 / $10 |
| 3 - Top | GPT-5.6 Sol; Claude Fable 5 | $5 / $30; $10 / $50 |

## Score the task (add the points)
| Question | 0 points | 1 point | 2 points |
|---|---|---|---|
| What's the output? | one word / yes-no / label / JSON fields | a paragraph or a normal answer | a long plan, report or big code |
| How much context? | short (< 2k tokens) | medium (one document) | lots (many docs, whole codebase, web research) |
| How many reasoning steps? | 1 (look and decide) | a few | many, with tools and long sessions |
| Cost of a wrong answer? | trivial, easy to spot | annoying | real money, a client, or a student learning something wrong |
| Is there a clear plan or template already? | yes, fully specified | partly | no, the model must make the plan |

**Score 0-2 → Tier 1. Score 3-6 → Tier 2. Score 7-10 → Tier 3**, but only if you can fill in this sentence:
> "The top model is worth it here because it measurably improves ______ (e.g. fewer bugs found later, a better weekly strategy, more client deals closed)."

If you can't fill it in, use Tier 2.

## Volume override
- Runs **> 100 times/day** → try one tier lower first and test on 10 real inputs.
- Runs **< 5 times/week** → don't bother optimising. Pick whatever gives the best result.

## Split check
Does the task do an easy part (sort or decide) **and** a hard part (write or plan)? Then split it: Tier 1 classifies → n8n **Switch** → the higher tier only for the items that need it.

## Downgrade test (must pass before switching)
1. Pin 10 real past inputs.
2. Run old model and new model side by side.
3. Keep the cheaper model if **≥ 9/10** outputs are as good (correct label, same facts, no safety problems).

## Rate-limit safety (every AI node)
- Retry On Fail: on, 3 tries, 5000 ms wait.
- Error Trigger workflow → alert to you (Telegram/email).
- Watch for HTTP **429** in Executions. Repeated 429s mean you're spending the allowance on the wrong tasks.

## Quick examples for your projects
| Task | Tier |
|---|---|
| TitanStudy contact message → SPAM / BILLING / ACCOUNT / STUDY | 1 |
| Extract name + email + course from a signup | 1 |
| "Is this Polymarket headline about market X? yes/no" | 1 |
| Write a tutor explanation for a quiz question | 2 |
| Draft a personalised cold-outreach email from a lead's website summary | 2 |
| UI change on titanstudy.com **with** a written implementation plan | 2 |
| Weekly "what students struggle with + which quizzes to build" strategy | 3 |
| Review the whole trading-bot codebase and produce a full test checklist | 3 |
| Full AI-automation proposal and roadmap for a high-ticket agency client | 3 |
