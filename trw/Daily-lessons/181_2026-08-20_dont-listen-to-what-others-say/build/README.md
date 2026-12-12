# Build - "Let the work talk" kit

The lesson is a mindset pep-talk (IDEA type), so there's no automation to build. It does imply three reusable assets, and they're all here, ready to use today:

| File | What it is | When to use it |
|---|---|---|
| `criticism-filter.md` | 3-question test to sort a comment into **noise** (ignore) or **signal** (act) | Whenever an opinion gets stuck in your head |
| `results-log.csv` | Spreadsheet template for stacking dated, measured results | Add one row every day |
| `proof-first-outreach.md` | Cold-message template that leads with a result, not an apology | Weekly, when you pick your best log row to show prospects |

**How to start (5 minutes):** import `results-log.csv` into Google Sheets (File → Import → Upload). Replace the example rows with your own real results, only numbers you actually measured. Print or pin `criticism-filter.md`.

**Optional upgrade later:** make an n8n workflow on flow.titanstudy.com with a **Form Trigger** node (fields: date, type, what, number, proof link) going into a **Google Sheets → Append Row** node pointing at the same sheet. Then you can log a result from your phone in 10 seconds. Add a **Schedule Trigger** (Sundays) → **Google Sheets → Get Rows** → **Gmail** node that emails you your weekly total, so you can see the stack growing.
