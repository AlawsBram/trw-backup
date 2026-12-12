# Build - Map The System First

This lesson is about **thinking, not building**, so the main assets are tools you can reuse for any workflow. There's also one n8n skeleton that was built from the worked map.

| File | What it is | Use it when |
|---|---|---|
| `system-map-worksheet.md` | Fill-in sheet: one-sentence goal, input/output per box, branches, loop exits, a "where each field comes from" table, finger test | Before you build any workflow with 4+ steps |
| `challenge-my-map-prompt.md` | Copy-paste prompt that makes Claude/ChatGPT check your map: find missing conditions, simplify steps, tighten loops | After you draw v1 yourself |
| `titanstudy-enquiry-map.md` | Worked example: the TitanStudy enquiry flow as a Mermaid diagram and a box table | As a model of what "finished" looks like |
| `n8n/workflow.json` | Importable n8n workflow built from that map (14 nodes) | To start building on flow.titanstudy.com |

## Import the n8n workflow
1. Open https://flow.titanstudy.com, then go to **Workflows**, then **Import from File**, and pick `n8n/workflow.json`.
2. It needs **no credentials**. The end nodes are **No Operation** placeholders, and the duplicate lookup is a Code node with a hard-coded list.
3. Test it: open the Webhook node, click **Listen for test event**, then send:
   ```bash
   curl -X POST https://flow.titanstudy.com/webhook-test/titanstudy-enquiry \
     -H 'Content-Type: application/json' \
     -d '{"name":"Amy","email":"mum@example.com","phone":"07123456","subject":"Maths","year_group":"Year 11","message":"mock exam soon"}'
   ```
   Expected result: it ends in **END: Sales** with score 100. Send it again with `"email":""` and the loop should run 3 times, then end in **Human Review**. Send it with `"email":"existing.parent@example.com"` and it should end in **Update Record + Tell Tutor**.
4. Replace the placeholders one at a time:
   - Duplicate lookup: Google Sheets "Get rows" or Postgres.
   - Sales: Gmail with the Cal.com link, plus Telegram.
   - Nurture: add to your email list.
   - Human review: Google Sheets "Append row".

   Run the three tests again after each swap.

I checked the Code nodes' logic offline with Node.js. A perfect enquiry scored 100, and an enquiry with no email stopped after 3 attempts.
