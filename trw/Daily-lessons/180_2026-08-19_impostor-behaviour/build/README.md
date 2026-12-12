# Build assets - Impostor Behaviour (IDEA lesson)

This was a mindset lesson, so there's no automation to build. Instead, two reusable tools you can use today:

- `impostor-to-evidence-worksheet.md` — a 10-minute fill-in sheet: catch the voice → ask the two questions → separate story from fact → list evidence → decide → act within 10 minutes → record what happened.
- `evidence-log.csv` — your running proof file (one example row included). Open in Google Sheets (File → Import) or Excel. Add a row after every brave action. When the impostor voice shows up, read this file before arguing with it.

Optional later upgrade: an n8n flow on flow.titanstudy.com with a **Schedule Trigger** (daily 9pm) → **Google Sheets** node (read today's rows from the log) → **IF** node (zero rows today?) → **Telegram** node sending "No brave action logged today — do the smallest one now." That turns the "brave-action count" check into an automatic nudge.
