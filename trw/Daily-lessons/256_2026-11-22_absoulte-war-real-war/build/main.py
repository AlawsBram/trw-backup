#!/usr/bin/env python3
"""
Friction Calculator - "Absolute War vs Real War" for a trading bot.

Takes the PERFECT-WORLD (absolute war) numbers from a backtest or paper test
and applies real-world FRICTION (fees, slippage, missed fills, downtime,
edge decay) to show what the bot will REALLY make (real war).

No installs, no API key, no money. Standard Python 3 only.

Usage:
    python3 main.py                      # uses example numbers below
    python3 main.py my_bot.json          # uses your own numbers
    python3 main.py --template > my_bot.json   # prints a blank config to fill in
"""
import json
import sys

EXAMPLE = {
    "name": "Polymarket crypto up/down bot (example numbers)",
    "trades_per_day": 40,           # how many trades the backtest made per day
    "avg_stake_usd": 25.0,          # average size of one trade in dollars
    "paper_edge_pct": 3.0,          # backtest profit per trade, % of stake (before any friction)
    "fee_pct": 0.0,                 # trading fee per trade, % of stake (check the market's fee rules)
    "slippage_pct": 1.2,            # % lost because the real price was worse than the price you saw
    "fill_rate_pct": 70.0,          # % of the trades you wanted that actually got filled
    "adverse_fill_penalty_pct": 0.5,# extra % lost: the fills you DO get skew toward the bad ones
    "uptime_pct": 95.0,             # % of the time the bot is actually running (crashes, VPS, API errors)
    "edge_decay_pct": 30.0,         # % of the edge you expect to lose because the market adapts / backtest overfit
    "days": 30,                     # how many days to project
    "starting_bankroll_usd": 500.0
}


def calc(c):
    # ---- Absolute war: the perfect-world number ----
    paper_trades = c["trades_per_day"] * c["days"]
    paper_profit = paper_trades * c["avg_stake_usd"] * c["paper_edge_pct"] / 100

    # ---- Real war: apply friction step by step ----
    steps = []
    edge = c["paper_edge_pct"]
    steps.append(("Backtest edge per trade", edge))

    edge = edge * (1 - c["edge_decay_pct"] / 100)
    steps.append((f"After edge decay (-{c['edge_decay_pct']}% of edge)", edge))

    edge -= c["fee_pct"]
    steps.append((f"After fees (-{c['fee_pct']} pts)", edge))

    edge -= c["slippage_pct"]
    steps.append((f"After slippage (-{c['slippage_pct']} pts)", edge))

    edge -= c["adverse_fill_penalty_pct"]
    steps.append((f"After adverse fills (-{c['adverse_fill_penalty_pct']} pts)", edge))

    real_trades = paper_trades * c["fill_rate_pct"] / 100 * c["uptime_pct"] / 100
    real_profit = real_trades * c["avg_stake_usd"] * edge / 100
    return paper_trades, paper_profit, steps, edge, real_trades, real_profit


def verdict(edge, paper_edge):
    if edge <= 0:
        return ("DEAD IN REAL WAR. Friction eats the whole edge. Do NOT go live. "
                "Cut costs (limit orders, bigger edge per trade, fewer trades) or drop the strategy.")
    kept = edge / paper_edge * 100 if paper_edge else 0
    if kept < 33:
        return (f"FRAGILE. Only {kept:.0f}% of the paper edge survives. One more bad assumption "
                "and it's negative. Go live only at tiny size and measure real slippage first.")
    if kept < 66:
        return (f"WORKABLE. {kept:.0f}% of the paper edge survives. Go live small, log every fill, "
                "and re-run this with your REAL numbers after 1-2 weeks.")
    return (f"ROBUST. {kept:.0f}% of the paper edge survives. Still start small: "
            "your friction guesses might be too kind.")


def main():
    if "--template" in sys.argv:
        print(json.dumps(EXAMPLE, indent=2))
        return
    cfg = dict(EXAMPLE)
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            cfg.update(json.load(f))

    paper_trades, paper_profit, steps, edge, real_trades, real_profit = calc(cfg)
    d = cfg["days"]
    line = "-" * 60
    print(line)
    print(f"FRICTION REPORT: {cfg['name']}  ({d} days)")
    print(line)
    print("ABSOLUTE WAR (the backtest dream)")
    print(f"  Trades:  {paper_trades:,.0f}")
    print(f"  Profit:  ${paper_profit:,.2f}   "
          f"({paper_profit / cfg['starting_bankroll_usd'] * 100:.0f}% of bankroll)")
    print(line)
    print("FRICTION, step by step (edge per trade, % of stake)")
    for label, val in steps:
        print(f"  {label:<45} {val:6.2f}%")
    print(f"  Trades lost to missed fills + downtime: {paper_trades - real_trades:,.0f}")
    print(line)
    print("REAL WAR (what you should actually expect)")
    print(f"  Trades:  {real_trades:,.0f}")
    print(f"  Profit:  ${real_profit:,.2f}   "
          f"({real_profit / cfg['starting_bankroll_usd'] * 100:.0f}% of bankroll)")
    gap = paper_profit - real_profit
    print(f"  THE GAP: ${gap:,.2f} disappears between paper and reality")
    print(line)
    print("VERDICT: " + verdict(edge, cfg["paper_edge_pct"]))
    print(line)


if __name__ == "__main__":
    main()
