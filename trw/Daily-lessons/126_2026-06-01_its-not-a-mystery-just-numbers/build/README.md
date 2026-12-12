# Build - "It's not a mystery, just numbers"

This is an IDEA lesson (mindset + sales method). The reusable assets it implies are a **funnel tracker** and a **diagnosis checklist**, so those are built here and ready to use today.

| File | What it is | How to use |
|---|---|---|
| `index.html` | **Funnel Leak Finder** - offline tool. Type leads / opened / replied / calls / closed; it shows each conversion rate against rough benchmarks, names your weakest step and gives the matching questions from the lesson. Warns you when you have under 50 leads (then the fix is more reps, not rewriting). "Save" keeps weekly history in your browser. | Double-click to open in any browser. No internet, no account, no API key. |
| `outreach-funnel-tracker.csv` | Google Sheets template with formulas for open/reply/call/close rate, plus "weakest step" and "one change tested" columns. Comes with 2 example rows (dental clinic outreach). | sheets.google.com → File → Import → Upload → this file. Delete the example rows and add one row per week. |
| `funnel-diagnosis-checklist.md` | 15-minute Sunday review: count, sample-size check, find the leak, offer clarity test, 10-second pitch template, prospecting habit. | Copy into Notion/Google Docs, or print it. |

## Optional next step (automate the counting in n8n)
On flow.titanstudy.com: **Schedule Trigger** (Sundays 18:00) → **Gmail** "Get Many" (label `outreach-sent`, last 7 days) → **Gmail** "Get Many" (label `outreach-replied`) → **Code** node (count items in each, return `{leads, replied}`) → **Google Sheets** "Append Row" into the tracker. Label emails in Gmail as you send or get replies; calls and closes you still type in by hand.
