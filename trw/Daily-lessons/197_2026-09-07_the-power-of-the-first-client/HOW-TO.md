# HOW-TO - Land and learn from your first agency client

One line: Applying *The Power Of The First Client* to your AI-Automation agency (selling AI systems to local businesses, with the prototype running on your self-hosted n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You've been "building the agency" for weeks: tweaking your n8n workflows, redoing your offer doc, rewriting your outreach message, researching prices, adding one more feature to your demo. But you have **zero paying clients**, and every decision (price, what to include, what to say on calls) is still a guess. You keep thinking "once it's perfect, I'll start reaching out."

This lesson is the fix when:
- you have a working (even rough) automation that solves **one** real problem, and
- you're delaying outreach because it doesn't feel "complete" yet.

This is **not** the fix when:
- you have **nothing** that works at all - build the smallest working prototype first (a day or two, not weeks);
- you **already have clients** and your problem is delivery quality or scaling - then the lesson to apply is about systems and processes, not "go get client one";
- the prototype doesn't solve a problem anyone actually feels - no amount of selling fixes that; pick a different problem.

## 2. Before you start
All free. **No money, no API key, no new server needed** for the method itself.
- A notes place to log what clients say: **Google Sheets** (https://sheets.google.com) or **Notion** (https://www.notion.so) - free.
- The ready-made logging sheet and scripts in this lesson's `build/` folder (see `build/first-client-playbook.md` and `build/first-client-log.csv`).
- Your existing **n8n** at flow.titanstudy.com to host the prototype demo (already running - nothing new to pay for).
- A way to reach businesses: email (Gmail, free), Instagram/Facebook DMs, or walking in. **Google Maps** (https://maps.google.com) to find local businesses.
- Optional for the demo: an **OpenAI API key** (https://platform.openai.com) if your prototype uses an AI reply step - costs a few cents in testing. If you don't want to pay anything, demo the workflow with a fixed template reply instead.
- A free **Loom** (https://www.loom.com) account to record a 2-minute demo video of the prototype.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method you run.

1. **Pick ONE problem.** Write one sentence: "I help [type of business] stop [painful thing] by [simple automation]." If your sentence has "and" in it more than once, cut it down.
2. **Freeze the prototype.** Strip your workflow down to the part that fixes that one problem. Write a "NOT in version 1" list for everything else (booking, CRM, dashboards, SMS...). Those become future upsells, not reasons to wait.
3. **Write down your assumptions.** Open `build/first-client-log.csv` (or copy it into Google Sheets). In Part B of `build/first-client-playbook.md`, write what you *think* about price, objections, what they care about. You'll compare these to reality later.
4. **Start conversations today.** Message 10-20 businesses in your niche. Goal of each message: a **10-15 minute call**, not a sale. Use the outreach template in the playbook.
5. **On every call, capture the real data** (this is the whole point of the lesson): their questions before buying, their objections, what they care about / don't, and their **exact words** for the problem. Type them into the log straight after the call.
6. **Sell the prototype** at a small, clear price with a clear scope ("set-up + 30 days of support"). Don't add features on the call to win the deal - write them on the "later" list.
7. **Deliver and keep a delivery log.** Each day you work on it, write: what took longer than expected, what was easier, what created the most value, what new problems you spotted.
8. **Close the loop at the end.** Ask for (a) a testimonial, (b) one or two referrals, (c) whether they'd like help with the next problem you spotted (upsell). Scripts are in the playbook.
9. **Rewrite your offer.** Compare your step-3 assumptions with your step-5 and step-7 notes. Update your price, your one-sentence offer, and your outreach message using the client's own words. That's "offer v2" - better *because* of client one.

## 4. Testing
Ask yourself these questions. If you can answer "yes" with proof, you did it right:
- **Did I talk to real businesses this week?** (Count the calls. Zero = you're still in the "perfecting" trap.)
- **Is my log filled with things a client actually said**, in their own words - not my own guesses?
- **Can I name at least one assumption that turned out wrong?** If every guess was "right", you probably weren't listening, or you haven't talked to enough people.
- **Did my offer/outreach message change after client one?** If it's word-for-word the same, you didn't use what you learned.
- **Did I ask for the testimonial, referrals and next project?** Yes/no - no in-between.

Good result: a log with 5+ real quotes, at least 2 wrong assumptions crossed out, and an "offer v2" sentence that sounds like the client talking, not like you.

## 5. How this exact example was applied
**Niche:** small local tutoring centres (you know this world from running TitanStudy, so you understand their problem fast).

**Before (the "perfect offer" trap):**
- Weeks spent building an "AI front desk" in n8n: website chat bot, auto-booking into Google Calendar, SMS reminders, payment links, a CRM, a weekly report email, and a parent FAQ bot.
- Price guessed at £1,500 because "it does a lot".
- Zero outreach sent because "the booking part still breaks sometimes."

**The cut-down prototype (one problem):** *"Every parent enquiry from your website gets a friendly, personal reply within 2 minutes, even at 10pm, and is logged in a sheet so nobody slips through."*

The workflow on flow.titanstudy.com uses real n8n nodes:
1. **Webhook** node (`POST /enquiry`) - receives the contact form (parent name, email, child's year group, subject, message).
2. **OpenAI** node (*Message a model*, e.g. `gpt-4o-mini`) with this prompt:
   > You are the friendly front desk of {{centre_name}}, a tutoring centre. A parent has written: "{{message}}". Their child is in {{year_group}} and needs help with {{subject}}. Write a warm reply of under 90 words: thank them by first name, show you understood their worry in one sentence, say a tutor will call within one working day, and offer a free 20-minute assessment. No prices. Sign off as "The {{centre_name}} team".
3. **Gmail** node (*Send a message*) - sends that reply to the parent.
4. **Google Sheets** node (*Append row*) - logs time, parent, subject, and "replied: yes" so the owner sees every lead.

Everything else (booking, SMS, CRM, reports) went on the **"NOT in version 1"** list.

**What client one would teach you (the lesson's point - fill this in from the real calls):** the kind of thing you typically discover is that owners ask *"Will it sound like a robot?"* before buying (so your demo should show a real reply), that their worry is *"we lose parents to the centre down the road because we reply the next day"* (now that exact sentence goes into your outreach), and that the job that "should take 2 hours" actually took a day because their website form was built in Wix and needed a different connection. You also spot the next pain - no-show assessments - which becomes the SMS-reminder upsell.

**After:**
- Offer v1 sold at a small set-up fee + monthly support, delivered in under a week.
- Testimonial: *"We now reply to every parent in minutes - two enquiries we'd have missed booked in the first week."* (example wording to aim for)
- Offer v2 outreach line rewritten in the client's own words: *"Are parents booking with another centre because you replied the next day?"*
- Upsell lined up: assessment reminder texts.

## 6. How YOU would apply it
- **What am I still "perfecting" that is really just a way to avoid sending messages?**
- **If I had to sell tomorrow, what's the ONE problem my current n8n workflow already solves well enough for someone to pay?**
- **Which of my beliefs about price and objections has a real business owner actually confirmed - and which are guesses?**
- **When my first client finishes, do I have the testimonial, referral and upsell questions ready, or will I just send an invoice and disappear?**
- **What did my last sales conversation teach me that I haven't yet put into my offer or outreach?**

**When this is the wrong tool: if your prototype doesn't actually work or doesn't solve a problem anyone feels, "just get a client" will burn your reputation in that niche - fix the core first. It's also the wrong tool for things where a half-built version can hurt someone, like your Polymarket/crypto trading bots handling other people's money: there, test thoroughly before anyone relies on it. And if you already have several clients, your bottleneck is delivery and systems, not getting client one.**

## 7. When you want to... stop polishing and actually start getting paid and learning
Plain English, no jargon:

1. **Step 1:** Choose one annoying problem a type of small business has, that your automation already fixes.
2. **Step 2:** Stop adding extra bits. Write the extras on a "maybe later" list.
3. **Step 3:** Write down what you *think* a business will say and pay, so you can check it later.
4. **Step 4:** Message real businesses and ask for a short chat. Aim for a chat, not a sale.
5. **Step 5:** On every chat, write down what they ask, why they hesitate, and the exact words they use for their problem.
6. **Step 6:** Sell the simple version for a fair, small price.
7. **Step 7:** While doing the work, note what was harder or easier than you expected and any other problems you notice.
8. **Step 8:** When you finish, ask: "Can I quote you?", "Who else do you know who has this problem?", and "Want help with the next thing I noticed?"
9. **Step 9:** Use everything you wrote down to improve your offer and your messages. Then do it again with client two.
