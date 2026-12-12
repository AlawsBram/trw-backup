# Build - Multi-Agent Mirage

| File | What it is | Use it for |
|---|---|---|
| `mirage-audit-checklist.md` | Reliability maths table + node-by-node audit questions + rewrite recipe | Run on any workflow (TitanStudy, n8n client builds, trading bots) before it goes live |
| `n8n/workflow.json` | Importable n8n workflow: TitanStudy tutor as a deterministic pipeline (2 AI calls max, 3 code gates, Switch routing, fallbacks) | Replace an agent-web tutor flow, or reuse as a client template |

## Import & run the workflow
1. n8n → Workflows → ⋯ → **Import from File** → `n8n/workflow.json`.
2. Credentials → New → **Header Auth**: Name `x-api-key`, Value = your Anthropic API key. Select it in both `AI Step` HTTP nodes.
3. Activate the workflow, then test:
   ```bash
   curl -X POST https://flow.titanstudy.com/webhook/tutor-pipeline \
     -H "Content-Type: application/json" \
     -d '{"student_id":"test1","question":"How do I solve 2x + 5 = 17?"}'
   ```
4. Expected: JSON with `ok: true`, `answer`, `subject: "maths"`, `ai_calls: 2`, token counts and `ms`.
   Try `"question":"hi"` (→ 400 "Please type a full question") and `"question":"best pizza topping?"` (→ off-topic reply, only 1 AI call).

Flow: Webhook → Gate 1 (Code) → IF → Claude Haiku classify (JSON) → Gate 2 (Code validate) → Switch → Claude Sonnet tutor → Gate 3 (Code) → Respond.
The model IDs (`claude-haiku-5-5`, `claude-sonnet-5-5`) can be swapped in the two HTTP node bodies. Everything else stays the same.
