# Build: reusable sales-call clarity kit

This is an IDEA lesson (sales mindset), so the "build" is a set of assets you can use on today's calls:

- **`call-state-playbook.md`**: keep it open while dialling. It gives the one job for each state (gatekeeper → routing, owner → clarity + decision, no answer → voicemail + follow-up), the exact lines for common stalls, and the five allowed call outcomes.
- **`post-call-clarity-scorecard.md`**: a 10-point check to fill in right after each call. Change only your weakest line for the next 10 calls.
- **`call-outcome-log.csv`**: import into Google Sheets (File → Import → Upload). It has one row per call, with example rows included. Delete those once you start. Filter the `outcome` column: any row that isn't ADVANCED / DQ / YES / NO / ROUTED / VM is noise you need to fix.

**Optional next step (later):** point an n8n Google Sheets Trigger node at the log so it sends you a Telegram message each morning listing the day's `next_step_date` follow-ups, so the "disciplined follow-up" part runs itself.
