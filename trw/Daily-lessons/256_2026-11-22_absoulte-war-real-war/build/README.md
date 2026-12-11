# Build - Absolute War & Real War

Two ready-to-use assets:

1. **`main.py`**: Friction Calculator. Turns a backtest's "absolute war" profit into a "real war" estimate after edge decay, fees, slippage, adverse fills, missed fills and downtime, and gives a verdict (DEAD / FRAGILE / WORKABLE / ROBUST).
   - `python3 main.py` runs the example
   - `python3 main.py --template > my_bot.json` makes a config for you to edit
   - `python3 main.py my_bot.json` runs your numbers
   - No installs (see `requirements.txt`), no API key.
2. **`real-war-checklist.md`**: a fill-in checklist for any plan (bot, n8n workflow, client offer, TitanStudy feature): dream version, friction table, guesses to check, realistic version, smallest test, kill line.
