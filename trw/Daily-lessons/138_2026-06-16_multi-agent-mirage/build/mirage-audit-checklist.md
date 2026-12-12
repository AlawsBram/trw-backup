# Multi-Agent Mirage - Audit Checklist

Use this on any n8n workflow, AI tutor flow, trading-bot pipeline or client build **before** it goes live.
Print it, or paste it next to the canvas. Score honestly.

## A. Do the reliability maths first (2 minutes)

Count every AI step a single run passes through **in a row** (one after another). Guess each step's success rate (be honest; 90% is optimistic).

`whole-chain success = step1 x step2 x step3 x ...`

| AI steps in a row | each 95% | each 90% | each 85% |
|---|---|---|---|
| 1 | 95% | 90% | 85% |
| 2 | 90% | 81% | 72% |
| 3 | 86% | 73% | 61% |
| 4 | 81% | **66%** | 52% |
| 6 | 74% | 53% | 38% |

- [ ] My chain is **under 80%** → I must cut AI steps or add code checks between them.
- [ ] Any step has a "try again" loop back to another agent → treat it as **failing**, rewrite it.

## B. Node-by-node questions (ask for EVERY AI node)

For each AI node, write Y/N:

1. **Could an IF, Switch, Filter, Set or Code node do this instead?** (routing, maths, date checks, "is this field empty", "is it one of these words", regex [a pattern-matching rule for text]) → if Y, **delete the AI node**.
2. **Does it output strict JSON** with fixed keys and allowed values? → if N, change the prompt to "Reply with ONLY one JSON object with keys ..." and list allowed values.
3. **Is its output checked by plain code before the next step runs?** (JSON.parse, `includes()` against an allowed list, length limit, number range) → if N, add a Code node gate.
4. **Does it receive only the fields it needs?** Not the previous agent's whole reply, not the full chat history → if N, pass `{{ $json.topic }}` etc., not `{{ $json }}`.
5. **Does it decide what runs next?** (an agent choosing which agent to call) → if Y, move that decision into a Switch node.
6. **Is there a hard limit on it?** (`max_tokens`, request timeout, max retries = 1-2) → if N, add them.

## C. Whole-workflow red flags

- [ ] Two or more agents that "talk" to each other (A → B → A).
- [ ] An "auditor / reviewer / manager" agent whose only job is to judge another AI's output.
- [ ] Total run time over **~4 seconds** for something a user waits on (check n8n Executions tab).
- [ ] Token use per run growing from run to run, or one run using 5x the tokens of a normal one.
- [ ] No fallback branch: when the AI fails, the user sees an error or nothing.
- [ ] You can't explain in one sentence what each AI node does.

**Any box ticked in C = not ready for a client / for real students / for real money.**

## D. The rewrite recipe

1. List what the workflow must do as tiny micro-steps (one verb each).
2. Mark each micro-step **CODE** (rule-based) or **AI** (needs to read/understand/write free text).
3. Build all CODE steps with normal nodes. Only AI steps get a model.
4. Every AI step → strict JSON out → Code gate → IF/Switch.
5. Every failure path → a safe fallback message + log.
6. Re-run section A. Target: at most 2 AI steps in a row, each gated.

## E. Golden rule (write it on a sticky note)

> **If an if-else, a Code node or a filter can do it, AI never does it. The AI is the train; code is the track.**
