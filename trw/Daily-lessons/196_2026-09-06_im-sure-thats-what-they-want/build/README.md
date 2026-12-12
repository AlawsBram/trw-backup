# Build - Market Feedback Log kit
This lesson is an IDEA lesson ("every outreach conversation is research"), so the build is a reusable research kit for your agency outreach.

| File | What it is | How to use it |
|---|---|---|
| `index.html` | Market Feedback Log: a single-file browser tool. | Double-click to open. Write your assumptions, log each prospect conversation, and read the automatic batch review ("reacted to headline", "actually said price", "top unpitched problem", plus warnings). Data stays in your browser (localStorage). "Load example batch" shows the dental-clinic worked case from HOW-TO.md. "Export CSV" downloads your log. |
| `conversation-research-kit.md` | The question script, what to log, and the 10-conversation review checklist. | Keep it open during calls. |
| `feedback-log-template.csv` | The same log as a spreadsheet. | Import into Google Sheets if you prefer sheets to the HTML tool. |

No money, no API key, no server needed.

Optional later upgrade: add a **Webhook** node in your n8n at flow.titanstudy.com that receives each entry and appends it to a Google Sheet with the **Google Sheets** node (Append Row), so your log is backed up and shareable. The CSV columns above match that sheet's headers.
