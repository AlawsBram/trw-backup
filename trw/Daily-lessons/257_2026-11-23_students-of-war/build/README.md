# Build - Students of War

IDEA lesson, so the build is a reusable asset:

- `hardship_test.py`: stress-tests a trading bot's closed-trade history (CSV with a `pnl` column). It reports a 6-check score and a verdict: BATTLE-TESTED / UNPROVEN / SURVIVING ON LUCK. Standard library only.
  - Try it: `python3 hardship_test.py sample_trades.csv --fee 0.05` (expect 2/6, SURVIVING ON LUCK)
  - Your data: `python3 hardship_test.py trades.csv --fee 0.02 --top 5 --sims 10000`
- `battlefield-map.md`: a one-page worksheet to fill in per bot, covering resources, enemy, adaptation, time pressure, win-without-fighting options, and the decision.
- `sample_trades.csv`: 60 example trades from a "lucky" long-shot bot.
