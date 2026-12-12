# Build - reusable assets for "Its Not Just the Courses"
This is an IDEA lesson, so the build is a small toolkit you can use today (no money, no API key, no server):

| File | What it's for | When |
|---|---|---|
| `weekly-real-world-scorecard.md` | Plan + track only outside-the-course numbers (outreach, replies, calls, clients, money) | Copy every Monday, review Sunday |
| `objection-log.csv` | Log every prospect objection/question in their exact words. Two example rows included - delete them when you start | Same day you hear it |
| `learn-next-prompt.md` | AI prompt that reads your log + scorecard and picks the ONE next lesson to study | Sunday review |

How to use: import `objection-log.csv` into Google Sheets (File -> Import), keep the scorecard as a doc or note, and on Sunday paste both into the prompt.

Optional upgrade later: an n8n workflow on flow.titanstudy.com with a **Form Trigger** node (quick "log an objection" form on your phone) -> **Google Sheets** node (append row), plus a **Schedule Trigger** every Sunday -> **Google Sheets** (read rows) -> **AI Agent** node with the learn-next prompt -> **Gmail** node to email you the weekly verdict. Only build this once you've used the manual version for 2+ weeks - building it first would be the exact trap the lesson warns about.
