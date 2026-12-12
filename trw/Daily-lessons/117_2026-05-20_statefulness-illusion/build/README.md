# Build - TitanStudy AI tutor memory vault

What's here (all usable today):

| File | What it is |
|---|---|
| `n8n/workflow.json` | Importable n8n workflow: Webhook → Load Student State (Postgres) → Build Injected Prompt → Tutor Reply (Claude Sonnet) → Prepare Reply → Respond to Student → Extract Facts (Claude Haiku, cheap) → Merge & Cap State → Save State to Vault |
| `schema.sql` | The one table you need (`student_memory`, one row per user_id) plus a demo student |
| `fact-extractor-prompt.md` | The background summarizer's prompt (already inside the workflow) |
| `state-injection-template.md` | The tutor system prompt with the memory card, plus a filled-in example |
| `test-requests.sh` | Two curl calls: "Monday" on web, then "Thursday" on WhatsApp with the same user_id |

## Setup (about 15 minutes)
1. Supabase → SQL Editor → paste `schema.sql` → Run.
2. n8n at flow.titanstudy.com → Workflows → Import from File → `n8n/workflow.json`.
3. Credentials:
   - **Postgres**: Supabase → Project Settings → Database → connection string (host, port 5432 or the pooler 6543, db `postgres`, user, password, SSL on). Attach it to *Load Student State* and *Save State to Vault*.
   - **Header Auth**: Name `x-api-key`, Value = your Anthropic key. Attach it to *Tutor Reply* and *Extract Facts*.
4. Click "Test workflow", then run `./test-requests.sh` (it uses the `/webhook-test/` URL by default).
5. Check Supabase → Table editor → `student_memory`: row `test-student-42` should hold Sam's facts.
6. Activate it, then point the TitanStudy chat widget (and later a WhatsApp bot) at `/webhook/titanstudy-tutor` with `{user_id, message, channel}`.

## Design choices
- **Reply first, remember second.** *Respond to Student* fires before fact extraction, so the student never waits for the memory step.
- **Code owns the hard facts.** `last_seen`, `channels` and `recent_turns` are written by JavaScript, not the AI. That's the "deterministic" part.
- **Fixed-size prompt.** Only the memory card + the last 3 exchanges are sent, so call 2 and call 200 cost about the same.
- **Never wipe memory.** If the cheap model returns broken JSON, the old values are kept.
- **Base64 trick.** The state goes to SQL as base64 so commas in the JSON can't break n8n's comma-separated query parameters.
- Swap models in the two HTTP nodes' JSON body if you use OpenAI or OpenRouter instead (you'd also need to change the URL, the headers and how the reply is read).
