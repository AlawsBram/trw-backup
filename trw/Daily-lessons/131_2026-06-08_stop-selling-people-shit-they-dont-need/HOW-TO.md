# HOW-TO - Qualify leads before you pitch them

Applying *Stop Selling People Shit They Don't Need* to **your AI-Automation agency outreach (selling AI systems to local businesses, delivered with your n8n at flow.titanstudy.com)**.

## 1. What problem this solves
**Are you facing this?** You scraped 200 plumbers (or dentists, or roofers), sent them all the same "I'll build you an AI chatbot" message, and got silence - or worse, you closed one, built the thing, and a month later they say "this isn't doing anything for us" and want their money back. You're busy, but nothing sticks. No testimonials, no referrals, no repeat work.

This lesson fixes that by adding a **qualifying step** (checking whether a business really has the problem before you pitch) between "found a lead" and "sent an offer". You talk to fewer people, but the ones you sell to get results, stay, and refer.

**It IS the fix when:** your close rate is low, clients churn (leave) or ask for refunds, or you can't explain in one sentence what each client's problem costs them.
**It is NOT the fix when:** you have zero leads at all (that's a volume/lead-gen problem - go send more outreach first), or your offer itself doesn't work (then fix delivery before selling anything).

## 2. Before you start
- **Nothing paid. No API key. No server.**
- The scorer in this folder: open `build/index.html` in any web browser (double-click it). It works offline.
- The checklist: `build/qualify-or-walk-checklist.md` - print it or keep it open during calls.
- The scripts: `build/discovery-and-walk-away-scripts.md` - the exact questions and the "this isn't for you" wording.
- Somewhere to log leads: a free Google Sheet (https://sheets.google.com) or Notion (https://www.notion.so). Optional later: your self-hosted n8n at https://flow.titanstudy.com to auto-sort leads.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you run on every lead.

1. **Write down your offer as a problem, not a product.** Not "AI receptionist" but "you're losing jobs because calls go unanswered while you're on site." If you can't write the problem, you can't qualify for it.
2. **List the 3 signs a business HAS that problem.** For the plumber example: (a) they're a 1-3 person crew so nobody's at the desk, (b) reviews mention "couldn't reach them" / "never called back", (c) no online booking or after-hours answer.
3. **Pre-qualify before outreach.** Check each lead against those signs using public info (Google reviews, their website, calling them once at 6 pm). Only leads with at least 2 of 3 signs get the message. The rest go into a "not now" list - don't pitch them.
4. **Open the conversation with questions, not a pitch.** Use the discovery questions in `build/discovery-and-walk-away-scripts.md`. Your goal is to find the wound: what's broken, how often, and what it costs.
5. **Put a number on it - in their words.** "So roughly 10 missed calls a week, maybe 3 of those were real jobs, at about £250 a job - that's around £750 a week walking away?" If they agree with the number, it's real. If they shrug, it isn't.
6. **Score them.** Put the answers into `build/index.html`. It gives GO HARD, NURTURE (check back later), or WALK AWAY.
7. **Act on the score honestly.**
   - GO HARD: show them the cost clearly, then your fix. Don't force - just show.
   - NURTURE: "Doesn't sound like this is the priority right now - mind if I check in in 2 months?"
   - WALK AWAY: say it out loud: "Honestly, you don't need this right now." Then leave a door open.
8. **Track the right numbers.** Each week log: leads contacted, % qualified, closes, and 30-day results for clients. Celebrate referrals and retention, not just closes.

## 4. Testing
Ask yourself, for each deal you closed this week:
- **"Can I say, in one sentence with a number in it, what was broken and what it cost them?"** If yes, it was a real sale.
- **"If they'd never bought, would they actually have felt it?"** If no, you sold a nice-to-have.
- **"Did I tell at least one person this week that they didn't need it?"** If you never walk away, you aren't qualifying - you're just pitching.

Good signs over 4-8 weeks: fewer pitches, higher close rate on the pitches you do make, zero refunds, clients sending you results screenshots, and at least one referral.

## 5. How this exact example was applied
**Situation:** the student's agency is selling a "missed-call text-back + AI booking" system to plumbers, built in n8n on flow.titanstudy.com.

**BEFORE (selling to everyone):**
- Scraped 150 plumbers from Google Maps, sent every one: *"Hey, I build AI automations for plumbers - want a free demo of an AI chatbot for your website?"*
- 2 replies. Closed 1: a 12-person company with a full-time office manager who already answers every call. Built the system. It fired twice in a month. Client asked for a refund. No testimonial.

**AFTER (qualify, then go hard only where it makes sense):**
1. Pre-qualify: kept only plumbers with 1-3 staff, reviews mentioning "didn't answer" / "never rang back", and no after-hours answer when called at 6:30 pm. 150 leads became 34.
2. New message to those 34: *"Hi Dave - I called you at 6:30 yesterday and got voicemail, and two of your Google reviews mention not being able to get through. Rough guess: how many calls a week do you think you miss while you're under a sink?"* (A question about their problem, not a pitch.)
3. Discovery on a call: Dave says ~12 missed calls a week, maybe a third are real jobs, average job £220. Student repeats it back: "So about £880 a week possibly going to whoever picks up first?" Dave: "Yeah, that's probably right, it's annoying."
4. Scorer says **GO HARD**. Student shows the fix: in n8n, a **Webhook** node receives the missed-call event from the phone provider (e.g. Twilio's call-status webhook), an **IF** node checks `CallStatus = no-answer`, a **Twilio** node sends "Sorry I missed you - what's the job? Book here: <link>", and a **Google Sheets** node logs each lead so Dave sees how many jobs it saved.
5. A different lead, Sarah's 10-person firm with a receptionist, scored **WALK AWAY**. Student said: "Honestly, you're already catching your calls - you don't need this. If you ever want help with quote follow-ups, I'm around." Sarah later referred a one-man plumber friend.

**Result:** fewer pitches (34 vs 150), more closes from them, a client who could literally count the saved jobs in the Google Sheet, and a referral that came from walking away.

## 6. How YOU would apply it
- **Which of my current leads have I never actually asked what's broken?**
- **For my last client: can I name the problem and its cost in one sentence with a number?** If not, did they really need it?
- **What are the 2-3 public signs that a business has the problem my offer fixes - and am I checking for them before I message?**
- **When did I last say "you don't need this right now"?** If never, am I qualifying at all?
- **Am I judging myself by close rate, or by client results and referrals?**

**When this is the wrong tool: if you have almost no leads, heavy qualifying will just make you send nothing - first get volume, then filter. It's also wrong when you're using "they might not need it" as an excuse to avoid the fear of pitching: if the problem and the cost are clear and they agree, stop hesitating and go hard. And it can't save a weak offer - if your system doesn't actually fix the problem, qualifying better only finds better people to disappoint.**

## 7. When you want to... only sell to people who actually need it
1. Before messaging anyone, write down the one problem you fix.
2. Look for clues the business has that problem (reviews, their website, calling them).
3. Only message the ones with clues. Ask them about the problem - don't pitch yet.
4. Ask how often it happens and what it costs them. Get a rough number and say it back.
5. If the number is big and they agree it hurts, show them your fix clearly.
6. If it's small or they don't care, tell them honestly it's not for them right now, and offer to check back later.
7. Count how happy your customers are and how many friends they send you - not just how many said yes.
