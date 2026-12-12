# HOW-TO - Find and fix the one link blocking your first sale

Applying *Why Are You Not Making Money* to **your AI-Automation agency (client outreach, lead-gen, selling AI systems to businesses)**.

## 1. What problem this solves
**Are you facing this?** You have been in the AI-Automation campus for weeks or months. You can build n8n workflows on flow.titanstudy.com, you have tweaked your offer three times, you have watched every lesson - and you still have **zero paying clients** for the agency. Every week feels busy, but the bank balance doesn't move.

This lesson is the fix when **you are busy but not paid** and you can't say in one sentence *why*. It gives you a method to find the exact step where clients fall out (or never enter) and stop hiding in comfortable work.

It is **not** the fix when:
- you already know the exact bottleneck and are actively working on it (then just keep going - don't re-plan),
- the problem is a skill you have literally never been taught (e.g. you have never built a single workflow) - then you need a focused tutorial, not a self-audit,
- you are already getting paid and want to grow - that is a scaling question (pricing, retainers, hiring), not a "first sale" question.

## 2. Before you start
- **Pen and paper, or a free Google Sheet** - https://sheets.google.com (free Google account).
- **The chain-mapper tool from this lesson**: open `build/index.html` in any web browser (double-click it). It runs offline, saves to your own browser, sends nothing anywhere.
- **The printable worksheet**: `build/bottleneck-map-worksheet.md`.
- **Your real numbers** from the last 2-4 weeks: how many leads you found, messages you sent, replies, calls, proposals, yes's, payments. Check your DMs, email "Sent" folder, and any lead sheet.
- Optional: your self-hosted n8n at flow.titanstudy.com, only if you want the weekly reminder in section 5.

**Costs: no money, no API key, no server needed.** (The n8n reminder uses the server you already run.)

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes. Give it 30-45 minutes the first time.

1. **Ask the right question.** Write at the top of the page: "Why am *I* not making money?" Cross out any answer that starts with the economy, AI, the algorithm, or other people.
2. **Write the chain backwards** (reverse engineer it - start from the goal and walk back):
   Sale ← Client ← Offer that solves a real problem ← Conversations ← Outreach ← Leads ← Niche.
   Then add **Delivery** and **Follow-up / asking for money** at the end, because those also block money.
3. **Put a real number next to every step** for the last 2 weeks. Example: Niche = "dental clinics in Manchester" (or "none chosen"). Leads = 60. Outreach sent = 25. Replies = 3. Calls booked = 0. Offers made = 0. Yes = 0. Paid = £0. Blank or "not sure" counts as **0**.
4. **Find the first big drop.** Read left to right. The **bottleneck** (the narrowest point) is usually the first step where the number collapses or is zero. In the example, 3 replies → 0 calls means the break is **"turning replies into calls"**.
5. **Get precise.** Ask "what exactly?" three times.
   - Why 0 calls? → "I reply but never suggest a time."
   - Why? → "I'm scared they'll say no / ask the price."
   - So the real bottleneck = **"I don't ask for the call because I'm afraid of the price question."**
6. **Audit your hours.** List what you actually did last week. Mark each item **C** (comfort work: offer redesign, website, research, lessons) or **B** (bottleneck work: the step from #5). If C > B, write down: "My monkey brain is protecting me from ___."
7. **Choose how to solve it** - pick one:
   - **Do it yourself** (the "10 uncomfortable minutes" today),
   - **Commission** someone who likes that step (e.g. a closer or appointment-setter on 10-20% of the deal),
   - **Partner / outsource / trade skills** with a **revenue share** (you split the money from the deal).
8. **Write one action for the next 24 hours.** Concrete, with a number: "Reply to all 3 leads with a call link and 2 time options by 8pm."
9. **Repeat weekly.** Once a link is fixed, the bottleneck moves further down the chain. That is progress.

## 4. Testing
You did it right if you can answer **yes** to all of these:
- **Can I say my bottleneck in one sentence with a number in it?** ("3 replies, 0 calls, because I don't ask for the call.") If your sentence is "sales" or "marketing", go back to step 5.
- **Is my next action uncomfortable?** If it feels pleasant and easy (e.g. "redesign the offer page"), you probably picked comfort work again.
- **Is it doable in under 24 hours?**
- **One week later, did the number at the bottleneck move?** (e.g. calls went from 0 to 1+.) If yes, the method worked; re-map to find the next link. If no, either you didn't do the action or you picked the wrong link - check step 6 honestly.

## 5. How this exact example was applied
Project: **the student's AI-Automation agency**, selling AI systems to local businesses. The student's own edge is that they already run **TitanStudy** (a tutoring and quiz site) with AI tutor prompts and n8n automations - so a natural niche is **private tutoring centres and education businesses**, because they can show a live system they built for themselves.

*(Numbers below are an illustration of how to fill it in - replace them with your real ones.)*

**Before** (what a typical week looked like):
| Step | Number | Notes |
|---|---|---|
| Niche | "any small business" | not chosen |
| Leads | ~15 | random Google Maps scrolling |
| Outreach | 6 | DMs, rewritten 5 times each |
| Replies | 1 | "sounds interesting" |
| Calls | 0 | never asked |
| Offer made / Yes / Paid | 0 / 0 / £0 | |
| Hours on comfort work | ~12h | rebuilt the agency site, 4 more lessons, new n8n demo |

**The map showed two kinks:** no niche (so leads were random and few) and replies never turned into calls. The *first* drop is the niche - fixing it feeds everything after it.

**After** (what changed):
1. **Niche fixed in 10 minutes:** "Tutoring centres in my city with 3+ tutors" - offer: *"An AI system that answers parent enquiries 24/7 and books trial lessons, the same setup that runs on titanstudy.com."*
2. **Leads:** 50 named tutoring centres in a Google Sheet (name, website, email, owner name if visible).
3. **Outreach rule:** every message ends with a direct ask: *"Would a 15-minute call on Tuesday or Thursday work to show you the live demo?"* - this fixes the "never ask for the call" kink.
4. **The scary bit, shared:** the student hates live phone calls, so instead of avoiding them, they offer a friend from the campus who likes calls **15% revenue share** on any deal they close. The student builds; the partner sells.
5. **Weekly re-map, automated** on flow.titanstudy.com with three n8n nodes:
   - **Schedule Trigger** node - every Sunday 18:00,
   - **Google Sheets** node (operation: *Get Row(s)*) - reads the "Pipeline" sheet with columns `leads, outreach, replies, calls, offers, yes, paid`,
   - **Send Email** node (or **Telegram** node) - sends: *"This week: {{leads}} leads → {{outreach}} sent → {{replies}} replies → {{calls}} calls → {{yes}} yes. Where's the biggest drop? What's your 10-minute task tomorrow?"*

**Result to look for:** within 1-2 weeks, *calls* moves off zero. Then the map will point at the next link (probably "closing" or "asking for money"), and the student repeats.

## 6. How YOU would apply it
1. If I had to bet my next £100 on *one* step that is stopping money right now, which step is it - and what number proves it?
2. What did I spend the most hours on last week, and did that step have a problem, or was it just comfortable?
3. What is the task I have postponed the longest - and what would 10 minutes of it look like today?
4. Is there someone (campus peer, friend, freelancer) who *enjoys* my weakest step, and what cut of the deal would I happily give them?
5. Have I picked a niche specific enough that I could list 50 real businesses in it by name in an hour?

**When this is the wrong tool: if you are already making sales and the issue is growth, pricing or burnout, this "first sale" chain is too basic - you need a scaling or pricing review. It is also wrong when you are using "re-mapping" as yet another comfortable planning task: if you already mapped it this week and know the bottleneck, stop mapping and go do the uncomfortable action.**

## 7. When you want to... figure out why you're not earning yet and fix it
Step 1. Get a sheet of paper.
Step 2. Write these words in a row: *Pick who to help → Find them → Message them → Talk to them → Offer help → They say yes → They pay → Do the work.*
Step 3. Under each word, write how many times you actually did it in the last two weeks. If you don't know, write 0.
Step 4. Look for the first place the number drops to zero or nearly zero. That's your problem spot.
Step 5. Ask yourself "why?" about that spot until the answer is something you could fix tomorrow.
Step 6. Notice if you have been doing easy, fun stuff instead of that spot. Be honest.
Step 7. Either do the scary thing for 10 minutes today, or find someone who likes doing it and share the money with them.
Step 8. Do this again every week. When one spot gets fixed, the next one will show up - that means you are moving forward.
