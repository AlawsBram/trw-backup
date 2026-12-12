# Bad-Moment Log

One line per setback. The point is to file each problem as **one bad moment**, not as **proof** that the day or the strategy is ruined.

**Tags:**
- **fault**: a real problem (a bug, a limit breached, an API error, bad data). It needs action.
- **variance**: the normal random ups and downs. No action, just log it.

| Date | What happened | Fault / Variance | What I did | Proof words caught? |
|------|---------------|------------------|------------|---------------------|
| 03 Nov | -18 USDC on 2 overnight Polymarket positions | variance | nothing, one bad moment | yes ("here we go again"), re-read the morning line |
| 03 Nov | Order failed: API timeout x3 | fault | paused bot, checked RPC/API status, restarted | no |
|  |  |  |  |  |

## Friday review (10 minutes)
1. Count the **fault** rows. Fix the root cause of each one (code, keys, data source).
2. Count the **variance** rows and add up their total P&L. Is it inside what the strategy's backtest said to expect?
   - **Inside:** change nothing. The bot is behaving normally.
   - **Outside over a decent sample:** now you can change settings, backed by a backtest, not a mood.
3. Count the **proof words caught** column. Fewer each week means the mantra is starting to stick.
