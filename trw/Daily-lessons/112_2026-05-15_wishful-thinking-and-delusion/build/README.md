# build/ - Lesson 112: Wishful Thinking and Delusion

This is an IDEA lesson, so the "build" is a set of reusable tools that turn the lesson into a habit for the student's **Polymarket trading bots**.

| File | What it is | Use it when |
|---|---|---|
| `main.py` | Reality Check script. Compares your bot's real trade log against the belief you wrote down **before** you started. Prints a verdict: NOT ENOUGH DATA / ON TRACK / ADJUST / DELUSION ALARM. | Every Sunday, or before you add money to a bot. |
| `thesis.json` | Your written-down belief and your "I was wrong" lines (min trades, stop ROI, max flat days, expected win rate, max Brier score). | Fill it in **once per strategy version, before** looking at results. Never edit it after - make a new version instead. |
| `trades.csv` | Example trade log (60 made-up trades, generated so the bot believes it wins 90% but really wins about 82%). Replace with your own. | Swap in your bot's export. |
| `reality-check-prompt.md` | Paste-in AI prompt that labels any belief as evidence / wishful thinking / delusion and forces one next move. | Non-trading beliefs too: TitanStudy features, outreach offers, n8n projects. |
| `requirements.txt` | Empty on purpose - standard library only. | - |

## Run it

```bash
python3 main.py                          # uses the example files
python3 main.py my_trades.csv my_thesis.json
```

Exit code is `2` on DELUSION ALARM, `0` otherwise, so a cron job or an n8n **Execute Command** node can react to it (for example, send you a Telegram message and flip the bot to paper-trading mode).

## trades.csv columns

`date` (YYYY-MM-DD), `market`, `side`, `stake` (USDC risked), `pnl` (realised profit/loss in USDC, negative for a loss), `predicted_prob` (optional - the probability your bot believed), `outcome` (optional - 1 if your side won, 0 if not), `strategy_version` (e.g. v1, v2).

If your bot doesn't log yet, add one line at the point it settles a trade that appends a row to this CSV. Closed positions for a wallet can also be pulled from Polymarket's public Data API (`https://data-api.polymarket.com/closed-positions?user=<your-wallet-address>`) - check the field names in https://docs.polymarket.com before mapping them.

## What the verdicts mean

- **NOT ENOUGH DATA** - fewer trades than your own minimum. Saying "it works" is wishful thinking, and so is saying "it's dead". Keep testing small.
- **ON TRACK** - the numbers agree with the belief. Keep going, keep checking.
- **ADJUST** - drifting the wrong way but not past your line. Change ONE thing.
- **DELUSION ALARM** - a line you set yourself has been crossed. Carrying on unchanged is exactly what the lesson calls delusion. Pause live money, ask "what am I missing?", make `v2`, re-test small.
