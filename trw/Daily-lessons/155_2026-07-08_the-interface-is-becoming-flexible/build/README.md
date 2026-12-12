# Build folder - The interface is becoming flexible

This is an IDEA lesson, so the main asset is a reusable worksheet. There is also a working n8n workflow that shows the lesson's own example (website lead → qualify → owner's phone + CRM) applied to TitanStudy.

| File | What it is |
|---|---|
| `input-system-output-worksheet.md` | Fill this in before building any workflow (yours or a client's). Input → access → system → approval → output → only then tools. |
| `n8n/workflow.json` | Importable n8n workflow: TitanStudy trial-lesson form → score lead → reply to site + log to Google Sheet + Telegram ping if hot / Gmail if not. |
| `score.js` | The same scoring code as the workflow's Code node, so you can test and tweak it locally: `node score.js` |

## Import and run the workflow
1. Open https://flow.titanstudy.com → **Workflows → Import from File** → pick `n8n/workflow.json`.
2. Create credentials and select them in the three nodes that show a red warning:
   - **Google Sheets** (OAuth2) — make a sheet with a tab called `Leads`, header row:
     `parent_name, email, phone, student_year, subject, exam_date, budget_per_hour, message, source, score, tier, reasons, summary, received_at`
     then paste the sheet ID (the long code in its URL between `/d/` and `/edit`) into the node.
   - **Telegram** — talk to @BotFather in Telegram, `/newbot`, copy the token into an n8n Telegram credential. Message your bot once, then open `https://api.telegram.org/bot<TOKEN>/getUpdates` to read your chat ID; paste it into the node.
   - **Gmail** (OAuth2) — put your own address in *To*.
3. Click **Test workflow**, then in a terminal send a fake lead:
   ```bash
   curl -X POST https://flow.titanstudy.com/webhook-test/titanstudy-trial-lead \
     -H 'Content-Type: application/json' \
     -d '{"parent_name":"Sarah K","email":"sarah@example.com","phone":"07700 900123","student_year":"Year 11","subject":"GCSE Maths","exam_date":"2027-01-20","budget_per_hour":35,"message":"Predicted a 4, needs a 6 for sixth form. Can we start this week?"}'
   ```
   Good result: the curl prints `{"ok":true,...}`, a new row appears in `Leads`, and your phone buzzes with a 🔥 Telegram message. Send one with only an email → you get an email instead, no ping.
4. Point the TitanStudy trial-lesson form's submit at `https://flow.titanstudy.com/webhook/titanstudy-trial-lead` (the production URL, no `-test`) and switch the workflow **Active**.

## Want WhatsApp instead of Telegram?
Swap the Telegram node for n8n's **WhatsApp Business Cloud** node. It needs a Meta developer app and a verified business number (free tier for low volume, but more setup). Telegram is the zero-cost way to prove the idea first.

## Next level ("best" version from the lesson)
Add a second workflow: **Telegram Trigger** → **AI Agent** node (Claude model) with a **Google Sheets tool** that reads the `Leads` tab. Then you can text the bot "is Sarah worth calling?" and it reads her row, past messages and suggests the next step. Same data, new interface — that is the whole lesson.
