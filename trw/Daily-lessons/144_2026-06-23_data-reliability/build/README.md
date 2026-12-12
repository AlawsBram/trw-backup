# build/ - Data Reliability toolkit

| File | What it is | Run |
|---|---|---|
| `cleaner.js` | `extractJson()` (strips ``` fences, removes chatter before/after, finds the matching `}` while ignoring braces inside strings, removes trailing commas, parses) and `validateQuiz()` (checks: 4 options, `answer_index` 0-3, explanation present) | used by the two files below |
| `test-cleaner.js` | 10 real-world bad outputs from the lesson | `node test-cleaner.js` → `All 10 cases behaved correctly.` |
| `n8n/workflow.json` | Importable n8n workflow: Webhook → Build Claude Request (sends the JSON schema in `output_config.format`) → Claude API (HTTP Request) → Clean + Validate → IF → 200 quiz / 422 rejected | Import in n8n, then add a Header Auth credential (`x-api-key`) |
| `n8n/make-workflow.js` | Rebuilds `workflow.json` from `cleaner.js` so the n8n code and the tested code stay identical | `node n8n/make-workflow.js` |

Notes:
- The Claude request uses the server-side refusal fallback (`fallbacks: "default"` plus the `anthropic-beta: server-side-fallback-2026-07-01` header). If Claude declines a request, the API retries it on a fallback model on its side. To turn this off, delete both.
- To reuse this in another workflow (e.g. lead extraction for agency clients), keep `extractJson` and write a new `validateX()` for that step's fields.
- What the workflow does **not** do yet: it doesn't automatically ask the AI again when validation fails. The caller gets a 422 and can retry. To add a retry, connect the IF node's FALSE branch back into `Build Claude Request` through a counter, and stop after 2 attempts.
