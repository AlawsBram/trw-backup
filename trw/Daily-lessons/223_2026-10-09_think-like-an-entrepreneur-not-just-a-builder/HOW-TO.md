# HOW-TO - Find a client's costly problem before you build anything

Applying *Think Like an Entrepreneur, Not Just a Builder* to **your AI-Automation agency outreach** (finding and selling AI systems to local businesses). The worked example targets **local tutoring centres**, a niche you already understand from running TitanStudy.

---

## 1. What problem this solves

**Are you facing this?**
- You built a nice n8n workflow on flow.titanstudy.com, say an "AI quiz generator" or an "AI chatbot", and now you're DMing businesses asking "do you want this?" Mostly you hear nothing back, or "not interested".
- Your outreach messages talk about *your tool* ("I build AI automations…") because you don't actually know what's hurting the business.
- When a prospect asks "how much would this save me?", you have no number.
- You keep chasing the newest tool or YouTube system, rebuilding your offer every few weeks.

**This IS the fix when** you're picking a niche, writing outreach, or deciding what to build for a client. The lesson flips the order: research a business, find a problem with a price tag, *then* design the system.

**This is NOT the fix when**:
- A client has already told you exactly what they want, signed off on it and paid. Then you just build it well.
- You're learning a tool for practice (for example, testing a new n8n node). Building just to learn is fine. Just don't confuse it with having an offer.
- The lesson also says product-first is a valid strategy in general. It's just not the one this bootcamp trains, and not the one this guide covers.

---

## 2. Before you start

All of this is **free**. No API key, no server and no money needed for the research itself.

| What | Why | Link |
|---|---|---|
| Google Maps | Find real local businesses in your niche, and read their reviews (reviews are the best free source of complaints) | https://maps.google.com |
| Google Sheets | Your research log and scorecard (or just use the CSV in `build/`) | https://sheets.google.com |
| The business's own website, Facebook and Instagram pages | See how they handle enquiries, bookings and FAQs | (their own pages) |
| Trustpilot / Google reviews | Pattern-hunting in complaints | https://www.trustpilot.com |
| The blueprint and scorecard in this lesson's `build/` folder | The step-by-step research plan and the problem-cost scoring sheet | `build/opportunity-research-blueprint.md`, `build/problem-scorecard.csv` |

Optional, and only at the very last stage: your self-hosted n8n at **flow.titanstudy.com**, for when you finally build the solution. If that solution uses an AI model, *that's* when you'll need an API key (for example OpenAI, https://platform.openai.com). Not before.

---

## 3. Step-by-step

This is an IDEA lesson, so the "steps" are **thinking passes**. Do them in order and don't skip ahead to building.

1. **Pick the client type first, not the tool.** Write one line: "I'm researching ___ (type of business) in ___ (area)." Choose something you understand. *Don't* write "businesses that need chatbots". That's starting from the tool.
2. **List 10 real businesses** of that type from Google Maps into the sheet (name, website, phone, number of reviews, rating).
3. **Understand how they make money.** For each one, write down how a customer finds them, how they enquire, how they book, and how they pay. This is the **customer journey** (every step a customer goes through). You're mapping it from the outside.
4. **Hunt for evidence of pain.** Read their 1-3 star reviews, and also the good reviews that mention "eventually", "finally", "took a while" or "hard to reach". Look at the website: is there online booking? Are FAQs answered? How long did it take them to reply to an enquiry? (Send a real, polite enquiry and time the reply if you want.) Copy the exact quotes into the sheet. **No evidence = no problem yet.**
5. **Connect the dots.** Scan all 10 rows. Which complaint shows up at 3 or more businesses? That repeated complaint is a **pattern**, and a pattern is a likely opportunity.
6. **Put a price tag on it.** For the top pattern, estimate the monthly cost with simple maths: *(how often it happens) × (what each one loses)*. Write down every guess you made as an **assumption**, so you know what to ask the owner about.
7. **Answer the 4 lesson questions** in the scorecard for that problem: Need? Willing to pay? Exact problem? Cost per month? Score each 1-5.
8. **Talk to the owner before you build.** Write outreach about *their* problem, not your tool. On the call, check your assumptions: "Is this actually happening? Roughly how many a week? What do you do about it now?"
9. **Only now design the solution.** It's probably an automation, but pick whatever fixes the confirmed problem most simply. Sometimes that's a booking link, not AI.
10. **Build last.** Open n8n on flow.titanstudy.com only once the problem, its cost and the owner's interest are written down.

---

## 4. Testing

There's nothing to "run". You check your *thinking*. Ask yourself:

> **"If a business owner asked me 'Why should I pay you?', could I answer with THEIR problem and THEIR number, backed by evidence I collected, without mentioning a single tool?"**

Good answer: *"You lose about 6 trial-lesson enquiries a month because messages after 6pm don't get a reply until the next day. That's roughly £1,000 a month in lost students. I found this in 4 of your reviews and when I timed your reply myself."*

Bad answer: *"I build AI chatbots with n8n and GPT, they're really powerful."* If that's what you've got, go back to step 4.

Extra checks:
- Does every number in your scorecard have either a source or the label "ASSUMPTION"?
- Could you have written this research **without** ChatGPT doing the thinking? (Using it to tidy up notes is fine.)
- Did the solution come *after* the problem in your notes, not before?

---

## 5. How this exact example was applied

**Project:** your AI-Automation agency outreach. **Niche picked:** local tutoring centres. You know this world from running TitanStudy, so you can spot problems faster than an outsider can.

> Honesty note: the businesses and numbers below are a *worked illustration* of the method, not real research results. Your own numbers come from doing steps 2-7 yourself.

### BEFORE (builder-first)
You had already built an n8n workflow on flow.titanstudy.com: **Webhook → OpenAI node ("generate 10 quiz questions on {topic}") → Google Docs node**, basically TitanStudy's quiz generator. You planned to sell it to tutoring centres with this message:

> "Hi! I build AI automations. I made a tool that generates quizzes automatically with AI. Would your tutoring centre be interested? Happy to show you a demo."

Problems: it's about *you*, it assumes they need quizzes (most tutors already have worksheets), there's no cost number, and there's no evidence. Expected reply rate: close to zero.

### AFTER (entrepreneur-first)
1. **Client type:** "Independent tutoring centres in [your city]." 10 listed from Google Maps.
2. **Journey mapped:** a parent finds them on Google → fills in the contact form or sends a WhatsApp → waits for a reply → books a free trial lesson → signs up for weekly lessons.
3. **Evidence found** (illustration):
   - 4 of the 10 had reviews like *"took 3 days to hear back"* or *"had to call twice to book the trial"*.
   - 7 of the 10 had no online booking for trial lessons, only a contact form.
   - A test enquiry sent at 7:30pm on a Tuesday got its first reply at 11:00am on Thursday.
   - Nobody complained about worksheets or quizzes at all. **The quiz-generator idea was an assumption with no evidence behind it.**
4. **Pattern:** *slow replies to new-parent enquiries, especially in the evenings when parents actually have time to ask.*
5. **Price tag** (with assumptions marked):
   - ~30 enquiries a month (ASSUMPTION, to check on the call)
   - ~20% go cold because of slow replies, which is 6 lost families a month (ASSUMPTION)
   - each family pays ~£40/week × ~4 weeks = £160/month, and stays ~6 months, so each family is worth ~£960
   - **6 × £960 ≈ £5,760 of lifetime revenue lost every month.** Even if the real figure is a quarter of that, it's still ~£1,400.
6. **Scorecard:** Need 4/5 (evidence in reviews and the test) · Pay 4/5 (worth far more than a few hundred £) · Problem clarity 5/5 · Cost 4/5 (estimate, still to confirm).
7. **New outreach message:**
   > "Hi [Name], I was looking at tutoring centres in [city] and noticed a couple of your reviews mention waiting a few days to hear back about a trial lesson. I sent an enquiry on Tuesday evening myself and heard back Thursday, so I can see how busy it gets. Most parents enquire in the evenings. Roughly how many new enquiries do you get a week? I've got an idea for replying to every one within 2 minutes, even at 9pm, but I'd like to understand how you handle them now first."
8. **Only now, the solution** (after the owner confirms the problem), built on flow.titanstudy.com:
   - **Webhook** node (their website contact form posts here) or **WhatsApp Business Cloud** trigger
   - **OpenAI** node: writes a short, friendly reply using the centre's real subjects, prices and the trial-lesson link. Uses the same kind of system prompt you already write for TitanStudy's AI tutor, restricted to facts the centre has given you.
   - **Send Email (Gmail)** / **WhatsApp Business Cloud** node: sends the reply with a **Cal.com** or **Calendly** booking link for the free trial
   - **Google Sheets** node: logs every enquiry, reply time and whether a trial got booked, so you can *prove* the result with numbers next month
   - **Wait** node + **IF** node: if there's no booking after 24h, send one follow-up

Notice what happened: the quiz generator you'd already built turned out to be the wrong product. The research found a different, more valuable problem, and the solution came out of the research.

---

## 6. How YOU would apply it

Ask yourself about your own work:

1. **"What am I currently trying to sell, and did a real business tell me they had that problem, or did I assume it?"**
2. **"Can I name the problem in the client's words and put a monthly £ number on it, with every guess marked as an assumption?"**
3. **"Where did my last idea come from: a YouTube video or new tool, or a pattern I found in at least 3 businesses?"**
4. **"Did I do the research myself, or did I ask AI for 'automation ideas for X' and call that research?"**
5. **"If every AI tool I use disappeared tomorrow, would my understanding of this niche still be worth something?"** It should be. That's the leverage the lesson is talking about.

**When this is the wrong tool: when the client has already defined and paid for a specific build (then just deliver it well); when you're building purely to learn a tool and aren't trying to sell it; when you're working on your own Polymarket or crypto bots, where *you* are the only "customer" and the question is "does this make money in a backtest?", not "what does a client need?"; and when you're stuck in endless research to avoid ever talking to an owner. The blueprint ends at a conversation, so after about 10 businesses, pick the strongest pattern and reach out.**

---

## 7. When you want to... make money helping a business, without wasting time building stuff nobody wants

**Step 1.** Pick one kind of business you understand (for example, tutoring centres).
**Step 2.** Write down 10 real ones near you.
**Step 3.** Read their bad reviews and check their websites. Write down exactly what customers complain about.
**Step 4.** Find the complaint that shows up again and again. That's your target.
**Step 5.** Work out roughly how much money that problem loses them each month. Write down which numbers are guesses.
**Step 6.** Message the owner about *their* problem, not about your tool. Ask if you've got it right.
**Step 7.** Only after they say "yes, that's a real problem", build the simplest thing that fixes it.
**Step 8.** Keep track of the result in numbers so you can show it worked.
