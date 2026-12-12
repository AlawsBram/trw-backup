# HOW-TO - Diagnose a client's real problem before you let AI build anything

Applying *The Difference Between An Entrepenuer & Freelancer* to your AI-Automation agency (client outreach and selling AI systems to businesses).

## 1. What problem this solves
**Are you facing this?** You find a local business, open Claude and type "what AI automations could I sell to a dental clinic?". You get a list of ten generic ideas (chatbot, review requests, appointment reminders), you build a demo of one, send it in your outreach… and the owner ignores you or says "we're fine, thanks". Or you get on a call, the owner says "we need a chatbot", you build exactly that, and three weeks later they're unhappy because nothing actually changed.

In both cases you were sitting in the **freelancer seat**: either AI picked the problem, or the client did, and you just solved whatever you were handed. This guide moves you into the **entrepreneur seat**: you find and name the real, costly broken thing in the business, *then* you hand it to AI and n8n to solve.

**This is the fix when:** your outreach feels generic, your demos don't land, you don't know what to pitch, or clients ask for "AI" without a clear reason.
**This is not the fix when:** the problem is already sharply named and agreed (e.g. a paying client gave you a precise spec) - then just build. It also won't fix a weak offer price or bad delivery skills; it fixes *what* you build, not *how well*.

## 2. Before you start
- **A notes doc or the worksheet in `build/problem-identifier.md`** (in this folder). Free.
- **A prospect** - one real business you can research or talk to. Google Maps (https://maps.google.com) and their website/reviews are enough.
- **Claude** (https://claude.ai, free tier works) - but only for step 6, *after* you've named the problem.
- **Your self-hosted n8n** at flow.titanstudy.com - only for the build at the end.
- **No money, no API key, no server** needed for the identification part. The build afterwards may need an API key (e.g. Twilio or Anthropic) depending on what you build.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes. Do them in order and don't open AI until step 6.

1. **Collect the chaos.** Spend 15 minutes gathering raw facts about the business: Google reviews (especially 1-3 stars), their website contact flow, how fast they reply to a DM or email you send, opening hours, what the call/booking process looks like. Write facts, not opinions. Also, if you get a call, ask: "Walk me through what happens from the moment a new customer finds you to the moment they pay."
2. **Circle the pain points.** Go through your facts and mark every spot where something leaks: a missed call, a slow reply, a manual copy-paste, a no-show, a complaint that repeats.
3. **Turn feelings into facts.** For each circled spot, kill the vague words ("busy", "messy", "slow"). Ask: *how often? how many? how much does it cost?* "Reviews mention phone never answered" becomes "4 of the last 20 reviews say nobody picked up the phone."
4. **Ask "worth solving?"** Rank the pain points by money or customers lost. Throw away anything that, if fixed, changes nothing for the owner's wallet or time.
5. **Write the one clean sentence.** For the top one, fill in: *"[Who] loses [what, how much] because [specific broken step], [how often]."* If you can't fill every blank, go back to step 1 for more facts. A solution word (chatbot, AI, automation) is **not allowed** in this sentence.
6. **Now hand it to the freelancer (AI).** Paste your sentence into the brief template in `build/problem-identifier.md` and give it to Claude: "Here is the problem. Propose 2-3 ways to solve it with n8n, pick the simplest, and list the nodes." AI is now solving *your* problem, fast and cheap.
7. **Use the sentence in your outreach.** Your first line to the owner is the problem sentence, not the tool. "Looks like calls after 6pm go unanswered - 4 recent reviews mention it" beats "I build AI chatbots".

## 4. Testing
Ask yourself these, and only move on if every answer is "yes":
- Can I say the problem in **one sentence** without the words "AI", "chatbot" or "automation"?
- Does the sentence have a **number** in it (how often, how many, how much)?
- If I read the sentence to the owner, would they nod and say "yeah, that's annoying" - because it's their pain, not mine?
- Did **I** write the sentence before I opened Claude? (If AI wrote it, you flipped the roles.)
- If I fixed this one thing, could I point to a before/after number in a month?

A good result: the owner replies to your outreach with "how would that work?" instead of silence.

## 5. How this exact example was applied
**Prospect:** a local driving school found on Google Maps. *(Illustrative example - the facts below show the kind of evidence to collect; swap in what you actually find for your own prospect.)*

**Before (freelancer seat):** prompt to Claude - *"What AI automations can I sell a driving school?"* Claude suggested a website chatbot, lesson reminder SMS and a social media content generator. Outreach sent: *"Hi, I build AI chatbots for driving schools, want a demo?"* No reply.

**Identification (entrepreneur seat):**
- Chaos collected: website says "call to book", no online form. Phone line open 9-5. Called at 6:30pm - voicemail, no callback until next day at 2pm. Reviews: 3 of the last 15 say "hard to get hold of", one says "booked with someone else in the end".
- Feeling killed: "hard to reach" → "calls after 5pm go to voicemail and get called back ~20 hours later."
- Worth solving: a learner usually books a block of lessons, so one lost learner is a lot of money; evenings are exactly when working learners call.
- **The one clean sentence:** *"The driving school loses new learners who call after 5pm, because those calls hit voicemail and nobody replies until the next afternoon - reviews suggest this happens several times a week."*

**Handed to the freelancer (AI + n8n):** Claude was given the sentence plus the brief template and asked for the simplest fix. Result, built on flow.titanstudy.com:
- **Webhook** node - receives Twilio's "missed call" status callback (Twilio Programmable Voice, call status `no-answer`/`busy`).
- **IF** node - only continue when the call is outside 9:00-17:00.
- **Twilio** node (Send SMS) - texts the caller within one minute: "Sorry we missed you! Reply with your name and the days you're free and we'll lock in your first lesson."
- **Google Sheets** node (Append Row) - logs number, time, and status so the owner sees every rescued lead next morning.

**After:** outreach first line became *"Called you at 6:30pm yesterday - straight to voicemail, and 3 of your recent reviews say the same. I can make every missed evening call get a text back in 60 seconds."* That's a message about *their* lost money, with the fix as the second sentence. You can measure it: number of after-hours missed calls that turned into bookings.

## 6. How YOU would apply it
- For the last prospect I pitched, could I say their problem in one sentence with a number in it - or did I just pitch the tool I like building?
- Am I opening Claude with "what should I…" prompts? Which one could I rewrite so I state the problem first?
- What evidence (reviews, a test call, a test enquiry, their booking page) can I collect in 15 minutes *before* I decide what to build?
- When a client says "we need X", have I asked "what goes wrong today that X would stop?"
- For my own TitanStudy or trading bots: what is the one broken, costly thing I could name right now, instead of adding another feature?

**When this is the wrong tool:** when the problem is already precisely named and agreed with a paying client, more "diagnosing" is just stalling - build it. It is also wrong when you're truly learning a skill from zero (e.g. your first n8n workflow); there, follow tutorials and solve given problems on purpose, because you need freelancer reps before you can spot problems well. And it's not an excuse to never use AI for research - AI can help you *gather* facts (summarise 100 reviews), but the final "this is the problem" sentence must be yours.

## 7. When you want to... figure out what's really wrong before building something
Step 1. Pick one business (or one of your own projects).
Step 2. Look at it for 15 minutes and write down what actually happens - bad reviews, slow replies, things done by hand.
Step 3. Circle the things that lose money, customers or time.
Step 4. Swap vague words like "slow" for real numbers: how often, how many.
Step 5. Pick the worst one and write it as one simple sentence, without saying what tool will fix it.
Step 6. Only now ask AI: "Here is the problem - what's the simplest way to fix it?"
Step 7. Tell the business owner the problem sentence first, and the fix second.
