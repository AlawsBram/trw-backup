# HOW-TO - Run a weekly "pit stop" on yourself and fix the one thing holding you back

Applying **Success Leaves Clues** to **your AI-Automation agency work (client outreach, lead-gen and selling AI systems to businesses)**.

## 1. What problem this solves
**Are you facing this?** You have learned to build n8n flows and AI chatbots, you have sent some outreach, and… nothing. A few "no thanks", a lot of silence, no paying client yet. You start thinking "outreach is dead", "my niche is wrong", "I need a better tool", and you jump to a new niche or a new course every week. It feels like it is taking forever.

This lesson is the fix when **you are busy but not moving** and you can't say *why*. It makes you stop, measure yourself honestly (like a pit crew checking a race car), spot the gap that successful people keep pointing at, and pick **one** thing to change this week.

It is **not** the fix when you have a clear, specific technical blocker (for example "my n8n Gmail node throws an auth error"). That is a skill/tool problem - go to the lessons or ask in the chats. It is also not a replacement for doing the work: the pit stop takes 30 minutes, then you go back out and race.

## 2. Before you start
- **No money, no API key, no server needed.**
- The scorecard in this folder: `build/pit-stop-scorecard.md` (copy it once a week).
- Somewhere to keep your numbers: a free Google Sheet (https://sheets.google.com) or just the markdown file.
- Your real outreach numbers from the last 7 days: how many messages sent, replies, calls booked, deals closed. If you send from Gmail, count from your Sent folder (https://mail.google.com). If you don't track this yet, that is your first finding.
- Optional: a weekly reminder. Easiest is Google Calendar (https://calendar.google.com). If you want, a tiny n8n flow on flow.titanstudy.com with a **Schedule Trigger** node (every Sunday 18:00) into a **Telegram** or **Gmail** node that sends you "Pit stop time - open the scorecard".
- 30 quiet minutes.

## 3. Step-by-step
1. **Collect the clues (5 min).** Write down 3-5 pieces of advice you have heard *more than once* from the professors, captains or successful people (e.g. "send more outreach", "follow up", "pick one niche and stay", "rejection is part of it", "have a daily routine"). Repetition = clue. Put a tick next to each one you are *actually doing* right now.
2. **Read the gauges (10 min).** Use the scorecard and rate yourself 1-5 on each pit-stop question: laps (experience), discipline, building systems, sales goals and conversion, persistence, handling adversity, handling rejection. Next to every score, write **one piece of evidence** (a number or a fact), not a feeling. "Discipline 2 - did outreach on 2 of 7 days" beats "Discipline: okay-ish".
3. **Find the worn tyre (3 min).** Circle the lowest score that also shows up in your clue list. That is your gap. If two tie, pick the one closest to money coming in (usually sales/outreach volume or follow-up).
4. **Check the engine is pointed the right way (5 min).** Answer in one sentence each: What is my purpose? What is my mission? Why am I doing this? If your only answer is "money", add what the money is *for* and who you are becoming. Money amplifies who you are, so the "who" matters.
5. **Pick ONE needle-mover (3 min).** Write a single action for the next 7 days that fixes the worn tyre, with a number. Example: "Send 15 personalised outreach messages every weekday before 10:00."
6. **Pick ONE routine change (2 min).** A small habit that makes the needle-mover easier. Example: "Phone stays in another room 08:00-10:00."
7. **Own it and book the next pit stop (2 min).** Write "This is my journey" under your plan (it sounds cheesy; it stops you blaming the market), and put next Sunday's pit stop in your calendar.

## 4. Testing
Ask yourself, at the end of the session:
- *Can I name my single biggest gap in one sentence, and point to a number that proves it?*
- *Is my next action specific enough that a friend could check on Sunday whether I did it (yes/no)?*
- *Is the gap something successful people have repeatedly told me about?*

If all three are "yes", you did it right. If you wrote five actions, or your evidence is feelings, redo steps 3 and 5.

The real test is next week's pit stop: did the weak score go up, and did the number it was meant to move (replies, calls, clients) move? If the score went up but results didn't, you picked the wrong tyre - choose the next lowest one.

## 5. How this exact example was applied
**Project: the student's AI-automation agency outreach** (selling AI chatbots / n8n automations to local businesses).

**Before (no pit stop):**
- Feeling: "Outreach doesn't work. Maybe I should switch from dentists to real-estate agents and learn a new tool first."
- Week's real numbers (from Gmail Sent folder): 11 cold emails sent, 1 reply ("not interested"), 0 follow-ups sent, 0 calls.
- Plan for next week: rebuild the demo chatbot, research a new niche, redo the website. (Three projects, none of them outreach.)

**The pit stop:**
- Clues heard more than once: "volume of outreach", "follow up", "stay in one niche", "rejection is data, not a verdict", "routine". Actually doing: none of them consistently.
- Scorecard: Laps 1 (11 messages total ever this month), Discipline 2 (outreach on 2 of 7 days), Systems 4 (can build n8n flows fine), Sales/conversion 1, Persistence 2, Adversity 3, Rejection 1 ("stopped for 4 days after the one no").
- Worn tyre: **Rejection + outreach volume.** The system skills (4/5) were never the problem - the "new tool / new niche" plan was blaming the track.
- Purpose line: "Build an agency that pays for my own projects (TitanStudy) and proves I can sell, not just build."

**After (the plan written on the scorecard):**
- **ONE needle-mover:** 15 personalised emails to dentists every weekday (75/week), plus a follow-up to every non-reply after 3 days. Same niche, same demo.
- **ONE routine change:** outreach first, 08:00-09:30, before opening n8n or any course.
- **Rejection rule:** every "no" gets logged in the sheet with one thing learned, then the next email is sent within 5 minutes.
- Optional support system: an n8n flow on flow.titanstudy.com - **Schedule Trigger** (weekdays 09:30) → **Google Sheets** node (read today's row count in the outreach log) → **IF** node (count < 15) → **Telegram** node: "You are at X/15 today." This uses the systems skill (the strong tyre) to support the weak one.

Next Sunday's check compares: messages sent (target 75 + follow-ups), replies, calls booked, and the Rejection score.

## 6. How YOU would apply it
- When I say "it's not working", what *exactly* have I done, in numbers, over the last 7 days?
- Which piece of advice have I heard from three different successful people that I am still not following?
- Am I fixing my strong tyre (building more systems) because it feels comfortable, while the weak one (selling, rejection) stays flat?
- If money showed up tomorrow, who would it amplify - the disciplined me or the "I'll start Monday" me?
- What is the ONE thing this week that, if I did it every day, would make everything else easier?

**When this is the wrong tool:** when you have a concrete technical bug or a missing skill (an API that won't connect, a prompt that gives wrong answers) - go learn or debug, don't journal about it. When you are already executing a clear plan and just need more reps - don't stop to self-assess every day; once a week is enough, more is procrastination dressed up as reflection. And if you are genuinely burned out, sick or in real-life trouble, this is not about "mindset" - rest and get help first.

## 7. When you want to... figure out why you're stuck and what to do next
Step 1. Write down the advice you keep hearing from people who already succeeded. If you hear it a lot, it matters.
Step 2. Tick the ones you are really doing. Be honest.
Step 3. Give yourself a score from 1 to 5 on: experience, discipline, building things, selling, not giving up, handling hard times, handling being told "no". Write a real fact next to each score.
Step 4. Find the lowest score. That is what is slowing you down, not the world.
Step 5. Write why you are doing all this, in one sentence. Not just "money".
Step 6. Choose one thing to do every day this week to fix the low score, with a number attached.
Step 7. Choose one small habit to change that makes it easier.
Step 8. Do it for a week, then sit down again and check if the score and the results went up.
