# HOW-TO - Catch yourself rejecting uncomfortable evidence and put cash flow first

Applying **The Semmelweis Reflex** to **your Polymarket and crypto trading bots**.

## 1. What problem this solves
**Are you facing this?** Your Polymarket bot has a red week and within seconds you've decided "the market was weird" or "the API was slow". Someone (or a lesson like "The Blueprint") says that trading a few hundred dollars won't change your life and that you should build cash flow first, and you feel instantly annoyed and close the tab. You've spent weeks tuning a strategy, and any number suggesting it has no real **edge** (a real, repeatable advantage over the market) gets explained away before you've looked at the trades.

That's the Semmelweis reflex: your brain protects what you already believe by rejecting the evidence first and inventing reasons afterwards. This method makes you **stop, log it and check the numbers** before deciding.

**This IS the fix when:** a result, a piece of feedback or a lesson makes you want to dismiss it immediately, especially when it points at *your* strategy, *your* habits or *your* time.
**This is NOT the fix when:** you already checked the evidence carefully and it really is wrong, or when you have a pure bug (a crash or a broken API key). That's a normal debugging job, not a mindset one.

## 2. Before you start
- **Python 3.8 or newer**, free: https://www.python.org/downloads/ (already on most Linux servers, check with `python3 --version`).
- The files in this lesson's `build/` folder: `main.py` and `reflex-checklist.md`.
- Your bot's **real trade history**: Polymarket shows your past trades on your portfolio page at https://polymarket.com/portfolio. For your crypto bots, use the exchange's trade-history export or your bot's own log or database.
- A notebook or a notes app.

**No money, no API key, no server, no installs needed.** The script uses only Python's built-in libraries.

## 3. Step-by-step
1. **Write down your honest numbers.** Look at your bot's live trades (not a **backtest**, which is a test run on old data) for at least the last 30 days. Note: capital in the bot, average monthly return after fees in %, and hours per week you spend on it (coding, watching, tweaking).
2. **Run the reality check:**
   ```bash
   cd build
   python3 main.py math --capital 400 --monthly-return 4 --monthly-savings 100 \
     --extra-cashflow 1500 --hours-per-week 10 --target-monthly 2000 --months 24
   ```
   Swap in your own numbers. For `--extra-cashflow`, use what a realistic cash-flow move could add each month, for example 10 more paying TitanStudy students or one agency client.
3. **Read the three uncomfortable lines:** bot profit **per hour of your time**, how much capital you'd need for the bot to pay your target income, and how many times bigger the cash-flow path is.
4. **Watch your first reaction.** If it's "yeah but…" within seconds, that's the reflex. **Don't argue with it now. Log it:**
   ```bash
   python3 main.py log --idea "Cash flow beats my bot right now" \
     --first-reaction "But the bot will scale once I fix the strategy" \
     --threatens "The months I've put into the bot"
   ```
5. **Do the same whenever the bot has a bad result.** A losing week becomes a log entry, not an instant excuse.
6. **Wait 48 hours, then run `python3 main.py review`.** For each entry, open the real trade history and answer honestly: what evidence did I check, did my reasons come before or after I rejected it, and what's my verdict?
7. **Work through `reflex-checklist.md` sections B to D** for anything you marked "partly" or "accept", and write **one concrete change for this week** (for example: "cap bot work at 3 hours a week and put 7 hours into getting TitanStudy students").
8. **Repeat every month.** Re-run `math` with the new live numbers. When you have a steady, serious cash flow, the bot becomes the multiplier it was meant to be.

## 4. Testing
- **The script works** if `math` prints Path A, Path B, a capital-needed line and "THE UNCOMFORTABLE QUESTION", and if `log` creates `build/reflex_log.csv`.
- **You did the method right** if you can answer **yes** to this question: *"For the last thing I rejected, can I name the actual numbers or trades I checked, and did I check them before deciding?"*
- A second check: after a month, `review` reports how often your reasons came **after** the decision. If that number is above zero, the method is catching real reflexes. If you've *never* accepted anything you first rejected, you're probably still running the reflex, just more politely.

## 5. How this exact example was applied
**Project:** Polymarket trading bot, with about $400 of capital, roughly 4% a month live, and about 10 hours a week spent tuning it.

**Before:**
- The bot had a -9% month. Reaction within seconds: "Polymarket volume was weird around the election markets, it'll bounce back." No trades were checked.
- Pope's "Blueprint" said to build cash flow first. Reaction: "That's for people who can't code bots." The tab was closed.
- 10 hours a week on the bot, about 2 hours a week on TitanStudy marketing.

**Running it:**
```
python3 main.py math --capital 400 --monthly-return 4 --hours-per-week 10 \
  --monthly-savings 100 --extra-cashflow 1500 --months 24
```
Real output:
```
Path A - 'dream of multiplication' (small pot + leftover savings)
  End balance:   5,090
  Bot profit:    2,290
  Your time:     1,040 hours on the bot
  Bot profit per hour of your time: 2.20
  Profit in month 1: 16
Path B - cash flow first (+1,500 a month of real income, same bot)
  End balance:   66,059
  Bot profit:    27,259
To earn 2,000/month from the bot alone at 4.0%/month,
you need about 50,000 in capital. You have 400 (0.8% of the way).
The extra cash flow is worth 15.7x what the bot earns in Path A.
```
Notice that **the same bot earns about 12x more profit in Path B**. The bot was never the problem. There just wasn't anything real for it to multiply.

**After:**
- Log entry: idea "Bot lost 9% in Nov", first reaction "market was weird", threatens "belief my edge is real". Review 48 hours later, with the last 40 trades open: the losses came from markets entered in the final hours before they resolved, which is a strategy flaw and not bad luck. Verdict: **partly**. Reasons came **after**.
- Concrete changes: the bot gets a rule to skip markets that resolve within 6 hours. Bot work is capped at 3 hours a week. The freed 7 hours go to TitanStudy (outreach to parents, a new free quiz to bring in sign-ups), aiming at the steady monthly cash flow the bot can multiply later.

## 6. How YOU would apply it
1. What's the last result from my bot that I explained away in under a minute, and have I actually opened the trades behind it?
2. What is my bot's real **profit per hour of my time**, and would I accept that hourly rate from any job?
3. Which advice have I rejected because accepting it would mean my past months were partly wasted?
4. Do I have a large, steady monthly cash flow yet? If not, why am I spending most of my hours on the multiplier?
5. When did I last change my mind because of evidence? If I can't remember, what does that say?

**When this is the wrong tool:** Don't use this to force yourself to accept every harsh opinion. Some ideas really are wrong, and checking them and *then* rejecting them is healthy. It's also the wrong tool for a plain technical bug, such as an API error, a crashed script or a wrong market ID. Fix those normally. And if the bot is already being fed by a steady income and its live, after-fee track record over many months is genuinely strong, the "cash flow first" part has already been done. Just keep using the log for bad results.

## 7. When you want to... stop brushing off things you don't want to hear (especially about your trading bot)
1. Notice when something makes you say "no" really fast, like a bad week for your bot or advice you don't like.
2. Don't decide yet. Write down what it was, what you said in your head, and what belief it made you feel defensive about.
3. Two days later, look at the real proof, such as your actual trades and actual money, and decide again.
4. Ask yourself whether you had your reasons before you said "no", or whether you made them up after.
5. Work out how much money your bot really makes for each hour you spend on it. Compare that with what those hours could earn from tutoring students or clients.
6. If steady income wins (it usually does when your pot is small), spend most of your time building that first. Let the bot grow the money later, once there's real money for it to grow.
7. Do this every month. The goal isn't to agree with everyone. It's to check before you disagree.
