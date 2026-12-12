#!/usr/bin/env python3
"""
Cost-per-outcome calculator.

Lesson: "The AI Race Is No Longer About the Biggest Model".
Compares two designs of the same AI workflow (e.g. "one big model does it all"
vs "routed: code -> small model -> big model only when needed") and prints
what ONE completed outcome costs in each, plus the monthly bill.

No API key, no internet, no installs: standard-library Python 3.8+ only.

Usage:
    python3 main.py                                  # uses titanstudy_tutor.json
    python3 main.py my_workflow.json
    python3 main.py titanstudy_tutor.json --outcomes 20000   # override monthly volume
"""
import json
import sys
from pathlib import Path


def step_cost(step, prices):
    """Expected cost of one step, per completed outcome."""
    tier = step["tier"]
    if tier not in prices:
        sys.exit(f"Unknown tier '{tier}' in step '{step['name']}'. Add it to 'prices'.")
    p = prices[tier]
    share = step.get("share", 1.0)            # fraction of outcomes that reach this step
    calls = step.get("calls", 1)              # model/tool calls per visit
    retry = step.get("retry_rate", 0.0)       # extra attempts, e.g. 0.2 = 20% get retried once
    cache_hit = step.get("cache_hit_rate", 0.0)  # fraction answered from cache for free
    tin, tout = step.get("input_tokens", 0), step.get("output_tokens", 0)

    one_call = tin / 1e6 * p["input_per_million"] + tout / 1e6 * p["output_per_million"]
    one_call += p.get("fixed_per_call", 0.0)
    return share * calls * (1 + retry) * (1 - cache_hit) * one_call


def run_design(name, steps, prices):
    rows, total = [], 0.0
    for s in steps:
        c = step_cost(s, prices)
        total += c
        rows.append((s["name"], s["tier"], s.get("share", 1.0), c))
    return rows, total


def money(x):
    return f"${x:,.5f}" if x < 1 else f"${x:,.2f}"


def main():
    args = sys.argv[1:]
    outcomes_override = None
    if "--outcomes" in args:
        i = args.index("--outcomes")
        outcomes_override = int(args[i + 1])
        del args[i:i + 2]
    path = Path(args[0]) if args else Path(__file__).with_name("titanstudy_tutor.json")
    cfg = json.loads(path.read_text())

    prices = cfg["prices"]
    outcomes = outcomes_override or cfg.get("outcomes_per_month", 1000)
    value = cfg.get("value_per_outcome")
    print(f"\n== {cfg.get('title', path.name)} ==")
    print(f"Outcome = {cfg.get('outcome', 'one finished task')}")
    print(f"Volume  = {outcomes:,} outcomes / month\n")

    results = {}
    for design_name, steps in cfg["designs"].items():
        rows, total = run_design(design_name, steps, prices)
        results[design_name] = total
        print(f"-- Design: {design_name}")
        print(f"   {'step':44} {'tier':8} {'reach':>6} {'cost/outcome':>14}")
        for n, t, sh, c in rows:
            print(f"   {n[:44]:44} {t:8} {sh:>6.0%} {money(c):>14}")
        print(f"   {'TOTAL per outcome':44} {'':8} {'':>6} {money(total):>14}")
        print(f"   Monthly bill: {money(total * outcomes)}")
        if value:
            margin = value - total
            print(f"   Value per outcome {money(value)} -> margin {money(margin)} "
                  f"({margin / value:.1%} of value kept)")
        print()

    names = list(results)
    if len(names) >= 2:
        a, b = names[0], names[-1]
        if results[a] > 0:
            saved = 1 - results[b] / results[a]
            print(f"'{b}' costs {saved:.0%} less per outcome than '{a}' "
                  f"(saves {money((results[a] - results[b]) * outcomes)} / month).")
    print("\nReminder: prices in the JSON are EXAMPLES. Replace them with the real numbers from "
          "your provider's pricing page, and token counts with numbers from your own logs.\n")


if __name__ == "__main__":
    main()
