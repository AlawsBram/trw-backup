# HOW-TO - Stop arguing with doubters and let a results log talk for you

Applying *Dont Listen to What Others Say* to your AI-Automation agency (client outreach and selling AI systems to businesses).

## 1. What problem this solves
**Are you facing this?** You tell friends or family you're starting an AI-automation agency and they say things like "you're too young", "nobody pays for that", "AI agencies are a scam", or they just laugh. Then you catch yourself spending evenings defending the idea, rewriting your plan to please them, or putting off outreach because you half-believe them. Even worse, that doubt leaks into your cold messages: they start with apologies ("I know I'm new, but...") instead of proof.

**This IS the fix when:** the doubt comes from people who have never run a business, never bought automation, and aren't your customers. Their opinion costs you energy and gives you nothing.

**This is NOT the fix when:** the "criticism" is a prospect saying no for a real reason, a client complaining that your workflow broke, your reply-rate numbers being bad, or someone who already runs a successful agency telling you what's wrong. That is **signal** (useful information). Ignoring it isn't confidence, it's just being stubborn.

## 2. Before you start
- **A results log.** Use the ready-made `build/results-log.csv`. Open it in Google Sheets (https://sheets.google.com, free) or any spreadsheet app.
- **The criticism filter.** `build/criticism-filter.md`, a 30-second checklist for "is this noise or signal?"
- **The proof-first outreach template.** `build/proof-first-outreach.md`.
- **Your n8n instance** at flow.titanstudy.com, only so you can screenshot or record a workflow you already built as proof. You don't need anything new.
- **Cost:** no money, no API key, no server beyond what you already have.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes plus one habit.

1. **Write your "why" (2 minutes).** At the top of the results log, write one line: who you're doing this for and what number would mean you won (for example "first 3 paying clients by March"). This is what you reread when doubt hits.
2. **Run the criticism filter on the last week (10 minutes).** List every opinion about your agency that got in your head. For each, ask the 3 filter questions in `build/criticism-filter.md`: *Have they done it? Are they paying or about to pay? Is it a fact I can check?* Three "no"s means **noise**: write "noise" next to it and drop it. Any "yes" means **signal**: write the one action it implies.
3. **Go quiet (ongoing).** Stop posting plans, stop explaining yourself in group chats, stop debating. If someone asks, give a one-line answer ("building automations for local businesses, going well") and change the subject. Every minute you save goes to step 4.
4. **Stack one result per day (ongoing).** A result is something with a **date and a number**: 20 outreach messages sent, 1 reply, 1 demo workflow finished, 1 call booked, one client workflow that saved 3 hours a week. Add a row to `results-log.csv` every day, even small ones.
5. **Turn doubt into fuel (in the moment).** When someone talks down on you, don't reply. Do one extra unit of work that day (10 more outreach messages, or one more node fixed) and log it with the note "fuel".
6. **Let the work talk (weekly).** Once a week, pick your best row from the log and put it in your outreach as proof, using `build/proof-first-outreach.md`. Results go where buyers see them, not where doubters argue.

## 4. Testing
Ask yourself these at the end of each week:
- "If a doubter asked me tomorrow 'so has it worked?', could I answer with **a number from my log** instead of an argument?" If yes, you did it right.
- "Did I spend more time this week **doing** the work than **talking** about it?" Compare log rows with how many times you explained or defended your plans.
- "Did I accidentally ignore **signal**?" Check that every prospect objection and every broken client workflow got an action, not a shrug.
- Good sign after 2 to 4 weeks: your log has 10+ dated rows and your cold messages open with a result, not an apology.

## 5. How this exact example was applied
**The situation:** you want to sell an "AI lead follow-up" automation to local tutoring centres and small businesses. People around you say no one will take a teenager seriously.

**Before (letting others steer):**
- Evenings spent arguing in a group chat about whether AI agencies are real.
- Cold message to a tutoring centre: *"Hi, I know I'm pretty young and just starting out, but I've been learning AI automation and I think maybe I could help your business if you're interested?"* It apologises, has no proof, and gives no reason to reply.

**After (quiet work, results talk):**
- You already run real automations on flow.titanstudy.com for TitanStudy. You screen-record one: a **Webhook** node catches a new enquiry from the titanstudy.com contact form, an **OpenAI** (or **Basic LLM Chain**) node drafts a personal reply using your AI tutor prompt, a **Gmail** node sends it, and a **Google Sheets** node logs the lead. That recording is your proof. You build it quietly and don't announce it.
- Results log rows like: `2026-12-08 | demo | Lead follow-up workflow live on TitanStudy | replies sent in under 2 min instead of next day`. Only log numbers you actually measured from your own n8n executions list.
- Cold message: *"Hi Sarah, I run the automations behind titanstudy.com. When a parent enquires, they get a personal reply in under 2 minutes, automatically. Here's a 40-second video of it working: [link]. Want me to set up the same thing for [Centre name]? Happy to show you on a 10-minute call."*
- The doubters get a smile and silence. The prospect gets proof.

## 6. How YOU would apply it
1. Whose opinion changed what I did on my agency this week, and have they ever bought or sold an automation?
2. What's the one result from my own n8n workflows I could show a prospect right now, with a real number?
3. Where am I spending energy convincing people (family, friends, online) that I could spend sending 10 more outreach messages?
4. Does my outreach message lead with **proof** or with an **apology**?
5. Which piece of criticism this month was actually **signal** (a lost deal's reason, a client complaint, a mentor's advice) that I need to act on, not ignore?

**When this is the wrong tool: when the "others" are your customers, your data, or people who've already done what you're attempting. If three prospects say the price is too high, if your reply rate is 0% after 200 messages, or if a client says the workflow keeps failing, that isn't hate to turn into fuel. It's the most valuable feedback you'll get, so change something. Also don't use "stay quiet" to hide from accountability: telling a mentor or study partner your weekly numbers is not "listening to haters", it's how you stay honest.**

## 7. When you want to... stop letting people's opinions slow you down (plain-English version)
1. Write down why you're doing this and what "winning" looks like.
2. When someone says something negative, ask: have they done this, are they paying me, is it a fact? If none of those, ignore it.
3. If it *is* from someone who knows, or from a customer, or it's a real number, take it seriously and fix something.
4. Stop arguing and explaining. Use that time to do the work.
5. Every day, write down one thing you got done, with a date and a number.
6. When you want people to believe in you, show them the list or a video of the thing working, not a speech.
7. When someone doubts you, do a bit extra that day. That's the comeback.
