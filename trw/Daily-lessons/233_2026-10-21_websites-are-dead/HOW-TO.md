# HOW-TO - Sell the business problem, not the website
Applying *Websites Are Dead* to your AI-Automation agency client outreach (finding local businesses, pitching them, and growing each into a long-term client).

## 1. What problem this solves
**Are you facing this?** You open your outreach doc to message a local business, you type "Hi, I build websites with AI...", and a voice in your head says *"they can just do this with an AI builder themselves, why would they pay me?"* So you either don't send it, or you send it and drop your price to almost nothing. Replies are rare, and when someone does say yes, it's a one-off $150 job with nothing after it.

**This is the fix when:** you're selling websites (or any build) to business owners and your pitch is about *what you make* instead of *what problem goes away*. It also fixes the "every client is a one-time job" problem.

**This is NOT the fix when:** you genuinely can't build a decent site yet (then learn the skill first), the business has no real problem (a site that already converts well and gets traffic - don't invent a problem), or the issue is that you're not sending enough messages at all (that's a volume problem, not a positioning problem).

## 2. Before you start
All free - **no money, no API key, no server** needed.
- A notes doc or Google Sheet to track prospects: https://sheets.google.com
- Google Search + Google Maps to look up businesses: https://www.google.com/maps
- **PageSpeed Insights** (free Google tool that grades how fast and mobile-friendly a site is): https://pagespeed.web.dev
- Your phone, to test the business's site like a real customer would.
- The ready-made kit in this lesson's `build/` folder:
  - `build/website-problem-audit.md` - 10-minute checklist to find the business problem
  - `build/discovery-questions.md` - what to ask on the call
  - `build/problem-first-outreach-templates.md` - before/after messages to copy
  - `build/client-value-ladder.md` - the "what they need next" map

## 3. Step-by-step
This is an IDEA lesson, so the steps are a **method** you run for every prospect.

1. **Pick one niche and one town.** For example dentists, roofers, driving schools or private tutors in one city. Same niche = same problems = you get faster.
2. **Find 10 businesses** on Google Maps. Put name, website (or "none"), phone, rating and review count in your sheet.
3. **Diagnose before you pitch.** For each one, run the 10-minute `website-problem-audit.md`. Sort them into the lesson's four problem buckets:
   - **A. No online presence** (no site, or only a Facebook page)
   - **B. Weak / outdated site** (broken links, 2015 design, wrong opening hours)
   - **C. Not converting** (no clear "Book now" / "Call" button, forms buried, slow on mobile)
   - **D. Not visible** (can't be found when you Google "[service] [town]")
4. **Turn the problem into money or time.** Write one sentence: *"Because of [problem], they are probably losing [customers/hours]."* Rough is fine: "8 out of 10 people search on phones, their site takes 9 seconds to load on mobile, most people leave after 3."
5. **Write the message around the problem, not the tech.** Use `problem-first-outreach-templates.md`. The word "website" can appear, but the *headline* is the result: more bookings, fewer missed calls, getting found.
6. **On the call, ask before you offer.** Use `discovery-questions.md`. Your goal is the owner saying their problem out loud in their own words - and how much of their time it eats.
7. **Price the outcome, not the pages.** A basic site's price is falling (the lesson admits this). A "site that turns visitors into bookings, with an auto-reply to every enquiry" is worth more because it solves something.
8. **Plan the next step before you finish the first.** Open `client-value-ladder.md` and note the 2 systems this client is most likely to need next (CRM, lead qualification bot, follow-up automation). Mention one of them at handover: "Next month, if you want, every enquiry from this site can go straight into a tracker and get a reply in 60 seconds."

## 4. Testing
Ask yourself these after writing any pitch or offer:
- **"If I delete every tech word (AI, website, code, design), does my message still make sense?"** If yes, you're selling a problem. If the message is empty, you're selling the wrench.
- **"Could the owner explain to their partner, in one sentence, what they get?"** ("He's fixing it so people can actually book us from their phone.")
- **"Is there a number in it?"** (bookings, calls, hours, stars, seconds of load time).
- **"Do I know what I'll offer this client next?"**
- Real-world signal: over your next 20 messages, reply rate and the price you close at should beat your old "I build websites" messages. Track both in your sheet.

## 5. How this exact example was applied
Worked case: a local driving school (an example prospect type, details made up for practice).

**Audit (10 minutes):**
- Site exists but is from 2017, not mobile-friendly. PageSpeed mobile score: 31/100.
- No "Book a lesson" button - you have to find a phone number in the footer.
- Google "driving lessons [town]" - they're on page 2. Google Maps: 4.8 stars from 60 reviews (great reputation, hidden behind a bad site).
- Bucket: **C (not converting)** + **D (not visible)**.

**BEFORE (tech-first message):**
> Hi! I'm a web developer and I build modern websites using AI. I can make you a new website for only $200. Let me know if you're interested!

**AFTER (problem-first message):**
> Hi Sarah - I was looking for driving lessons in [town] and found you on Maps: 4.8 stars from 60 reviews, which is better than everyone above you. But on my phone your site took about 9 seconds to load and I couldn't find a way to book - just a number in the footer. Most people searching on a phone leave before then, so you're probably losing students who already want you.
> I fix exactly this for local businesses: a fast page with a one-tap "Book a lesson" button, and every enquiry gets an instant reply so nobody goes cold while you're in the car teaching.
> Want me to send a 2-minute video showing what I found?

**What changed:** the pitch names her real problem (losing students who already chose her), respects her time (she's in a car all day - the instant reply saves her chasing), and plants the next system.

**The ladder after the website** (from `client-value-ladder.md`):
1. Website with booking button (the entry point).
2. An **n8n** workflow on your self-hosted instance (flow.titanstudy.com): **Webhook** node receives the site form → **Google Sheets** node logs the lead (simple CRM) → **Gmail** node sends an instant "Thanks, here are our prices and free slots" reply → **Telegram** node pings Sarah's phone.
3. Later: a lead-qualification step (an **OpenAI** or **Anthropic** node that reads the enquiry and tags it "ready to book" / "just asking price"), reminder messages before lessons, review-request message after a student passes.

One $300 website became a client paying monthly for systems - because you understood the business, not because your code was special.

## 6. How YOU would apply it
- **In my last 5 outreach messages, how many led with a problem the owner actually has, and how many led with what I make?**
- **For my current niche, which of the 4 buckets (no presence / weak site / not converting / not visible) is most common - and can I make that my headline offer?**
- **Can I say, in money or hours, what the problem costs the owner each month?**
- **For each client or prospect, what are the next two systems they'll need after the website, and when will I mention them?**
- **Am I lowering my price because of AI fear, or because my offer genuinely has no result attached?**

**When this is the wrong tool:** Don't use problem-first selling to cover up that you can't deliver - if you can't build a fast, working site yet, practise first. Don't invent problems for a business whose site already works and is easy to find; you'll lose trust. And if you're getting zero replies because you only send 5 messages a week, the fix is more volume, not better wording. Finally, if a client truly just wants a cheap brochure page and nothing more, it's fine to sell that quickly at a fair market price - just don't build your whole agency on it.

## 7. When you want to... stop being scared that AI makes your website skill worthless
Step 1. Remember: business owners *can* do lots of jobs themselves (cleaning, accounts, websites). They pay others because their time is better spent running the business.
Step 2. So don't sell "a website". Find out what's going wrong for the business: nobody can find them, their site is old, or visitors leave without buying.
Step 3. Say that problem back to them in plain words, with a rough number: "You're probably losing about X customers a month."
Step 4. Offer to fix *that problem*. The website is just how you fix it.
Step 5. Charge for the result, not the number of pages.
Step 6. Once they trust you, offer the next useful thing: a list that tracks every customer, automatic replies, automatic reminders.
Step 7. Keep doing this. You stop being "the website kid" and become "the person who fixes our business problems with tech" - and nobody's AI builder can replace that.
