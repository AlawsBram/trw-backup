#!/usr/bin/env python3
"""
Reality Check for a trading-bot strategy
(Lesson 112 - Wishful Thinking and Delusion)

You write down, BEFORE looking at results, what "this strategy works" means
(thesis.json). The script then reads your trade log (trades.csv) and tells you
honestly which zone you are in:

  NOT ENOUGH DATA  -> any claim that "it works" is still wishful thinking. Keep testing small.
  ON TRACK         -> the data agrees with your thesis. Keep going.
  ADJUST           -> data is drifting against you. Change one thing and re-test.
  DELUSION ALARM   -> your own pre-set "I was wrong" line has been crossed.
                      Stop live trading this version and find out what you're missing.

Standard library only. Usage:
    python3 main.py                       # uses trades.csv + thesis.json next to this file
    python3 main.py my_trades.csv my_thesis.json
"""
import csv
import json
import math
import sys
from datetime import date, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent


def parse_date(text):
    text = text.strip()
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S", "%d/%m/%Y"):
        try:
            return datetime.strptime(text[:19], fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Can't read date: {text!r} (use YYYY-MM-DD)")


def load_trades(path):
    trades = []
    with open(path, newline="", encoding="utf-8") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            try:
                t = {
                    "date": parse_date(row["date"]),
                    "market": row.get("market", "").strip(),
                    "stake": float(row["stake"]),
                    "pnl": float(row["pnl"]),
                    "version": (row.get("strategy_version") or "v1").strip(),
                }
                p = (row.get("predicted_prob") or "").strip()
                o = (row.get("outcome") or "").strip()
                t["prob"] = float(p) if p else None
                t["outcome"] = int(float(o)) if o else None
            except (KeyError, ValueError) as e:
                sys.exit(f"Row {i} of {path} is broken: {e}")
            trades.append(t)
    if not trades:
        sys.exit(f"No trades found in {path}")
    trades.sort(key=lambda t: t["date"])
    return trades


def wilson(wins, n, z=1.96):
    """95% range for the true win rate (Wilson interval)."""
    if n == 0:
        return 0.0, 1.0
    p = wins / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


def longest_flat_stretch(trades):
    """Most days in a row without a new equity high (no real progress)."""
    equity, peak, peak_day, worst = 0.0, 0.0, trades[0]["date"], 0
    for t in trades:
        equity += t["pnl"]
        if equity > peak + 1e-9:
            peak, peak_day = equity, t["date"]
        worst = max(worst, (t["date"] - peak_day).days)
    return worst, (trades[-1]["date"] - peak_day).days, equity


def main():
    trades_path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "trades.csv"
    thesis_path = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "thesis.json"
    thesis = json.loads(Path(thesis_path).read_text(encoding="utf-8"))
    all_trades = load_trades(trades_path)

    version = thesis.get("strategy_version")
    trades = [t for t in all_trades if not version or t["version"] == version]
    if not trades:
        sys.exit(f"No trades tagged strategy_version={version!r}")

    n = len(trades)
    wins = sum(1 for t in trades if t["pnl"] > 0)
    staked = sum(t["stake"] for t in trades)
    pnl = sum(t["pnl"] for t in trades)
    roi = pnl / staked if staked else 0.0
    lo, hi = wilson(wins, n)
    rets = [t["pnl"] / t["stake"] for t in trades if t["stake"]]
    mean = sum(rets) / len(rets)
    sd = math.sqrt(sum((r - mean) ** 2 for r in rets) / (len(rets) - 1)) if len(rets) > 1 else 0.0
    t_stat = mean / (sd / math.sqrt(len(rets))) if sd else 0.0
    worst_flat, current_flat, equity = longest_flat_stretch(trades)

    scored = [t for t in trades if t["prob"] is not None and t["outcome"] is not None]
    brier = sum((t["prob"] - t["outcome"]) ** 2 for t in scored) / len(scored) if scored else None

    min_trades = thesis["min_trades_before_judging"]
    exp_wr = thesis["expected_win_rate"]
    kill_roi = thesis["stop_if_roi_below"]
    max_flat = thesis["max_days_without_new_high"]
    max_brier = thesis.get("max_brier_score")

    print("=" * 64)
    print(f" REALITY CHECK - {thesis.get('strategy_name', 'strategy')} ({version or 'all versions'})")
    print("=" * 64)
    print(f" Belief written down: \"{thesis.get('belief', '')}\"")
    print(f" Period: {trades[0]['date']} -> {trades[-1]['date']}   Trades: {n}")
    print(f" Total staked: {staked:,.2f}   Profit/loss: {pnl:+,.2f}   ROI: {roi:+.1%}")
    print(f" Win rate: {wins}/{n} = {wins / n:.1%}  (honest 95% range: {lo:.1%} - {hi:.1%})")
    print(f" You expected: {exp_wr:.1%}")
    print(f" Avg return per trade: {mean:+.2%}   signal strength (t-stat): {t_stat:+.2f}")
    print(f" Longest stretch with no new profit high: {worst_flat} days (now: {current_flat} days)")
    if brier is not None:
        print(f" Forecast accuracy (Brier score, lower is better, 0.25 = coin flip): {brier:.3f}")
    print("-" * 64)

    red, amber = [], []
    if n >= min_trades:
        if roi < kill_roi:
            red.append(f"ROI {roi:+.1%} is below your own stop line of {kill_roi:+.1%}.")
        if hi < exp_wr:
            red.append(f"Even the BEST case win rate ({hi:.1%}) is below what you expected ({exp_wr:.1%}).")
        elif wins / n < exp_wr:
            amber.append(f"Win rate {wins / n:.1%} is under your expected {exp_wr:.1%} (not proven wrong yet).")
        if max_brier is not None and brier is not None and brier > max_brier:
            red.append(f"Your probabilities are worse than you promised (Brier {brier:.3f} > {max_brier}).")
        if roi < 0 and t_stat > -1:
            amber.append("Losing, but the result could still be noise. Change ONE thing, don't double down.")
    if current_flat > max_flat:
        red.append(f"{current_flat} days with no new profit high (your limit: {max_flat}). That is 'zero progress'.")
    elif worst_flat > max_flat:
        amber.append(f"You once went {worst_flat} days with no progress (limit {max_flat}). Watch for it.")

    if red:
        verdict = "DELUSION ALARM"
        advice = ("Reality has already answered, using the line YOU set before you started. "
                  "Pause live money on this version. Ask 'what am I missing?', change one thing, "
                  "bump strategy_version, and re-test small.")
    elif n < min_trades:
        verdict = "NOT ENOUGH DATA"
        advice = (f"Only {n}/{min_trades} trades. Saying 'it works' right now is wishful thinking, "
                  "and so is saying 'it's dead'. Keep testing at small size until you hit the minimum.")
    elif amber:
        verdict = "ADJUST"
        advice = "Feedback -> adjustment. Pick the single biggest warning below and test a fix."
    else:
        verdict = "ON TRACK"
        advice = "The data agrees with your belief so far. Keep going, and keep checking."

    print(f" VERDICT: {verdict}")
    print(f" {advice}")
    for r in red:
        print(f"   [RED]   {r}")
    for a in amber:
        print(f"   [AMBER] {a}")
    print("-" * 64)
    print(" Answer honestly before your next trade:")
    print("   1. What would I tell a friend who showed me these exact numbers?")
    print("   2. Am I blaming the market, or asking what I'm missing?")
    print("   3. What is the ONE change I will test next, and by what date?")
    print("=" * 64)
    return 2 if verdict == "DELUSION ALARM" else 0


if __name__ == "__main__":
    sys.exit(main())
