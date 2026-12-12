# HOW-TO - Run a 10-minute AAR after every sales call

Applying **The Importance Of An AAR** to **your AI-Automation agency sales calls** (selling n8n automations to local businesses).

## 1. What problem this solves
**Are you facing this?** You've done 10, 15, 20 discovery calls (first sales calls where you learn about the business) with business owners - a dentist, a gym, a roofing company - pitching them an automation like "missed-call text-back" or "auto lead follow-up" built on your n8n server. Some say "send me something", some ghost you, almost nobody pays. After each call you think "he just wasn't the right fit" or "that went okay I guess", and the next call goes the same way. You feel busy, but your close rate (how many calls turn into paying clients) isn't moving.

**This is the fix when:** you're getting calls, but they keep ending the same disappointing way and you can't say exactly why.

**This is NOT the fix when:** you're not getting calls at all (that's an outreach/lead-gen problem - fix your messages first), or your offer is something nobody needs (that's an offer problem - an AAR will just keep telling you "they didn't care"). You also need at least a few calls to review; one call is a story, ten calls are data.

## 2. Before you start
- **Something to write in.** Any of these, all free:
  - The AAR tool in this lesson: open `build/index.html` in your browser (works offline, saves on your computer).
  - Or the plain template `build/AAR-template.md` copied into Google Docs (https://docs.google.com) or Notion (https://www.notion.so).
- **Optional but powerful: a recording of the call.** Google Meet (https://meet.google.com) or Zoom free (https://zoom.us) can record; a phone voice memo works for phone calls. **Always ask the prospect "Mind if I record so I don't miss anything?" first** - in many places recording without consent is illegal.
- **Optional: a free transcript** (text version of the call) - Google Meet / Zoom captions, or upload the recording to a transcription tool. Useful to count how much you talked.
- **Money:** none. **API key:** none. **Server:** none. (Section 5 shows an optional extra that logs AARs into your own n8n at flow.titanstudy.com - still free since you already self-host it.)
- **Time:** 10 minutes, blocked straight after every call, *before* you open anything else.

## 3. Step-by-step
1. **Block the 10 minutes.** When you book a call, book 10 minutes after it in your calendar called "AAR". Treat it like part of the call.
2. **Cool down for 60 seconds.** Stand up, drink water. The lesson says no emotion and no ego - you can't review honestly while you're still buzzing or annoyed.
3. **Pass 1 - Facts only ("What happened?").** Write 3-6 lines of what happened in order, like a camera would see it. No "I think", no "he seemed". Example: "Opened with agenda. He asked price at minute 4. I gave price. He said he'd think about it."
4. **Pass 2 - Check the four danger zones.** For each, answer yes/no plus one line of proof:
   - **Discovery:** Did I control the questions, or did they take over?
   - **Talk ratio:** Did I talk more than about 40% of the call? (If you recorded, check roughly.)
   - **Pain:** Did I find the *real* pain (how much money/time the problem costs them) or stop at the first answer?
   - **Frame / tonality / silence:** Did I lead the call? Did I sound sure? Did I rush to fill pauses?
5. **Pass 3 - What went well.** Write exactly **3** things. Be specific ("asked 'what happens to a lead who calls after 6pm?' and he went quiet and thought") - this tells you what to keep doing.
6. **Pass 4 - Where did I personally slip?** Write exactly **3** things that were *your* fault. Banned words here: "lead", "timing", "he", "she", "they". Every sentence starts with "I". If you catch yourself blaming, rewrite it.
7. **Pass 5 - What did I correct during the call?** Anything you caught and fixed live. (Shows you're improving in real time.)
8. **Pass 6 - The one or two changes.** Pick **only 1 or 2** adjustments for the *next* call, written as an action you can see yourself doing. Good: "Ask 'who else decides on this?' before minute 10." Bad: "Be more confident."
9. **Copy the 1-2 changes somewhere you'll see them before the next call** - a sticky note, the top of your call script, or the "next-call focus" box in the tool.
10. **Next AAR starts by checking the last changes.** First question of every AAR: "Did I actually do the change I promised?" If not, that's the slip to fix first - don't add new ones.
11. **Every 10 calls, read all your AARs in one go.** Look for the slip that keeps repeating. That's your biggest leak.

## 4. Testing
For an idea lesson, test the AAR itself. After writing it, ask yourself:
- **"Could a stranger read my 'What happened' and picture the call?"** If it says "went okay", no - rewrite it.
- **"Does every 'slip' start with 'I'?"** If any blames the lead, timing or another person, it fails.
- **"Is my next-call change something I could tick yes/no next time?"** "Ask the decision question before minute 10" = testable. "Do better discovery" = not testable.
- **"Did I write at most two changes?"** Ten changes means zero changes.

The real test comes over weeks: after about 10 calls with AARs, you should be able to answer **"Why do my calls not close?"** in one sentence with evidence - and that answer should change over time as you fix things. If the same slip shows up 5 AARs in a row, you're writing AARs but not applying them.

## 5. How this exact example was applied
**The call:** a 25-minute Google Meet discovery call with the owner of a small dental clinic. The pitch: an n8n workflow on flow.titanstudy.com that catches missed calls and texts the caller back within a minute (Twilio Trigger node -> IF node "call status = no-answer" -> Twilio node sends SMS -> Google Sheets node logs the lead). The owner said "send me a proposal" and then went quiet.

**BEFORE - the note the student would normally write:**
> "Dentist call. Seemed interested but said send a proposal. Probably not a big priority for them. Bad timing maybe. Will follow up next week."

That note has no facts, blames timing, and changes nothing.

**AFTER - the AAR (filled in with `build/index.html`):**
- **What happened (facts):** Opened with a 30-second agenda. Asked how many calls they get a day - "about 60". At minute 6 I started explaining how the n8n workflow and Twilio work. Owner asked the price at minute 11; I said "$800 setup + $150/month". Owner said "send me a proposal and I'll look at it with my partner". Call ended at minute 25.
- **Discovery:** Lost control - I started explaining the build at minute 6, before I knew what a missed call costs them.
- **Talk ratio:** Transcript showed me at about 65% of the talking. Too much.
- **Pain:** Surface level. I knew "60 calls a day" but never asked how many are missed or what one new patient is worth.
- **Frame/tonality/silence:** After the price I filled the silence with "but we can adjust it" - I discounted myself without being asked.
- **3 went well:** (1) Clear agenda at the start. (2) Got a real number (60 calls/day). (3) Booked the call within 24h of their reply.
- **3 slips (mine):** (1) I pitched the tech before finding the pain. (2) I never asked who else decides - the "partner" surprised me at the end. (3) I filled the silence after saying the price.
- **What I corrected live:** I stopped going into Google Sheets details when I saw them glaze over.
- **Next-call changes (only two):**
  1. **Ask "Who else is involved in a decision like this?" before minute 10.**
  2. **No explaining the automation until I have two numbers: missed calls per week and value of one new patient.**

**The result:** on the next call (a physio clinic) the student asked the decision question at minute 7 and learned the office manager had to approve it - so they invited her to the follow-up call instead of sending a proposal into the void. The next AAR's first line: "Change 1: done (minute 7). Change 2: partly - explained the Twilio step at minute 12, before getting the patient value."

**Optional automation (still free):** to keep every AAR in one place, add a tiny n8n workflow: **Webhook** node (POST `/webhook/aar`) -> **Set** node (date, prospect, slips, next changes) -> **Google Sheets** node "Append Row" to a sheet called `Sales AARs`. Then every 10 calls, sort the "slips" column and the repeating leak jumps out. (The HTML tool also has a "Download all as CSV" button that gives you the same table without n8n.)

## 6. How YOU would apply it
1. On my last 3 sales calls, can I say in one fact-only sentence *why* each one didn't close - without mentioning the lead, timing or luck?
2. At what minute did I first start explaining my n8n build, and did I know the prospect's real pain in money or hours by then?
3. Did I ask who makes the decision, and was it before the last five minutes?
4. What slip have I made on more than one call - and have I ever written it down as a next-call change?
5. Right now, how many calls have I done vs. how many AARs have I written?

**When this is the wrong tool: an AAR improves something you are already doing. If you have no calls booked, write outreach instead - reviewing zero reps gives zero data. Don't AAR while you're still emotional (wait 60 seconds, not 3 days - after a day you'll forget the facts). Don't turn it into a 1-hour self-attack: it is 10 minutes, facts, 1-2 changes, then go again. And if many AARs say "they didn't care about the problem at all", the issue isn't your call skills - it's your offer or who you're targeting.**

## 7. When you want to... get better at sales calls instead of just doing more of them
Step 1. Right after a call ends, wait one minute and calm down.
Step 2. Write down what actually happened, like a camera saw it. No excuses, no guesses about what they were thinking.
Step 3. Write 3 things you did well.
Step 4. Write 3 things *you* did wrong. Each sentence starts with "I". Don't blame the other person.
Step 5. Pick just 1 or 2 things you will do differently on the next call. Make them simple enough that you can tick "did it" or "didn't".
Step 6. Put those 1-2 things where you'll see them right before the next call.
Step 7. After the next call, first check: did I do them? Then repeat from Step 1.
Step 8. Every 10 calls, read all your notes together and find the mistake that keeps coming back. Fix that one first.
