# HOW-TO - Stop building ahead and sell a prototype first
Applying "Don't Rush To Solve Problems You Don't Have Yet" to your AI-Automation agency (selling AI systems to businesses, prototyped on your self-hosted n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You've watched the awareness lessons and now you have ten tabs open: voice agents, RAG chatbots (a bot that answers from a company's own documents), CRM syncs, multi-client n8n setups, Docker scaling for flow.titanstudy.com. You're spending your evenings learning how to install things - but you haven't sent a single outreach message this week, and no business has told you what they'd pay for. You feel busy, but no money is coming in, and you keep feeling "not ready" to contact anyone.

**This is the fix when:** you are building or learning something advanced and you can't name the specific client who asked for it.

**This is NOT the fix when:** a client has already paid or signed and you genuinely need to learn the advanced part to deliver - then go deep, that's exactly the right time. It's also not an excuse to skip the basics: you still need your first working AI system (stage 1) before you can prototype anything.

## 2. Before you start
- **Pen and paper, or a notes app** - free. This is mostly a thinking method.
- **The checklist in this lesson's `build/problem-gate.md`** - free, use it today.
- **Your n8n** at flow.titanstudy.com (already self-hosted, so no extra cost). If you didn't have it: n8n Cloud free trial at https://n8n.io or self-host free with https://docs.n8n.io/hosting/.
- **Loom** (free screen recorder for demo videos): https://www.loom.com - to show your prototype to prospects without a live call.
- **TRW support channels / captains / community** - for when you're stuck on the current step.
- **Money: none. API key: only the one your prototype already uses** (e.g. an OpenAI or Anthropic key inside n8n). **New server: none** - do NOT buy one until a client needs it.

## 3. Step-by-step
1. **Locate yourself.** Write the course stages in order: (1) first AI system, (2) AI awareness, (3) niche + industry research, (4) prototype, (5) outreach, (6) sales, (7) advanced implementation. Circle the one you're honestly in. "Honestly" = the earliest stage you haven't finished.
2. **List everything you're currently learning or building.** Every tutorial, every half-built workflow, every tool you're "looking into".
3. **Run each item through the Problem Gate** (in `build/problem-gate.md`): *Who asked for this? Which stage does it belong to? Do I need it to finish my current stage?* If no named person asked AND it belongs to a later stage, it goes in the **Parking Lot** (a list of later ideas - written down, not deleted, not worked on).
4. **Write the one-line target.** "I help **[niche]** fix **[pain point]** with **[simple AI system]**." If you can't fill the brackets, you're in stage 2 or 3 - go finish that, not the build.
5. **Build the smallest prototype that shows the result.** Rule of thumb: one afternoon, 3-6 n8n nodes, fake/sample data is fine. It must *show the outcome*, not handle every edge case.
6. **Record a 2-minute Loom** of the prototype working and send it in outreach to 10-20 businesses in your niche.
7. **Log every reply in one sheet**: yes / no / question, and the exact words of their feedback. Rejections count as data.
8. **Refine the prototype only on what real people said.** Change it, send again.
9. **Sell.** Once someone agrees to pay, write down exactly what *they* need.
10. **Now open the Parking Lot** and only pull out the items that this specific client needs. Learn and build those properly. Everything else stays parked.
11. **When stuck at any step:** write the specific question ("my Webhook node returns 404 when..." not "n8n is confusing") and post it in the support channel. Then get back to the current step.

## 4. Testing
Ask yourself these and answer out loud:
- **"Can I name the real person or business who asked for what I'm working on today?"** If yes, you're doing it right. If no, it's a problem you don't have yet.
- **"Did I contact at least one prospect this week?"** If you're past stage 4 and the answer is no, you're hiding in building.
- **"Is my prototype shown to anyone yet?"** A prototype nobody has seen is just a slow product.
- **"Is my Parking Lot getting longer while my outreach log also grows?"** That's healthy - it means you're noticing ideas but not chasing them.

## 5. How this exact example was applied
**Niche picked:** small local tutoring centres (you already understand tutoring from running TitanStudy, so the pain is real to you).
**Pain point:** parents enquire by web form or email in the evening, the centre owner replies the next day, and the parent has already booked a competitor.

**Before (rushing to unowned problems):**
The plan was a "full AI front desk for tutoring centres": a voice agent answering phone calls, a RAG chatbot trained on each centre's timetable PDFs, two-way Google Calendar booking, a CRM sync to HubSpot, payment links through Stripe, and a multi-client setup on flow.titanstudy.com with separate credentials per centre - plus researching moving n8n to queue mode (n8n's mode for running lots of workflows at once with Redis and worker servers) "in case it gets busy". Estimated time: 4-6 weeks. Clients talked to: zero.

**Problem Gate result:** voice agent, RAG, HubSpot, Stripe, multi-client setup, queue mode -> all **Parking Lot** (stage 7, nobody asked). Only one thing passes: "show a parent getting a helpful reply within 1 minute."

**After (the prototype, built in one afternoon on flow.titanstudy.com):**
1. **n8n Form Trigger** node - a simple "Ask about tutoring" form: parent name, email, child's year group, subject, question.
2. **Code** node (or **Set** node) - holds a short fake fact sheet for "Demo Tutoring Centre": subjects, price per hour, open slots, address.
3. **AI Agent** node (or **OpenAI** / **Anthropic Chat Model** node) with this prompt:
   > You are the friendly front desk of {{centre_name}}. A parent has asked: "{{question}}" about {{subject}} for a child in {{year_group}}. Using ONLY these facts: {{fact_sheet}}, write a warm reply under 120 words. Answer the question, suggest one free trial slot from the facts, and end by asking them to reply YES to book it. If the facts don't answer the question, say the owner will reply personally by tomorrow - never invent prices or times.
4. **Gmail** node - sends the reply to the parent's email and BCCs the owner.

Then: a 2-minute Loom showing the form being filled and the email landing in under a minute, sent to 15 tutoring centres. Imagine two replies come back (these are examples of the kind of feedback to expect, not real quotes yet): "most of our enquiries come on WhatsApp, not email" and "I'd want to approve the message before it's sent". Comments like these - not your guesses - decide the next version: swap Gmail for a WhatsApp node later, and add an approval step (e.g. a **Send and Wait for Response** / approval email to the owner) before sending. The voice agent and HubSpot stay parked until a paying centre asks for them.

**What changed:** 4-6 weeks of building for nobody -> one afternoon of prototype, real conversations this week, and a build list written by the customer.

## 6. How YOU would apply it
- What am I learning or building right now, and **who exactly asked for it**?
- Which course stage am I *honestly* in - and what's the one thing left to finish it?
- If I had to send a demo to 10 businesses tomorrow, what's the smallest thing I could build tonight that shows the result?
- What feedback (including "no") have I collected so far, and did I actually change anything because of it?
- What specific thing don't I understand in my current stage - and have I asked the captains/community about it yet?

**When this is the wrong tool: when a client has already said yes (or paid) and the advanced part is what you must deliver - then stop prototyping and learn it properly. Also when the "future problem" is a safety basic that's cheap now and painful later: back up your n8n workflows, keep API keys out of shared screenshots, and don't send real client data through a test setup. And it's not a reason to skip stage 1: you still need one real working AI system so you're not prototyping blind. For your own trading bots, the rule flips on risk: never run real money on an untested "prototype" - test with paper trades first.**

## 7. When you want to... stop wasting time building things nobody asked for
Step 1. Write down what you're working on right now.
Step 2. Next to each item, write the name of the person who asked for it. If there's no name, move it to a "later" list.
Step 3. Pick one type of business and one problem they complain about.
Step 4. Make the smallest, quickest demo that shows that problem being fixed. An afternoon, not a month.
Step 5. Show the demo to real businesses. Write down exactly what they say, good and bad.
Step 6. Change the demo based on what they said. Show it again.
Step 7. When someone agrees to pay, build the full proper version for them - only the parts they need.
Step 8. Stuck? Write your exact question and ask the community. Then go back to the step you were on.
