# HOW-TO - Turn an agent web into a reliable step-by-step pipeline
Applying Multi-Agent Mirage to the TitanStudy AI tutor (running in n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** A student types a question into the TitanStudy tutor and either waits 20-40 seconds, or gets an answer in the wrong subject, a half-finished reply, or raw `{"error"...}` text. Your Anthropic/OpenAI bill jumps on random days, and when you open the n8n Executions tab you see one run with 15,000 tokens next to normal runs with 1,500. Your canvas has several "agents" (an intent agent, a researcher, a checker, a writer) feeding each other, maybe with a "try again" loop.

That is the multi-agent mirage. Each AI step is a little unreliable, and chained together they become very unreliable, slow and costly.

**This IS the fix when** a workflow has several AI steps in a row, AI deciding the route, AI checking AI, or loops between agents.
**This is NOT the fix when** you have one AI call that is slow only because the model is big (then pick a smaller model), when the problem is rate limits (queue the calls instead), or when the AI's answer is wrong because it lacks facts (then it needs better data or retrieval, not fewer steps).

## 2. Before you start
- **Your n8n** (self-hosted at flow.titanstudy.com, or free self-host: https://docs.n8n.io/hosting/). No extra cost.
- **An AI API key**, which you already use for the tutor. The example uses Anthropic: https://console.anthropic.com/ (pay-per-token, so the pipeline should end up *cheaper*). Any provider works; swap the URL and body.
- **The checklist** in this folder: `build/mirage-audit-checklist.md`.
- **The example workflow**: `build/n8n/workflow.json` (import via n8n → Workflows → ⋯ → Import from File).
- A calculator, and 30 minutes. No new server, no new paid account.

## 3. Step-by-step
1. **Map what you have.** Open the tutor workflow. On paper, list every node in the order a single student question passes through. Circle every node that calls an AI model.
2. **Do the maths.** Write a realistic success rate next to each AI node (90% if you don't know). Multiply them. Four in a row at 90% = 66%. Any loop counts as "worse than this".
3. **Split into micro-steps.** Rewrite the job as tiny one-verb steps: *check the question isn't empty → work out subject/topic/level → refuse off-topic → write the explanation → check the answer is complete → send it*.
4. **Label each step CODE or AI.** Ask: "Could an IF, Switch, Filter or Code node do this?" Empty check = CODE. Allowed-subject check = CODE. Routing = CODE. Word count = CODE. Understanding a messy question = AI. Writing the explanation = AI.
5. **Force JSON out of every AI step that isn't the final answer.** In the prompt: *"Reply with ONLY one JSON object. Keys: subject (one of: maths, physics, ...), topic, level (one of: gcse, a-level, other)."* Set `temperature: 0` (temperature = how random the model is; 0 = as consistent as possible).
6. **Put a Code node "gate" right after each AI step.** It does `JSON.parse`, checks each value against an allowed list, and sets `valid: true/false` plus a `route` field. No AI judges AI.
7. **Route with a Switch node**, never an agent: `tutor` → next AI step, `off_topic` → friendly canned reply, `fallback` → safe "please rephrase" reply plus log the error.
8. **Feed the next AI only the fields it needs.** Use `{{ $json.subject }}`, `{{ $json.topic }}`, `{{ $json.level }}`, `{{ $json.question }}`, not `{{ $json }}` or the previous model's whole reply.
9. **Add hard limits:** `max_tokens` on every AI call, a timeout (15-25 s), at most 1 retry, and no loops back to an earlier AI node.
10. **Check the final answer with code too** (not empty, under a word limit, `stop_reason` isn't `max_tokens`), then reply.
11. **Delete the old agents and loops.** Run the checklist's section C, then compare old and new in the Executions tab.

## 4. Testing
- Fire 10 test questions at the webhook (mix: normal maths, a history question, "lol", a 2,000-character paste, "what's the best pizza", "just give me the answer to q3"):
  `curl -X POST https://flow.titanstudy.com/webhook/tutor-pipeline -H "Content-Type: application/json" -d '{"student_id":"test1","question":"How do I solve 2x + 5 = 17?"}'`
- **Good output:** every one of the 10 gets a sensible reply (an answer, the off-topic message, or "please type a full question"). **None** returns an n8n error, a blank, or raw JSON from the model.
- In the Gate 3 output, `ai_calls` is always **2**, `ms` is usually a few seconds, and token counts are roughly the same run to run (no 10x spikes).
- **Self-check question:** *"If I ran this same question 20 times, would it take the same path through the canvas every time?"* If the answer is "it depends what the agent decides", you haven't finished.

## 5. How this exact example was applied
**Before (the mirage), the TitanStudy tutor canvas:**
Webhook → **Intent Agent** (AI Agent node, free text: "The student seems to be asking about...") → **Research Agent** (gets the intent agent's full reply + the question) → **Checker Agent** ("Is this answer good? If not, send back to Research Agent", which loops up to 3×) → **Writer Agent** (gets everything above) → Respond.
Four AI steps in a row at about 90% each ≈ 66% good runs. With the loop, some runs made 7 AI calls and took 40+ seconds. Context grew from ~300 tokens to ~6,000 by the Writer step.

**After, `build/n8n/workflow.json` ("TitanStudy Tutor - Deterministic Pipeline"):**
1. `Student Question (Webhook)`: POST `/tutor-pipeline` with `{student_id, question}`.
2. `Gate 1: Check Input (Code)`: no AI. Rejects under 5 or over 1,500 characters. → `Input OK?` (IF) → bad ones go to `Reply: Bad Input` (400).
3. `AI Step 1: Classify to JSON (Claude Haiku)`: HTTP Request to `https://api.anthropic.com/v1/messages`, model `claude-haiku-5-5`, `temperature 0`, `max_tokens 200`. Prompt: *"Reply with ONLY one JSON object... Keys: subject (one of: maths, physics, chemistry, biology, english, history, other), topic (max 6 words), level (one of: gcse, a-level, other), wants_full_answer_only (true/false)."*
4. `Gate 2: Validate JSON (Code)`: `JSON.parse`, then `SUBJECTS.includes(data.subject)`, `LEVELS.includes(data.level)`, a topic length check, and a boolean check. Outputs **only** `subject, topic, level, wants_full_answer_only, question` plus `route`.
5. `Route (Switch, no AI)`: `tutor` / `off_topic` / `fallback`. Off-topic and fallback get instant canned replies, so they cost **zero** extra tokens.
6. `AI Step 2: Tutor Answer (Claude Sonnet)`: gets only those fields. The system prompt is built by code: if `wants_full_answer_only` is true, it gives the method and first step but not the final answer (anti-copying, decided by a rule, not an agent).
7. `Gate 3: Check Answer (Code)`: non-empty, ≤ 400 words, `stop_reason !== 'max_tokens'`, else a safe message. Logs `ai_calls`, tokens and `ms`.
8. `Reply: Tutor Answer`.

Result: **2 AI calls max, always in the same order, every AI output checked by code, no loops.** Reliability ≈ 0.95 × 0.92 ≈ 87%, and the remaining failures land on a polite fallback instead of a broken reply. Latency is a few seconds, and tokens per run stay flat.

**Setup:** in n8n create a *Header Auth* credential (Name `x-api-key`, Value = your Anthropic key), select it in both HTTP nodes, then activate.

## 6. How YOU would apply it
- How many AI calls does one TitanStudy question (or one n8n lead-gen run, or one Polymarket bot cycle) go through in a row, and what's that number multiplied out?
- Which of my AI nodes is really doing an IF/Switch job, like routing, checking a list, or comparing numbers?
- Where does one AI's raw text flow straight into another AI without a `JSON.parse` + allowed-values check?
- Which nodes get `{{ $json }}` or full chat history when they need three fields?
- When the AI fails, what does the student/client actually see, and is there a fallback branch?

**When this is the wrong tool: if the task is open-ended research where you genuinely can't know the steps in advance (for example a one-off deep-dive into a new market for your own trading research, where you sit watching it), a free-roaming agent can be fine, because a human is the guardrail and speed and cost per run don't matter. It's also overkill for a single AI call that already works. Don't add gates to a one-node workflow that isn't failing. And if your problem is missing knowledge (the tutor doesn't know your syllabus), fewer steps won't fix it; give it the right data.**

## 7. When you want to... make your AI automation stop breaking, stop being slow and stop costing a fortune
1. Write down every step your automation does, in order.
2. Put a star next to each step where an AI is used.
3. For each starred step ask: "Could a simple rule do this? Like 'is it empty', 'is it one of these words', 'is the number bigger than X'?" If yes, use a normal rule block instead and remove the AI.
4. For the AI steps that are left, tell the AI to answer in a fixed form with labelled boxes (JSON), like `subject: maths, level: gcse`.
5. Right after each AI step, add a simple rule block that checks those boxes. Wrong or missing → send a polite "please try again" message instead of carrying on.
6. Give the next AI only the boxes it needs, not everything that came before.
7. Never let one AI send work back to another AI to "try again". No loops.
8. Test with 10 weird questions. Every one should get a sensible reply in a few seconds, every time, by the same route.
