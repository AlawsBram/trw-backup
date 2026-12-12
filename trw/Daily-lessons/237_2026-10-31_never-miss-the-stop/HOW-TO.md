# HOW-TO - Put your daily goal on a bus timetable
Applying *Never Miss The Stop* to your self-hosted n8n automations (flow.titanstudy.com), using a daily commitment bot.

## 1. What problem this solves
**Are you facing this?** You open the laptop meaning to "work on TitanStudy" or "sort out the n8n stuff". Three hours later you've tweaked a colour, read some Discord and started two things without finishing either. Your to-do list says "improve the AI tutor" and has said that for two weeks. Nobody knows what you planned, so nobody notices you didn't do it, and you don't notice much either.

This lesson fixes that kind of drift. Your goals have no **time** (when exactly), no **finish line** (what "done" looks like) and no **witness** (someone who'd notice a miss).

**It is the fix when:** you know what matters but keep not starting, or you start lots of things and finish none.
**It is NOT the fix when:** you don't know *what* to work on yet (that is a strategy problem, so decide the priority first). It also won't help when the task is truly blocked by something outside your control, such as waiting on a client or an API approval, or when you're burnt out and need rest rather than more schedule.

## 2. Before you start
- **Nothing to pay for.** The core method needs only a calendar (or a sticky note) and the TRW **#daily-accountability** channel.
- **Optional bot (in `build/n8n/workflow.json`):**
  - Your own n8n, which you already run at flow.titanstudy.com (docs: https://docs.n8n.io).
  - A free **Telegram** account and a bot made with **@BotFather**: https://t.me/BotFather (BotFather gives you a **token**, which is a password for your bot).
  - Your chat id from **@userinfobot**: https://t.me/userinfobot
  - **No API key costs, no AI model, no new server.** It runs on the n8n you already host.
- The templates in `build/daily-stop-template.md`.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a daily method. The bot just makes it hard to skip.

1. **Pick the route (07:15, 2 minutes).** Choose ONE objective for today. It must have a clear finish line, ideally with a number in it: "publish 10 algebra quiz questions", not "work on quizzes".
2. **Shrink it until it fits today.** If you couldn't finish it before bed, cut it in half and check again.
3. **Give it a 7:15.** Write an exact clock time and place: "16:00, desk". Put it in your calendar (Google Calendar is fine, so is paper). Something with a time on it is hard to forget, the same way you rarely forget an appointment.
4. **Put people at the stop.** Post it in #daily-accountability (or the AI Automation chat) *before* you start, using the morning template:
   `📍 31/10 - Today I will: publish 10 algebra quiz questions on titanstudy.com by 16:00. I'll confirm here in 24h.`
5. **Drive the route at the time you set**, whether you feel like it or not. The bus doesn't wait for motivation.
6. **Close the loop 24 hours later.** Reply to your own post with ✅ Done or ❌ Missed (one honest line), and post tomorrow's stop in the same message.
7. **Repeat. Use the same route if it's still the right one.** Doing the same right thing every day is the plan, not a failure to pick something new.
8. **(Optional) Automate the nagging.** Import the n8n bot (see `build/README.md`). It pings you at 07:15 for your stop and at 21:00 to ask whether you made it, and it keeps a streak.

## 4. Testing
Ask yourself these each evening. All must be YES:
- **Could a stranger read my morning post and tell, by tonight, whether I did it?** If not, the route was too vague.
- **Did it have an exact time, and did I start within about 30 minutes of it?**
- **Did I post it *before* doing it, not just report afterwards?**
- **Did I post the 24-hour follow-up, even when the answer was "missed"?**

For the bot: send `/streak`. After a week of real use it should show a number above 0. On a day you skipped, the 21:00 message should say "taxi day". If it never does, check that the workflow is **Active** (static data only saves on active runs).

## 5. How this exact example was applied
**Project:** n8n on flow.titanstudy.com, used as the timetable for TitanStudy work.

**Before (taxi mode):**
- To-do note: "improve AI tutor, more quizzes, fix signup flow".
- No times and no posts. Some days nothing moved, and no one, including you, could point to a missed day.

**After (bus mode).** The workflow `Never Miss The Stop - Daily Commitment Bot` has 7 nodes:
- **Schedule Trigger "07:15 Bus Leaves"** → **Code "Ask For Today's Stop"** → **Telegram "Send To Me"**: "🚌 07:15. The bus is leaving. What is today's ONE stop?" If yesterday's stop was never confirmed, it says so and resets the streak.
- **Telegram Trigger "Telegram: My Reply"** → **Code "Book / Confirm Stop"** → **Send To Me**. You reply:
  `STOP: write 10 GCSE algebra quiz questions on TitanStudy @ 16:00 desk`
  The bot saves it in workflow static data and sends back a ready-to-paste post:
  `📍 2026-10-31 - Today I will: write 10 GCSE algebra quiz questions on TitanStudy by 16:00. I'll confirm here in 24h.`
  You paste that into #daily-accountability, which puts the people at the stop.
- At 16:30 you reply `DONE` → "✅ Stop made… Streak: 1 day(s)", plus the follow-up text for the channel.
- **Schedule Trigger "21:00 Check-In"** → **Code "Did You Make The Stop?"** → **Send To Me**: if you didn't reply DONE, "🕘 Did you make the 16:00 stop? Reply DONE or MISSED."

The difference: every day now has one named stop, a clock time, a public post and a streak you don't want to break. That gives 30 small, provable wins a month instead of one vague "improve TitanStudy".

## 6. How YOU would apply it
- **What is my ONE stop today, and could someone else check whether I finished it?**
- **Which goal on my list has been "in progress" for over a week with no time attached?** That is a taxi goal, so give it a 7:15 today.
- **Am I using the accountability channel as a diary (reporting after) or as a timetable (committing before)?**
- **Is my objective year-sized?** ("get agency clients", "make the Polymarket bot profitable") What would today's piece of it look like? ("send 20 outreach DMs by 18:00", "backtest one setting by 20:00")
- **Am I switching routes every day because I'm bored, when the right move is to run the same route again?**

**When this is the wrong tool:** when you don't yet know what's worth doing (scheduling the wrong task just gets you somewhere useless on time). When you're sick or burnt out (a bus with a broken engine needs repairs, not a stricter timetable). When the task depends on someone else's reply. Also when posting publicly would leak private details: never post client names, trading positions or API keys in a public channel. Post "outreach block done", not the client list.

## 7. When you want to... actually do the thing you keep saying you'll do
1. In the morning, pick one small job you can finish today. Make it something you can count, like "10 questions", not "work on stuff".
2. Pick the exact time you'll do it, like 4 pm, and the place, like your desk.
3. Tell someone. Post it in the group chat: "Today at 4 pm I'll do X."
4. At 4 pm, do it, even if you don't feel like it. A bus leaves on time whether the driver feels like it or not.
5. The next day, tell the same people "done" (or "missed", honestly) and what today's job is.
6. Do it again tomorrow. It's fine if it's the same job.
7. If you forget easily, let the n8n bot message you at 7:15 and 9 pm so it does the reminding.
