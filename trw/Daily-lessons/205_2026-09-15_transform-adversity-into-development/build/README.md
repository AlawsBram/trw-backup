# Build - Adversity Debrief tools

This is an IDEA lesson, so the build is a reusable asset you can use today.

| File | What it is | How to use |
|---|---|---|
| `index.html` | Offline debrief tool. Walks you through the lesson's five questions, suggests which of the five responses fits, saves debriefs in your browser (localStorage, the browser's built-in storage) and exports Markdown. | Double-click to open in any browser. No internet, account, API key or server needed. |
| `adversity-debrief.md` | The same debrief as a plain template. | Copy it into Notion, Google Docs or a notebook after every setback. |

**Optional upgrade (not built, steps for later):** in n8n at flow.titanstudy.com, add a **Schedule Trigger** (every Friday) → **Google Sheets → Get Rows** (this week's outreach log) → **Code** node (reply rate per subject line / niche) → **Gmail → Send** to yourself: "This week's batch: X% replies. Time to debrief, open index.html." That way the debrief happens every week instead of only when you remember.
