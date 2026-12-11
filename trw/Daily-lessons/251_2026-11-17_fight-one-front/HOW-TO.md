# HOW-TO - Pick one front and put all your force on it

Applying **Fight One Front** to **your AI-Automation agency (client outreach and selling AI systems to businesses)**, with TitanStudy, the trading bots and n8n side experiments put on pause.

## 1. What problem this solves
**Are you facing this?** On Monday you tweak the TitanStudy AI tutor prompts. On Tuesday you're in the Polymarket bot logs chasing an edge (a small advantage in the odds). On Wednesday you build a fun n8n workflow on flow.titanstudy.com that no client asked for. On Thursday you remember you meant to send outreach messages to local businesses, so you send six. You are tired every night, yet at the end of the month: no new client, the bot is about where it was, and TitanStudy has a few more half-finished pages. You are busy, but you are not winning on any of them.

**This is the fix when:** you have 3 or more projects getting real hours each week, and none of them brings in money reliably yet.

**This is NOT the fix when:** one project already pays you every month and the "other fronts" are only an hour or two of upkeep. Or the problem is that you are not working at all. If the problem is effort, splitting your time less won't help. Fix how much you work first.

## 2. Before you start
- **A list of every project you touched in the last 2 weeks.** Pen and paper, or a notes app.
- **The One Front Scorecard** in this lesson's `build/` folder. Open `build/index.html` in any web browser (double-click it, it runs offline) or use `build/one-front-scorecard.md` on paper.
- **Optional time tracker:** Toggl Track free plan, https://toggl.com/track/, or just your Google Calendar, https://calendar.google.com.
- **Cost: nothing.** No money, no API key (a password-like code that lets a program use a paid service), no server.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes.

1. **Count your fronts.** Write down every project you spent time on in the last 14 days, with a rough number of hours each. Be honest and include "just checking the bot" time.
2. **Do the 2,000-men maths.** Add up all the hours. Divide by the number of projects. That is how much force each front is getting. Write it next to each one.
3. **Score each front** with the scorecard (1 to 5 on each question):
   - Can it bring **cash in within 30 days**?
   - Do I **already have the skill** for it?
   - Is there a **clear next action** I could do today?
   - Does winning it **make the next front easier** (gives money, skills or proof)?
4. **Pick the one front with the highest score.** If two tie, pick the one closest to money. Pope's rule is that your first front is **everyday cash flow with one skill**.
5. **Freeze the others in writing.** For each other project write one line: "Paused until <front> brings in <amount> a month for 2 months in a row." Then write down exactly what it gets while paused. For example: the bot runs as-is with no new features, and the site stays up with no new pages.
6. **Move the force.** Give the chosen front about 80% or more of your work hours. Plan the first week now, block by block, in your calendar.
7. **Write the "breakthrough" line.** Decide what counts as winning this front, in numbers. Only when you hit it do you open the next front. Any new idea that comes up goes on a "Later" list, not into your week.

## 4. Testing
Ask yourself these at the end of each week:
- **"If I add up my hours, did one front get at least 80% of them?"** If not, you're still split.
- **"Did that front move closer to money this week?"** Count things you can measure, like messages sent, calls booked and offers made, not hours spent.
- **"Did I open a new front?"** Any new repo, new idea or new niche you started this week is a failed test.

You did it right when, after 4 weeks, one project has clearly moved (a client, a sale, a result you can show) and the paused ones have quietly ticked along without you.

## 5. How this exact example was applied
**Before (a real-feeling two weeks, ~40 work hours):**

| Front | Hours | Money result |
|---|---|---|
| TitanStudy: rewriting AI tutor prompts, new quiz page | 12 | £0 new |
| Polymarket bot: new market filter, backtests | 11 | roughly flat |
| n8n "cool stuff" on flow.titanstudy.com (a Telegram digest no one asked for) | 9 | £0 |
| Agency outreach | 5 (14 messages sent) | 0 calls |
| Crypto research tooling | 3 | £0 |

That's 40 hours split across 5 fronts, so about 8 hours each. That is Pope's "2,000 men on every front."

**Scorecard result:** The agency scored highest. It can get cash in within 30 days if someone signs. The skill is already being taught in the campus. The next action is clear (send outreach). Winning it pays for everything else and gives you case studies. TitanStudy came second, the bot third.

**After (the next two weeks, same ~40 hours):**
- **Agency: 33 hours.** 100 personalised outreach messages to one niche (say, local driving schools). Follow-ups on day 3 and day 7. One demo system built for that niche.
- **n8n is used only for the front.** The Telegram digest workflow is switched off. A new workflow on flow.titanstudy.com supports outreach:
  `Schedule Trigger` (every weekday 08:00) → `Google Sheets` (Read rows where `status = "sent"` and `last_contact` is 3+ days ago) → `IF` (no reply yet) → `Gmail` (Send the follow-up template, as a draft for you to check) → `Google Sheets` (Update `status = "followed_up_1"`).
- **TitanStudy: 3 hours** of upkeep, written in as "paused until the agency brings in £1,000/month for 2 months." No new pages and no prompt rewrites.
- **Polymarket bot: 2 hours.** It runs on the current settings, and only a weekly 15-minute check for errors is allowed. No new strategies.
- **Crypto tooling: 0 hours.** It goes on the "Later" list.
- **Breakthrough line:** "2 paying agency clients, or £1,000/month." Only after hitting that does TitanStudy get its hours back.

## 6. How YOU would apply it
- How many different projects did I actually touch last week, and how many hours did the one closest to money get?
- Which of my fronts could put money in my account within 30 days, and am I giving it most of my hours?
- What am I working on because it's fun or comfortable, not because it moves my main front forward?
- What exact number would count as "this front is won", so I know when I'm allowed to open the next?
- What would each paused project need to keep running without me (one cron job, one alert), so I stop checking on it?

**When this is the wrong tool:** Don't use this to quit something every time it gets hard and call it "focusing." Picking one front means staying on it through the boring middle part. It is also the wrong move when a "side front" is really part of the main one. Building n8n workflows for agency clients is the agency front, not a second front. Finally, don't apply it to things that are not fronts at all, like school, sleep, training and family. Those are your supply lines, not battles to drop.

## 7. When you want to... stop being busy at five things and actually finish one
1. Write down everything you worked on in the last two weeks and roughly how long each took.
2. Notice how little time each one actually got when it's split up like that.
3. Ask which one could earn you money soonest, using a skill you already have.
4. Choose that one. Just one.
5. Write a note for the others saying "paused until..." and the money goal that unlocks them.
6. Spend most of your working time each week on the chosen one.
7. When a new idea pops up, write it on a "later" list and get back to work.
8. Once the chosen one earns money regularly, pick the next one and do the same again.
