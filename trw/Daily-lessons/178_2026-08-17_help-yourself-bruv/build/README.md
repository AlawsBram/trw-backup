# Build folder - Help Yourself Bruv

This was an **IDEA** lesson (mindset: shape your environment instead of relying on willpower). It points to two reusable assets, both built here:

## 1. `environment-checklist.md`
A printable checklist covering the night-before prep, the start-of-session setup, one-time "make good easy / make bad annoying" setup, and a weekly review. Use it today, no setup needed.

## 2. `n8n/workflow.json` - Night-before outreach prep
This does the lesson's "have the list ready the day before" for you, every night, on your self-hosted n8n (flow.titanstudy.com).

**What it does:** every night at 21:00 it reads your `Leads` Google Sheet, takes the next 20 rows whose `status` is `new`, marks them `queued` with tomorrow's date, and emails you a "morning brief" listing each lead and its personal hook. You wake up and the work is already laid out.

**Nodes:** Schedule Trigger → Google Sheets (read) → Filter (`status = new`) → Limit (20) → splits into:
- Edit Fields/Set (`status = queued`, `queued_for = tomorrow`) → Google Sheets (update, matched on `row_number`)
- Code (builds the brief text) → Gmail (send to yourself)

**Sheet layout needed** (tab named `Leads`, row 1 = headers):
`business_name | website | email | personal_hook | status | queued_for`
Put `new` in `status` for every fresh lead.

**To import:**
1. In n8n: Workflows → Import from File → choose `workflow.json`.
2. Open both Google Sheets nodes. Pick your Google Sheets credential (OAuth2) and paste your sheet URL in place of `PASTE_YOUR_GOOGLE_SHEET_URL_HERE`.
3. Open the Gmail node. Pick your Gmail credential and replace `PASTE_YOUR_OWN_EMAIL`.
4. Check the n8n timezone (Settings, or the workflow settings) so "21:00" means *your* 21:00.
5. Click **Test workflow** once with 3-4 test rows, check the sheet and your inbox, then toggle **Active**.

No paid API needed. It uses free Google OAuth credentials and the n8n server you already run.
