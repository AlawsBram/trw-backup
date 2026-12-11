# Build - Semmelweis Reflex toolkit

This is an IDEA lesson, so the "build" is a reusable tool plus a checklist, aimed at the student's Polymarket and crypto trading bots.

| File | What it is |
|---|---|
| `main.py` | Python script (standard library only). `math` = multiplication reality check, `log` = record a reflex moment, `review` = judge it later. |
| `requirements.txt` | Empty on purpose. Nothing to install. |
| `reflex-checklist.md` | A 4-part checklist to run whenever a result or a lesson makes you want to say "no" instantly. |
| `reflex_log.csv` | Created automatically the first time you run `log`. |

## Run it
```bash
cd build
python3 main.py math --capital 400 --monthly-return 4 --monthly-savings 100 \
  --extra-cashflow 1500 --hours-per-week 10 --target-monthly 2000 --months 24
python3 main.py log --idea "Bot lost 9% in November" --first-reaction "Polymarket was weird" \
  --threatens "My belief the strategy has an edge"
python3 main.py review      # 48 hours later
```

Use your **live** average monthly return (from real trades, after fees) for `--monthly-return`, never your best backtest.
