# HOW-TO - Stop polishing your outreach and run 10 real reps

Applying Certainty to your AI-Automation agency client outreach (cold DMs, emails and discovery calls selling AI systems to businesses).

## 1. What problem this solves
**Are you facing this?** You've rewritten your cold outreach message six times. Your offer doc ("I build AI receptionists / lead-follow-up automations for local businesses") has three versions in Google Docs. You've watched another hour of sales videos. You have a list of 50 leads in a spreadsheet - and you've messaged maybe two of them. Every evening you think "one more tweak and then I'll send." That loop is the problem this lesson fixes.

**This IS the fix when:** the thing you're working on already works well enough to show someone, you know what the next step is (send, call, post), and the only thing stopping you is that it might get rejected or ignored.

**This is NOT the fix when:** the thing is genuinely broken (the demo automation crashes, your offer promises something you can't deliver, your message has the wrong business name in it), or you truly don't know what to do next (e.g. you've never heard of a discovery call - then learn the basics first, briefly). It is also not permission to spam people with low-effort junk - the lesson says clearly "there is still a standard."

## 2. Before you start
- **A lead list** you already have - a Google Sheet is fine: https://sheets.google.com (free).
- **Your current outreach message and offer** - whatever version you have right now, even if you "hate" it.
- **The rep log** in this folder: `build/rep-log.csv` (open it in Google Sheets: File -> Import -> Upload) and the checklist `build/ready-or-hiding-checklist.md`.
- **A way to send:** your normal email (Gmail https://mail.google.com) or the DM platform you already use (Instagram, LinkedIn https://www.linkedin.com).
- **For calls (optional):** a free Google Meet link https://meet.google.com, and your phone's voice recorder or Meet's notes so you can review the call.

**Cost: no money, no API key (a password-like code that lets software talk to a service), no server.** Optional later: you can log reps automatically into the sheet from your self-hosted n8n at flow.titanstudy.com, but you do not need that to start - a hand-typed sheet is enough and avoids another "preparation" project.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a thinking method plus a short action loop.

1. **Write down every prep task you're "working on"** for outreach. Example: "rewrite opener", "research more niches", "make a nicer offer PDF", "watch objection-handling video".
2. **Run the Ready-or-Hiding check on each one** (`build/ready-or-hiding-checklist.md`). For each task ask: (a) Does the current version work well enough to show a real person? (b) Do I know the next action? (c) Has this version ever met a real prospect? If (a) yes, (b) yes, (c) no -> it's **hiding**. Freeze it.
3. **Do a 2-minute standard check, not a rewrite.** Correct business name? No typos? A clear ask ("open to a 15-minute call Thursday?")? Works on a phone screen? If yes, it passes the "minimum standard." Stop editing.
4. **Set a rep target, not a quality target.** For example: "10 messages sent today" or "3 calls booked this week." Write it at the top of the rep log.
5. **Send / call. Log every rep immediately** in `rep-log.csv`: date, lead, version used, what happened (no reply / reply / objection / booked / paid), and the exact words of any objection or confusion.
6. **After every 10 reps, do one review pass (15 minutes max).** Look only at the log. What got zero replies? What question came up more than once? Which line did you stumble over out loud on a call?
7. **Change ONE thing** based on that evidence (e.g. shorten the opener, change the niche, answer the most common objection inside the message). Save it as version 2 (v2) in the log.
8. **Go again.** Repeat steps 5-7. Your goal is to reach **v10 with real data**, not v1 with perfect wording.

## 4. Testing
Ask yourself these, honestly, at the end of the week:
- **"How many reps did reality judge this week?"** If the rep log has fewer rows than the number of times you edited your script, you didn't apply the lesson.
- **"Can I name one thing I learned that I could NOT have figured out by thinking?"** (e.g. "Dentists keep asking if it works with their booking software.") If yes, it worked.
- **"Is my current version based on what prospects said, or on what I imagined?"** It should be the first.
- Good result looks like: 30+ rows in the log, 2-4 versions, and a list of real objections in prospects' own words. Even zero sales with that data is a win - it's feedback you can apply.

## 5. How this exact example was applied
**Project:** selling an "AI missed-call text-back" system (when a local business misses a call, an n8n workflow sends the caller a text and books them in) to dental clinics.

**Before (hiding in preparation):**
- 3 weeks spent. Offer doc rewritten 7 times. Built a beautiful demo workflow on flow.titanstudy.com (Webhook node -> IF node -> Twilio node -> Google Sheets node). Researched 4 other niches "just in case."
- Outreach message v1 (never sent):
  > "Hi Dr. Patel, I'm an AI automation specialist helping healthcare practices leverage cutting-edge AI to streamline patient acquisition and optimise operational efficiency. Would you be interested in learning more?"
- Messages sent: 2. Calls: 0. Information learned: none.

**Ready-or-Hiding check:** Demo works? Yes. Next action known? Yes - send to the 50 dentists in the sheet. Ever met a real prospect? No. -> **Hiding.** Froze the offer doc and the demo.

**Reps 1-10 (v1 sent as-is after a typo check):** 0 replies out of 10. Logged it.

**Review after 10:** the message is all jargon ("leverage", "streamline") and never says what actually happens. Changed one thing - made it concrete.

**After - v2:**
  > "Hi Dr. Patel - quick one. When your front desk misses a call, does anyone text that person back? I set up a system that texts missed callers within 60 seconds and offers them a booking link. Happy to show you a 2-minute demo - worth a look?"

**Reps 11-30 (v2):** 4 replies, 1 call booked. On the call, the receptionist manager asked twice: "Does it work with Dentally?" (their booking software) - a question that had never come up in 3 weeks of research. Logged it.

**v3:** added "works alongside your existing booking system (Dentally, Software of Excellence, etc.)" to the message and a one-line answer to the call script.

**Result:** in 8 days, 30 real reps, 3 versions, 1 call, 1 repeated objection discovered and answered. Three weeks of prep produced none of that. Certainty about the offer now comes from the log, not from a feeling.

## 6. How YOU would apply it
1. What am I "polishing" right now that a real prospect has never seen?
2. If I sent the current version today, what is the worst thing that would *actually* happen - and would that outcome teach me something?
3. How many versions of my outreach have met reality: 0, 1, or 10?
4. What is my rep target this week, as a number I can count?
5. Am I waiting to *feel* confident before calling - and when has that feeling ever shown up before the reps?

**When this is the wrong tool: if the thing is actually broken or dishonest - the demo crashes, the message has the wrong name, the offer promises results you can't deliver, or your trading bot hasn't been backtested (tested on past data) and would risk real money - fix it first. "Ship and learn" works when a failed rep costs you a bit of pride or one lead; it does not apply when a failed rep costs real money, someone's trust, or breaks a platform's rules (for example sending hundreds of identical automated DMs and getting your account banned). Speed means fast feedback, not recklessness.**

## 7. When you want to... stop getting ready and actually start
1. Step 1: Write down what you keep "fixing" instead of doing.
2. Step 2: For each one, ask: "Does it basically work, and do I know what to do next?" If yes, stop fixing it.
3. Step 3: Do a quick check for silly mistakes (spelling, names, links). Two minutes, not two days.
4. Step 4: Pick a number - like "send it to 10 people today."
5. Step 5: Do it. After each try, write down what happened and what people said.
6. Step 6: After 10 tries, read your notes and change just one thing.
7. Step 7: Do 10 more. Keep going. You'll feel sure *after* the tries, not before - that's normal.
