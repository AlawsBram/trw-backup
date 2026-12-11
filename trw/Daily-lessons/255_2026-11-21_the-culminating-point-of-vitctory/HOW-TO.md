# HOW-TO - Spot when to stop pushing and lock in your gains

Applying *The Culminating Point of Victory* to your Polymarket and crypto trading bots.

> Heads up: this lesson is audio-only (no transcript). This guide is built on Clausewitz's idea, which the lesson title names and which lesson 257 confirms is part of this series. Listen to `audio.mp3` for Pope's own examples.

## 1. What problem this solves
**Are you facing this?** Your Polymarket bot has a great week. It wins 8 of its last 10 trades, so you double the bet size, add five new markets, and loosen the filters so it trades more often. Two weeks later the bankroll is lower than before the hot streak and you can't tell what went wrong. That's crossing the **culminating point** (the peak where pushing further starts to cost you more than it gains). The winning streak was real, but it ended. Meanwhile your bigger size, thinner markets (fewer buyers and sellers, so prices move against you) and looser rules turned small losses into big ones.

**This is the fix when:** something is working, and you're tempted to scale it (more size, more markets, more clients, more features) because it's working.
**This is not the fix when:** the strategy never had an edge (an edge is a real, repeatable advantage). Stopping at the peak can't save a losing system. Go back and test the strategy itself first. It's also not a reason to never scale. The lesson is to scale on numbers, not on feelings.

## 2. Before you start
- **Python 3.8+** (free): https://www.python.org/downloads/. It's already on your server.
- **Your bot's trade history as a CSV** (a spreadsheet saved as plain text) with columns `timestamp,market,size_usd,pnl_usd`. If your bot logs to SQLite (a small database stored in one file) or JSON (a plain-text data format), export it into that shape. Polymarket's own trade history is also available from its data API: https://docs.polymarket.com/
- The checker in `build/main.py`. It uses **no money, no API key, no server, and no extra packages**.
- Optional: your self-hosted n8n at flow.titanstudy.com, if you want it to run automatically every day.

## 3. Step-by-step
1. **Write your stop rules before you look at any results.** In a text file, write: "I consolidate when: (a) edge drops by half or turns negative, (b) I'm 15% below my peak, (c) I raised size while edge fell." You do this first because once you're on a streak, you'll argue yourself out of stopping.
2. **Name your supply line.** For a bot, that's your **bankroll** (the money it can trade with) and the **liquidity** of the markets it trades (how much money is waiting to buy and sell). Write down both numbers.
3. **Export the trade log** to `trades.csv` in the format above.
4. **Run the check:** `python3 build/main.py trades.csv --window 20 --bankroll 1000`. Use your real starting bankroll.
5. **Read the verdict:**
   - **ADVANCE**: still getting stronger. You may raise size, but by 20% at most, and then re-check after the next window.
   - **HOLD**: at the peak. Don't scale. Fix the one warning first.
   - **CONSOLIDATE**: past the peak. Cut size back to what it was when the edge was strong, withdraw some profit, and drop the newest or thinnest markets.
6. **Lock in gains.** "Consolidate" means moving part of the profit out of the bot's wallet, so a counter-attack (a bad run) can't take it back.
7. **Re-check on a schedule, not when you feel like it.** Daily, or every 20 trades. It's the calm, regular check that beats the excited one.

## 4. Testing
- **Build test:** run `python3 build/main.py build/sample_trades.csv`. Good output is a `CONSOLIDATE` verdict with two warnings, "Edge is fading" and "Overextending", and exit code `2`. That sample is built to show a bot that doubled its size while its edge died.
- **Idea test:** ask yourself, *"Could I have written down my stop point yesterday, before I saw today's results? And did I actually obey it?"* If your decision to push came from the feeling of a streak and not a number you set earlier, you haven't applied the lesson yet.

## 5. How this exact example was applied
**Before:** a Polymarket bot trading about $20 per trade on 6 markets made +$0.32 per $1 risked over 20 trades. Feeling unstoppable, the owner raised the size to about $45 and kept going. Nothing warned them. They only noticed when the bankroll had dropped about $100 from its peak.

**After:** `build/main.py` runs on the log (`build/sample_trades.csv`):
```
Edge            : +0.316 -> -0.104 per $1 risked
Avg trade size  : $19.68 -> $44.75
Warning signals :
  - Edge is fading: +0.316 -> -0.104 profit per $1 risked
  - Overextending: size up +127% while edge went down
VERDICT         : CONSOLIDATE - past the culminating point.
```
Action taken: cut the size back to $20, withdraw the profit above the starting bankroll, and pause the two newest markets.

**Automating it in n8n (flow.titanstudy.com):** a **Schedule Trigger** node (daily, 08:00) → an **Execute Command** node running `python3 /path/to/main.py /path/to/trades.csv` → an **IF** node checking whether `{{$json.exitCode}}` is ≥ 1 → a **Telegram** node (or Discord / Email) sending `{{$json.stdout}}` to your phone. The exit code is 0 for ADVANCE, 1 for HOLD and 2 for CONSOLIDATE, so the IF node needs no text parsing. Note: the Execute Command node only works on self-hosted n8n, which is what you have. In n8n v2 it's disabled by default, so you have to switch it on in your server settings first.

## 6. How YOU would apply it
- Which of my bots am I about to scale *right now*, and is that because of a number or a feeling?
- What's the supply line for this project (bankroll, liquidity, API rate limits, my hours), and how close to empty is it?
- If the worst week of the last six months happened again tomorrow, at my current size, would I survive it comfortably?
- What have I "won" that isn't locked in yet (open profit, unrealised gains, a strategy with no written rules)?
- Where else am I overextending? Too many TitanStudy features at once, or too many agency leads I can't follow up on?

**When this is the wrong tool:** when you're *not yet* winning. Early on, with no edge and no traction, the risk is stopping too soon, not pushing too far. You need to attack, test and gather data. It's also wrong with too little data: a check on 10 trades is noise (random ups and downs that mean nothing). And it's wrong as an excuse to quit something that's having one normal bad day. The culminating point is about a pattern (fading edge plus growing exposure), not a single loss.

## 7. When you want to... know when to stop while you're ahead
1. Before you start anything that's going well, write down: "I'll stop pushing when ___." Use a number.
2. Notice what gets used up as you push: money, time, energy, or the number of people who'll buy from you.
3. Every so often, on a fixed day, compare how well it's working now with how well it worked before.
4. If it's working worse *and* you've been pushing harder, stop growing. Keep it at the size where it worked well.
5. Take some of what you won and put it somewhere safe, so one bad day can't take it all back.
6. Only push again once the numbers improve, not just because you feel good.
