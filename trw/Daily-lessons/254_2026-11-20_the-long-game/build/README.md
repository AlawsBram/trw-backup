# Build - Long-game outreach kit

This lesson is an IDEA lesson, so the build is a set of reusable assets for playing the long game with agency outreach:

| File | What it is |
|---|---|
| `long-game-nurture-sequence.md` | 6 value-first follow-up emails (touches) to copy and personalise |
| `weekly-long-game-scorecard.md` | A 5-minute Friday check to see if your list is getting warmer |
| `n8n/workflow.json` | Importable n8n workflow: drafts each day's due follow-ups in Gmail and moves the dates forward |

## Google Sheet setup (needed for the n8n workflow)
Create a sheet with a tab called **`Leads`** and these column headers in row 1, exactly:

`email | first_name | business | niche | stage | touch_count | last_touch | next_touch | notes`

- `stage`: one of `cold`, `nurture`, `warm`, `client`, `stop`. Rows marked `client` or `stop` are never emailed.
- `touch_count`: a number from 0 up. The workflow sends touch `touch_count + 1` (1 to 6, after which it loops back to touch 4).
- `next_touch` / `last_touch`: dates written as `YYYY-MM-DD` (e.g. `2026-12-14`).

## Importing the workflow into n8n (flow.titanstudy.com)
1. In n8n, go to **Workflows → Import from File** and choose `n8n/workflow.json`.
2. Open the **Get Leads** node, pick or create a *Google Sheets OAuth2* credential, and choose your spreadsheet and the `Leads` tab. Do the same on **Update Lead**.
3. Open **Create Gmail Draft** and pick or create a *Gmail OAuth2* credential.
4. Click **Test workflow**. Check Gmail → Drafts: you should see one draft per due lead, and their `next_touch` in the sheet should have moved 21 days ahead.
5. When it looks right, switch the workflow to **Active**. It runs weekdays at 08:00.

It only creates **drafts**. You read and send them yourself, so nothing embarrassing goes out automatically and your send volume stays under your control (the survival rule).

Edit the email bodies in the **Pick Due Leads + Touch** Code node, in the `TOUCHES` list.
