#!/usr/bin/env python3
"""
Culmination Check - "have I pushed past my culminating point?"

Reads a trade log CSV from your Polymarket / crypto bot and tells you whether
the strategy is still gaining strength (ADVANCE), is at the top of the curve
(HOLD), or has gone past it and should stop and lock in gains (CONSOLIDATE).

Based on Clausewitz's "culminating point of victory": past a certain point,
every extra push makes you weaker, not stronger.

CSV columns (header required):
    timestamp,market,size_usd,pnl_usd
    timestamp = any sortable text (ISO dates are best)
    size_usd  = how much money the trade risked
    pnl_usd   = profit (+) or loss (-) once the trade closed

Usage:
    python3 main.py sample_trades.csv
    python3 main.py my_trades.csv --window 20 --max-dd 0.15 --bankroll 1000
Standard library only. No API key, no server, no money needed.
"""
import argparse
import csv
import sys
from statistics import mean


def load(path):
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            try:
                rows.append({
                    "ts": r["timestamp"],
                    "market": r.get("market", ""),
                    "size": float(r["size_usd"]),
                    "pnl": float(r["pnl_usd"]),
                })
            except (KeyError, ValueError) as e:
                sys.exit(f"Bad row {r}: {e}. Need columns timestamp,market,size_usd,pnl_usd")
    rows.sort(key=lambda x: x["ts"])
    return rows


def edge(trades):
    """Profit per dollar risked (0.05 = 5 cents of profit per $1 risked)."""
    risked = sum(t["size"] for t in trades)
    return sum(t["pnl"] for t in trades) / risked if risked else 0.0


def check(rows, window, max_dd, bankroll):
    if len(rows) < window * 2:
        sys.exit(f"Need at least {window * 2} trades (have {len(rows)}). Lower --window or trade more first.")

    prev, last = rows[-2 * window:-window], rows[-window:]
    edge_prev, edge_last = edge(prev), edge(last)
    size_prev, size_last = mean(t["size"] for t in prev), mean(t["size"] for t in last)

    # Equity curve and drawdown (drop from the best point so far)
    equity, peak, dd = bankroll, bankroll, 0.0
    for t in rows:
        equity += t["pnl"]
        peak = max(peak, equity)
        dd = max(dd, (peak - equity) / peak if peak > 0 else 1.0)
    current_dd = (peak - equity) / peak if peak > 0 else 1.0

    # Longest losing streak in the latest window
    streak = worst = 0
    for t in last:
        streak = streak + 1 if t["pnl"] < 0 else 0
        worst = max(worst, streak)

    signals = []
    if edge_last < edge_prev * 0.5 or (edge_prev > 0 and edge_last <= 0):
        signals.append(f"Edge is fading: {edge_prev:+.3f} -> {edge_last:+.3f} profit per $1 risked")
    if size_last > size_prev * 1.3 and edge_last < edge_prev:
        signals.append(f"Overextending: size up {size_last / size_prev - 1:+.0%} while edge went down")
    if current_dd >= max_dd:
        signals.append(f"Counter-attack: currently {current_dd:.0%} below peak equity (limit {max_dd:.0%})")
    if worst >= max(4, window // 4):
        signals.append(f"Losing streak of {worst} in the last {window} trades")
    if size_last > equity * 0.10:
        signals.append(f"Supply line thin: average trade ${size_last:.0f} is over 10% of equity ${equity:.0f}")

    if len(signals) >= 2:
        verdict = "CONSOLIDATE - past the culminating point. Cut size, take profit, stop adding markets."
    elif len(signals) == 1:
        verdict = "HOLD - at the top of the curve. Don't size up. Fix the warning first."
    else:
        verdict = "ADVANCE - still getting stronger. You may push carefully (size up at most ~20%)."

    print("=== Culmination Check ===")
    print(f"Trades analysed : {len(rows)} (comparing last {window} vs the {window} before)")
    print(f"Edge            : {edge_prev:+.3f} -> {edge_last:+.3f} per $1 risked")
    print(f"Avg trade size  : ${size_prev:.2f} -> ${size_last:.2f}")
    print(f"Equity          : ${equity:.2f} (peak ${peak:.2f}, worst drawdown {dd:.0%})")
    print("Warning signals :")
    for s in signals or ["none"]:
        print(f"  - {s}")
    print(f"VERDICT         : {verdict}")
    return len(signals)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("--window", type=int, default=20, help="trades per comparison window (default 20)")
    p.add_argument("--max-dd", type=float, default=0.15, help="drawdown limit as a fraction (default 0.15)")
    p.add_argument("--bankroll", type=float, default=1000, help="starting money in USD (default 1000)")
    a = p.parse_args()
    n = check(load(a.csv), a.window, a.max_dd, a.bankroll)
    sys.exit(2 if n >= 2 else 1 if n == 1 else 0)  # exit code usable by n8n / cron


if __name__ == "__main__":
    main()
