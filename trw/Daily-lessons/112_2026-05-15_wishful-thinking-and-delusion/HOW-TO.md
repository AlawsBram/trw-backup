# HOW-TO - Put a reality check on your trading bot before you lie to yourself

Applying Wishful Thinking and Delusion to your Polymarket trading bots.

## 1. What problem this solves

**Are you facing this?** One of your Polymarket bots has been running for weeks. The balance is roughly where it started, or a bit lower. Every time you look you tell yourself "it's just variance (random ups and downs), it'll come back", or "the market is being irrational this month". You haven't changed the strategy, you haven't counted how many trades it's actually made, and part of you wants to give it *more* money so it can "prove itself". Or the opposite: you've spent a month reading about strategies and backtesting (testing on old data) but never let a bot place a single real trade because it's "not ready".

The first is **delusion** (the data has answered and you're not listening). The second is **wishful thinking** (you're hoping it'll work without ever finding out). This guide gives you a fixed method so the numbers, not your mood, decide.

**This IS the fix when:** you already have, or are about to start, a strategy that produces results you can count: trades, replies, sign-ups, sales.

**This is NOT the fix when:** the strategy has been live for two days and you're panicking over three losses. That's the opposite mistake (giving up on noise). It also won't fix a bot that's simply broken. If it's crashing or placing wrong orders, that's a bug to debug, not a mindset problem.

## 2. Before you start

- **Python 3** (free): https://www.python.org/downloads/ - the checker script in `build/main.py` uses only built-in Python, so there's **nothing to `pip install`**.
- **Your bot's trade log** as a CSV (a spreadsheet file saved as plain text). If your bot doesn't keep one, add a line that writes one row per settled trade. Polymarket's public Data API (an address that returns your data as JSON) can also give you closed positions: docs at https://docs.polymarket.com.
- **A text editor** to fill in `thesis.json` (VS Code is free: https://code.visualstudio.com/).
- Optional: any AI chat (https://chatgpt.com or https://claude.ai, free tiers are fine) for `build/reality-check-prompt.md`.

**No money, no API key, no server needed.** Reading public Polymarket data doesn't need a key. You only need the wallet address your bot trades from.

## 3. Step-by-step

1. **Write the belief down BEFORE looking at results.** Open `build/thesis.json`. In one sentence, write what you believe the strategy does: "Fading hyped longshots priced 5-15c wins about 90% of the time and makes about +4% per trade." Vague beliefs ("it's a good strategy") can't be checked, and that's how wishful thinking hides.
2. **Set your "I was wrong" lines.** Still in `thesis.json`, fill in:
   - `min_trades_before_judging` - how many trades before any verdict counts (40 is a sensible floor for a high-win-rate strategy).
   - `expected_win_rate` - the win rate your belief implies.
   - `stop_if_roi_below` - the ROI (return on investment: profit divided by money staked) that means stop, for example `-0.05` = down 5%.
   - `max_days_without_new_high` - how many days with no new profit high counts as "zero progress" (the lesson's "a month with no progress"). 21 days is a good start.
   - `max_brier_score` - optional. Brier score (how far your bot's probabilities were from what actually happened; 0 is perfect, 0.25 is a coin flip).
   Save it with a `strategy_version` like `v1`. **Never edit these numbers later to make a bad result pass.** That's moving the goalposts, which is delusion in action. New idea = new version.
3. **Run small.** Let the bot trade at a size you're fine losing until it reaches `min_trades_before_judging`. This step kills wishful thinking: you stop "getting ready" and get real data.
4. **Export the log** into `build/trades.csv` format: `date, market, side, stake, pnl, predicted_prob, outcome, strategy_version`.
5. **Run the check:** `python3 build/main.py your_trades.csv your_thesis.json`.
6. **Obey the verdict.**
   - NOT ENOUGH DATA: keep going small. Don't claim it works *or* that it's dead.
   - ON TRACK: carry on, check again next week.
   - ADJUST: pick the single biggest warning and change ONE thing.
   - DELUSION ALARM: pause live money on this version. That's your own rule firing, not the market being wrong.
7. **Ask "what am I missing?"** (not "why is the market wrong?"). Paste the numbers into `build/reality-check-prompt.md` and run it through an AI. Take its 3 likely reasons and choose one to test.
8. **Make `v2`, write a fresh thesis, go back to step 3.** Feedback -> adjustment -> progress.
9. **Put it on a schedule.** Every Sunday, run the script. That makes reality checks a habit instead of something you only do when you're already scared.

## 4. Testing

- **Run the example first:** `cd build && python3 main.py`. You should see a report ending in `VERDICT: DELUSION ALARM` with one `[RED]` line about the Brier score and two `[AMBER]` lines, and the process exits with code 2 (`echo $?` prints `2`).
- **Check the "too early" case:** run it on only the first 15 trades (`head -16 trades.csv > small.csv && python3 main.py small.csv thesis.json`). It should say `NOT ENOUGH DATA`, proving the tool won't let you call a winner on tiny samples.
- **The question to ask yourself:** *"If a friend showed me these exact numbers and said 'it's working, it just needs time', would I agree?"* If you'd tell your friend to change something, and you're not changing anything, you haven't applied the lesson yet.
- **Second check:** *"Did I write my stop line before or after I saw the results?"* If after, start over with a new version.

## 5. How this exact example was applied

**The project:** a Polymarket bot that "fades longshots": it buys **NO** on markets where hype has pushed YES to 5-15c, on the theory that crowds overpay for unlikely exciting outcomes. It reads markets from Polymarket's **Gamma API** (`https://gamma-api.polymarket.com/markets`) and places orders through the **CLOB API** (the order book Polymarket trades run through) via the `py-clob-client` Python library.

**Before (wishful thinking turning into delusion):**
> "It's won 51 out of 60, that's 85%. It's clearly working. The ROI is a little negative but that's just a few unlucky upsets. I'll double the stake size so the wins add up faster."

No written expectation, no stop line, and a plan to *add* money while the account is flat. Every symptom from the lesson: "this offer is amazing, people just don't get it", in trading form.

**After (running `build/main.py` on the 60 trades with the pre-written `thesis.json`):**
```
 Trades: 60   Total staked: 2,372.55   Profit/loss: -72.53   ROI: -3.1%
 Win rate: 51/60 = 85.0%  (honest 95% range: 73.9% - 91.9%)
 You expected: 90.0%
 Longest stretch with no new profit high: 19 days (now: 14 days)
 Forecast accuracy (Brier score ...): 0.132
 VERDICT: DELUSION ALARM
   [RED]   Your probabilities are worse than you promised (Brier 0.132 > 0.12).
   [AMBER] Win rate 85.0% is under your expected 90.0% (not proven wrong yet).
   [AMBER] Losing, but the result could still be noise. Change ONE thing, don't double down.
```
**What it showed:** 85% sounds great, but when you pay 84-92c for NO (about 88c on average) you need roughly an 88% win rate just to break even. "Winning most trades" and "making money" are different things, and the excitement over the first one hid the second. The question flips from "why are the upsets so unlucky?" to **"what am I missing?"** Answer: the bot pays too close to the true odds, so it has no edge (no real advantage over the market price).

**The ONE change (v2):** only enter when the bot's own probability beats the market price by at least 4 cents, and skip markets that resolve in under 48 hours (where late news causes the upsets). New `thesis.json` with `strategy_version: "v2"`, stake back to the small test size, 40 trades before judging. No doubling down.

## 6. How YOU would apply it

1. **Which of my bots or projects have I said "it just needs time" about for more than three weeks, and what number would prove it isn't working?**
2. **Did I write down what "working" means before I started, or am I deciding afterwards so it always passes?**
3. **When I lose (a trade, a client, a TitanStudy user), is my first thought "they're wrong" or "what am I missing"?**
4. **What am I still "getting ready" for that I could test small this week?** (A new bot idea sitting in a notebook, a cold email never sent, an n8n workflow never switched on.)
5. **Am I defending this because the data supports it, or because it was my idea?**

**When this is the wrong tool:** Don't use it on a brand-new strategy with a handful of results. Ten trades or five cold emails is noise, and "reality checking" that early turns into quitting good ideas, which is a mistake in its own right. Don't use it when the problem is a technical bug (wrong order size, API errors). Fix the code first, then judge the strategy. And don't use it to swap your vision for whatever the last week's numbers said. The lesson keeps belief and vision. It just says to steer them with data.

## 7. When you want to... check whether you're kidding yourself about something you built

Steps:
1. Write one sentence saying what you think your thing will do, with a number in it. ("My bot will win 9 out of 10 trades and make a bit of money.")
2. Write down when you'll judge it (for example, after 40 tries) and what result means "I was wrong" (for example, "if I'm down 5%, or no new best result for 3 weeks").
3. Start it small, with money or time you're fine losing. Don't wait until you feel ready.
4. Write down every result honestly, good and bad.
5. When you reach the number of tries you picked, compare what happened with your sentence from Step 1.
6. If it matches, keep going. If it doesn't, don't blame the world. Ask "what am I missing?" and change one thing.
7. Start again with the new version, and write a new sentence first.
8. Do this check on the same day every week so it's a habit, not a panic.
