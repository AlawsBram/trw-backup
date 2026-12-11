# Semmelweis Reflex Checklist - for trading-bot results and uncomfortable advice

Print this or pin it next to your bot dashboard. Run it whenever a number, a review or a lesson makes you want to say "no" within a few seconds.

## A. Catch it (takes 10 seconds)
- [ ] Did I reject this in under 30 seconds?
- [ ] Do I feel heat, annoyance or "that's rubbish" in my body?
- [ ] Does it point at **my** habit, **my** strategy or **my** time spent, rather than at the market or someone else?

If you ticked 2 or more, it is probably the reflex. Don't decide now. Log it:
`python3 main.py log --idea "..." --first-reaction "..." --threatens "..."`

## B. Examine it (later, with a cool head, about 15 minutes)
- [ ] Write the idea in one plain sentence, in its **strongest** form, not a strawman (a weak version made up so it's easy to knock down).
- [ ] What evidence would prove it **right**? Go and look for that evidence first.
- [ ] Pull the real numbers: last 30+ live trades, net P&L (profit and loss) after fees, win rate, average win vs average loss.
- [ ] Did my reasons for rejecting it exist **before** I felt the "no", or did I find them **after**?
- [ ] If a friend showed me these exact numbers about *their* bot, what would I tell them?

## C. The Blueprint order check (cash flow first, then multiply)
- [ ] How much capital is actually in the bot? What did it earn per month **live** (not in a backtest, a test run on old data)?
- [ ] Run `python3 main.py math ...` with honest numbers. What is the bot profit **per hour of my time**?
- [ ] What would those same hours earn if spent on cash flow (TitanStudy students, an agency client)?
- [ ] Is there a steady monthly income big enough that multiplying it matters? If not, cash flow is the priority.

## D. Decide and record
- [ ] Verdict: accept / reject / partly / still unsure.
- [ ] One concrete change I'll make this week because of it (or "none", with the evidence that justified keeping things as they are).
- [ ] Run `python3 main.py review` to save the verdict.

Rule of thumb: **rejecting an idea after checking is fine. Rejecting it without checking is the reflex.**
