# HOW-TO - Find the leaking step in your client outreach and fix it

Applying *Its not a mystery, just numbers* to **your AI-Automation agency outreach (landing your first paying client)**.

## 1. What problem this solves
**Are you facing this?** You've been sending cold emails or DMs to businesses for a few weeks, offering AI automations (the kind you already build in n8n for TitanStudy). Nobody has paid you yet. It feels random. You keep rewriting your email, switching niches (types of business you target), or watching more videos, hoping something "clicks." You honestly can't say whether the problem is *who* you're emailing, *what* you're saying, or *how* you're asking.

This lesson is the fix when: you are actually doing outreach, but you don't know **which step** is failing. Counting turns the vague feeling "it's not working" into a precise sentence like "my open rate is fine, my reply rate is 0.5% - my offer is the problem."

This is **not** the fix when: you haven't sent anything yet (then the fix is simply to start sending), or when you have no service you can deliver (then build one demo first - e.g. a lead-reply bot in n8n - before chasing numbers).

## 2. Before you start
- **A tracker:** Google Sheets - https://sheets.google.com (free, Google account), or just the offline tool in this folder: `build/index.html` (open it in any browser, no internet needed).
- **Your outreach tool:** whatever you already send from (Gmail - https://mail.google.com). If you want open-tracking, a free tier of a cold email tool works, but it's **optional** - replies and calls are the numbers that matter most.
- **Lead sources (free):** Google Maps - https://maps.google.com (search "dentist near me", copy names/sites), and local events on Meetup - https://www.meetup.com and Eventbrite - https://www.eventbrite.com.
- **Optional automation:** your self-hosted n8n at https://flow.titanstudy.com to log outreach automatically.
- **Cost:** no money, no API key, no server required. The tracker template is `build/outreach-funnel-tracker.csv` - import it into Google Sheets.

## 3. Step-by-step
1. **Write down your funnel stages** (the steps a stranger walks through to become a client). Use these five: **Leads contacted → Opened → Replied → Call booked → Closed (paid)**.
2. **Fill in last 2-4 weeks from memory and your Sent folder.** Count emails sent, replies (any real human reply, even "no thanks"), calls booked, clients closed. If you can't count opens, leave it blank.
3. **Compute each conversion rate** (the % of people who move from one step to the next): opened ÷ contacted, replied ÷ opened, call ÷ replied, closed ÷ call. The `build/index.html` tool does this for you.
4. **Check your sample size first.** If you've contacted fewer than ~100 leads, your #1 job is **more reps**, not rewriting. Small numbers lie.
5. **Compare each rate to the rough rule-of-thumb benchmarks** (these are ballpark cold-outreach figures, not laws): opens ~40%+, replies ~3-5% of contacted, calls ~30-50% of positive replies, closes ~10-25% of calls.
6. **Pick the ONE worst step** and use the matching question from the lesson:
   - Few leads → *Am I finding enough good leads?*
   - Low opens → *Is it the subject line (or am I landing in spam)?*
   - Opens but no replies → *Is it the copy, the offer, or how I frame it?*
   - Replies but no calls → *Am I trying to close on first contact instead of asking for a 15-minute chat?*
   - Calls but no closes → *How do they react? Can I hold a real conversation? Is my offer simple?*
7. **Change ONE thing** for that step only (new subject line, shorter offer, a softer ask). Write down what you changed and the date.
8. **Send another batch of 50-100**, then recount. Better → keep it. Same or worse → try a different change.
9. **Add offline reps:** write a 10-second pitch (`build/funnel-diagnosis-checklist.md` has a template) and book one local business meetup this month. Log in-person conversations as leads too.
10. **Repeat weekly.** Every Sunday: update numbers, find the worst step, change one thing.

## 4. Testing
Ask yourself: **"Can I name my weakest funnel step as a number, and what I changed about it this week?"** If you can say "replies are 0.8% of 120 sends, so this week I cut my email from 180 to 70 words and changed the offer to a free 15-minute audit" - you did it right. If your answer is "I think my emails are kind of bad" - you're still guessing. A second check: next week's number for that step should move. If it doesn't, that's still data - you just learned that change wasn't the fix.

## 5. How this exact example was applied
**Project:** your agency outreach offering an "AI missed-call/lead-reply assistant" to local dental clinics (a demo you can build in n8n using a **Webhook** node → **OpenAI** (or Anthropic) chat node → **Gmail** node to auto-reply to website enquiries in under a minute).

**Before (3 weeks, no tracking, gut feeling "nobody wants AI"):** reconstructing from the Gmail Sent folder gave:

| Stage | Count | Rate |
|---|---|---|
| Leads contacted | 80 | - |
| Opened | ~44 (from tracker pixel) | 55% |
| Replied | 1 | 2.3% of opens |
| Call booked | 0 | - |
| Closed | 0 | - |

Diagnosis: opens are fine (subject line works), **replies are the leak**. The email was this:

> *Subject: AI for your clinic*
> *Hi, I run an AI automation agency. We build custom AI agents, chatbots, workflow automations, CRM integrations and voice agents using n8n, OpenAI and more. Would you be open to a call this week to discuss how we can transform your business?*

Problems found with the lesson's questions: jargon-heavy (n8n, CRM - the owner doesn't care), no specific pain, too many things offered (complexity), and a big ask ("call to transform your business") on first contact.

**After (one change: the copy + offer, same lead list type, same subject line):**

> *Subject: AI for your clinic*
> *Hi Dr. Patel - I tried your website contact form on Tuesday evening and got no reply until Wednesday afternoon. Most patients book whoever answers first. I set up a small assistant that replies to every enquiry within 60 seconds, 24/7, and offers booking times. Want me to send a 1-minute video of it working on a clinic like yours?*

Next 100 sends: 52% opens, **6 replies (6% of contacted)**, 3 asked for the video, 2 booked calls. The whole funnel moved because only the leaking step was fixed. To stop counting by hand, an n8n workflow on flow.titanstudy.com logs it: **Schedule Trigger** (every Sunday) → **Gmail** node ("Get Many" messages, label `outreach-sent` and `outreach-replied`) → **Code** node (count each) → **Google Sheets** node ("Append Row" to the funnel tracker).

## 6. How YOU would apply it
1. How many businesses did I actually contact in the last 14 days - a real number, not "a lot"?
2. Of those, how many gave me a real human reply, and how many became a call?
3. Which ONE step has the worst rate, and what is the one change I'll test this week?
4. Could a busy shop owner understand my offer in one sentence with zero tech words?
5. If I met a business owner at a café tomorrow, what exactly would I say in 10 seconds?

**When this is the wrong tool:** when you have almost no data yet (under ~50 contacts) - then numbers are noise and the only right move is more reps; when you have nothing deliverable to sell (build one working demo first); when a deal is a single big, relationship-heavy client where one conversation matters more than volume; and in your trading bots, where "just do more reps" is dangerous - more trades on a losing strategy only loses money faster. This lesson is about outreach volume, not about increasing risk.

## 7. When you want to... figure out why nobody is buying from you yet
1. Count how many businesses you messaged.
2. Count how many wrote back, how many agreed to talk, and how many paid.
3. Divide each number by the one before it to get a percentage.
4. Find the smallest percentage - that's where people are dropping out.
5. Change just one thing about that step (who you message, the subject, the message, or what you ask for).
6. Message another 50-100 businesses.
7. Count again. If it got better, keep the change. If not, try something else.
8. Meanwhile, practise a 10-second "what I do" line and go meet business owners in person.
9. Do this every week. Being nervous is normal - keep going anyway.
