# Build - Pattern Audit tools

This is an IDEA lesson, so the build is a reusable asset you can use today.

| File | What it is | How to use |
|---|---|---|
| `index.html` | Offline tool. **Audit** tab: list business and life stops, run the why-ladder (it warns you when an answer still blames something outside you), write your one sentence and your one change. **Daily log** tab: 3-minute nightly check-in with a streak count and a count of how often each reason repeats. It saves in your browser (localStorage, the browser's built-in storage) and exports Markdown. | Double-click to open in any browser. No internet, account, API key or server needed. |
| `pattern-audit.md` | The same method as a print/copy template, with a 14-day log. | Print it or paste into Google Docs / Notion. |

**Optional upgrade (not built, steps for later):** in n8n at flow.titanstudy.com, add a **Schedule Trigger** (every day 21:30) → **Telegram → Send Message** (or **Gmail → Send**) to yourself: "Did you do the change today? Where didn't you execute, and why? Reply in one sentence." Then a **Telegram Trigger** → **Google Sheets → Append Row** (date, reply) logs the answers. A Sunday **Schedule Trigger** → **Google Sheets → Get Rows** → **Code** node (count repeated words/reasons) → **Telegram** sends you the weekly summary. That keeps the daily introspection going even when you don't feel like opening the file.
