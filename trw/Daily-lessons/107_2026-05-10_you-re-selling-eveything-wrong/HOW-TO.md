# HOW-TO - Build a separate pain-first pitch for each offer you sell
Applying "You're Selling Everything Wrong" to your AI-Automation agency outreach (selling websites, lead scrapers, outreach systems and AI automations to local businesses).

## 1. What problem this solves
**Are you facing this?** You send cold DMs or emails like "Hey, I build AI systems and websites for businesses like yours, want to hop on a call?" Almost nobody replies. When someone does get on a call, you run the same flow whether they need a website or a lead scraper. They say "sounds interesting, I'll think about it", and that's the last you hear from them.

**This is the fix when** you have reach (you are actually sending messages and getting some calls), but your messages and calls sound the same whatever you're offering, and you can't explain in one sentence what each offer fixes.

**This is NOT the fix when** you aren't sending enough outreach at all (that's a volume problem, so send more first), or when your offer genuinely doesn't work yet (no demo, no result). Sharper wording can't save a product that doesn't deliver.

## 2. Before you start
- **Nothing to pay for. No API key, no server.**
- A notes app or Google Docs (free: https://docs.google.com) to fill in the worksheet.
- The worksheet in this folder: `build/offer-pain-map.md` (fill-in template plus question banks for each offer).
- Optional: the AI prompt `build/pain-diagnosis-prompt.md`. Paste it into any free chatbot (for example https://claude.ai or https://chatgpt.com) to stress-test your pain statements.
- A list of the offers you actually sell, plus your last 5 to 10 outreach messages and call notes, so you can compare before and after.

## 3. Step-by-step
1. **List your offers separately.** Write down every product you sell as its own line, for example: Website, Lead scraper, Email outreach system, AI receptionist/chatbot, n8n automation. Don't group them under a label like "AI services".
2. **Give each offer one job.** For each one, write the single business problem it fixes, using the lesson's split:
   - Website → **trust and conversion** (visitors arrive but don't act).
   - Lead scraper → **pipeline** (not enough people entering the funnel).
   - Email outreach system → **turning lists into booked conversations**.
   - AI automation → **a bottleneck** (a manual, slow step eating hours or losing customers).
3. **Write the pain sentence.** Use the format "Right now, [type of business] loses [money/time/customers] because [specific broken thing]." One sentence for each offer.
4. **Write 3 to 5 diagnostic questions for each offer.** These are questions that prove or disprove the pain. Ready-made banks are in `build/offer-pain-map.md`. For a website you ask about what happens *after* someone lands on the page. For a scraper you ask about where new customers come from.
5. **Write the "what it looks like when fixed" line.** Use a number if you can, for example "Missed calls become booked appointments: about 6 extra bookings a week."
6. **Rewrite your outreach opener for each offer.** Lead with the pain sentence, not the product. One opener per offer, never a shared one.
7. **Restructure your call.** The order is: diagnose (your questions) → reflect back what's broken in their words → show the specific fix → close. No feature talk before step 3 of the call.
8. **Run the stress test.** Paste each pain sentence into the AI prompt in `build/`. If it says the pain is vague or belongs to a different offer, rewrite it.

## 4. Testing
For each offer, ask yourself:
- **"Could I swap this message onto a different offer without changing a word?"** If yes, you failed. Rewrite it.
- **"Can I say what's broken, where the bottleneck is and what this fixes, in under 15 seconds?"**
- After a real call: **"Can I write the prospect's exact problem, in their words, in one line?"** If not, you skipped the diagnosis.
- Track it: send 20 messages with the old opener and 20 with the new pain-first one. Compare reply rates. A good sign is clearly more replies that *mention their problem back to you*.

## 5. How this exact example was applied
**Real project:** your AI-Automation agency, offering two things to local service businesses (dentists, roofers, salons): (a) a **website rebuild** and (b) an **AI missed-call / booking automation** built on your self-hosted n8n at flow.titanstudy.com (a Webhook node catches the missed-call event from Twilio → an OpenAI/Claude node writes a reply → a Twilio "Send SMS" node texts the caller a booking link → a Google Sheets node logs the lead).

**BEFORE (one message for both):**
> "Hey Dr. Patel, I help dental clinics grow with AI and modern websites. Would you be open to a quick 15-min call to see how we can help?"

The same call script for both: intro → "here's what we build" → demo → price.

**AFTER: two separate offers, two separate conversations.**

*Website (pain = trust and conversion):*
> "Hi Dr. Patel, I looked at your site on my phone. The 'Book now' button is below three screens of text, and there are no reviews on the homepage. People who find you on Google are probably leaving before they call. Want me to send a 2-minute video of what I'd change?"

Diagnostic questions: "Roughly how many people visit the site a month? How many of them call or book? What do new patients say when they first ring: did they find you on Google?"

*AI missed-call automation (pain = bottleneck: calls missed while the front desk is busy):*
> "Hi Dr. Patel, quick question: when the front desk is with a patient and the phone rings, what happens to that caller? Most clinics I've looked at miss 20–30% of calls, and those people just ring the next dentist. I built a system that texts every missed caller a booking link within 10 seconds."

Diagnostic questions: "How many calls a day go unanswered? What's a new patient worth to you over a year? Who calls them back, and how long does that take?"

**Result:** the website pitch talks about *what visitors see*. The automation pitch talks about *what happens to missed calls*. Neither message would work if you swapped them, which is exactly the test from section 4.

## 6. How YOU would apply it
- Which of my offers have I been pitching with the **same opener**? Which one is suffering most?
- For my n8n automation offer, what is the **one bottleneck** it removes? Can I put a number on it (hours, missed calls, lost bookings)?
- In my last 3 calls, **how many minutes went by before I asked a question about their business**?
- Am I selling a website with "lead" language, or a scraper with "trust" language? In other words, is the **pain matched to the product**?
- If a prospect asked "so what's actually broken in my business?", could I answer **from what they told me**, not from my script?

**When this is the wrong tool: if nobody is seeing your messages at all (you send 5 DMs a week), your issue is volume, not pain clarity. If your product doesn't actually work or you have no proof, fix delivery first. And if the prospect has already diagnosed themselves and asks "how much for X?", don't drag them through a diagnosis. Confirm the problem in one question and give them the price.**

## 7. When you want to... sell something without sounding like every other salesperson
1. Write down each thing you sell on its own line.
2. Next to each one, write what is broken for the customer that this thing fixes. One sentence.
3. Write a few questions you'd ask to check whether they really have that problem.
4. When you message someone, start with their problem, not with what you make.
5. On a call, ask your questions first and listen. Then say back to them what's broken.
6. Only then show how your thing fixes it.
7. Never reuse the same message for two different products. If you could, it's too vague.
