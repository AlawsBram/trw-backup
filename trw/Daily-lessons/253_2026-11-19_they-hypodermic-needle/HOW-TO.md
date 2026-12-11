# HOW-TO - Guard the gate before a trade idea gets in

Applying "The Hypodermic Needle" to your Polymarket and crypto trading bots and research tooling.

## 1. What problem this solves
**Are you facing this?** You open X (Twitter), a Telegram "alpha" group or Polymarket's trending page "just to check". Forty minutes later you're sure some market is mispriced or some coin is about to run. You can't really say why, except that you saw it five times. Then you nudge your bot's settings or put on a manual position. Meanwhile your real edge (backtests [testing a strategy on old data], logging and slowly tuning the bot) feels slow and boring next to the screenshots of people making 10x overnight.

That's Pope's needle. A **switched-off mind** takes in the same message again and again until it becomes "the picture in your head", and real trading, where **real money takes months**, starts to feel wrong.

**This is the fix when** your trades, bot changes or research priorities come from what your feeds pushed at you rather than from questions you chose to ask.
**It is not the fix when** the problem is technical (bot crashing, API errors, bad fills), or when you've already tested an idea properly and are just nervous about pulling the trigger. Then you need debugging or position-sizing rules, not a mindset check.

## 2. Before you start
- **No money, no API key, no server needed.** This is a thinking method plus one small offline tool.
- The tool in this folder: `build/index.html`, the **Gate Check**. Open it in any browser (Chrome, Firefox, Edge). It runs entirely on your computer and saves your log in the browser's local storage (a small private storage area inside your browser). Nothing is sent anywhere.
- The printable version: `build/gate-checklist.md`.
- Optional, for checking claims yourself: Polymarket's public market data at https://gamma-api.polymarket.com/markets (free, no key) and the Polymarket docs at https://docs.polymarket.com. For crypto prices, the free CoinGecko site at https://www.coingecko.com.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you run on every idea before it reaches your bot or your wallet.

1. **Catch the horse.** Whenever you feel "I should trade this" or "I should change the bot", stop and write the idea down in one sentence. Don't act yet.
2. **Name the source.** Where did this idea come from? Pick one: *I went looking for it* (switched on), or *it was served to me* (feed, group, notification, trending page). Served ideas aren't banned, but they have to pass every check below.
3. **Count the needle.** How many times did you see this same message before you believed it? Three or more times from a feed is repetition, not evidence.
4. **Open the horse.** What picture of the world is the idea selling? ("This is free money", "everyone is early", "it can only go up".) If it promises an **instant reward for no work**, mark it red.
5. **Find independent proof.** Get one piece of evidence that didn't come from the feed. Examples: the market's actual volume and price history from the Gamma API, the resolution rules on the Polymarket market page, your own backtest, or your bot's own logs.
6. **Write the "I'm wrong if…" line.** Before you trade, write the price, date or event that would prove you wrong. If you can't write one, you don't understand the trade.
7. **Make a gate decision.** Let it in (trade or test it, at a size set by your normal rules), send it to research (add it to your backtest queue), or block it. Log the decision either way.
8. **Review weekly.** Once a week, compare your "served" ideas with your "chosen" ideas. Which made money? Which wasted time? Use the answer to close or unfollow the gates that keep letting in losers.

## 4. Testing
For an idea lesson, the test is a question you answer honestly.

- **The core question:** *"If my feeds had been off for the last 24 hours, would I still be about to do this?"* If the answer is no, the needle wrote this trade, not you.
- **Good sign after one week:** your Gate Check log has entries, and you can point to at least one idea you blocked or sent to research instead of trading on impulse.
- **Good sign after one month:** more of your log is "I went looking for it" than "it was served to me", and your bot changes trace back to backtests or logs, not screenshots.
- **Bad sign:** you skip the check "just this once" because the move is happening *right now*. That urgency is exactly how the horse gets dragged inside.

## 5. How this exact example was applied
**Project:** your Polymarket research tooling and bot.

**Before (switched off):**
- Your inputs were Crypto Twitter, two Telegram alpha groups and the Polymarket "Trending" tab. All of them are chosen by an algorithm or by someone else's agenda.
- A market like "Will X happen by Friday?" showed up in 6 posts in one evening, all saying "free money at 20¢". You bought YES manually and set the bot to add more at that price.
- When it moved against you, your own slower strategy (the one backed by your logged fills and real data) felt pointless next to "everyone is printing".

**After (switched on), the same idea run through the Gate Check:**
- **Idea:** "YES on 'Will X happen by Friday?' is underpriced at 20¢."
- **Source:** served (Telegram plus X). **Times seen before believing:** 6. Both flags go red.
- **Picture being sold:** "Free money, insiders know." That's instant reward, no work. Red.
- **Independent proof:** you pull the market from `https://gamma-api.polymarket.com/markets?slug=<market-slug>` and look at `volume`, `outcomePrices` and `endDate`, then read the resolution rules on the market page. The rules need an official announcement, which nobody in the posts mentioned.
- **"I'm wrong if…":** "No official statement by Thursday 18:00 UTC."
- **Gate decision:** **Research, not trade.** It goes into your backtest/watch list with a tiny test size at most, under your normal risk rules.
- **Tooling change:** in your research script, every signal you save now gets a `source` field (`chosen` or `served`) and a `seen_count`. Your weekly review splits profit and loss by `source`. That's the switched-on habit turned into data, so you can see in numbers whether the feeds are helping or injecting.

## 6. How YOU would apply it
- Which of my last 5 trades or bot changes started with something I was **served**, and which with something I **went looking for**?
- Which app, group or account is the horse I drag inside every night, and what picture of the world does it leave behind?
- Does my real work (backtesting, logging, tuning) feel "wrong" or "too slow" lately? What fed me the idea that it should be faster?
- Can I write a clear "I'm wrong if…" line for every open position right now?
- If I turned off the algorithmic feeds for 7 days, what would my trading look like?

**When this is the wrong tool:** Don't use the Gate Check for bugs, API outages or execution problems. Those need debugging. Don't use it as an excuse to never act. If an idea has passed your tests and your rules, take it. And don't treat all outside information as poison. News, data and other people's research are useful *when you chose to go and get them and you checked them*. The lesson is about the switched-off mind, not about cutting yourself off from the world.

## 7. When you want to... stop your feeds from making your trading decisions for you
1. When you get the urge to trade or change your bot, write the idea down first and don't touch anything yet.
2. Ask yourself whether you went looking for this, or whether an app or group put it in front of you.
3. Count how many times you saw it before you believed it. Seeing something a lot doesn't make it true.
4. Ask what story it's telling you. If the story is "easy money, fast", be very suspicious.
5. Check one fact yourself from a source that isn't the feed: the real numbers, the real rules, or your own past results.
6. Write down what would prove you wrong.
7. Then decide: do it small, test it first, or drop it. Write down what you chose.
8. Once a week, look back and see which ideas actually worked. Stop following the places that keep sending you bad ones.
