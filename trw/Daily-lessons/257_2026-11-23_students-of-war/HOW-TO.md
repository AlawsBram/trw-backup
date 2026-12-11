# HOW-TO - Battle-test your trading bot before you trust it with more money

Applying **Students of War** to **your Polymarket and crypto trading bots**.

## 1. What problem this solves
**Are you facing this?** Your Polymarket bot has been green for a few weeks. You're thinking about doubling its bankroll. But you don't really know *why* it's winning. Was it a smart edge, or a couple of lucky long-shot payouts and a quiet market? And you've never asked who is on the other side of your trades or what they'll do once they notice you.

Pope's lesson: in low-stakes places, **a bad idea can survive for a long time on luck**. Markets are one of the few places that behave like real war. The other side thinks and adapts, and they will take your money the moment your luck runs out. So you put your strategy through a "hardship test" *before* the market does it for you.

**This is the fix when:** a bot looks profitable but you can't explain the edge, you're about to add capital, or a strategy that used to work has started bleeding money.
**This is NOT the fix when:** the bot is broken technically (bad API calls, wrong order sizes, crashes). That's debugging, so fix the code first. It's also not the fix when you have fewer than about 30 closed trades. There's not enough data yet, so keep the size tiny and wait.

## 2. Before you start
- **Python 3** (free). Check with `python3 --version`. Download: https://www.python.org/downloads/
- **Your bot's closed-trade history as a CSV** (a spreadsheet saved as plain text) with a `pnl` column (profit or loss per trade, in dollars). If your bot logs to a database or JSON, export it. Your Polymarket trade history is also visible on your profile at https://polymarket.com and through the public data API: https://docs.polymarket.com
- **The two files in this lesson's `build/` folder:**
  - `build/hardship_test.py`, the stress-test script (standard library only)
  - `build/battlefield-map.md`, a one-page worksheet
- **Cost:** no money, no API key (a secret password that lets a program use a paid service), no server, no internet. It runs on your laptop or your VPS in under a second.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes, plus one script that does the maths for you.

1. **Pass 1: Name the general's goal.** Write one sentence: "This bot exists to ____." Example: "to earn 2% a month by buying underpriced NO shares in sports markets." If you can't write it, the bot is fighting for nothing (war is a tool, never the purpose).
2. **Pass 2: Map your limited resources.** Open `build/battlefield-map.md` and fill in section 1: money you can afford to lose, hours per week, how fast your bot reacts, and any data you have that others don't.
3. **Pass 3: Identify the enemy.** Section 2: who takes the other side of your trades? On Polymarket that's often market makers (bots that always offer buy and sell prices) and faster arbitrage bots (bots that grab tiny price differences between markets). Are they faster, better informed or bigger than you? Two or more "yes" answers mean you're the easy target.
4. **Pass 4: Assume they adapt.** Section 3: if your edge is real, how long before others copy it? How could someone exploit your bot's predictable behaviour?
5. **Pass 5: Run the hardship test.** Export trades to `trades.csv`, then run:
   `python3 build/hardship_test.py trades.csv --fee 0.02 --top 5`
   (`--fee` is the extra cost per trade you might be forgetting, like slippage, meaning you get filled at a worse price than you expected. `--top` is how many of your best trades to remove to see if the rest still makes money.)
6. **Pass 6: Look for the fight you can skip.** Section 5: could you win *without fighting*, for example by trading niche markets the big bots ignore, resting limit orders (orders that wait at your price) instead of racing, or simply not trading?
7. **Pass 7: Decide like a general.** Section 7: add capital, hold, shrink or kill. Write one sentence of reasoning. Repeat monthly, because the battlefield changes.

## 4. Testing
**Run the script on the example first** to see what output looks like:
```
python3 build/hardship_test.py build/sample_trades.csv --fee 0.05
```
Expected: `Score 2/6 -> SURVIVING ON LUCK`. The example bot made +$6.16, but it was only profitable because of two huge wins. Removing the top 5 trades gives **-$92.52**, and half of the 5,000 reshuffles lost money.

**Good output on your real data** looks like `Score 6/6 -> BATTLE-TESTED`. Every line reads PASS, especially "Still profitable without top 5 wins" and "loss chance <= 5%".

**The self-check question:** *"If the market got harder tomorrow (no lucky long-shots, higher fees, a faster bot copying me), could I still explain in one sentence why this bot wins?"* If the answer is no, you haven't finished the map.

## 5. How this exact example was applied
**The bot:** a Polymarket "long-shot" bot that buys YES shares at 3-8¢ on sports and politics markets, using the Polymarket CLOB API (the order book interface, `py-clob-client`) to place orders.

**Before:**
- 60 closed trades, total P&L **+$6.16**. The plan was to raise the bankroll from $200 to $1,000 "because it's working."
- No idea who was on the other side. Win rate 33%, which *felt* fine.

**Applying the lesson:**
- `hardship_test.py` result: **2/6, SURVIVING ON LUCK.** t-stat 0.09 (pure noise), 50.3% loss chance on reshuffle, **-$92.52 without the top 5 wins**, max drawdown $56.27 (bigger than all the profit).
- Battlefield map: the other side of cheap long-shot YES orders was mostly market makers who *price long-shots slightly too high on purpose* (the "favourite-longshot bias"). The bot was picking a fight on the enemy's best ground.
- Win-without-fighting pass: switch to niche low-volume markets where the bot has real information (for example, education and exam-date markets close to TitanStudy's world). Use resting limit orders, and cap each trade at 1% of the bankroll.

**After:**
- Bankroll **not** increased. $800 stayed out of the market.
- Bot changed to v2 (niche markets, limit orders only, size cap), run on paper (pretend trades) for 50 trades. Capital only gets added when the test scores at least 5/6.
- Monthly calendar reminder: re-run the map and the test.

## 6. How YOU would apply it
1. If I removed my 5 best trades (or my best month), would my bot or strategy still be profitable?
2. Who is on the other side of my trades, and are they faster, better informed or bigger than me?
3. What will my opponents do once they notice my pattern? Have I planned for that, or am I treating the market like a puzzle that sits still?
4. Am I fighting on the enemy's best ground (speed races, crowded big markets) when there's quieter ground I could take without a fight?
5. Did my results come from my edge, or from a calm market and luck, the trading version of "a parent paying the bills"?

**When this is the wrong tool:** Don't use the war mindset for things that aren't contests. Debugging your code, studying, or helping a TitanStudy student isn't a battle, and treating partners, clients or students as enemies makes you paranoid and aggressive, which Pope warns against directly. Don't use the hardship test on tiny samples (under about 30 trades). It can't tell luck from skill yet, so the answer is "keep it small and collect data." And don't let "it passed 6/6" make you careless. A strategy that passed last month can fail this month, because the enemy adapts.

## 7. When you want to... check whether your money-making plan is actually good or just lucky
1. **Step 1:** Write down in one sentence what you're trying to win.
2. **Step 2:** Write down what you have to work with: how much money, how much time, how fast you are.
3. **Step 3:** Write down who else wants the same thing and is trying to stop you. Assume they're smart and will change what they do.
4. **Step 4:** Look at your past results and cross out your few luckiest wins. If what's left is a loss, you've been lucky, not good.
5. **Step 5:** Ask "is there a way to get what I want without going head-to-head with someone stronger?" Go there if there is.
6. **Step 6:** Only put more money or time in once it still works after Step 4. Check again every month, because the other side keeps changing.
