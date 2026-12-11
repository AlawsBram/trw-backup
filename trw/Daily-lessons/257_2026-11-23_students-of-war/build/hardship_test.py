#!/usr/bin/env python3
"""
Hardship Test - "would this strategy survive a real war, or is it surviving on luck?"

Lesson 257 "Students of War" (Pope): in business (and trading) a bad idea can
survive for years on luck or a good market. This script stress-tests a trading
bot's closed-trade history so you find out BEFORE the market does.

Input: a CSV with a column named `pnl` (profit/loss per closed trade, in dollars).
Optional columns: `date`, `market`, `side`. Extra columns are ignored.

Usage:
    python3 hardship_test.py trades.csv
    python3 hardship_test.py trades.csv --fee 0.02 --top 5 --sims 10000

Standard library only. No API key, no internet, no server.
"""
import argparse
import csv
import math
import random
import statistics
import sys


def load_pnls(path):
    pnls = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or "pnl" not in [h.strip().lower() for h in reader.fieldnames]:
            sys.exit("ERROR: CSV needs a header row with a 'pnl' column.")
        key = next(h for h in reader.fieldnames if h.strip().lower() == "pnl")
        for i, row in enumerate(reader, start=2):
            raw = (row.get(key) or "").strip()
            if not raw:
                continue
            try:
                pnls.append(float(raw))
            except ValueError:
                sys.exit(f"ERROR: line {i}: pnl '{raw}' is not a number.")
    if len(pnls) < 2:
        sys.exit("ERROR: need at least 2 trades.")
    return pnls


def max_drawdown(pnls):
    peak = equity = 0.0
    worst = 0.0
    for p in pnls:
        equity += p
        peak = max(peak, equity)
        worst = min(worst, equity - peak)
    return -worst


def bootstrap_loss_chance(pnls, sims, seed=7):
    """Resample the trades with replacement many times. How often is the
    total <= 0? High number = your profit could easily be luck."""
    rng = random.Random(seed)
    n = len(pnls)
    losses = 0
    for _ in range(sims):
        total = sum(pnls[rng.randrange(n)] for _ in range(n))
        if total <= 0:
            losses += 1
    return losses / sims


def main():
    ap = argparse.ArgumentParser(description="Hardship test for a trading strategy.")
    ap.add_argument("csv")
    ap.add_argument("--fee", type=float, default=0.0,
                    help="extra cost per trade to subtract (fees/slippage you forgot), dollars")
    ap.add_argument("--top", type=int, default=5, help="how many best trades to remove in the 'lucky wins' test")
    ap.add_argument("--sims", type=int, default=5000, help="bootstrap simulations")
    a = ap.parse_args()

    pnls = load_pnls(a.csv)
    n = len(pnls)
    total = sum(pnls)
    mean = statistics.mean(pnls)
    sd = statistics.stdev(pnls)
    t = mean / (sd / math.sqrt(n)) if sd > 0 else float("inf")
    wins = sum(1 for p in pnls if p > 0)

    top_n = min(a.top, n - 1)
    without_top = total - sum(sorted(pnls, reverse=True)[:top_n])
    with_fee = total - a.fee * n
    loss_chance = bootstrap_loss_chance(pnls, a.sims)
    dd = max_drawdown(pnls)

    checks = []
    checks.append(("Enough trades (>= 50)", n >= 50, f"{n} trades"))
    checks.append(("Edge is not noise (t-stat >= 2)", t >= 2, f"t = {t:.2f}"))
    checks.append(("Profit survives reshuffling (loss chance <= 5%)", loss_chance <= 0.05,
                   f"{loss_chance*100:.1f}% of {a.sims} resamples lost money"))
    checks.append((f"Still profitable without top {top_n} wins", without_top > 0, f"${without_top:,.2f}"))
    checks.append((f"Still profitable after ${a.fee:.2f}/trade extra cost", with_fee > 0, f"${with_fee:,.2f}"))
    checks.append(("Drawdown smaller than total profit", dd < total, f"max drawdown ${dd:,.2f}"))

    print("=" * 64)
    print("HARDSHIP TEST - is this strategy tested, or just lucky?")
    print("=" * 64)
    print(f"Trades: {n}   Win rate: {wins/n*100:.1f}%   Total P&L: ${total:,.2f}   Avg/trade: ${mean:,.3f}")
    print("-" * 64)
    passed = 0
    for name, ok, detail in checks:
        passed += ok
        print(f"[{'PASS' if ok else 'FAIL'}] {name:<48} {detail}")
    print("-" * 64)
    if passed == len(checks):
        verdict = "BATTLE-TESTED: the edge survives every stress test. Still size small and keep watching - the enemy adapts."
    elif passed >= len(checks) - 2:
        verdict = "UNPROVEN: some edge may exist, but a weak spot could kill it. Fix the FAILs before adding money."
    else:
        verdict = "SURVIVING ON LUCK: do not add capital. This idea would not survive a real war."
    print(f"Score {passed}/{len(checks)} -> {verdict}")


if __name__ == "__main__":
    main()
