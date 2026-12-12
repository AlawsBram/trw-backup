# Build - "I'm Stuck" Fallacy toolkit

This is an IDEA lesson, so these files are reusable assets you can use today. They don't depend on any one project.

| File | What it is | Use it when |
|---|---|---|
| `debug-packet-prompt.md` | A copy-paste prompt plus a level-2 "here are the docs" add-on and a 5-point self-check | Any time you see an error, in n8n, a Vercel deploy, a Python trading bot or anywhere else |
| `n8n/workflow.json` | An n8n **error workflow** called "Debug Packet on Error": Error Trigger → Code (builds the packet) → Gmail | You want n8n at flow.titanstudy.com to email you a ready-to-paste debug packet automatically whenever a workflow fails |

## Install the n8n error workflow (about 5 minutes)
1. In n8n: **Workflows → Add workflow → ⋯ menu → Import from File**, then pick `n8n/workflow.json`.
2. Open the **Email Packet To Me** node, connect your **Gmail** credential (OAuth (a "log in with Google" connection), free), and change `sendTo` to your own address. You can swap it for a Telegram or Discord node if you prefer.
3. **Save** it. Error workflows don't need to be activated to work.
4. In each workflow you care about (quiz emails, signup webhook, AI tutor), go to **Settings → Error workflow → "Debug Packet on Error"**, then save.
5. Make sure **Settings → Save failed production executions** is on, so the execution link in the email works.

## Test it
Make a test workflow: Webhook (or Schedule) trigger → Code node with `throw new Error('test packet');`. Set its error workflow, **activate** it and trigger it. Error workflows only fire on production runs (ones started by a trigger), not on manual test runs. You should get an email titled `[n8n FAIL] <workflow> -> <node>` containing the full packet.

The Code node logic has been checked locally with sample Error Trigger data. It produces the subject `[n8n FAIL] TitanStudy - Quiz Result Email -> Send results` and the full packet text. The JSON parses as valid.

## Then
Open the execution link from the email, copy the failing node, the node before it and one input item into the blanks, and paste the whole packet into Claude or ChatGPT.
