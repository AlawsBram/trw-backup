# Build - Think and Sprint Pace Tracker

This is an IDEA lesson, so the build is a reusable tool for applying it, not an automation.

## What's here
- `index.html` - a self-contained pace tracker for your agency outreach. Open it in any browser (double-click). No install, no account, no API key, no server. Data is saved in your browser's localStorage (local storage - a small private save-box inside the browser), so use the same browser each time, and press **Export CSV** now and then as a backup.

## How to use it
1. **Set your daily floor** (default 10 messages - the lesson's example).
2. Each morning, tick the boxes in **Gear Question** and press **Pick my gear**. It tells you Sprint, Marathon or Recalibrate and what that means today.
   - Any recalibrate signal wins (no point sprinting the wrong way).
   - Otherwise any real sprint trigger -> Sprint (write an end date in the note).
   - Otherwise -> Marathon (most days).
3. Each evening, **log the day** (messages, follow-ups, replies, calls, gear, note).
4. Read the **Weekly Direction Check**. It warns you when:
   - 100+ messages and 0 positive replies -> recalibrate the message/offer/niche,
   - you missed your floor on too many days -> shrink the floor,
   - you had more than 3 sprint days -> check they were real triggers.
5. Watch the **running total** grow - that's the compounding the lesson talks about.

## Optional later upgrade (n8n on flow.titanstudy.com)
Export the CSV to a Google Sheet, then: **Schedule Trigger** (Sunday 18:00) -> **Google Sheets** (read last 7 rows) -> **Code** (sum messages/replies, compute reply rate) -> **IF** (messages >= 100 AND replies = 0) -> **Telegram** ("Recalibrate: change the message, not the volume"). Same rule as the tool, just pushed to your phone.
