# HOW-TO - Put a trace on every AI tutor conversation

Applying *Silent Failures (Flying Blind Without Tracing)* to **the TitanStudy AI tutor (titanstudy.com), running as a workflow on your self-hosted n8n at flow.titanstudy.com**.

## 1. What problem this solves
**Are you facing this?** A parent emails: "Your AI tutor told my kid the answer to question 4 is 12. It's 8." Or a student screenshots the tutor saying "try Chegg for this." You open n8n and every node is green. The lesson-search request returned 200 OK, and the model call returned 200 OK. Nothing crashed, nothing is red. You have no idea whether the lesson notes were wrong, the search came back empty, the prompt got too long, or the model just made it up. So you add "NEVER mention other websites" to the system prompt and hope.

That's a **silent failure** (something went wrong but nothing reported an error). This lesson fixes it by giving every conversation turn a **trace** (a saved record of every step: the exact prompt, what each tool got asked and sent back, how long each step took, and how many tokens it used). When a complaint arrives, you look the turn up instead of guessing.

**This IS the fix when:** real people use your AI and you can't explain a bad answer afterwards.
**This is NOT the fix when:** your workflow actually crashes with a red error (n8n's normal **Executions** list already shows you that), or you're still prototyping alone and nobody else uses it yet. Tracing doesn't *prevent* bad answers either. It tells you *why* they happened, so you can fix the real cause.

## 2. Before you start
Everything below has a free option:
- **Your self-hosted n8n** at flow.titanstudy.com (you already have it). Docs: https://docs.n8n.io
- **A Google account + Google Sheets**, used as your free trace store: https://sheets.google.com. Connect it in n8n under *Credentials → Google Sheets OAuth2* (guide: https://docs.n8n.io/integrations/builtin/credentials/google/).
- **An AI model API key.** The ready-made workflow uses Anthropic (https://console.anthropic.com). That's the one thing that costs money per message, and you're already paying it to run the tutor. Swapping to another provider only means changing one node.
- **Optional, a proper LLM observability platform** (the kind the lesson recommends). All have free tiers:
  - Helicone, https://www.helicone.ai (easiest: you change the model URL and add one header)
  - LangSmith, https://smith.langchain.com
  - Braintrust, https://www.braintrust.dev
  - Langfuse, https://langfuse.com (open source, and you can self-host it on the same server as n8n)
- No new server is needed. The ready-made workflow is in `build/n8n/workflow.json`.

## 3. Step-by-step
1. **Make the trace sheet.** Create a Google Sheet named *TitanStudy tutor traces* with a tab called `traces`. Put these headers in row 1:
   `trace_id, started_at, session_id, topic, student_message, answer, status, flags, total_ms, tool_status, tool_latency_ms, tool_result_count, tool_request, tool_raw_response, tool_error, llm_model, llm_status, llm_latency_ms, input_tokens, output_tokens, stop_reason, raw_prompt, llm_error`
2. **Import the workflow.** In n8n, go to *Workflows → Import from File* and choose `build/n8n/workflow.json`.
3. **Point the tool at your real lesson search.** Open the node **Tool: search lesson notes** and replace `https://titanstudy.com/api/lessons/search` with whatever your tutor really uses to fetch lesson content. If your API returns something other than `{ "results": [ { "title", "content" } ] }`, edit the line marked `ADAPT THIS` in **Record tool step**.
4. **Add the AI key.** Open **Call AI model**, then *Credential → Header Auth*. Name: `x-api-key`. Value: your Anthropic key.
5. **Connect the sheet.** Open **Save trace row (Google Sheets)**, pick your Google credential and paste the sheet URL.
6. **Check n8n keeps its own history.** In *Workflow settings*, "Save successful production executions" should be **on** (the file already sets this). On self-hosted n8n, also check that `EXECUTIONS_DATA_PRUNE` / `EXECUTIONS_DATA_MAX_AGE` don't delete history sooner than you'd need for a complaint (the default is 14 days).
7. **Point TitanStudy's chat box at the new webhook.** Activate the workflow. Then have the site send `POST https://flow.titanstudy.com/webhook/tutor-traced` with `{ "session_id", "student_message", "topic" }`. The reply is `{ "answer", "trace_id" }`. **Store the trace_id next to the chat message** on the website, so any complaint can be matched to its exact trace.
8. **Read the sheet weekly.** Filter `status = SUSPICIOUS` and look at the `flags` column. That's your bug list, already sorted by cause.
9. **When a complaint comes in, diagnose in this order:** (a) the tool columns: was it empty, an error or slow? (b) `raw_prompt`: was the right lesson text actually in there, and was the system prompt complete? (c) `input_tokens` and `stop_reason`: too long, or cut off? (d) only if all of those look fine, the model itself, which is the one case where editing the prompt is the right fix.

## 4. Testing
Run these two tests from a terminal (or the n8n "Test URL"):

```bash
# Normal question: should answer, and the row should say status=ok
curl -s -X POST https://flow.titanstudy.com/webhook/tutor-traced \
  -H 'Content-Type: application/json' \
  -d '{"session_id":"test1","topic":"algebra","student_message":"How do I factorise x^2+5x+6?"}'

# Topic that doesn't exist: should NOT call the model, should reply "I won't guess", flags=tool_empty
curl -s -X POST https://flow.titanstudy.com/webhook/tutor-traced \
  -H 'Content-Type: application/json' \
  -d '{"session_id":"test2","topic":"zzz-no-such-topic","student_message":"Explain this"}'
```

**Good output:** each call returns an `answer` and a `trace_id`, and each makes one new row in the sheet. Row 1 should have `status = ok` with token counts filled in. Row 2 should have `status = SUSPICIOUS`, `flags = tool_empty`, and `raw_prompt = (model not called: no lesson content)`. (The code logic was dry-run locally with fake tool and model replies, and both paths produced exactly this.)

**The self-check question:** *"If a parent forwarded me a bad answer right now, could I find the exact prompt, the exact lesson data the tutor saw, and the step that went wrong in under a minute?"* If yes, it worked.

## 5. How this exact example was applied
**Before:** the tutor flow was Webhook → HTTP Request (lesson search) → AI call → Respond to Webhook. When a student got "I don't have notes on that, but sites like Chegg explain it well", every node was green. The only saved record was the final message on the website. The "fix" would have been adding *"Never mention other websites"* to the system prompt.

**After** (`build/n8n/workflow.json`):
`Tutor chat (webhook)` → `Start trace` (gives the turn a trace_id and a start time) → `Tool: search lesson notes` (HTTP Request, 5 s timeout, *continue on error* so a failure gets recorded instead of vanishing) → `Record tool step` (saves the exact query, raw response, status code, milliseconds, result count, and flags `tool_empty` / `tool_slow` / `tool_error`) → `Lesson content found?` (IF node)
- **yes** → `Build prompt` (the full system prompt plus the lesson text, kept word-for-word) → `Call AI model` (Anthropic `/v1/messages`) → `Record AI step` (saves tokens, latency and stop_reason, and flags `answer_cut_off`, `llm_error`, `mentions_competitor`)
- **no** → `Safe fallback` ("I couldn't load the lesson notes… so I won't guess"). The model is **never** handed an empty context to improvise from.

→ `Finalize trace` (one flat row) → `Save trace row (Google Sheets)` → `Reply to student` (answer + trace_id).

The trace row for the Chegg complaint now reads: `tool_status=200, tool_result_count=0, tool_latency_ms=4870, flags=tool_empty, tool_slow`. That's the same story as the lesson. The lesson search was slow and came back empty, so the model had nothing to teach from. The real fix is speeding up or repairing the lesson search for that topic (for example, the topic slug "simultaneous-equations" not matching what's stored). The prompt line wouldn't have touched that. And now an empty search can't turn into a made-up answer anyway.

## 6. How YOU would apply it
- If a student complained about yesterday's tutor answer, could I pull up the **exact prompt and lesson data** the model saw? Or only the final message?
- Which of my tools (lesson search, quiz-answer lookup, student-history fetch) can come back **empty or slow without anyone noticing**? What does the AI do then?
- How many of my past "fixes" were just **new lines in the system prompt**? Did I ever confirm the cause first?
- Do I record **token counts**? Would I notice if long chat histories were pushing my rules out of the context window?
- Which words or behaviours should **always** flag a turn as suspicious for my use case: competitor names, "I'm not sure", a cut-off answer, a reply over 20 seconds?

**When this is the wrong tool: if your problem is a loud crash (red node, error message), use n8n's normal Executions view and fix the error. If the AI isn't live with real users yet, test it directly first. And if your traces already clearly show the model itself got good data and still answered badly, stop tracing and improve the prompt, the model choice or your test examples. Tracing finds the cause. It doesn't fix it for you. Also, don't trace sensitive student data forever: keep traces only as long as you need them, and don't log passwords or payment details.**

## 7. When you want to... find out why your AI said something stupid
Step 1. Accept that an AI won't tell you when it gets something wrong. It just says something wrong, confidently.
Step 2. So, for every message, save a "receipt": what the student typed, the exact instructions you gave the AI, what information you looked up for it, what came back, how long each part took, and what it answered.
Step 3. Give each receipt an ID number and keep that ID next to the chat message, so you can find it later.
Step 4. Have the system mark a receipt "suspicious" on its own when something looks off: the lookup found nothing, something was slow, or the answer mentions things it shouldn't.
Step 5. If the lookup found nothing, don't let the AI answer anyway. Have it say "I can't find that right now" instead of making something up.
Step 6. When someone complains, open their receipt and read it top to bottom. Find the first step that went wrong.
Step 7. Fix that step, whether it's the lookup, the data or the length, and only change the AI's instructions if everything before it was fine.
Step 8. Once a week, read the suspicious receipts and fix the most common cause.
