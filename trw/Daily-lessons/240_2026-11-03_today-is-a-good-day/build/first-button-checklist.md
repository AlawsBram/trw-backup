# First-Button Checklist (trading day) - 2 minutes, BEFORE opening any P&L

From Pope's lesson "Today Is a Good Day!": get the first button right and the rest of the day lines up.

Copy this block into your notes each morning and fill it in **before** you look at any numbers.

```
Date: ____________

1. First button (say it, then type it):
   "Today is a good day."

2. How I run today (one line):
   "I follow the bot's rules and judge it on the week, not the hour."

3. Pause limits - decided NOW, while calm:
   - Max daily loss before I pause the bot: ______ USDC
   - Pause immediately on: API errors / failed orders / stale price feed / ____________
   - Max manual trades today: ______ (default: 0)

4. Settings rule:
   No change to thresholds, sizes or markets today unless a pause limit was hit
   OR I write the reason + data first. Everything else waits for Friday review.

5. Only NOW open the dashboard/logs.  [ ]
```

## During the day - the proof-word alarm
If you think or say **"typical", "I knew it", "here we go again", "this always happens"**:
1. Stop. Hands off the bot settings for 30 minutes.
2. Re-read line 2 and line 3 above.
3. Has a limit in line 3 actually been hit?
   - **Yes:** it's a **fault**. Pause the bot and investigate properly.
   - **No:** it's **variance**, one bad moment. Log it in `bad-moment-log.md` and carry on.

## End of day (30 seconds)
- [ ] Did I type the first button before looking at P&L?
- [ ] Did every settings change have a written reason?
- [ ] Is every bad moment logged and tagged fault/variance?
