# HOW-TO - Make your own calls and own the results

Applying *Now It's Up To You To Decide* to **your Polymarket and crypto trading bots and research tooling**.

## 1. What problem this solves
**Are you facing this?** Your Polymarket bot has had a bad week, and you've got a message half-written to the campus chat, a friend or ChatGPT: *"Is my strategy broken? Should I turn it off?"* You already have the trade log, the fill prices and the PnL (profit and loss) numbers, but you want someone else to say yes or no. Or you've been sitting on a change for days, like raising the minimum edge (how far the market price has to be from your estimated fair price before the bot bets) from 3% to 5%, because nobody has told you it's "right". Then when something goes wrong, your first thought is "the market is rigged" or "that guy's strategy was bad".

**This is the fix when** you already have data (logs, backtests, notes) and the thing slowing you down is confidence, not information. It turns "please decide for me" into "here's my decision, what am I missing?", and it gives you a record so every call, right or wrong, makes your judgement better.

**This is NOT the fix when** you are missing basic knowledge you can't reason your way to: how a Polymarket order type works, what a tax rule says, or whether an API endpoint is rate-limited (only allows so many requests per minute). Look those up or ask about them directly. It's also not an excuse to skip safety checks. Being confident doesn't mean you should put real money on a decision you haven't tested.

## 2. Before you start
- **A place to write:** any text editor, or the templates in this lesson's `build/` folder (`decision-brief.md`, `decision-log.csv`, `ai-sparring-prompt.md`).
- **A spreadsheet to keep the log:** Google Sheets (https://sheets.google.com, free) or LibreOffice Calc (https://www.libreoffice.org, free). Open `build/decision-log.csv` in either one.
- **Your bot's own data:** the trade logs or database your bot already writes. If you want to pull results again later, Polymarket's public data is documented at https://docs.polymarket.com.
- **Optional AI sparring partner:** Claude (https://claude.ai) or ChatGPT (https://chatgpt.com) free tier, used with `build/ai-sparring-prompt.md`. Its job is to challenge your conclusion, not to make it.
- **Cost:** no money, no API key and no server needed.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a thinking method. Do them in this order every time you're about to ask someone "should I…?".

1. **Catch the question.** When you notice yourself typing "is this right?" or "should I…?", stop. Copy the question into a new `decision-brief.md`.
2. **Write the decision as a choice.** Rewrite it as "Option A vs Option B (vs C)". Example: "Keep min-edge at 3% / raise it to 5% / pause the bot."
3. **List what you already know.** Spend 10 minutes pulling the facts you already have: number of trades, win rate, average edge at entry, slippage (the gap between the price you expected and the price you actually got), and PnL by market type. Write down numbers, not feelings.
4. **Do one round of research.** Check one thing you don't know yet, such as whether the losses all came from one type of market, or a campus lesson on the topic. Keep it to 30 minutes so you don't use research as a way to put off deciding.
5. **Pick your answer and give your reasons.** Write "I'm going with ___ because 1) ___ 2) ___ 3) ___." You have to pick one. "It depends" isn't allowed.
6. **Write your prediction.** Write down what you expect to happen and by when, as a number: "Over the next 50 trades, win rate stays ≥ 55% and slippage drops below 1¢." This is the assumption you'll check against reality.
7. **Write down what would prove you wrong.** For example: "If PnL after 50 trades is below −$20, I roll back." Choosing the exit rule now stops you blaming the market later.
8. **Only now, ask for input (optional).** Use the lesson's format: *"This is what I'm thinking: ___. Here's why: ___. What's your perspective / what am I missing?"* Send it to the campus chat, a mentor, or the AI prompt in `build/`. Change your decision only if they give you a **reason** you hadn't considered, not just because someone sounded sure of themselves.
9. **Act, then log it.** Make the change, and add a row to `decision-log.csv` with the date, the decision, your reasons, your prediction and a review date.
10. **Review on the date you set.** Fill in the actual result. Then write one sentence starting with "I decided…" (never "the market…" or "they told me…") about what you learned. That sentence is your new data.

## 4. Testing
For an idea lesson, the test is a set of honest questions you ask yourself:
- **Could a stranger read my brief and see my answer in the first two lines?** If it ends with a question mark and no answer, you haven't decided.
- **Did my message to others include "here's why"?** If someone only answered yes or no, you asked the wrong kind of question.
- **Is the prediction a number and a date?** "It should do better" can't be checked against reality.
- **At review time, does my "what I learned" line start with "I"?** If it starts with "the market", "the strategy" or a person's name, you're blaming instead of owning.
- **After a month:** count the log rows. Do you have more decisions logged than "should I?" messages sent? Are your predictions getting closer to what actually happens? If they are, your judgement is improving, and that's the whole point.

## 5. How this exact example was applied
**Project:** the student's Polymarket trading bot (the numbers below are an illustrative example; swap in your real log figures), which buys YES/NO shares when its estimated probability differs from the market price by more than a set threshold.

**Before (asking someone else to decide):**
> "My bot lost money this week 😩 is my strategy bad? should I turn it off or change something?"

The person reading has no data, no options and no reasoning, so they're left guessing. Whatever they say, the student hasn't learned anything, and if it goes badly the student will blame the advice.

**After (decision brief, written by the student first):**
> **Decision:** Keep min-edge at 3%, raise to 5%, or pause.
> **What I know:** 84 trades this week. Win rate 52% (last month 58%). 61 of the 84 trades were entered with 3-4% edge, and those lost $38 combined. Trades with ≥5% edge made +$22. Average slippage on the 3-4% trades was 1.4¢, which wipes out most of the edge.
> **Research:** Checked the order book depth on the losing markets through Polymarket's public market data (docs.polymarket.com). They were thin markets, which explains the slippage.
> **My call:** Raise min-edge to 5% **and** skip markets with under $2k liquidity, because the losses come from small edges eaten by slippage in thin markets, not from the probability model itself.
> **Prediction:** Next 50 trades: fewer trades (about 25/week), win rate ≥ 56%, average slippage < 0.8¢, PnL ≥ $0.
> **I'm wrong if:** PnL after 50 trades is below −$15, or the win rate doesn't improve. Then the problem is the model, not the threshold, and I'll re-test the model.
> **Question to the campus:** "I'm raising min-edge to 5% and filtering out thin markets because slippage is eating my 3-4% edge trades (numbers above). What am I missing?"

**Result:** A mentor pointed out that the liquidity filter should use the **spread** (the gap between the best buy and best sell price), not just total liquidity. That's guidance: it improved the reasoning, but the decision stayed with the student. The student changed one config value and added one filter, then logged the row in `decision-log.csv`. Three weeks later they filled in the result and wrote: *"I decided to raise the edge. Win rate went to 57%, but trade count dropped more than I expected. Next time I'll predict volume as well."* There's no blame in that line, just new data.

## 6. How YOU would apply it
- **What question am I about to ask someone that I could answer with 10 minutes of looking at my own logs?**
- **Which bot change have I been putting off for more than a day because I'm waiting for permission?**
- **When my last trade or strategy went wrong, who or what did I blame, and what would the "I decided…" version sound like?**
- **Is my prediction for this change a number with a date, so reality can prove me right or wrong?**
- **Am I using AI to challenge my thinking, or to do my thinking for me?**

**When this is the wrong tool:** Don't use "trust your judgement" to override hard facts or safety limits. If the bot has a bug, an API is returning errors, or you're about to risk money you can't afford to lose, stop and fix or ask first. Also don't spend 30 minutes building a brief for a question that is just a fact lookup ("what's the Polymarket fee on this market?"); look it up. And don't treat ownership as a reason to ignore a clear warning from someone more experienced. Listen to their reason, then decide.

## 7. When you want to... make up your own mind and stop waiting for someone to say "yes"
1. **Step 1:** Notice when you're about to ask "is this right?"
2. **Step 2:** Write down the two or three choices you actually have.
3. **Step 3:** Write down what you already know about them, using numbers where you can.
4. **Step 4:** Look up the one thing you don't know. Spend a short time on it, not all day.
5. **Step 5:** Pick one choice and write three reasons why.
6. **Step 6:** Write what you think will happen and by when.
7. **Step 7:** If you want help, say "Here's what I think and why. What am I missing?" instead of "What should I do?"
8. **Step 8:** Do it.
9. **Step 9:** When the date comes, check what really happened. Write one sentence starting with "I decided…" about what you learned. Don't blame anyone or anything else. That's how you get better at deciding.
