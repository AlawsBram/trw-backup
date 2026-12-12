# Build - The Choice is Yours

IDEA lesson, so the build is a reusable decision kit rather than an automation.

## Files
- `index.html` - self-contained tool. Open it in any browser (double-click). No install, no internet, no API key. It:
  1. scores your stability (Stable / Shaky / Critical) from 6 yes/no questions plus a "need money now" red flag,
  2. tells you which mode you're in (cash first / protect the base / free to build),
  3. lets you enter up to 3 options and flags any "burn the boats" option (worst case you can't survive),
  4. generates an options + clarity question you can paste into the campus chat,
  5. writes your ownership statement. Everything saves in your browser (localStorage, meaning it stays on your own computer) and can be copied out as text.
- `direction-worksheet.md` - the same method on paper / in a notes app.

## How to use
Open `index.html`, fill it top to bottom, press **Copy summary**, paste it at the top of your agency notes. Re-open it monthly and update the ground check.

## Possible later upgrade
A monthly n8n reminder on flow.titanstudy.com: **Schedule Trigger** (1st of each month) → **Gmail** node sending yourself a link to the worksheet and last month's summary pulled from a **Google Sheets** node. Not needed to use the lesson.
