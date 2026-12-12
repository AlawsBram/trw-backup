# HOW-TO - Stop planning and start real conversations with business owners
Applying "You're getting paralysed by your own thoughts" to your AI-Automation agency outreach (finding and selling AI systems to local businesses).

## 1. What problem this solves
**Are you facing this?** You built a prototype (a quick demo version) - maybe a website, maybe an n8n flow on flow.titanstudy.com - and it's been "nearly ready" for two weeks. You keep reopening the niche (the type of business you target) question: dentists? gyms? tutoring centres? You're watching one more tutorial on voice agents "so you feel ready". You've written a pricing sheet for services nobody has asked for. And you've sent **zero** outreach messages (messages to business owners to start a conversation).

This lesson is the fix when **the thing stopping you is a question only a real business owner can answer**: what they need, what they'll pay, what to sell next, which niche bites.

It is **not** the fix when the blocker is real and practical: your prototype literally doesn't load, you have no way to contact anyone, or you don't yet know the basics of what you'd be selling at all. Fix those quickly (hours, not weeks), then come back here.

## 2. Before you start
- **Your existing prototype** - whatever you already have. Don't build a new one.
- **A list of businesses to contact** - free from Google Maps: https://www.google.com/maps
- **A place to send messages** - your normal email (e.g. Gmail https://mail.google.com), Instagram DMs (https://www.instagram.com), or phone.
- **A place to log conversations** - either the free tracker in this folder (`build/next-move-tracker.html`, opens in any browser, saves on your own computer) or a Google Sheet (https://sheets.google.com).
- **The conversation script and excuse check** in `build/conversation-script-and-excuse-check.md`.

**Cost: no money, no API key (secret password a program uses to talk to a service), no server.**

## 3. Step-by-step
1. **Dump every open question.** Write down everything you're "still figuring out" before outreach: niche, price, upsells, what automation to learn next, how to answer tough objections (reasons a client says no).
2. **Run the excuse check on each one.** Ask: *"Can I answer this honestly without a business owner telling me?"*
   - If **no** -> it's a market question. Move it to a list called **"Ask the market"**. Stop thinking about it.
   - If **yes and it takes under 1 hour** (e.g. "my demo link is broken") -> fix it today.
   - If **yes but it takes days** (e.g. "learn a whole new tool") -> it's almost always the comfort-zone trap. Delete it.
3. **Lock your niche for now.** Pick the one you already have a prototype for. Write: "I'm testing this niche for 2 weeks / 20 conversations, then I decide." You're not marrying it - you're running a test.
4. **Write your one next move.** Just one, with a number and a date, e.g. "Send 20 messages to tutoring centres by Friday." Nothing after it.
5. **Do the outreach.** Use the prototype only as the opener ("I made a quick demo of how your site could take bookings - can I show you?"). Its job is to start a chat, not to be perfect.
6. **In each conversation, listen more than you pitch.** Use the questions in the script: where do leads come from, what happens after someone enquires, what eats your week, what have you tried. Turn your "Ask the market" questions into real questions here.
7. **Log every conversation straight after** - business, what they said in their own words, the problem you heard, time/money it costs them. Use the tracker.
8. **After every 5 conversations, look at the pattern.** Which problem came up most? That's your real offer. That's where your price and upsell come from.
9. **Recalibrate.** Write the new one next move based on what you heard (e.g. "Build a lead follow-up demo for the 3 centres who said they reply late"). Repeat from step 4.

## 4. Testing
Ask yourself these, honestly, at the end of each week:
- **"How many real conversations did I have this week?"** If it's zero, you didn't apply the lesson - no matter how much you planned.
- **"Can every big decision I made this week point to something a real owner said?"** If a decision came only from your head, it's a guess.
- **"Is my 'Ask the market' list getting shorter?"** It should, because conversations are answering it.
- **"Did a new question pop up right before I was supposed to send messages?"** If yes and you acted on it instead of sending, the trap got you.

Good result: a log with real quotes in it, at least one problem you hadn't thought of, and a next move that came from that log.

## 5. How this exact example was applied
**Project:** your AI-Automation agency, using your TitanStudy experience to target **local tutoring centres** (you understand their world: parents enquire, kids book sessions, reminders get forgotten).

**Before (the paralysed version):**
- Prototype: a simple booking-and-quiz landing page modelled on titanstudy.com. Rebuilt the hero section 3 times.
- Open questions: "Should I do dentists instead? They pay more." "Do I charge £500 or £1,500?" "What do I upsell after the website?" "I should learn Vapi voice agents first in case they ask."
- Messages sent: **0**. Data collected: **0**.

**Applying the method:**
- Excuse check: niche, price, upsell -> all "Ask the market". Vapi -> days of learning, comfort-zone trap, deleted. Broken mobile layout on demo -> 30-minute fix, done that day.
- Niche locked: tutoring centres, 20 conversations.
- Next move: "Find 30 tutoring centres on Google Maps in my area and message 20 by Friday, using the demo page as the opener."
- Logged each reply in `build/next-move-tracker.html`.

**What conversations like these typically reveal (this is the kind of thing the lesson says you'll hear):**
- "Parents DM us on Instagram and fill in our contact form, but we often don't reply for 2 days - by then they've booked someone else." -> **lead follow-up problem.**
- "I spend Sunday evenings texting reminders for Monday's sessions." -> **reminder problem.**
None of this is about the website you were polishing.

**After (the next move the data points to):**
Build a small follow-up demo in your self-hosted n8n at flow.titanstudy.com:
- **Webhook** node (or **n8n Form Trigger**) - catches a new enquiry from the centre's contact form.
- **Google Sheets** node - "Append Row" to save the lead (name, parent email, child's year, subject).
- **Gmail** node - instantly sends a friendly "Thanks, here are our free trial slots" reply.
- **Wait** node (24 hours) -> **Google Sheets** "Get Row" -> **IF** node "has this lead booked?" -> if not, a second **Gmail** follow-up.
Then you go back to the centres who mentioned slow replies and show *that* - now your offer, price and upsell (reminders next) came from what they actually told you.

## 6. How YOU would apply it
- What question am I "still figuring out" right now that **only a business owner** can answer?
- When did I last have a **real conversation** with a business owner - and what's the date of the next one?
- Is the thing I'm improving (prototype, offer, skill) actually stopping me from starting a conversation, or is it just **more comfortable** than sending messages?
- Can I name one **problem I learned from a real owner** this month that I'd never have guessed?
- What is my **one next move**, with a number and a deadline?

**When this is the wrong tool: if the blocker is genuinely practical and fast to fix (your demo link is broken, you have no list of businesses, you can't explain in one sentence what you do), fix that first - "just go talk to people" doesn't help if you have nothing to show or no one to reach. It's also wrong for things that should be planned before acting: legal or money risks, like signing a contract, promising a client a deadline you can't hit, or putting real money into your Polymarket/crypto bots - those deserve thinking and testing first, not "act and see".**

## 7. When you want to... stop overthinking and actually start selling
1. Write down every question that's holding you back.
2. For each one, ask: "Can I answer this without asking a real customer?" If not, stop thinking about it - you'll ask them.
3. If a fix takes under an hour, do it now. If it takes days, it's probably an excuse - skip it.
4. Use what you already have to start conversations. It doesn't need to be perfect.
5. Pick just one next step, like "message 20 businesses by Friday". Do only that.
6. When you talk to owners, ask about their problems and really listen.
7. Write down what each person said, in their words.
8. After a few chats, look for the problem that keeps coming up. That's what to sell.
9. Choose your next single step from what they told you, and repeat.
10. If your brain suddenly invents "one more thing to sort out first" just before you start, notice it - and send the messages anyway.
