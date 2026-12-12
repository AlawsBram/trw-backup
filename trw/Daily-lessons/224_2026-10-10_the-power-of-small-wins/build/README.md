# Build - The Power of Small Wins

IDEA lesson, so the build is a reusable tracking tool you can use today.

| File | What it is | How to use |
|---|---|---|
| `index.html` | **Win Log** - an offline app. Set your big goal and daily minimum, log wins as Action / Result / Lesson, star big ones, and see your streak, weekly count and a "spiral" meter (up / flat / down). Has a belief-rewrite box and a Sunday review summary. | Double-click to open in any browser. No account, server or API key. Data stays in the browser's localStorage (saved storage on your computer) - use **Export CSV** to back up or move to Google Sheets, **Import CSV** to restore. |
| `win-log-template.md` | The same system on paper / in markdown. | Copy weekly, fill in daily. |

Spiral meter logic:
- **UP** - logged wins on 4+ of the last 7 days, and at least one Result or Lesson.
- **FLAT** - 2-3 days with wins, or only Actions (warns you to check your offer if it stays like this).
- **DOWN** - 0-1 days with wins in the last 7 → "take one small action today".

Optional upgrade later: an n8n workflow on flow.titanstudy.com (Schedule Trigger at 21:00 → Telegram node asking "What was today's win?" → Telegram Trigger reply → Google Sheets "Append Row") so you log from your phone.
