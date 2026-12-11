#!/usr/bin/env python3
"""
Semmelweis Reflex toolkit for a trading-bot builder.

Two jobs, no extra installs (Python 3.8+ standard library only):

1. `math`  - the "multiplication reality check". Puts your trading bot's
             realistic profit next to what extra cash flow would do, so the
             uncomfortable number is on screen instead of in your head.
2. `log`   - a reflex journal. Every time you catch yourself rejecting an
             idea or a bad number in seconds, log it, then review it later
             with a cooler head.

Examples:
  python3 main.py math --capital 400 --monthly-return 4 --hours-per-week 10 \
          --monthly-savings 100 --extra-cashflow 1500 --months 24
  python3 main.py log --idea "Bot lost 9% this month" --first-reaction "Polymarket was weird this week" \
          --threatens "My belief that the strategy has an edge"
  python3 main.py review
"""
import argparse
import csv
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(HERE, "reflex_log.csv")
LOG_FIELDS = ["date", "idea", "first_reaction", "threatens", "reasons_came", "verdict", "evidence_checked"]


def grow(capital, monthly_rate, monthly_add, months):
    """Compound monthly: add the deposit, then apply the return."""
    total = capital
    deposited = capital
    for _ in range(months):
        total += monthly_add
        deposited += monthly_add
        total *= 1 + monthly_rate
    return total, total - deposited


def money(x):
    return f"{x:,.0f}"


def cmd_math(a):
    r = a.monthly_return / 100.0
    months = a.months

    # Path A: the "dream of multiplication" - small pot + leftover savings into the bot.
    a_total, a_profit = grow(a.capital, r, a.monthly_savings, months)
    # Path B: cash flow first - same bot, but fed by real extra monthly income.
    b_total, b_profit = grow(a.capital, r, a.monthly_savings + a.extra_cashflow, months)

    hours = a.hours_per_week * 52 / 12 * months
    hourly = a_profit / hours if hours else 0.0
    first_month_profit = a.capital * r

    # Capital you'd need for the bot alone to pay you your target per month.
    need = a.target_monthly / r if r > 0 else float("inf")

    print("\n=== MULTIPLICATION REALITY CHECK ===")
    print(f"Assumed bot return: {a.monthly_return}% per month (be honest - use your LIVE average, not your best backtest)")
    print(f"Time horizon: {months} months\n")

    print("Path A - 'dream of multiplication' (small pot + leftover savings)")
    print(f"  End balance:   {money(a_total)}")
    print(f"  Bot profit:    {money(a_profit)}  (the part the bot actually earned)")
    print(f"  Your time:     {hours:,.0f} hours on the bot")
    print(f"  Bot profit per hour of your time: {hourly:,.2f}")
    print(f"  Profit in month 1: {money(first_month_profit)}\n")

    print(f"Path B - cash flow first (+{money(a.extra_cashflow)} a month of real income, same bot)")
    print(f"  End balance:   {money(b_total)}")
    print(f"  Bot profit:    {money(b_profit)}")
    print(f"  Cash flow alone added: {money(a.extra_cashflow * months)}\n")

    print(f"To earn {money(a.target_monthly)}/month from the bot alone at {a.monthly_return}%/month,")
    print(f"you need about {money(need)} in capital. You have {money(a.capital)} "
          f"({a.capital / need * 100 if need else 0:.1f}% of the way).\n")

    print("=== THE UNCOMFORTABLE QUESTION ===")
    if a.extra_cashflow * months > a_profit:
        ratio = (a.extra_cashflow * months) / a_profit if a_profit > 0 else float("inf")
        print(f"The extra cash flow is worth {ratio:,.1f}x what the bot earns in Path A.")
        print("If your first reaction is 'but my bot will scale' - that's the reflex. Write it down:")
        print('  python3 main.py log --idea "Cash flow beats my bot right now" --first-reaction "..." --threatens "..."')
    else:
        print("On these numbers the bot out-earns the extra cash flow. Check the return figure is your LIVE")
        print("average over 3+ months, not a backtest or one lucky month, before you believe it.")
    print()


def cmd_log(a):
    new = not os.path.exists(LOG_PATH)
    with open(LOG_PATH, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
        if new:
            w.writeheader()
        w.writerow({
            "date": dt.date.today().isoformat(),
            "idea": a.idea,
            "first_reaction": a.first_reaction,
            "threatens": a.threatens,
            "reasons_came": "",
            "verdict": "",
            "evidence_checked": "",
        })
    print(f"Logged to {LOG_PATH}. Don't judge it now. Run `python3 main.py review` in 48 hours.")


def ask(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        return ""


def cmd_review(_a):
    if not os.path.exists(LOG_PATH):
        print("No reflex log yet. Use `python3 main.py log ...` first.")
        return
    with open(LOG_PATH, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    open_rows = [r for r in rows if not r["verdict"]]
    if not open_rows:
        print("Nothing to review - every entry has a verdict.")
        return
    for r in open_rows:
        print("\n----------------------------------------")
        print(f"[{r['date']}] Idea I pushed away: {r['idea']}")
        print(f"My first reaction:  {r['first_reaction']}")
        print(f"It threatened:      {r['threatens']}")
        r["evidence_checked"] = ask("What evidence did you actually look at now? (numbers, trades, logs): ")
        r["reasons_came"] = ask("Did your reasons come BEFORE or AFTER you decided to reject it? (before/after): ")
        r["verdict"] = ask("Verdict after checking (accept / reject / partly / still unsure): ") or "still unsure"
    with open(LOG_PATH, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
        w.writeheader()
        w.writerows(rows)
    after = sum(1 for r in rows if r["reasons_came"].lower().startswith("after"))
    flipped = sum(1 for r in rows if r["verdict"].lower() in ("accept", "partly"))
    print(f"\nSaved. Of {len(rows)} entries: reasons came AFTER the decision {after} times; "
          f"you accepted or partly accepted {flipped} ideas you first rejected.")


def main(argv=None):
    p = argparse.ArgumentParser(description="Semmelweis Reflex toolkit")
    sub = p.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("math", help="multiplication reality check")
    m.add_argument("--capital", type=float, required=True, help="money in the bot now")
    m.add_argument("--monthly-return", type=float, required=True, help="LIVE average return per month, in %%")
    m.add_argument("--monthly-savings", type=float, default=0, help="leftover money you add each month")
    m.add_argument("--extra-cashflow", type=float, default=1000, help="extra monthly income a business could add")
    m.add_argument("--hours-per-week", type=float, default=5, help="hours you spend on the bot each week")
    m.add_argument("--target-monthly", type=float, default=2000, help="monthly income you want")
    m.add_argument("--months", type=int, default=12)
    m.set_defaults(func=cmd_math)

    l = sub.add_parser("log", help="log a reflex moment")
    l.add_argument("--idea", required=True, help="the idea or number you pushed away")
    l.add_argument("--first-reaction", required=True, help="what you said/thought in the first seconds")
    l.add_argument("--threatens", required=True, help="which belief or habit it threatened")
    l.set_defaults(func=cmd_log)

    r = sub.add_parser("review", help="review open entries with a cool head")
    r.set_defaults(func=cmd_review)

    a = p.parse_args(argv)
    a.func(a)


if __name__ == "__main__":
    sys.exit(main())
