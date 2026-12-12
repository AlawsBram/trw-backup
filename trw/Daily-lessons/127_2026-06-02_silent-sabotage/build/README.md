# Build folder - Silent Sabotage
This is an IDEA lesson, so the build is reusable assets:

- `end-user-buyin-kit.md` - owner questions, the end-user interview script, a "don't say / say instead" framing list, a build & handover checklist, and sabotage warning signs. Use it on every client deal.
- `n8n/workflow.json` - "Client Usage Alarm": a daily n8n workflow that counts how many times each client workflow ran in the last 7 days (via the n8n public API) and emails you if any falls below the number you expect. Silent sabotage is silent - this makes it loud.

## Setting up the usage alarm
1. In n8n (flow.titanstudy.com): Settings → n8n API → Create an API key.
2. Workflows → Import from file → choose `n8n/workflow.json`.
3. Open the **Watch list** Code node and replace the example entries with your real client workflow IDs (the ID is in the workflow's URL: `/workflow/<ID>`) and the minimum runs per week you expect.
4. Open **Get executions (n8n API)**: create a "Header Auth" credential with Name `X-N8N-API-KEY` and Value = your API key. If the client's workflows live on a different n8n, change the URL to that instance.
5. Open **Email alert**: add an SMTP credential (e.g. Gmail with an app password) and set the from/to addresses.
6. Click "Test workflow" once, then activate it. It runs every day at 09:00.

Note: the API returns up to 250 executions per call; if a workflow can exceed 250 runs a week it is clearly being used, so the count simply caps at 250, which is fine for an under-use alarm. Also make sure the workflows you watch save successful executions (Workflow settings → "Save successful production executions"), or they won't be counted.
