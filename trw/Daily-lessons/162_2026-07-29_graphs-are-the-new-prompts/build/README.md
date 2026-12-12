# Build - Graphs Are The New Prompts

| File | What it is |
|---|---|
| `n8n/workflow.json` | Importable n8n workflow: the TitanStudy inquiry graph (14 nodes, no API key needed) |
| `graph-map-template.md` | Reusable checklist + node cards for mapping ANY automation before prompting |
| `titanstudy-inquiry-graph.md` | The same graph as a Mermaid diagram + node cards |

## Import and run
1. On https://flow.titanstudy.com go to **Workflows -> Add workflow -> ⋯ -> Import from File** and pick `n8n/workflow.json`.
2. Open **Inquiry In (Webhook)** and click **Listen for test event**.
3. From a terminal, send the test messages (replace the host if your test URL differs):
```bash
URL=https://flow.titanstudy.com/webhook-test/titan-inquiry
curl -s -X POST $URL -H 'Content-Type: application/json' -d '{"name":"Sam","email":"sam.parent@example.com","message":"Can I book another session this week?"}'
curl -s -X POST $URL -H 'Content-Type: application/json' -d '{"name":"Jo","email":"jo@example.com","message":"How much does it cost?"}'
curl -s -X POST $URL -H 'Content-Type: application/json' -d '{"name":"Al","email":"al@example.com","message":"I want a refund, I was charged twice"}'
curl -s -X POST $URL -H 'Content-Type: application/json' -d '{"name":"X","email":"bad","message":"hi"}'
```
Expected results: Sam gets `auto_reply` mentioning GCSE Maths and Ms Patel. Jo gets `auto_reply` with the pricing link. Al gets **202** `waiting_for_approval`. The last one gets **400**.

The node logic was tested outside n8n with Node.js and gave exactly those four results. The workflow JSON was checked to be valid, with every connection pointing to a real node. It has **not** been run inside a live n8n instance yet, so do the curl test above once after importing.

## Make it real
- **2 Check CRM (mock)**: replace with a **Google Sheets -> Get Row(s)** node (filter column `email`) or your TitanStudy database, keeping the output fields `existing` and `record`.
- **7a**: add a **Telegram -> Send Message** or **Gmail -> Send** node after it, with the text `{{ $json.approval_text }}`.
- **7b**: add **Gmail -> Send** (to `{{ $json.email }}`, body `{{ $json.draft }}`) before or after the respond node.
- **1 Classify**: optionally swap for an AI node with the one-line label prompt from HOW-TO step 8. Keep the same output fields so nothing else in the graph changes. That's the point of the graph.
