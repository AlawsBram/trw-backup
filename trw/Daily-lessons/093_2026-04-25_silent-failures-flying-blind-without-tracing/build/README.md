# Build - traced TitanStudy AI tutor (n8n)

`n8n/workflow.json` is an importable n8n workflow that wraps one AI tutor turn in a full trace.

## Flow
Tutor chat (webhook, POST `/webhook/tutor-traced`) → Start trace → Tool: search lesson notes (HTTP, 5 s timeout, continue on error) → Record tool step → Lesson content found? (IF)
- yes → Build prompt → Call AI model (Anthropic Messages API) → Record AI step
- no → Safe fallback (model NOT called, replies "I won't guess")

→ Finalize trace → Save trace row (Google Sheets, tab `traces`) → Reply to student `{answer, trace_id}`

## Flags it sets on its own
`tool_error`, `tool_http_<code>`, `tool_empty`, `tool_slow` (>3 s), `llm_error`, `llm_empty`, `answer_cut_off` (hit max_tokens), `mentions_competitor` (edit the regex list in *Record AI step*), `slow_turn` (>15 s). Any flag makes `status = SUSPICIOUS`.

## Setup (about 10 minutes)
1. Create a Google Sheet with a tab named `traces` and these headers in row 1:
   `trace_id, started_at, session_id, topic, student_message, answer, status, flags, total_ms, tool_status, tool_latency_ms, tool_result_count, tool_request, tool_raw_response, tool_error, llm_model, llm_status, llm_latency_ms, input_tokens, output_tokens, stop_reason, raw_prompt, llm_error`
2. In n8n, go to Workflows → Import from File and choose `workflow.json`.
3. **Tool: search lesson notes**: replace the placeholder URL `https://titanstudy.com/api/lessons/search` with your real lesson-content endpoint. If the response shape isn't `{results:[{title,content}]}`, edit the `ADAPT THIS` line in **Record tool step**.
4. **Call AI model**: create a Header Auth credential (name `x-api-key`, value your Anthropic key). Change `model` in **Build prompt** if you want a different one.
5. **Save trace row**: attach your Google Sheets credential and paste the sheet URL over `PASTE_YOUR_GOOGLE_SHEET_URL_HERE`.
6. Activate the workflow, then have the website call the webhook and store the returned `trace_id` with each chat message.

## Optional upgrade: a real observability dashboard
If you want the timeline view the lesson describes, send the model call through **Helicone**. In *Call AI model*, change the URL to `https://anthropic.helicone.ai/v1/messages` and add the headers `Helicone-Auth: Bearer <your Helicone key>` and `Helicone-Session-Id: {{ $json.trace_id }}`. You keep the Sheet as your own copy. If you'd rather host it yourself, Langfuse can run on the same server as n8n.

## What was verified
The JSON parses, and every connection points to a real node. All six Code nodes compile. Both paths were dry-run in Node.js with fake replies: an empty search produced `status=SUSPICIOUS, flags=tool_empty`, and the model was skipped; a model answer mentioning Chegg produced `flags=mentions_competitor` with token counts recorded. It has not yet been run against the live titanstudy.com API, because the lesson-search URL is a placeholder you need to fill in.
