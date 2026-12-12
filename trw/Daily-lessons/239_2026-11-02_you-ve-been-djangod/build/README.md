# Build - Winter Ledger + Winter Plan

**Lesson type: IDEA** (mindset). The reusable asset this lesson implies is a way to **see your left hand**: a daily log of the unseen work, measured against your own minimums, with right-hand time (lifestyle and flex scrolling) counted honestly.

## Files
- `index.html` is the **Winter Ledger**. It's a single file: no install, no login, no API key, no server, no money.
- `winter-plan.md` is a fill-in template for your winter, plus the Sunday "wrong hand" check questions.

## How to use the ledger
1. Double-click `index.html` to open it in Chrome, Firefox or Edge.
2. **Section 1:** write your chains line, set your winter start and end dates (for example 90 days), and adjust the daily minimums. The defaults suit a new AI-automation agency: 20 outreach, 10 follow-ups, 1 demo, 1 build hour. Then set a right-hand limit in minutes. Click **Save winter plan**.
3. **Every night (Section 2):** enter today's real numbers and your right-hand minutes from your phone's Screen Time, plus one honest line about what you did when you slipped. Click **Log today**.
4. **Every Sunday (Section 3):** read the 7-day stats and the verdict, then change ONE thing for next week.
5. **Export CSV** to back up your data or paste it into a Google Sheet.

Data is saved in your browser's localStorage (a small storage space inside the browser). If you clear browser data or switch browsers, it's gone, so export a CSV each week.

## Optional upgrade later
Make it automatic with your self-hosted n8n (flow.titanstudy.com):
**Schedule Trigger** (21:00 daily) → **Google Sheets: Read** (count today's rows in your outreach sheet) → **Telegram: Send Message** ("Outreach today: 14/20. Left hand, not right hand."). That way the numbers come from your real lead sheet instead of memory.
