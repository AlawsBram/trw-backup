# HOW-TO - Build an upward spiral with a daily small-wins log
Applying **Small Wins Compound** to **your AI-Automation agency client outreach** (cold messages to local businesses offering AI systems).

## 1. What problem this solves
**Are you facing this?** You sent 15 outreach messages to local businesses (dentists, gyms, tutoring centres) offering an AI booking assistant. Two people replied "not interested", the rest ignored you. Now opening your outreach sheet makes your stomach drop, so you "research" instead, or rebuild your n8n demo for the fifth time. You haven't sent a message in four days. That is the **downward spiral** from the lesson: negative belief ("nobody wants this") → less action → fewer results → stronger negative belief.

**This IS the fix when** the real problem is that you have stopped acting because you feel like you're getting nowhere, and you have no visible proof of progress.

**This is NOT the fix when** the problem is the actual offer or message. If you have sent 200 well-targeted messages and got zero replies, celebrating wins won't save you - you need to change the offer, the target niche, or the copy. Small wins keep you moving; they do not replace fixing something that is broken.

## 2. Before you start
- **The win-log tool in this lesson:** `build/win-log.html` - open it in any browser (Chrome, Firefox, Edge). It saves to your browser only (localStorage = a little storage box inside your browser), no account, no internet needed.
- **The daily scorecard:** `build/daily-outreach-scorecard.md` - copy into Notion, Google Docs or a paper notebook.
- **Optional:** a free Google Sheet (https://sheets.google.com) if you want your log on your phone too.
- **Optional upgrade:** your self-hosted n8n at flow.titanstudy.com to send yourself a weekly "evidence report" on Telegram (https://core.telegram.org/bots#how-do-i-create-a-bot - free bot via @BotFather).

**Cost:** no money, no API key, no server needed for the core method. The n8n upgrade uses the server you already have.

## 3. Step-by-step
1. **Write the gap.** In one line each: *current reality* (e.g. "0 paying clients, 15 messages sent") and *desired reality* (e.g. "1 client paying £300/month for an AI booking bot"). Put both at the top of your log.
2. **Shrink the target to today-sized wins.** List actions that are 100% in your control and take under 30 minutes: "send 5 personalised messages", "record one 60-second Loom demo", "follow up with 3 old leads", "fix the webhook in my demo workflow".
3. **Decide what counts as a win - including "no".** A reply, even "no thanks", is a win (it is a rep, and data). A message sent is a win. A follow-up is a win. Write this rule down so you don't argue with yourself later.
4. **Act, then log immediately.** After each action, add one line to the win log: what you did + the evidence (screenshot name, reply text, number). Takes 20 seconds.
5. **Translate every "bad" result into a lesson.** When something goes wrong, the log forces the format "I learned that...". Example: "Gym owner said too expensive → I learned to lead with time saved, not price."
6. **Celebrate at the end of the day.** Read today's wins out loud or tick them off. Small, but done every day. This is where belief gets updated.
7. **Weekly look-back (Sunday, 10 minutes).** Scroll the whole week. Count wins and lessons. Ask: "What does this evidence say I'm capable of?" Pick next week's small target to be **slightly** bigger (5 messages a day → 7).
8. **Catch the downward spiral early.** If you log zero wins two days in a row, don't plan a big comeback - do the smallest possible action (send ONE message) and log it. That restarts the loop.

## 4. Testing
Ask yourself at the end of week one:
- **Can I scroll back and *see* at least 10 pieces of evidence?** If yes, the log is working.
- **Did my number of actions per day go up or at least stay steady?** That is the spiral moving upward.
- **Did I write "failed" anywhere, or did every bad result become an "I learned that..."?**
- **Gut check:** "Do I believe a little more than last Monday that I can land a client?" If the honest answer is yes, you did it right. If you only logged and never acted more, you are collecting feelings, not evidence - go back to step 2 and make the actions concrete.

## 5. How this exact example was applied
**Project:** agency outreach selling an "AI missed-call text-back + booking bot" (built in n8n on flow.titanstudy.com) to local tutoring centres and dentists.

**Before (the downward spiral):**
- Outreach Google Sheet: 15 rows, 2 marked red "NO", 13 blank. Last row added 4 days ago.
- Inner script: "Nobody replies. Maybe this niche is dead. Let me rebuild the demo first."
- Actions this week: 0 messages, 6 hours polishing the n8n demo (Webhook → OpenAI → Google Calendar nodes) that nobody has seen.

**Applied method:**
- Gap written: *Now:* 0 clients, 15 sent, 2 replies. *Want:* 1 client at £300/month.
- Daily target: 5 personalised messages + 1 follow-up + 1 log entry per result.
- Win rule: sent = win, any reply = win, "no" = win + a lesson.

**After (one week of the win log):**
```
Mon  WIN   Sent 5 DMs to tutoring centres (Instagram)          evidence: 5 screenshots
Mon  LEARN "We already use Calendly" -> lead with missed-call texts, not booking
Tue  WIN   Sent 5 DMs, rewrote opener to mention missed calls  evidence: new template v2
Wed  WIN   First positive reply: "how much is it?"             evidence: reply screenshot
Wed  WIN   Recorded 60s Loom of the n8n demo                   evidence: loom link
Thu  WIN   Followed up 3 old leads, 1 opened Loom              evidence: Loom view count
Fri  LEARN Call went quiet when I said "AI" -> say "auto text-back" instead
Fri  WIN   Booked first discovery call for next Tuesday        evidence: calendar invite
Week: 31 actions, 9 wins logged, 3 lessons, 1 call booked
```
The "no" from Monday directly produced the better opener on Tuesday, which produced the reply on Wednesday. That is the positive spiral in a real outreach week: belief (“I can send 5”) → action → result (reply) → belief (“people *do* respond to the missed-call angle”) → more action (follow-ups, Loom).

**Optional n8n upgrade (on flow.titanstudy.com):** a **Schedule Trigger** node (Sundays 18:00) → **Google Sheets** node (operation: *Get Rows* from your "Win Log" sheet) → **Code** node (count rows from the last 7 days by type WIN/LEARN) → **Telegram** node (*Send Message*: "This week: 9 wins, 3 lessons. Biggest: booked first call."). It turns your evidence into a weekly message you can't ignore. Full build steps are in `build/README.md`.

## 6. How YOU would apply it
- **What did I actually finish this week that I didn't count because it felt too small?**
- **Which "no" or bad result am I still calling a failure - and what is the one-sentence lesson inside it?**
- **What is the smallest action I can take in the next 30 minutes that would give me one piece of evidence?**
- **Which negative belief is quietly stopping me from acting (for outreach, for TitanStudy, for my trading bots)?**
- **Is my goal for this week made of actions I control, or outcomes I don't (like "get a client")?**

**When this is the wrong tool:** when the evidence itself is telling you to change course. Celebrating small wins is for keeping momentum on something that works or is still being tested - not for feeling good about a trading bot that has lost money for 8 weeks straight, or an offer that got zero interest after 200 good messages. In those cases, the "lesson" from the log is to stop, change the strategy, and then start a new spiral. Also, don't let logging become the work: if you spend more time decorating your win log than sending messages, you have swapped action for a nicer-looking notebook.

## 7. When you want to... keep going when you feel like you're getting nowhere
Step 1. Write down where you are now and where you want to be, one line each.
Step 2. Pick tiny jobs you can finish today in under 30 minutes each.
Step 3. Do one tiny job.
Step 4. Write it down straight away, with proof (a screenshot, a number, a link).
Step 5. If something went badly, write "I learned that..." instead of "I failed".
Step 6. At night, read the list and give yourself credit for each line.
Step 7. Every Sunday, read the whole week. Notice the list is longer than you thought. Make next week's tiny jobs a little bigger.
Step 8. If you stop for two days, don't make a big plan. Just do one tiny job and write it down. That gets you moving again.
