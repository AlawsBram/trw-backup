# Build - Stop Looking For Inspiration

This is an IDEA lesson, so the "build" is two ready-to-use files:

| File | What it is | How to use it |
|---|---|---|
| `unstuck-card.md` | The lesson's anti-resistance method (observe → bird's-eye → goal → success → ONE thing → execute), plus a "freestyle check" before changing anything | Run it whenever you feel stuck or unmotivated. 5 minutes, then act. |
| `outreach-tracker.csv` | A tracking sheet for agency outreach, so you collect the **data** the lesson says you need before you start adjusting | Import into Google Sheets (File → Import → Upload). Delete the example row. One row per message sent. |

## Tracker rules
1. Put the campus guide's template in a note as **V1**. Don't edit it until 50 rows say `sent = yes`.
2. Reply rate = rows with `replied = yes` ÷ rows with `sent = yes`.
3. Read the `their_words_or_objection` column at 50 sends. Change ONE thing → **V2** → next 50.

## Optional upgrade later (n8n)
When you're comfortable, you can automate the logging on your self-hosted n8n (flow.titanstudy.com): a **Gmail Trigger** node watching for replies → **Google Sheets** node (Update Row, matched by contact email) setting `replied = yes`. Only do this *after* you've run the tracker by hand for a while. Same lesson: master the manual way first.
