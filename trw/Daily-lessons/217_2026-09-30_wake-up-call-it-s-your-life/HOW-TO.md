# HOW-TO - Make your own call, then let real data steer you
Applying "Wake Up Call, It's Your Life" to your AI-Automation agency (picking your first offer and niche, and running client outreach).

## 1. What problem this solves
**Are you facing this?** You've watched the lessons, you can build an n8n workflow on flow.titanstudy.com, you've made a site for TitanStudy... and you still haven't sent a single outreach message. You keep going back and forth: "Should I sell websites like they say, or AI automations? Is tutoring centres a good niche or should I do dentists? Is my message good enough?" You post the question in the chats, get five different answers, and wait for someone to say "yes, do that." Weeks pass. Zero clients, zero data.

This lesson is the fix when the thing stopping you is **indecision** - you have enough info to pick, you just haven't picked. It turns "waiting for a yes" into "decide, test for a fixed time, read the numbers, adjust."

It is **not** the fix when you are missing a real **skill** (you genuinely can't build the thing you'd sell yet - go learn that first) or a real **fact** (for example a legal question about contacting businesses in your country - go and check that, don't "just decide" it). It is also not permission to ignore good advice: listen first, then decide.

## 2. Before you start
- **A notes app or paper** - anything. No money, no API key (a secret password that lets a program use a service), no server needed.
- **Google Sheets** (free) to count your results: https://sheets.google.com - or use the ready-made `build/outreach-tracker.csv` in this folder (open it with Sheets via File -> Import).
- **The decision card** in this folder: `build/decision-card.md`. Copy it, fill it in.
- **Optional:** your self-hosted n8n at flow.titanstudy.com if you want the tracker to fill itself later (see section 5). Not needed to do this lesson.

## 3. Step-by-step
1. **List the open decisions.** Write every choice you've been putting off about the agency. Usually: *which niche* (type of business), *which first offer* (website, missed-call follow-up, lead-gen, booking bot...), *which outreach channel* (email, DMs, walking in). Keep it to the 3 biggest.
2. **Collect advice - once, with a time limit.** Give yourself 1 day. Re-read the relevant lessons, ask *one* specific question in the chats (not "is this okay?", but "what reply rate is normal for cold email to tutoring centres?"). After the day, advice-gathering is closed.
3. **Pick using a simple rule.** For each decision, choose the option where you have the **most unfair advantage** (something you already know or have built) and that is **fastest to cash** (the campus's "speed" point). Write the pick on the decision card. No "maybe". One niche, one offer, one channel.
4. **Write down that it's yours.** On the card, finish the sentence: "If this doesn't work, it's because *I* chose ___ and I'll learn ___." This is the "take responsibility" step - you can't blame the map later.
5. **Set the test before you start.** Decide *in advance*: how long (e.g. 14 days), how much (e.g. 60 messages), and what number means keep / tweak / switch (e.g. 3+ replies = keep, 1-2 = change the message, 0 = change the niche or offer). Deciding this before you see results stops you from quitting just because you feel nervous.
6. **Drive.** Do the work every day and log every action in the tracker: who, when, what you sent, did they reply, did they book a call.
7. **Check the dashboard, not your feelings.** At the end of the test window (not halfway through because you had a bad day), read the numbers and apply the rule you wrote in step 5.
8. **Adjust and keep moving.** Change **one** thing (message, niche, offer or channel), write a new decision card, start the next test. Never stop for more than 2 days between tests.

## 4. Testing
Ask yourself these three questions. If you can say "yes" to all three, you did it right:
- **"Did I make the call before anyone told me it was okay?"** If your plan only started after someone said "yes, do that" - you asked for permission again.
- **"Can I point to a written rule that decides what I do next?"** If the next step depends on your mood, you haven't really decided.
- **"Do I have real numbers?"** "I sent 60, 4 replied, 1 booked a call" is data. "It feels like nobody's interested" is not.

A good sign: the question you post in the chats changes from "Should I...?" to "I did X, got Y - here's what I'm changing. Anything I'm missing?"

## 5. How this exact example was applied
**The real project:** the student's AI-Automation agency, starting point = picking a first offer.

**Before (the permission loop):** a draft message in the campus chat:
> "Hey guys, should I start with websites or automation? I was thinking maybe tutoring centres because I run TitanStudy but idk if that's a good niche. Is that okay?"

No outreach sent in three weeks. The n8n server at flow.titanstudy.com is running TitanStudy workflows, but nothing for clients.

**The decision (filled-in card from `build/decision-card.md`):**
- **Niche:** small private tutoring centres and independent tutors. Why: the student already runs TitanStudy, so they speak the language (parents' enquiries, trial lessons, no-shows) - an unfair advantage.
- **Offer:** a "never miss an enquiry" follow-up system. A parent fills in the centre's contact form -> they get an instant reply, a booking link, and two polite follow-ups if they don't book. Built in n8n with a **Webhook** node (catches the form), a **Gmail** node (sends the instant reply), a **Wait** node (waits 1 day, then 3 days) and an **IF** node (stops if they booked). The website lesson still matters: the "door" is a free one-page mock-up of a better enquiry page, sent with the first message - exactly the "entry point" use the lesson describes.
- **Channel:** cold email to 60 centres found on Google Maps.
- **Test:** 14 days, 60 emails (about 5 a day including follow-ups).
- **Rule written in advance:** 3+ positive replies = keep going and book calls; 1-2 = rewrite the first line and offer; 0 = switch niche to driving schools (same "enquiry follow-up" problem).
- **Ownership line:** "If this flops, it's because I chose tutoring centres and email. I'll learn whether the offer or the niche is the problem."

**Tracking it:** each send is a row in `build/outreach-tracker.csv` (imported into Google Sheets). Later, to make it automatic, an n8n workflow on flow.titanstudy.com can use a **Schedule Trigger** node (every evening) + **Google Sheets** node ("Get Many Rows") + a **Code** node that counts sends, replies and calls, then a **Telegram** or **Gmail** node that messages the student "Day 9: 41 sent, 2 replies, 0 calls."

**After (the new chat message):**
> "Day 14 report: 60 emails to tutoring centres offering an enquiry follow-up system + free page mock-up. 2 replies, 1 call booked, 0 closed. My rule says 1-2 replies = change the message, so I'm rewriting the opener to lead with 'parents who don't hear back in 1 hour book elsewhere'. Anything else you'd change?"

Same person, same skills - but now they are driving, with data, and the advice they get back is useful because it's about real results.

## 6. How YOU would apply it
- What decision about my agency (or TitanStudy, or my trading bots) have I been "researching" for more than a week, and what would I pick if I had to decide in the next 10 minutes?
- Which recent question I asked others was really me asking for permission? How would I rewrite it as "I'm doing X - what am I missing?"
- What is my unfair advantage (TitanStudy, n8n skills, bot-building) that makes one path clearly faster to cash for *me*?
- What number, written down today, would tell me in 14 days to keep, tweak or switch?
- When something I chose goes wrong, do I say "they told me to" - or "I chose this, and here's what I learned"?

**When this is the wrong tool:** when you're missing a real skill or a hard fact, not a decision - "just decide" won't teach you n8n or tell you the law on cold email in your country; go learn or check it. When the choice risks money you can't afford to lose (for example putting real savings into a Polymarket or crypto bot "to see what happens") - there, slow down, test with tiny amounts or paper trading (pretend money), and get an expert's view first. And when you have real data saying a path works, don't use "it's my life" as an excuse to jump to a shiny new path out of boredom - that's not taking control, that's running away from the numbers.

## 7. When you want to... stop waiting for someone to tell you what to do
1. Write down the one choice you keep putting off.
2. Give yourself one day to ask for tips. Then stop asking.
3. Pick the option you're already a bit good at and that could make money soonest.
4. Write: "This is my choice. If it goes wrong, that's on me, and I'll learn from it."
5. Decide how long you'll try it (like 2 weeks) and what result means "keep going" or "change something."
6. Do it every day and write down what actually happens (how many people you contacted, how many answered).
7. At the end, look at what you wrote down, not at how you feel.
8. Change one thing if needed, and start again straight away. You're the driver - keep driving.
