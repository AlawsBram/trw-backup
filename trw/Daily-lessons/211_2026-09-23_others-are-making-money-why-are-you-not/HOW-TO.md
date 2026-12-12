# HOW-TO - Find where your agency sales are breaking and copy people who already got paid
Applying *Others Are Making Money, why are you not* to your AI-Automation agency outreach (selling AI systems and n8n automations to businesses).

## 1. What problem this solves
**Are you facing this?** You've done the lessons. Your n8n at flow.titanstudy.com is full of workflows, and you can build a lead-scraper or an AI chatbot. But you've had zero paid clients for weeks. Each day you tweak a workflow, watch another lesson or rewrite your offer, and you still haven't sent much outreach. Meanwhile other students post $300 and $1,000 sales in the wins channel.

**This is the fix when** you have the skills but no money is coming in, and you can't say clearly *why*. The method gives you numbers that show the exact broken step, plus real answers from people who already got past it.

**This is not the fix when** you truly can't deliver what you sell yet (for example, you promised a client a workflow you've never built). In that case, finish one working demo first. It's also not the fix if you're getting sales and want to grow faster. That's a scaling problem, not a "why am I not making money" problem.

## 2. Before you start
- **The TRW AI-Automation campus**, especially the **wins channel** (where students post their sales) and the chats where you can DM other students. You already have access.
- **A place to count your numbers.** Use the free tool in this folder, `build/index.html` (open it in any browser, no internet needed), or a free Google Sheet at https://sheets.google.com.
- **The DM template** in `build/win-interview-dm.md`.
- **It needs no money, no API key and no server.** All it costs is about 1 hour today and 15 minutes a day after that.

## 3. Step-by-step
1. **Write the goal in one line.** For example: "Close one paid AI-automation client at $100 or more within 30 days." Stick it above your desk. Ask yourself whether each task you do moves you toward this line.
2. **Finish-or-kill pass.** List every half-built project (workflows, demos, the website, an offer doc). Next to each one, write **FINISH** (it's needed to sell, so finish it within 2 days) or **PARK** (it's nice-to-have, so stop touching it). Most projects should be marked PARK.
3. **Count your last 14 days honestly.** Write down: businesses contacted, replies, calls booked, calls done, offers or proposals sent, and sales closed. Put the numbers into `build/index.html`.
4. **Find the bottleneck.** The tool shows the step where the most people drop off. The usual patterns:
   - **Very few contacted** (under 50): the bottleneck is volume. You're avoiding outreach.
   - **Lots contacted but almost no replies**: the problem is your message or your target list.
   - **Replies but no calls**: your follow-up and your call-to-action (the exact thing you ask them to do next) are weak.
   - **Calls but no sales**: your offer, price or way of talking on calls needs work.
5. **Ask "what am I avoiding?"** Write one honest sentence, for example: "I'm avoiding cold DMs because rejection feels bad, so I keep 'improving' my workflow instead."
6. **Interview 3 winners.** Go to the wins channel and pick 3 recent wins that look like what you sell, ideally ones from the last 2 weeks. DM each student using `build/win-interview-dm.md`. Keep it short and specific, and thank them.
7. **Steal one change.** When the answers come in, write down the one thing they do that you don't. Maybe it's "they contacted 200 people, not 20", or "they sold a simple $150 automation, not a $2,000 system". Change only that one thing in your process.
8. **Run 7 days and re-count.** Keep doing the bottleneck step every day, for example 30 new contacts a day. After a week, put the new numbers into the tool. Has the bottleneck moved further down the funnel? If so, it's working.

## 4. Testing
For an idea lesson, the test is a set of honest checks:
- **Can you name your bottleneck as a number?** For example: "I sent 22 messages and got 1 reply." Vague answers like "I need to learn more" mean you skipped step 3.
- **Did at least one winner reply,** and did you change something specific because of it?
- **After 7 days, did the weak number go up?** For example, contacts went from 22 to 180, or the reply rate went from 2% to 6%.
- **The key question:** *"If I keep doing what I did this week, will I have a paying client in 30 days?"* If you can't honestly say yes, look at the bottleneck again.

## 5. How this exact example was applied
**Project:** the student's AI-Automation agency. The offer is a done-for-you n8n automation for local businesses, built and hosted at flow.titanstudy.com. A typical one is a **missed-call text-back plus lead capture** workflow (a **Webhook** node takes the form or call event, an **OpenAI** node writes a reply, a **Twilio** node sends the SMS, and a **Google Sheets** node logs the lead).

**Before (what most stuck students look like):**
- In 3 weeks, they built 5 workflows and polished the TitanStudy landing page. They watched about 20 lessons.
- Outreach over the last 14 days: **18 businesses contacted, 1 reply, 0 calls, 0 sales.**
- Their own explanation: "My Twilio node keeps failing on the test number, so I need to fix that before I sell." That's a *technical* excuse.

**Running the method:**
- The bottleneck tool showed the biggest drop at **"Contacted"**. 18 contacts in 14 days is about 1.3 a day, which is nowhere near enough volume to judge anything else.
- The honest sentence was: "I'm avoiding cold outreach. The Twilio bug is a hiding place."
- They DM'd 3 students from the wins channel. One had sold a **$250 Google Review auto-reply** workflow to a dentist. Their answers: "Found them on Google Maps. Contacted about 120 local businesses by email and Instagram before the first yes. Sold the simplest thing, not my best workflow."
- The one change they copied: **volume plus a simpler offer.** They parked 4 of the 5 workflows and kept only the missed-call text-back. They used an n8n lead-gen flow (**Schedule Trigger**, then an **HTTP Request** node to a Google Maps scraper, then a **Google Sheets** node) to build a list of 300 local dentists and plumbers.

**After (7 days later):**
- **210 contacted, 9 replies (4.3%), 3 calls booked, 2 calls done, 1 offer sent, 0 sales yet.**
- The bottleneck has **moved** from "contacted" to "offer to sale" (the tool's verdict for these numbers). That's progress. The next week focuses on call scripts and the offer, the next learning curve.
- The Twilio bug got fixed in 40 minutes once a real prospect asked for a demo. It really was just a learning curve.

## 6. How YOU would apply it
- How many businesses did I actually contact in the last 14 days? Write the real number, not the one you wish it was.
- Which project am I polishing that no client has asked for?
- Which "technical problem" am I using as a reason not to send outreach today?
- Who are 3 people in the wins channel who sold something similar to my offer, and have I messaged them yet?
- Would I take a $100 job this week? If not, why not?

**When this is the wrong tool:** Don't use this if you can't yet deliver anything. If you have no single working automation to show, build one simple demo first (1 to 3 days, max). It's also the wrong fix when you're already closing deals and need systems to deliver faster, or when a real outside problem is blocking you (school exams, no internet, a legal or age limit on taking payments) and needs solving directly. And don't treat winners' answers as a copy-paste script. Their market, country or offer might be different from yours. Take the pattern (volume, a simple offer, persistence) rather than their exact words.

## 7. When you want to... figure out why you're not making money yet
1. Write down one goal: "Get one paying client this month."
2. Look at everything you're working on. Keep only what helps you get that client. Pause the rest.
3. Count what you did in the last two weeks: how many businesses you messaged, how many replied, how many talked with you, and how many paid.
4. Find the number that's tiny. That's where you're stuck.
5. Admit to yourself which part you've been dodging. It's usually messaging strangers.
6. Message three students who just posted a sale. Ask what they sold, how they found the client, how many people they messaged, and how many tries it took.
7. Copy the one thing they do differently.
8. Do it every day for a week, then count again. If the tiny number has grown, keep going. If not, ask more people.
