# HOW-TO - Set the first button before every trading day

Applying **Today Is a Good Day!** to **your Polymarket and crypto trading bots and research tooling**.

## 1. What problem this solves
**Are you facing this?** You open your laptop and the first thing you do is check the bot's P&L (profit and loss, how much you made or lost). Overnight it lost on two Polymarket positions. Before breakfast you're thinking "here we go again, this bot is broken." The rest of the day runs on that thought. You tweak settings at random, you pull the bot out of a market too early, or you take a manual "make it back" trade. Traders call that **tilt** (making worse decisions because you're upset). Then the next small loss feels like **proof** the whole strategy is rubbish, and maybe you switch it off on a normal losing day.

**This is the fix when:** the bot's rules are basically fine, but *your reactions* to normal ups and downs are what cause the damage: over-tweaking, revenge trades (trying to win back a loss straight away), or quitting strategies too early.

**This is NOT the fix when:** the bot really is broken. That means a bug, a dead API key, a wrong price feed, or losses bigger than your set limits. Saying "today is a good day" doesn't debug code. The lesson itself says it isn't pretending: bad things still happen. Fix real faults with real checks. The mantra only decides how calmly you *meet* them.

## 2. Before you start
- **Nothing to buy. No API key, no server, no money.**
- A notes app or a plain text file. Use the ready-made files in this folder:
  - `build/first-button-checklist.md` is the 2-minute morning routine.
  - `build/bad-moment-log.md` is a one-line-per-problem log.
- Optional: a free [Obsidian](https://obsidian.md) vault or a [Google Doc](https://docs.google.com) if you want the log on your phone.
- Your existing bot dashboard or logs, the place you normally check first.

## 3. Step-by-step
1. **Pick your first button.** Write down the very first thing you do on a trading day, for example "open laptop, check overnight P&L". That moment is your first button.
2. **Move the decision in front of it.** Before you look at any number, say or type: **"Today is a good day."** Add one line about how you'll run the day: "I follow the bot's rules and I judge it on the week, not the hour."
3. **Set your limits while calm.** Write today's real stop rules *before* you see the numbers, for example "If the daily loss is over X USDC (a dollar-pegged crypto coin) or the bot throws errors, I pause it and investigate." Because you decided while calm, a bad number later triggers a plan, not a panic.
4. **Then look at the numbers.** Now open the dashboard. Separate two things:
   - **A real fault** (a bug, a limit breached, an API error) is fixed with real action.
   - **Normal variance** (variance means the ordinary random ups and downs of any strategy) is one bad moment. Log it and move on.
5. **Log every bad moment in one line.** Use `build/bad-moment-log.md`: what happened, fault or variance, what you did. Writing "one bad moment" next to it stops your brain filing it as "proof".
6. **Watch for proof words.** If you catch yourself thinking "typical", "I knew it" or "this always happens", stop. Re-read your morning line. Don't touch the bot's settings for 30 minutes.
7. **Repeat every trading day,** good or bad. The lesson's point is that words you repeat become words you believe. One morning does nothing. Thirty in a row changes how you trade.

## 4. Testing
Ask yourself at the end of each day:
- **"Did I say my first-button line *before* I looked at any P&L?"** If you looked first, the button went on wrong. Fix it tomorrow.
- **"Did any loss today change the bot's settings without a written reason?"** If yes, you treated a moment as proof.
- **"Is every entry in my bad-moment log tagged fault or variance?"** If you can't tell which, you reacted on feeling, not checks.

After 2 weeks, count how many settings changes or manual trades you made *right after* a loss, and compare with the 2 weeks before. Fewer reaction trades with the same or better results means it's working.

## 5. How this exact example was applied
**Project:** the Polymarket trading bot plus its overnight run.

**Before (wrong first button):**
- 7:40am: wake up, grab phone, open the bot's log. Two overnight positions lost about 18 USDC in total.
- Thought: "Here we go again, the edge is gone."
- 8:10am: lowers the bot's confidence threshold "to catch more trades". No test, no reason written down.
- 11:00am: another normal loss gets read as **proof**. You place a manual revenge bet on a market you hadn't researched. Day ends down more than the bot would have lost by itself.

**After (first button set):**
- 7:40am: before opening anything, open `first-button-checklist.md` and type: *"Today is a good day. I follow the rules and judge the bot on its weekly numbers. Pause rule: daily loss over 40 USDC or any API error."*
- 7:43am: open the log. Down 18 USDC, which is under the 40 limit, and the error count is 0. Tag it **variance**.
- Log line: `03 Nov | -18 USDC on 2 positions | variance | no action, one bad moment`.
- 11:00am: another small loss. Proof words show up ("typical..."). Re-read the morning line, check the limit (still under), log it, and leave the settings alone.
- Friday: review the week's log in one sitting and only then decide whether the threshold needs to change, using a backtest (re-running the strategy on past data) instead of a mood.

Same losses, different person. That is the lesson in action.

## 6. How YOU would apply it
- What is the very first thing I look at on a trading day, and does it make me complain before I've decided anything?
- Which of my last 5 bot changes happened within an hour of a loss? Were any of them backed by data?
- Do I have written pause limits, or do I decide "it's broken" based on how I feel?
- When the bot loses, do I say "one bad moment" or "see, I knew it"?
- Could I keep this routine on a day I wake up tired? That's the day it matters most.

**When this is the wrong tool:** when there is a real, measurable problem. That covers a limit breached, a bug, bad data, a strategy that has lost over a properly long sample (many trades over weeks, not one rough morning), or money you can't afford to lose. Positive words don't replace stopping the bot, fixing the code or cutting your position size. Using "today is a good day" to talk yourself out of a real red flag is exactly the pretending Pope warns against.

## 7. When you want to... start your day in a way that a bad moment can't wreck
Step 1. Before you check anything that could upset you (money, messages, results), say "Today is a good day."
Step 2. Write down, while you're calm, what would *really* count as a problem today and what you'd do about it.
Step 3. Now look at things.
Step 4. When something goes wrong, ask: "Is this a real problem from my list, or just one bad moment?"
Step 5. Real problem: fix it. One bad moment: write it down in one line and carry on.
Step 6. Do the same thing tomorrow, even if you're tired. Saying it every day is what makes you believe it.
