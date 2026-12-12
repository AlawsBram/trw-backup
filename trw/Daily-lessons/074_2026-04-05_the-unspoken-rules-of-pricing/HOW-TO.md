# HOW-TO - Hold your price and raise value instead of discounting

Applying *The Unspoken Rules of Pricing* to your AI-Automation agency (selling AI systems like n8n lead-follow-up automations to local businesses).

## 1. What problem this solves
**Are you facing this?** You send outreach, get a call with a dentist or a gym owner, pitch your AI lead-follow-up system for $2,000 setup + $300/month, and they say "hmm, that's a lot, the guy on Fiverr does chatbots for $150." Your gut says: drop to $500 so at least you get *a* client. Or you've already done it - you've got three $100/month clients, each wants changes every week, and you're still broke and busy.

This lesson is the fix when: **people are interested but don't buy at your price**, or you're **tempted to discount** to close, or you have **lots of cheap clients and no good results to show**.

It is **not** the fix when: you have **no one to pitch to at all** (that's a lead-gen / outreach problem), when the **thing you deliver genuinely doesn't work yet** (fix the product first - a high price on a broken system just burns trust faster), or when the business **truly can't benefit** (a one-person shop with 3 enquiries a month doesn't need a lead system at any price - that's the wrong prospect, not the wrong price).

## 2. Before you start
- **Nothing to buy. No API key. No server.** This is a thinking method plus a worksheet.
- The worksheet in this lesson's folder: `build/pricing-playbook.md` (value-equation scorecard, "add value instead of cutting price" list, and objection replies).
- A notes app or a free Google Sheet (https://sheets.google.com) to keep your numbers.
- Optional, for proof-building: your own self-hosted n8n at https://flow.titanstudy.com to record a short demo of the system running, and a free screen recorder like Loom (https://www.loom.com) or OBS (https://obsproject.com).
- The Value Equation background (Alex Hormozi, *$100M Offers*) - the formula is written out in step 3, you don't need the book.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you run on your offer.

1. **Write down your current offer and price in one line.** Example: "AI chatbot for your website - $500 one-off."
2. **Diagnose the "no".** For the last 3-5 people who didn't buy, write what they actually said. Sort each into: *didn't understand the result*, *didn't believe it would work for them*, *didn't trust me*, *too slow/too much hassle*, or *truly no money*. Only the last one is a real price problem - and it's usually the smallest pile.
3. **Score your offer on the Value Equation** (1-10 each):
   **Value = (Dream Outcome × Perceived Likelihood of Success) ÷ (Time Delay × Effort & Sacrifice)**
   - *Dream outcome*: how big and wanted is the result? (e.g. "fill 20 more appointments a month")
   - *Likelihood of success*: how sure does the buyer feel it will work for *them*?
   - *Time delay*: how long until they see results? (lower is better)
   - *Effort & sacrifice*: how much work/hassle for them? (lower is better)
   Use the scorecard in `build/pricing-playbook.md`.
4. **Reframe from tool to outcome (the steakhouse pass).** Rewrite the offer so it names the result, not the tech. "AI chatbot" → "Every missed call and website enquiry gets a reply in under 60 seconds and booked into your calendar - so no lead goes cold."
5. **Raise likelihood of success (the proof pass).** Add at least one: a 2-minute demo video, a case study (even from a free pilot), real numbers, a guarantee ("if it doesn't book X in 60 days, I work free until it does").
6. **Cut their time and effort (the white-glove pass).** "Done for you, live in 7 days, you do nothing but a 20-minute onboarding call." Add a monthly report, WhatsApp support, a check-in call.
7. **Do the margin math.** Cost to deliver (your hours × a fair hourly rate + tools/API costs) vs. price. If profit is thin, the price is too low to serve people properly.
8. **Pick the "1 client × $X" path.** Decide on fewer, bigger clients you can serve deeply. Write your new price - same or **higher** - and never lower.
9. **Rehearse the price out loud** until you say it flatly, with no "um, but I can do a discount." Prepare replies to "too expensive" (in the playbook) that **add value or change scope** - never just cut the number.

## 4. Testing
Ask yourself these after each pass:
- **"If I said this offer out loud to the owner, would they hear a *result* or a *gadget*?"** If gadget - redo step 4.
- **"What specific proof do I show that makes them *sure* it'll work?"** If you can't point to one thing - redo step 5.
- **"Did my price go down anywhere in this process?"** If yes, you did it wrong. Value goes up, price stays or rises.
- **"Can I give every client a genuinely great experience at this price and still make good profit?"** If no - price is too low.
- Real-world check: on your next 5 calls, track how many "too expensive" objections you get. If the frame and proof are working, price objections drop or turn into "how soon can we start?"

## 5. How this exact example was applied
**The offer:** an n8n "missed-lead rescue" system for a dental clinic, built on your self-hosted n8n (flow.titanstudy.com).

**BEFORE (the Honda Civic pitch):**
> "Hi, I build AI chatbots with n8n and OpenAI. I can set one up on your site for $500. Interested?"

Result: "We already have a contact form." / "Too expensive." Temptation: drop to $250.

**Diagnosis (step 2):** the owner didn't say "no money" - they said "we already have a contact form." That's a *didn't understand the result* problem. Value score: Dream outcome 4, Likelihood 3 (no proof), Time delay 5, Effort 5 → value = (4×3)/(5×5) = **0.48**. Weak.

**The system itself (unchanged - only the frame changes):**
- **Webhook** node (receives the website form / missed-call alert from their phone provider, e.g. Twilio's missed-call webhook)
- **OpenAI** node (or **AI Agent** node) drafts a friendly reply using the clinic's services and opening hours
- **Twilio** node sends an SMS within 60 seconds: "Hi Sarah, sorry we missed you! Want to book a check-up? Here's our calendar: …"
- **Google Calendar** / Calendly link for booking
- **Google Sheets** node logs every lead; a **Schedule Trigger** + **Gmail** node sends the owner a Monday report: "14 leads, 9 replied, 6 booked."

**AFTER (the Ferrari pitch):**
> "Most clinics lose 20-30% of new-patient enquiries because nobody replies fast enough - they just call the next dentist. I install a system that texts every missed caller and web enquiry back in under 60 seconds and books them straight into your calendar. Live in 7 days, you don't touch anything, and every Monday you get a report showing exactly how many patients it booked. Here's a 2-minute video of it running. Setup is $2,500, then $400/month for monitoring, tweaks and the weekly report. If it hasn't booked at least 10 new appointments in 60 days, I keep working free until it has."

New value score: Dream outcome 8 ("more booked patients"), Likelihood 7 (demo + guarantee + report), Time delay 3 (7 days), Effort 2 (done-for-you) → (8×7)/(3×2) = **9.3**. Value up ~19×, price up 5×.

**If they still say "too expensive":** don't cut. Change the scope: "We can start with just the missed-call text-back for $1,500 and add the web form and weekly report next month." Same price per piece of value - smaller package.

**Margin check:** ~10 hours to build and set up + ~$20/month in Twilio/OpenAI costs. At $2,500 + $400/month you can afford the check-in calls, the weekly report, and fast fixes - the "lemonade on the lot." At $250 you couldn't afford to answer their emails.

## 6. How YOU would apply it
1. **When did I last lower (or think about lowering) a price - and what did the buyer *actually* say before that?** Was it really money, or doubt?
2. **Does my pitch describe a tool (chatbot, automation, n8n workflow) or a result the owner wants (more bookings, fewer no-shows, hours saved)?**
3. **What is my single strongest piece of proof right now - and if I have none, what free pilot or demo can I record this week to get one?**
4. **Am I chasing ten $100 clients when one $1,000+ client would give me better results, a case study, and more free time?**
5. **What could I add (speed, reporting, support, a guarantee) that costs me little but makes the buyer feel looked after like a Ferrari customer?**

**When this is the wrong tool: if your system doesn't reliably work yet, if you have zero leads to talk to, or if the prospect is too small to ever get the outcome (e.g. a business with a handful of enquiries a month), holding a high price won't help - fix the product, fix your outreach, or pick a better-fit prospect. Also, offering a smaller *scope* for less money is fine; what this lesson warns against is selling the *same* thing for less just to close.**

## 7. When you want to... charge what your work is worth without lowering your price
Step 1. When someone says "too expensive," don't drop your price. Their "no" is usually a "I'm not sure this will work for me."
Step 2. Write down exactly what they said, and work out whether they didn't understand, didn't believe, or truly had no money.
Step 3. Rewrite your offer so it talks about the result they get ("more customers booked"), not the gadget ("a chatbot").
Step 4. Add proof: a short demo video, a real result, numbers, or a promise to keep working until it delivers.
Step 5. Make it easy for them: you do the work, it's live fast, they get a simple report.
Step 6. Check your price leaves you enough profit to treat each client really well.
Step 7. Prefer a few well-paying clients you can look after properly over lots of cheap ones you can't.
Step 8. Say your price confidently. If they still can't afford it, offer a smaller package - not the same thing cheaper.
