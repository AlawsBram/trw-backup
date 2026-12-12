# Build - Pipeline Audit kit

This lesson is an IDEA lesson ("audit your reps, not your time"). These files are the reusable tools that come out of it:

| File | What it is | How to use |
|---|---|---|
| `index.html` | Offline pipeline diagnosis tool | Double-click to open in a browser. Type your real counts, press **Diagnose**. It shows every conversion rate (the % of people who move from one step to the next), flags the weakest step, says what to fix, and writes a ready-to-paste feedback post for the campus chat. Press **Load example** to see a worked case. Data stays in your browser only. |
| `pipeline-audit-checklist.md` | Step-by-step audit checklist | Go through it before any big decision (switching niche, offer or course). |
| `pipeline-audit-log.csv` | Weekly tracking sheet | Import into Google Sheets (File → Import). Add one row every Sunday so you can see whether the weak step is improving. |

The "rough targets" in the tool (5% reply rate, 1 follow-up per contact, 30% of replies become conversations, 30% of conversations get a demo or proposal, 20% of proposals close) are rules of thumb for spotting the biggest drop, not official campus numbers. Check them against what the captains say is normal for your niche.

Optional later upgrade: an n8n workflow on flow.titanstudy.com with a `Schedule Trigger` (Sunday 18:00) → `Google Sheets` node (read this week's row) → `Code` node (same rate maths as `index.html`) → `Telegram` or `Gmail` node that sends you "your weakest step this week is X".
