# HOW-TO - Turn your agency into a "build it, get paid" specialist offer

Applying *Why I'd Never Teach Paid Advertising* to your AI-Automation agency (client outreach, lead-gen, and selling AI systems built on your self-hosted n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You've been doing outreach for your AI-Automation agency, but the replies are "what exactly do you do?" or silence. Your pitch says something like "AI solutions, chatbots, automations, marketing, ads", so nobody knows what you're selling. Or a prospect said "sure, just take a cut of whatever extra sales it brings", and now your pay depends on their sales team, their prices and luck. You're also tempted to run Facebook or Google ads to find clients, but you have about £0 to spend.

**This is the fix when:**
- your offer is vague or "full-service"
- your pay depends on results you don't control
- you want to buy ads before you've won a single client for free

**This is NOT the fix when:**
- you already have a sharp, paid, repeatable offer and the real problem is **volume** (you need more outreach, not a new offer)
- your outreach is sharp but nobody opens it (that's a deliverability or copy problem)

## 2. Before you start
Everything here is **free**. You need **no money, no API key and no server**.
- **A doc or notes app** to write your offer on. Google Docs (https://docs.google.com) is fine.
- **A free AI chat** for pain-point research: ChatGPT (https://chatgpt.com) or Claude (https://claude.ai).
- **Reddit** (https://www.reddit.com) and Google, to read real business owners complaining.
- **A free Google Sheet** (https://sheets.google.com) to log the pain points you find.
- Optional: your existing n8n at flow.titanstudy.com, to build a small demo of the offer (n8n docs: https://docs.n8n.io).
- The two files in `build/`: `offer-filter-scorecard.md` and `specialist-offer-template.md`.

## 3. Step-by-step
1. **Write down every service you currently offer or mention.** Copy it word for word from your bio, website, DM script and email signature.
2. **Run each one through the "money in" test** (`build/offer-filter-scorecard.md`). For each service, ask: *Do I get paid when I deliver, or only if outside factors go right?* Cross out anything paid on commission, % of revenue or "pay on results". Also cross out anything you haven't actually built and been paid for yourself.
3. **Pick ONE industry** you can reach for free. Local service businesses are a good start (dentists, gyms, driving schools, tutoring centres). You already understand tutoring from TitanStudy, which is an unfair advantage.
4. **Map their whole "end-to-end" customer process** in 5-7 boxes, the way Pope maps paid advertising. Example: get noticed → enquiry comes in → reply → book → show up → pay → review or referral.
5. **Find the most painful box.** Ask AI ("What are the top 5 operational complaints of UK driving-school owners? Quote typical phrases they use"). Then check with real people: search Reddit for things like `"missed calls" dentist`, and ask 3-5 owners in your outreach, "What's the most annoying part of handling new enquiries?" Log every quote in your Sheet. The box with the most quotes wins.
6. **Design one deliverable that fixes ONLY that box.** It must be something you **build and hand over**, e.g. "an n8n system that replies to every new enquiry in under 60 seconds and books it into your calendar".
7. **Price it as a fixed fee for the build**, with 50% upfront and 50% on delivery. You can add a fixed monthly fee for maintenance. Never "% of extra bookings".
8. **Fill in `build/specialist-offer-template.md`**: one-sentence offer, the pain, the deliverable, the price, the timeline, and "what you get even if…".
9. **Rewrite your bio, DM and cold email** so they say only this one offer. Delete the rest.
10. **Get clients with free methods only**: cold email, DMs, Loom (https://www.loom.com) video demos, and local walk-ins. Set a rule that you won't spend money on ads until you have at least 3 paying clients **and** can put in about $1,000 for a real test.
11. **After each job, write a 5-line "what I learned" note** (what the client loved, what broke, what you'd change). This is your "I still walk away with experience" bank.

## 4. Testing
Ask yourself these and answer honestly:
- **The stranger test:** could a stranger repeat back what you sell, to whom, and for how much after reading your bio once? If not, it's still too broad.
- **The "it flopped" test:** if the client's sales go down next month for reasons that have nothing to do with you, do you still get paid in full? It must be **yes**.
- **The proof test:** can you show at least 5 real quotes or conversations proving this pain exists? Your opinion doesn't count.
- **The capability test:** have you actually built this thing at least once (even as a demo on flow.titanstudy.com)?
- **The cost test:** did you get your last 10 leads without spending money?

If you can say yes to all five, you've applied the lesson. In practice, sharper offers usually get more replies that ask "how much?" and fewer that ask "what is this?".

## 5. How this exact example was applied
**Before** (a typical vague agency pitch):
> "Hi! We're an AI & digital marketing agency. We do chatbots, automations, websites, SEO and paid ads. We can work on a performance basis: you pay us 15% of the extra revenue we bring in. Interested?"

Problems with this pitch: it lists five services (generalist), it gets paid on results that depend on the client's sales (no guaranteed money in), and it offers ads, which you've never run with a real budget.

**Thinking passes:**
- **Industry:** private tutoring centres (you already know the world from TitanStudy).
- **End-to-end process:** parent finds centre → sends enquiry (website form, WhatsApp, missed call) → centre replies → trial lesson booked → trial happens → parent signs up → monthly payment.
- **Pain research:** you ask AI and read owner forums. The repeated complaint is **"parents enquire in the evening when we're teaching, and by the time we reply next day they've booked someone else."** That's the box: **reply and booking speed**.
- **Deliverable** (built on n8n at flow.titanstudy.com):
  - **Webhook** node receives the website form (or a **Gmail Trigger** catches enquiry emails).
  - **AI Agent** node (or the **OpenAI** node) writes a warm, personalised reply using a fixed prompt: *"You are the friendly admin for {Centre}. Reply to this parent's enquiry in under 80 words. Confirm the subject and year group, and offer the trial-lesson booking link {link}. Never invent prices."*
  - **Gmail** node (or a **Twilio** node for SMS) sends the reply within 60 seconds.
  - **Google Sheets** node logs the lead, and an **IF** + **Wait** node sends one friendly follow-up after 24 hours if no booking has happened.
- **Price:** fixed £___ build fee (50% upfront), live in 7 days, with optional £___/month maintenance. No percentage of sign-ups.

**After:**
> "Hi {Name}, quick one. Most tutoring centres lose parents who enquire in the evening while you're teaching, because they've booked elsewhere by morning. I build a system that replies to every enquiry in under 60 seconds, sounds like you, and sends them your trial-lesson booking link. It's a fixed price, set up in 7 days, and you keep it. Want a 2-minute video of it working on a demo centre?"

It's one pain, one build and a fixed price. You get paid when it's live, whether or not they sign up more students. Every build teaches you which reply wording gets the most bookings, which makes the next pitch stronger.

## 6. How YOU would apply it
- Which of my current offers only pays me **if something outside my control** goes right, and how do I turn it into a fixed-fee deliverable?
- If I had to delete every service but one tomorrow, **which one would I keep**, and is it the one tied to the **biggest pain** in my niche?
- What are **five real quotes** from business owners that prove this pain exists? Where did I get them?
- Am I about to spend money (ads, tools, courses) to skip a free method I **haven't really pushed yet**?
- After my last client job, what did I **learn** that I can put in my next pitch?

**When this is the wrong tool:** Don't use this when you already have a proven, fixed-fee specialist offer and the problem is simply too little outreach. Then you need volume and consistency, not another rethink. It's also not a rule against paid ads forever. If you (or TitanStudy) have a real budget of $1,000+ to test with, a product that already sells through free channels, and you'll run the ads yourself rather than as a pay-on-results service, a paid test can make sense. And if a client insists on a performance bonus, that's fine **on top of** a fixed fee, never **instead of** one.

## 7. When you want to... sell something people actually understand, and always get paid for it
1. Write down everything you say you can do for businesses.
2. Cross out anything where you only get paid "if it works out" for them.
3. Cross out anything you've never actually done yourself.
4. Pick one type of business you can easily message for free.
5. List the steps their customers go through, from first noticing them to paying.
6. Ask AI and real owners which step annoys them most. Write down what they say.
7. Make one thing that fixes just that step.
8. Charge a set price for making it: half before you start, half when it's done.
9. Tell people about it with free messages and short videos, not paid ads.
10. After every job, write down what you learned so the next one goes better.
