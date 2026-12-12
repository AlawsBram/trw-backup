# HOW-TO - Split your day into decision sprints and build grinds
Applying **High-Intensity Sprints + Long Grind Work** to the student's **self-hosted n8n automations at flow.titanstudy.com**.

## 1. What problem this solves
**Are you facing this?** You open n8n at flow.titanstudy.com to build "that one workflow" for TitanStudy. Three hours later it still isn't working, you feel slow, you keep tabbing to Discord and Polymarket "for a second", and halfway through you change your mind about whether the trigger should be a Webhook or a Schedule - so you tear half of it down. Then you feel guilty because "real Gs move fast".

This lesson fixes that: **decide fast in a short burst, then build slow in a long protected block.** The guilt goes away because the speed lives in the decision, not in the building.

**It IS the fix when:** you have long build work (workflows, prompts, site pages) and keep mixing deciding with doing, or you feel you're "not moving fast enough" while building.
**It is NOT the fix when:** the workflow is blocked by a real technical bug you don't understand (then you need to learn or ask for help, not a timer), or you are exhausted/sick (no schedule fixes no sleep), or the task is truly a 5-minute task (just do it).

## 2. Before you start
- **A timer** - your phone, or the free tool in this lesson: `build/index.html` (open it in any browser, works offline).
- **The day template** - `build/sprint-grind-day-plan.md` (copy it into your notes app, Notion, or a paper notebook).
- **Your n8n instance** - already running at https://flow.titanstudy.com. Docs if you need them: https://docs.n8n.io
- **Optional calendar** to block time: Google Calendar https://calendar.google.com (free).

**Costs:** no money, no API key, no new server. Everything here is free and uses what you already have.

## 3. Step-by-step
1. **The night before (2 minutes):** write tomorrow's task list in one dump, no sorting yet.
2. **Label every task SPRINT or GRIND.** Rule: if it is a *decision, plan, choice, message or short call* -> **SPRINT** (5-10 min). If it is *construction* (building a workflow, writing a page, coding a bot) -> **GRIND** (60-120 min). The `index.html` tool does this sorting with you.
3. **Morning, fresh brain - run the sprints back to back.** Set a 10-minute timer per sprint. For every GRIND task, one sprint must come first: fill in the **Sprint Card** (goal, trigger, data in, output, "done when..." line, what's out of scope). When the timer rings, **decide** - even if it's 80% sure.
4. **Short break.** Coffee, walk, 10-15 minutes away from the screen. This is the hat swap from operator to bulldozer.
5. **Grind block.** Close Discord, Telegram, trading dashboards. Open only n8n and the Sprint Card. Set 90 minutes. **Do not re-open decisions** - if you find a new question, write it in a "parking lot" line at the bottom of the card and keep building around it.
6. **End of block (3 minutes):** check the "done when..." line. Done? Mark it. Not done? Write the exact next step so tomorrow's grind starts in 10 seconds, not 30 minutes.
7. **Parking-lot questions become tomorrow's sprints** - not today's interruptions.

## 4. Testing
Ask yourself at the end of the day:
- "Did every grind block have a written Sprint Card with a **done when...** line *before* I started?"
- "Did I change a big decision *during* a grind block?" (Should be no.)
- "Did my best morning hour go to decisions, not to email or random tinkering?"
- "Did at least one GRIND task actually reach its done line this week?"
If you said yes, no, yes, yes - you did it right. A good sign after one week: workflows finish in 1-2 sessions instead of dragging over 5-6.

## 5. How this exact example was applied
**Project:** a "Daily quiz digest" n8n workflow on flow.titanstudy.com that emails a summary of yesterday's TitanStudy quiz results.

**Before (mixed mode):**
- Opened n8n at 9pm, tired. Dragged in a Webhook node, then decided a Schedule was better, deleted it.
- Spent 40 minutes debating whether to read from the database or from the TitanStudy API, while building.
- Added a Slack node, then switched to Gmail. Checked Polymarket twice.
- After 3 hours: half a workflow, nothing sent, felt "slow".

**After (sprint then grind):**
*Morning SPRINT, 8 minutes - Sprint Card:*
- **Goal:** each morning, email me yesterday's quiz stats (attempts, average score, 3 hardest questions).
- **Trigger:** `Schedule Trigger` node, every day 07:00.
- **Data in:** `Postgres` node, one SELECT on the quiz attempts table for yesterday (fallback: `HTTP Request` node to the TitanStudy API if the DB isn't reachable from n8n).
- **Logic:** `Code` node - count attempts, average score, sort questions by % wrong, take top 3.
- **Output:** `Gmail` node -> my inbox, plain HTML table.
- **Done when:** I click "Execute workflow" and an email with real numbers lands in my inbox.
- **Out of scope today:** Slack, charts, per-student emails.

*Coffee break, 10 minutes.*

*GRIND, 90 minutes:* only n8n open. Built `Schedule Trigger -> Postgres -> Code -> Gmail` in that order, tested each node with "Execute step". One new question popped up ("should I also send to tutors?") - written in the parking lot, not acted on.

*Result:* email received at 10:40 with real numbers. Done line hit. "Send to tutors" became the next morning's 5-minute sprint.

## 6. How YOU would apply it
- Which workflow, prompt or page have I "been building" for more than a week - and does it have a written **done when...** line?
- What did I spend my first, freshest hour on today - deciding, or tinkering?
- When did I last change a big decision in the *middle* of a build, and what did it cost me?
- Which of my tasks are really 5-minute decisions that I've let sit for days?
- If I had one helper, which grind task would I hand them first - and can I make it simple enough to hand off later?

**When this is the wrong tool:** when you're stuck on a real bug or a skill you don't have yet (go learn it or ask for help - more timers won't fix it); when the market or a client needs a fast reaction *right now* (a live trading-bot problem or an urgent client message beats your schedule); when you're running on no sleep (rest first); and when you use "sprint" as an excuse to only do tiny easy tasks and never sit down for the hard build.

## 7. When you want to... get big things built without feeling slow
1. Write down everything you need to do today.
2. Put each item in one of two boxes: **"quick decide"** (under 10 minutes of thinking) or **"long build"** (hours of making).
3. In the morning, when your head is fresh, do all the "quick decide" things one after another, each with a 10-minute timer.
4. For every "long build" thing, spend one of those 10-minute slots writing down exactly what you'll build and how you'll know it's finished.
5. Take a short break - drink something, stand up.
6. Turn off distractions and work on one long build for about 90 minutes, following what you wrote down. Don't change your plan in the middle; write new ideas down for later.
7. At the end, check: is it finished like you said it would be? If not, write down the very next step so you can start straight away next time.
