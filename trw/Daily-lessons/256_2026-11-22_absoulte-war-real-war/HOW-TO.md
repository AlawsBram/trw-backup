# HOW-TO - Plan for the real world, not the perfect one
Applying **Absolute War & Real War** to **your Polymarket and crypto trading bots**.

> Honesty note: this lesson is audio-only (no transcript), so this guide applies the core idea named in the title (Clausewitz's "absolute war vs real war", which Pope summed up in the next lesson as "the gap between the perfect plan on paper and what really happens"). Pope's own spoken examples aren't captured.

## 1. What problem this solves
**Are you facing this?** Your backtest (a test of a strategy on old price data) says the bot makes 3% per trade and would have tripled your bankroll last month. You put it live and... it makes almost nothing, or slowly bleeds. You blame "bad luck" or "the market changed", tweak a setting, and backtest again.

That's the gap between **absolute war** (the backtest: perfect prices, every order filled instantly, no fees, bot never crashes) and **real war** (live trading: slippage (getting a worse price than the one you saw), orders that don't fill, fees, API errors, a VPS (rented server) that restarts at 3 a.m., and other bots that copy your edge until it's gone).

**This IS the fix when:** you're about to go live, size up, or tell yourself a strategy "works" based on paper numbers.
**This is NOT the fix when:** the strategy has no edge even on paper. Friction thinking only shrinks numbers; it can't create an edge that isn't there. Fix the strategy first.

## 2. Before you start
- **Python 3** (free): https://www.python.org/downloads/ (already on most Linux servers: type `python3 --version`).
- The calculator in this lesson: `build/main.py`. **No money, no API key, no server, no installs** (standard library only).
- Your bot's backtest numbers: trades per day, average stake, edge per trade.
- Optional but best: your bot's **real trade logs** (from your own database/CSV, or your fills on Polymarket). Polymarket API docs if you want to pull fills: https://docs.polymarket.com
- The printable checklist: `build/real-war-checklist.md`.

## 3. Step-by-step
1. **Write the absolute-war number.** From your backtest, note: trades per day, average stake in $, edge per trade in % of stake. This is the dream. Don't argue with it yet.
2. **List every friction.** Go through: fees (check the fee rules for that market type: many Polymarket markets have no fee, some short-term crypto markets charge takers), slippage, fill rate (how many orders actually get matched), adverse fills (when the orders that DO fill are more often the bad ones, because the other side knew something), uptime, and edge decay (how much of the edge vanishes once it's live or because the backtest was over-fitted (tuned too tightly to old data)).
3. **Put a number on each.** If you have live logs, measure them (e.g. average of `fill_price - quoted_price`). If you don't, guess **pessimistically**: slippage 1-2%, fill rate 60-70%, edge decay 30-50%.
4. **Run the calculator.** `python3 build/main.py --template > build/my_bot.json`, edit the numbers, then `python3 build/main.py build/my_bot.json`.
5. **Read the verdict.** DEAD = don't go live. FRAGILE = tiny size only. WORKABLE/ROBUST = go live small.
6. **Fix the biggest friction, not the strategy.** Usually slippage. Use limit orders (you set the price) instead of market orders (you take whatever price is there), trade fewer but higher-edge signals, avoid thin markets.
7. **Go live small and log everything.** Every intended trade, every fill, quoted vs fill price, every crash.
8. **After 1-2 weeks, replace your guesses with real numbers** and re-run. Now your plan is built on real war, not absolute war. Repeat monthly.

## 4. Testing
- Run `python3 build/main.py` with no arguments. Good output: a report with an "ABSOLUTE WAR" profit, a step-by-step friction table, a smaller "REAL WAR" profit, "THE GAP", and a VERDICT line.
- Set `slippage_pct` to something huge (e.g. 5) and the verdict should flip to **DEAD IN REAL WAR**. If it does, the tool is working.
- **The idea check:** ask yourself, *"If my live result came in at the REAL WAR number instead of the backtest number, would I be surprised?"* If yes, you haven't absorbed the lesson. If no, and you've still sized your bankroll so that number is fine, you did it right.

## 5. How this exact example was applied
**Project:** a Polymarket crypto up/down bot (bets on whether BTC is up or down over a short window).

**Before (absolute-war thinking):**
> "Backtest: 40 trades/day, $25 each, 3% edge. That's $900 in 30 days on a $500 bankroll, 180%. Let's go live at full size."

**Friction listed (the real-war pass):**
- Slippage: order book is thin; bot uses market orders, so it pays ~1.2% worse than the backtest mid-price.
- Fill rate: ~30% of signals come too late; the price has already moved, so only ~70% fill.
- Adverse fills: the fills it does get lean toward the losers (-0.5%).
- Uptime: VPS restarts and API timeouts = ~95% uptime.
- Edge decay: 30% of the backtest edge is assumed to be over-fitting or copied by other bots.

**After (running `python3 build/main.py`):**
```
ABSOLUTE WAR  Profit: $900.00  (180% of bankroll)
REAL WAR      Profit:  $79.80  (16% of bankroll)
THE GAP: $820.20 disappears between paper and reality
VERDICT: FRAGILE. Only 13% of the paper edge survives.
```
**Decisions that came out of it:**
1. Don't go live at full size: start at $5 stakes.
2. Switch the order code from market orders to **limit orders at the quoted price** (cuts slippage; fewer fills, but better ones).
3. Add a logging line on every trade: `signal_time, quoted_price, fill_price, filled (yes/no)`, so next run uses real numbers.
4. Add a restart watchdog (e.g. a `systemd` service with `Restart=always`) to raise uptime.
5. Kill line: if real edge after 2 weeks is below 0.3% per trade, stop the bot.

The plan stopped being "this makes 180%" and became "this might make 16%, here's how I'll find out cheaply". That's real war.

## 6. How YOU would apply it
1. Which of my bots or plans am I judging by its **best-case number** instead of its live number?
2. What are the **three frictions** most likely to eat my edge, and have I actually **measured** any of them?
3. If friction were **twice** what I think, would I still be profitable, or would I be wiped out?
4. Am I keeping a **buffer** (bankroll I don't touch, time I don't schedule) for when real war hits?
5. Where am I **planning forever** instead of running a small live test this week?

**When this is the wrong tool: don't use friction-thinking as an excuse never to start. If you're padding every plan until nothing looks worth doing, you've swapped one fantasy (everything goes right) for another (nothing can go right). Also skip it for tiny, cheap, reversible experiments (a $2 test trade, a one-off n8n test run): just do them, because doing them IS how you learn the real friction.**

## 7. When you want to... make sure your plan survives real life
Step 1. Write down what you expect if everything goes perfectly.
Step 2. Write down every annoying thing that could slow it down or go wrong.
Step 3. Guess how much each one costs you, and guess on the bad side.
Step 4. Take those costs away from the perfect number. That's your real number.
Step 5. If the real number is still good, try it small. If it's bad, fix the biggest problem first, or drop it.
Step 6. While trying it, write down what actually happens.
Step 7. Use what actually happened to update your numbers, and only then go bigger.
