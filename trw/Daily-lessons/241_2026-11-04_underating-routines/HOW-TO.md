# HOW-TO - Build a daily routine that n8n holds for you
Applying **Underating Routines** to **your self-hosted n8n automations at flow.titanstudy.com**. n8n becomes the "boss" that holds the magnifying glass.

## 1. What problem this solves
**Are you facing this?** You have four projects going at once: TitanStudy, your n8n flows, your Polymarket bots and agency outreach. Some days you start at 7, some days at 11. You open the laptop, ask yourself "what should I do today?", touch three projects, check prices, watch a video, and do a burst of work at midnight. At the end of the week nothing is *finished*. No page shipped, no 20 emails sent. You have energy and skill, but it's spread across the whole day like sunlight with no glass to focus it.

**This is the fix when** the problem is *focus and consistency*: you know what to do, but your days have no shape.
**This is NOT the fix when** the problem is that you don't know *how* to do the task (that needs learning, not a routine), or when you're actually ill or burnt out (that needs rest first).

## 2. Before you start
- **Paper or a notes app.** Free. This is the core of the method, and you could stop here.
- **Your n8n**, already running at flow.titanstudy.com. Free, because it's self-hosted (you run it on your own server).
- **Telegram** (https://telegram.org) plus a free bot made with **@BotFather** (https://t.me/BotFather).
- The files in `build/`: `routine-checklist.md` and `n8n/workflow.json`.

**No money, no paid API key and no new server are needed.** You only need a free Telegram bot token.

## 3. Step-by-step
1. **Pick your fixed times.** Choose them once: wake (e.g. 06:30), deep-work block (08:00-11:00), plan-tomorrow (21:00) and sleep (22:30). Pick times you can hit on a normal day, not on a perfect day.
2. **Give each weekday a focus.** For example Mon = outreach, Tue = TitanStudy, Wed = outreach follow-ups, Thu = AI tutor prompts, Fri = bot research, Sat = n8n, Sun = rest and review. This is the glass pointing at *one* spot per day.
3. **Tonight at 21:00, fill in the night-before checklist** in `build/routine-checklist.md`. Write ONE task that must be **finished** tomorrow, plus up to 2 backups, the things you're saying NO to, and the first physical action at 08:00.
4. **Set up the bot.** Create it in @BotFather, get your chat ID, then import `build/n8n/workflow.json` into n8n (full steps are in `build/README.md`). Set the timezone and edit the `WEEK` list, then switch it to Active.
5. **Run the day without re-deciding.** At 07:00 the bot tells you the focus. From 08:00 to 11:00 you work only on task #1, with your phone in another room. Take one planned break and no random ones.
6. **At 22:30, score the day** in the 7-day tracker (Y/N for each of the four columns), then screens off.
7. **On Sunday, review the week.** Count your Y's. Fix only the weakest column next week and don't add more rules.

## 4. Testing
- **Bot test:** in n8n, test each of the three Schedule Triggers one at a time (pick it from the *Execute workflow* button's trigger list, or open the trigger and click *Execute step*). Each run should send one Telegram message within seconds, so you should end up with three: "🔍 PLAN ... NOW", "☀️ 07:00 - THE GLASS IS IN YOUR HAND" and "🌙 22:30 - SHUTDOWN". If none arrive, check the chat ID and the bot token.
- **Routine test:** after 7 days, ask yourself: *"Did I decide each day before it started, and did at least 5 of my 7 #1 tasks get FINISHED?"* If yes, the glass is working. If your wake time moved by more than an hour on most days, the glass is still wobbling, so fix that first.

## 5. How this exact example was applied
**Before:** a typical day. Wake at 10:40, check Polymarket positions, open the TitanStudy repo, then switch to an n8n flow that broke. Reply to one lead, watch a video, and fiddle with the quiz page at 1am. Zero things finished, and the outreach list wasn't touched for 4 days.

**After:** the n8n workflow `Underating Routines - Hold The Glass` runs on flow.titanstudy.com with these nodes:
- `21:00 - Plan tomorrow` (**Schedule Trigger**, cron `0 21 * * *`) → `Build plan-tomorrow message` (**Code**) → `Telegram - send to me` (**Telegram**, *Send Message*).
- `07:00 - Start the day` (**Schedule Trigger**, `0 7 * * *`) → `Build morning routine message` (**Code**). This node looks up today's weekday in a `WEEK` list. On Tuesday it sends *"Today's focus area: TitanStudy - build/ship one feature or page"* and the time blocks.
- `22:30 - Shutdown` (**Schedule Trigger**, `30 22 * * *`) → `Build shutdown message` (**Code**) → the same Telegram node.

Monday night's checklist says: *"#1: Ship the TitanStudy quiz results page (score + wrong answers + 'try again' button). First action at 08:00: open results.html in VS Code. NO to: checking Polymarket before 11:00."* On Tuesday the 07:00 message arrives and the plan is already made. By 11:00 the results page is live. That's one hole burned through the paper, where the old way left four projects "a bit warm".

## 6. How YOU would apply it
- What time did I *actually* start work on each of the last 5 days, and how far apart are those times?
- Right now, can I name tomorrow's ONE must-finish task, or would I decide it in the morning?
- Which "corporate waste" have I copied into my own day (random breaks, scrolling, calls with no outcome)?
- How many projects am I touching in one day? Could each weekday get just one?
- If my n8n bot messaged me at 07:00 tomorrow, would I already know what to do with it?

**When this is the wrong tool: don't use a strict routine when you are sick, exhausted, or in the middle of exams where the school timetable already holds the glass. Rest or follow that timetable instead. Don't use it to replace learning either: a perfect 08:00 block is useless if you don't yet know how to build the thing, so first spend that block on a tutorial. And don't let building the bot become the work. If tweaking the n8n flow takes more than 30 minutes, stop and use the paper checklist.**

## 7. When you want to... get more done by making every day look the same
Step 1. Pick a time to get up and a time to go to bed. Keep them the same every day.
Step 2. Each evening, write down the one job you will finish tomorrow.
Step 3. When you wake up, don't think about what to do. Do that one job first, with your phone away.
Step 4. Only take the break you planned. Skip the random ones.
Step 5. Before bed, tick whether you did it, and write tomorrow's one job.
Step 6. If you want, let your computer send you a message at those times so you don't have to remember. That's what the bot file does.
Step 7. After a week, look at your ticks. Fix the one thing you missed most, and keep everything else the same.
