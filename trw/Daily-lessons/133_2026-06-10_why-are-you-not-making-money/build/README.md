# Build - Why Are You Not Making Money

This is an IDEA lesson, so the build is three reusable assets you can use today:

| File | What it is | How to use |
|---|---|---|
| `index.html` | **Bottleneck Mapper** - type in your numbers for each link (leads → outreach → replies → calls → offers → yes → paid → delivered). It highlights the weakest link, suggests a fix, checks comfort-work vs bottleneck hours, saves weekly history in your browser, and copies the result as Markdown. | Double-click to open in any browser. Works offline. No account, no API key. |
| `bottleneck-map-worksheet.md` | The same method as a printable/paper worksheet. | Print it or copy into a note every Sunday. |
| `n8n/workflow.json` | **Weekly reminder** for flow.titanstudy.com: Schedule Trigger (Sunday 18:00) → Google Sheets (reads a "Pipeline" tab) → Code (finds the biggest drop) → Send Email (your weekly bottleneck questions). | See setup below. |

## n8n setup (10 minutes)
1. Make a Google Sheet with a tab named `Pipeline` and columns: `week, leads, outreach, replies, calls, offers, yes, paid`. Add one row per week.
2. In n8n: **Workflows → Import from File** → pick `n8n/workflow.json`.
3. **Read Pipeline Sheet** node: connect your Google Sheets credential and paste your sheet URL.
4. **Send Reminder Email** node: connect an SMTP credential (e.g. a Gmail app password) and fill in sender/recipient. (Swap it for a **Telegram** node if you prefer.)
5. Click **Test workflow** - you should receive an email like: *"Weakest link: calls (3 replies -> 0 calls)"*.
6. Toggle the workflow **Active**.

Costs: nothing extra - uses your existing self-hosted n8n and free Google account.
