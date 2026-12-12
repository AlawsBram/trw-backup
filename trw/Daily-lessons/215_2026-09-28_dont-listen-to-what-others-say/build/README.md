# Build - Dont Listen to What Others Say

This is a mindset (IDEA) lesson, so there's no software to build. These are two ready-to-use assets that turn the idea into a daily habit for your AI-Automation agency outreach.

| File | What it is | How to use it |
|---|---|---|
| `noise-or-signal-filter.md` | The 3-question checklist that sorts criticism into **NOISE** (ignore and turn into fuel) or **SIGNAL** (act on it) | Run it every time a comment stings. It takes about 30 seconds. |
| `proof-stack-log.csv` | A results log with one row per doubt and per day of work, plus your outreach numbers | Import into Google Sheets (File → Import → Upload) or open in Excel or LibreOffice. Delete the 2 example rows and start logging. |

## Daily routine (5 minutes)
1. Something negative comes up, so you add a row and run the filter.
2. If it's NOISE, do the fuel action that day. If it's SIGNAL, test one fix.
3. At the end of the day, fill in `outreach_sent`, `replies`, `calls_booked`, `demos_built` and `clients_closed`.
4. On Sunday, sum the columns. The rows of results are your "work talking later". Share a result only once it's real.

## Optional upgrade later
If you want it automatic, build a tiny n8n workflow on flow.titanstudy.com:
1. A **Form Trigger** node with the fields from the CSV.
2. A **Google Sheets** node with "Append Row" pointed at your imported log.
3. A **Schedule Trigger** node every Sunday at 18:00, then a **Google Sheets** node to read the rows, a **Code** node to sum the week's numbers and count NOISE vs SIGNAL, and a **Gmail** or **Telegram** node to send yourself the weekly summary.

It needs no paid API, just your Google credentials in n8n.
