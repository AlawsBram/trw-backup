# Build - Strategist/Worker model split

This is an IDEA lesson, so the build is a reusable asset plus a working example.

| File | What it is | How to use it |
|---|---|---|
| `model-routing-card.md` | Checklist to label each AI step STRATEGIST or WORKER, plus strategist, worker and review prompt templates | Open it whenever you add or audit an AI step |
| `n8n/workflow.json` | Importable n8n workflow: strong model plans a TitanStudy quiz, cheap model writes each question | Import into flow.titanstudy.com (see below) |

## Import and run the n8n workflow
1. Get an OpenRouter API key: https://openrouter.ai/keys (add a few dollars of credit, or use `:free` models only).
2. In n8n: **Credentials -> New -> Header Auth**. Name: `OpenRouter`. Header name: `Authorization`. Value: `Bearer YOUR_KEY`.
3. **Workflows -> Import from File** -> pick `n8n/workflow.json`.
4. Open both HTTP Request nodes ("Strategist - plan quiz", "Worker - write one question") and select the `OpenRouter` credential.
5. Open **"Quiz settings"** and set `topic`, `level`, `count`. Check the two model slugs exist on https://openrouter.ai/models and swap in what you prefer:
   - `strategist_model` default: `anthropic/claude-sonnet-4.5` (any strong model)
   - `worker_model` default: `deepseek/deepseek-chat` (any cheap/free model)
6. Click **Execute workflow**. The last node, "Collect quiz", outputs the full quiz plus token usage for each role.
7. For production, replace the Manual Trigger with a Webhook node and add an HTTP Request node at the end that saves the quiz to TitanStudy.

## What good output looks like
```json
{
  "topic": "Photosynthesis",
  "level": "GCSE Biology",
  "questions": [
    {"n":1,"difficulty":"easy","question":"...","options":["...","...","...","..."],"answer":"...","explanation":"..."}
  ],
  "usage": {"strategist_tokens": 900, "worker_tokens": 2400, "worker_calls": 5, "failed_items": []}
}
```
If `failed_items` is not empty, the worker returned bad JSON for those questions - tighten the worker prompt before upgrading the model.
