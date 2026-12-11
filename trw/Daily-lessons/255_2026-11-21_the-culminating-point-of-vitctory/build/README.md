# Culmination Check (build)

A small tool that answers: **"Has my trading bot pushed past its culminating point?"**

## Files
- `main.py` - the checker. Standard library only, no API key, no server.
- `requirements.txt` - empty on purpose (no packages needed).
- `sample_trades.csv` - 40 demo trades: a strong first half, then double the size with a fading edge.

## Run
```
python3 main.py sample_trades.csv
python3 main.py your_trades.csv --window 20 --max-dd 0.15 --bankroll 1000
```
CSV columns: `timestamp,market,size_usd,pnl_usd`.

## What it checks
| Signal | Meaning in Clausewitz terms |
|---|---|
| Edge fading (profit per $1 risked halves or turns negative) | The attack is losing strength |
| Size up 30%+ while edge went down | Overextending your supply line |
| Drawdown at or above the limit | The counter-attack has started |
| Long losing streak in the latest window | Troops exhausted |
| Average trade over 10% of equity | Supply line too thin to take a hit |

0 signals = **ADVANCE** (exit 0) · 1 = **HOLD** (exit 1) · 2+ = **CONSOLIDATE** (exit 2).

## Automate (n8n at flow.titanstudy.com)
Schedule Trigger (daily) → Execute Command (`python3 /path/main.py /path/trades.csv`) → IF `exitCode >= 1` → Telegram node sending `stdout`.
