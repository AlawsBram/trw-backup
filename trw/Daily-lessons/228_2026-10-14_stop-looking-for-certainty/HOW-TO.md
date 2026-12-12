# HOW-TO - Turn "which niche/offer is best?" into a test you can run this week

Applying **Stop Looking for Certainty** to **your AI-Automation agency client outreach**.

## 1. What problem this solves
**Are you facing this?** You've been going back and forth for days (or weeks) on questions like: "Should I sell to tutoring centres or dental clinics?", "Will anyone pay for an AI quiz/tutor bot like the one I built for TitanStudy?", "Should my offer be a chatbot or a missed-call text-back?". You've watched videos, asked in the chats, maybe asked ChatGPT. You still don't know - and you've sent **zero** outreach messages.

That's the exact pain this lesson fixes. Nobody can tell you the answer, because the answer doesn't exist yet. It only appears once real business owners react to a real offer.

**This IS the fix when:** you're stuck choosing between options and you have no real-world data (replies, calls, "no"s) to choose with.

**This is NOT the fix when:** you haven't done any basic research yet (you can't even explain what the business does or what problem you solve - do that first), or when the "test" could do real damage (e.g. putting real money into a trading bot you haven't back-tested - that's a different kind of risk, see section 6).

## 2. Before you start
All free. **No money, no API key, no server needed.**
- **Google Maps** - to find businesses in a niche: https://maps.google.com
- **Google Sheets** - to log every message and result: https://sheets.google.com (or use the tracker in `build/index.html`, which runs offline in your browser and saves to your browser's local storage)
- **Your email (Gmail) or Instagram/LinkedIn DMs** - to send outreach: https://mail.google.com
- **The test card** in `build/outreach-test-card.md` - fill this in before you send anything.
- Optional later: your self-hosted n8n at flow.titanstudy.com to automate the logging (not needed for the first test).

## 3. Step-by-step
1. **Do "enough" research - and put a time limit on it.** Give yourself **1 hour max** per niche. Answer only: Who is the owner? What's one painful, repeated task they have? How do they make money? Write it in 3 lines. When the hour ends, research is over.
2. **Write ONE offer per niche in one sentence.** Format: "I help [who] get [result] by [the AI system], without [pain]." Example: "I help tutoring centres give every student instant homework help 24/7 with an AI tutor trained on their own material, without hiring more tutors."
3. **Fill in the test card** (`build/outreach-test-card.md`): what you're testing, how many messages, and - most important - **the decision rule you'll follow afterwards**, written *before* you start. (E.g. "If I get 2+ interested replies from 100 messages, I keep going. If 0 interested from 100, I change the offer, not the niche.")
4. **Pick a first batch of 20 businesses** for each option you're torn between. Put them in your sheet/tracker: name, contact, channel.
5. **Send the 20 messages.** Same message for everyone in a batch, so you're testing the offer and not your mood that day.
6. **Log every result** the same day: no reply / rejection / question / interested / call booked.
7. **Read the data at 20.** At 20 you'll usually see *something* (a question, an objection, one "tell me more"). Don't decide yet unless something is extremely clear. Use what people said to tighten the message.
8. **Scale to 100, then 200** - exactly what the lesson says. Change **one thing at a time** (subject line, offer wording, or niche), never everything at once, so you know what caused the change.
9. **Apply your pre-written decision rule.** Keep, tweak, or switch. You're not married to the niche or the offer - but you only change when the numbers say so.
10. **Write the next test.** Every review ends with one line: "Next I'm testing ___." That line is the thing you actually need - not certainty.

## 4. Testing
Ask yourself these three questions:
- **"What is my data count?"** If the number of real business owners who've seen your offer is 0, you haven't done the lesson yet. Good = at least 20 this week, heading to 100.
- **"Did I write my decision rule before I saw the results?"** If yes, you're making a data-based decision. If you made up the rule after, you're probably just following your feelings.
- **"Can I say in one sentence what I'm testing next?"** If yes, you've done it right. If you're still asking "but which one is best?", go back to step 4.

## 5. How this exact example was applied
**Project:** your AI-Automation agency. **The real question you were stuck on:** "Do I sell an AI tutor/quiz bot (the TitanStudy-style thing I already know how to build) to private tutoring centres, or an AI receptionist/missed-call text-back to dental clinics?"

**Before (stuck in your head):**
- 2 weeks of watching niche videos and asking "is tutoring a good niche?" in the chats.
- Offer: half-written, changed three times, never sent.
- Data: **0 messages sent, 0 replies.** Decision quality: a guess.

**After (testing it):**
- Research capped at 1 hour each. Notes: tutoring centres lose students when kids get stuck on homework between sessions; dental clinics lose bookings from missed calls.
- Two one-sentence offers written:
  - A: *"I help tutoring centres give students instant homework help 24/7 with an AI tutor trained on your own worksheets - I built the same thing for my own tutoring site, titanstudy.com."*
  - B: *"I help dental clinics turn missed calls into booked appointments with an automatic text-back that replies in under a minute."*
- Test card filled in: 20 per offer, by email, decision rule written first: *"At 100 each, keep the offer with more interested replies. If both get 0 interested, change the offer wording before changing niche."*
- 20 tutoring centres + 20 dental clinics found on Google Maps, logged in `build/index.html`.
- After the first 20 of each, you have real things to work with: which one got questions, what objections came back ("we already have a receptionist", "is it safe for kids?"). Those objections go straight into the next version of the message.
- Next step (from the lesson): scale the one that showed *any* life to 100, rewrite the other once, and keep logging.

The numbers you get will be your own - the point is that after one week you have **real** numbers, instead of a two-week-old guess. A demo link to your TitanStudy AI tutor becomes proof you can show the tutoring centres, which you'd never have discovered while sitting in your head.

**Later automation (optional):** in n8n at flow.titanstudy.com, a **Gmail Trigger** node (fires on new replies) → **IF** node (is the sender in my outreach list?) → **Google Sheets** node ("Append or Update Row" setting status = replied) keeps the tracker updated for you once you're sending 100+.

## 6. How YOU would apply it
- **What question am I asking other people right now that only a real test can answer?**
- **How many real business owners have actually seen this offer?** (If it's under 20, I'm not allowed to call it a failure yet.)
- **What's the smallest test I can run in the next 48 hours** - 20 messages, one offer, one niche?
- **What number would make me change my niche or offer?** Have I written it down before starting?
- **What am I testing next** - and is it only one change from last time?

**When this is the wrong tool:** when you haven't done even basic research (you can't describe the customer's problem - go learn that first, research reduces ignorance); when a failed test costs real money or harm you can't undo, like switching a Polymarket or crypto bot to live trading on a hunch - there, test on paper/back-test data or with tiny stakes first; and when the question already has a known answer (how to set up an n8n webhook isn't something you "test with the market" - just look it up).

## 7. When you want to... stop overthinking and find out if your idea actually works
1. Stop asking other people if your idea will work. They don't know either.
2. Spend one hour learning about the type of business you want to help. Then stop.
3. Write what you're offering in one sentence.
4. Before you start, write down what result would make you keep going and what would make you change things.
5. Send that sentence to 20 real businesses.
6. Write down what each one said - even "no" and even silence.
7. Use what they said to make your message better. Change just one thing.
8. Send it to 100 more. Then 200.
9. Keep what works, change what doesn't, using the numbers - not your feelings.
10. Always know the next thing you're going to try. That's all the "certainty" you need.
