# HOW-TO - Swap "one more lesson" for real outreach reps
Applying **Stop Fooling Yourself** to **your AI-Automation agency client outreach (lead finder + cold messages)**.

## 1. What problem this solves
**Are you facing this?** You've watched the lead-finder lessons and the outreach lessons, your notes doc is long, and you've sent close to zero messages to real businesses. Every evening you open "just one more" video because it feels like progress. Or you sent 15 messages, nobody answered, and now you're "waiting" by binge-watching section 5 (the advanced lessons).

**This is the fix when** you already know your next step and keep avoiding it. Avoiding things looks like learning, tweaking, "researching", or reorganising your Notion.

**This is NOT the fix when** you really don't know how to do the next step. Say you've never built a lead finder and have no idea what n8n is. Then a lesson *is* the right next action. Watch exactly the one you need, and go back to doing straight after.

## 2. Before you start
All free. **No money, no API key, no server needed** for the method itself.
- A timer, like your phone or https://pomofocus.io
- A Google Sheet for your outreach log: https://sheets.google.com
- The **Learn-or-Act Gate** in this lesson's `build/` folder:
  - `build/learn-or-act-gate.html` opens in any browser, works offline and saves to your browser.
  - `build/learn-or-act-checklist.md` is the same gate on paper.
  - `build/outreach-log-template.csv` gets imported into Google Sheets.
- Optional, only if you're running the lead finder: your self-hosted n8n at https://flow.titanstudy.com. If the lead finder scrapes Google Maps through Apify (https://apify.com, free plan has monthly credits), you need an **Apify API token**, which is free to create.

## 3. Step-by-step
1. **Write down your next real action** in one sentence, with a number in it. "Send 20 cold DMs to dental clinics today" counts. "Get better at outreach" doesn't.
2. **Run the gate** before you open any lesson. Ask: *"Do I already know how to do this action, at least roughly?"*
   - **Yes:** close the course. Go to step 3.
   - **No:** name the *one* exact gap (for example, "I don't know how to put Apify results into Google Sheets in n8n"). Watch only the lesson that fills that gap, set a 30-minute cap, then go to step 3.
3. **Do the reps.** Set a timer for 60 to 90 minutes and only do the action: build the node, send the messages, make the calls. Log every message as one row in the outreach log.
4. **Expect to be ignored. Log it anyway.** No reply is data, not failure.
5. **Use the wait (never "nothing to do").** While you wait for replies, pick one lever from the lesson:
   - **Offer:** make the outcome clearer, for example "I'll make your missed calls get an SMS reply in 60 seconds."
   - **Outreach:** rewrite the first line to be about *them*.
   - **Leads:** add 50 more to the sheet.
   - **Volume:** send more today than yesterday.
   - **Data:** read the log.
6. **Read the data every 3 days.** Work out sent, replies and reply % for each message version. Change one thing at a time.
7. **Let a real problem choose your next lesson.** When someone replies and you don't know what to say, or a call gets booked and you've never run one, *that* is when you go learn, because the world just asked you a question.
8. **Repeat the gate question daily:** *"Do I actually need more information right now, or is it time to act?"*

## 4. Testing
Ask yourself at the end of each day:
- **"How many real-world actions (messages sent, calls made, nodes shipped) did I do today, and how many minutes did I spend consuming content?"** If content minutes went up and actions stayed at zero, you fooled yourself today.
- **"Can I name the real problem that made me watch each lesson I watched?"** If you can't, that lesson was procrastination.
- **"Did my log get new rows today?"** It worked if, after a week, the outreach log has real numbers (for example 100 sent, 4 replies, 1 call) and your lesson list is *shorter* and *more specific* than before.

## 5. How this exact example was applied
**Project:** your AI-automation agency outreach, run from your self-hosted n8n at `flow.titanstudy.com`.

**Before (fooling yourself):**
- You'd watched the lead-finder lesson twice and the outreach lessons three times.
- You'd half-built a workflow and stopped at "I'll finish it after the advanced section".
- You had **0 leads in the sheet and 0 messages sent**.
- Your evenings went: open campus, watch, take notes, feel productive, sleep.

**The gate, run honestly:**
- "Do I know how to build the lead finder?" **Yes, mostly.** The one gap: paging through Apify results. That's one 20-minute lookup, not a course.
- "Do I know how to write a first message?" **Yes.** So no more outreach lessons this week.

**After (acting). The lead finder you actually finish, in n8n:**
1. **Schedule Trigger** node: runs every weekday at 07:00.
2. **HTTP Request** node: `POST https://api.apify.com/v2/acts/compass~crawler-google-places/run-sync-get-dataset-items?token={{$credentials.apifyToken}}`. The body searches `"dentist"` in `"Manchester, UK"` with `maxCrawledPlacesPerSearch: 50`.
3. **Edit Fields (Set)** node: keeps only `title`, `phone`, `website`, `totalScore`, `reviewsCount`.
4. **Filter** node: keeps places that have a website and fewer than 100 reviews. Smaller businesses are more likely to say yes.
5. **Google Sheets** node, *Append or Update Row* (matching on `website`). Writes to the `Leads` tab of your outreach log.

**Then the reps:** 20 personalised messages a day, each one logged as a row (`date, business, channel, message_version, replied, notes`).

**Message before** (written after 5 lessons, never sent):
> "Hi, I run an AI automation agency and we help businesses leverage cutting-edge AI to streamline operations and boost efficiency. Would you be open to a quick chat?"

**Message after** (version B, written *after* 40 sends of version A got 0 replies):
> "Hi Dr Patel, I called your clinic at 6:40pm yesterday and went to voicemail. I build a small system that texts missed callers back within a minute with a booking link, so they don't ring the next dentist on Google. Want me to send a 60-second video of it working?"

**Result you're aiming for:**
- After 7 days: around 140 sent, with real reply % numbers for version A and version B.
- The first reply brings a *new* problem: "how much does it cost?"
- **Now** the pricing / sales-call lesson is worth watching, because the real world asked for it.

## 6. How YOU would apply it
- What is the **one action I already know how to do** that I've been putting off the longest?
- In the last 7 days, **how many minutes did I spend learning versus doing** (messages, calls, shipped nodes)?
- Which lesson I watched this week was answering a **real problem I hit**, and which was just comfort?
- While I'm waiting for replies, which lever am I pulling today: **offer, outreach, leads, volume or data**?
- What does my outreach log **actually say** about which message works, and have I changed anything because of it?

**When this is the wrong tool: if you truly don't know the next step (you've never built anything in n8n, or you have no idea what to offer), go learn the specific missing piece first. Charging ahead blind just burns leads. It's also the wrong tool when your "action" is risky: don't "just send it" on a live Polymarket trading bot with real money or a TitanStudy change that could break the site for students. Test those properly first. Finally, it's not a reason to skip rest. Burning out is not the same as taking action.**

## 7. When you want to... stop watching videos and actually get clients
1. **Step 1:** Write down the one thing you should be doing, with a number. Example: "Message 20 businesses today."
2. **Step 2:** Ask: "Do I already know how to do this?" If yes, close all videos.
3. **Step 3:** If no, find the one short video that teaches that one missing piece. Watch it, then stop.
4. **Step 4:** Set a timer and do the thing. Write down every message you send in a sheet.
5. **Step 5:** Most people won't answer. That's normal. Change the message a little and send more.
6. **Step 6:** While you wait, don't sit around. Find more businesses, make your offer clearer, or send more.
7. **Step 7:** Every few days, count how many people answered. Keep the message that works better.
8. **Step 8:** When someone answers and you don't know what to do next, *that's* the moment to go learn. Then go back to step 1.
