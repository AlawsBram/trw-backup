# Build - Small Wins Compound

This is an IDEA lesson (mindset), so the build is a set of reusable tools for collecting **evidence** of small wins, applied to the student's AI-Automation agency outreach.

## What's here
| File | What it is | How to use |
|---|---|---|
| `win-log.html` | Self-contained win log. No install, no account, no internet. Saves in your browser's localStorage (a small storage box inside the browser). | Double-click to open in Chrome/Firefox. Fill in your gap, set a daily target, log each WIN or LEARN with evidence. It shows today / 7-day counts, a streak, warns when you write "failed", and flags a downward spiral after 2 idle days. "Export CSV" downloads everything. |
| `daily-outreach-scorecard.md` | Paper/Notion version of the same method plus a weekly look-back and spiral warning signs. | Copy the block once a day. |

Note: localStorage is per browser and per device. Export CSV weekly as a backup; clearing browser data wipes the log.

## Optional upgrade: weekly evidence report from n8n (flow.titanstudy.com)
Not built as a JSON file here because it depends on your own Google and Telegram credentials; these are the exact steps.

1. Make a Google Sheet called **Win Log** with columns: `date | type | what | evidence`. Import `win-log.csv` from the HTML tool, or log straight into the sheet from your phone.
2. In n8n, create a new workflow and add:
   - **Schedule Trigger** - Rule: weeks, Sunday, hour 18.
   - **Google Sheets** - Credential: Google Sheets OAuth2. Operation: *Get Row(s)*. Document: Win Log. Sheet: Sheet1.
   - **Code** (JavaScript, "Run Once for All Items"):
     ```js
     const weekAgo = Date.now() - 7 * 864e5;
     const rows = $input.all().map(i => i.json).filter(r => new Date(r.date).getTime() >= weekAgo);
     const wins = rows.filter(r => r.type === 'WIN');
     const lessons = rows.filter(r => r.type === 'LEARN');
     const text = `Weekly evidence report\n` +
       `Wins: ${wins.length} | Lessons: ${lessons.length}\n\n` +
       `Top wins:\n${wins.slice(-3).map(w => '- ' + w.what).join('\n') || '- none logged: do ONE action tomorrow'}\n\n` +
       `Lessons:\n${lessons.slice(-3).map(l => '- I learned that ' + l.what).join('\n') || '- none'}`;
     return [{ json: { text } }];
     ```
   - **Telegram** - Credential: your bot token from @BotFather. Resource: Message. Operation: *Send Message*. Chat ID: your own chat ID (message @userinfobot to get it). Text: `{{ $json.text }}`.
3. Click **Test workflow**. Good output: one Telegram message listing your week's win count, top 3 wins and lessons.
4. Toggle the workflow **Active**.

Result: every Sunday the evidence comes to you, even on weeks you'd rather not look - which is exactly when the downward spiral starts.
