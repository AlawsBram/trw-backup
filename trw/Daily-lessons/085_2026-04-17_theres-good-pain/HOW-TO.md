# HOW-TO - Find the task you're dodging and do it anyway

Applying *Theres Good Pain* to your AI-Automation agency work: turning the n8n prototype on flow.titanstudy.com into real outreach and real follow-ups.

## 1. What problem this solves
**Are you facing this?** You built (or half-built) an n8n demo on flow.titanstudy.com, say an "instant lead reply" bot that answers a business's website enquiries in under a minute. It has been "almost ready" for two weeks. Every evening you tweak the prompt, rename nodes, add another error branch, or watch one more campus lesson. You have sent zero outreach messages. Or you got a reply ("sounds interesting, how much?") and it's been sitting unanswered for four days because "you're working out pricing."

That's resistance. It isn't a skill problem. It's your brain keeping you away from the next unfamiliar step.

**This IS the fix when** you already know roughly what to do next and you just keep not doing it, and one step has quietly taken far longer than it should.

**This is NOT the fix when** you really lack information (for example, you truly don't know how to connect Gmail in n8n, so go learn that one specific thing, with a deadline), when you're actually exhausted or ill (rest is not avoidance), or when the next step really is a bad idea, like spamming 500 people with a broken demo.

## 2. Before you start
- **A notebook or a free Google Sheet** (https://sheets.google.com). This is your "resistance log."
- **The worksheet in this lesson:** `build/resistance-audit.md` (print it or copy it into a note).
- *Optional:* any free AI chat (https://claude.ai or https://chatgpt.com) with the coach prompt in `build/resistance-coach-prompt.md`. It acts as a strict accountability partner.
- **No money, no API key, no server needed.** It's a thinking method. You only use your own n8n server for the actual work you've been avoiding.

## 3. Step-by-step
1. **List your open work (5 min).** Write every task you're "working on" in the agency: prototype, outreach list, follow-ups, client questions.
2. **Add two numbers to each task:** *days spent so far* and *days it should honestly take*. Any task where spent is 2× or more the honest estimate gets circled. That's the warning sign from the lesson: too long on one task.
3. **Name the next step behind each circled task.** Ask: "If this were finished, what would I have to do next?" (For example: "if the demo is done, I have to DM 10 dentists.") The step you're dreading is usually that *next* one, not the task you're polishing.
4. **Find your stage.** Mark which one you're in: learning → building / prototype → outreach / interested lead → follow-up / client surprise → answer. That tells you your current level. Don't feel bad about it, just be honest.
5. **Write your excuse down word for word**, then label it: *real blocker* (missing a fact or tool) or *brain protecting me* (fear of something new). Be honest. "It's not ready yet" is almost always the second one.
6. **Make the pain of staying the same bigger.** Write one sentence: "If I'm still here in 90 days, it costs me ___." Use real numbers, like "0 clients, so €0 from the agency, and 3 more months of lessons with nothing shipped."
7. **Shrink the scary step to the first 15 minutes.** Not "do outreach" but "send 5 DMs before 18:00 today using the draft I already have." Put it on your calendar.
8. **Do it before you touch the comfortable task again.** No prototype edits until the 5 DMs are sent. That's the commitment the lesson talks about: decide, believe you can, act.
9. **Log the result in one line:** what you were afraid would happen vs. what actually happened.
10. **Next day, repeat from step 2.** When the scary step feels normal (after a few reps), your resistance point has moved. Find the new, bigger one.

## 4. Testing
For an idea lesson, the test is a question you ask yourself:

- **"Did something leave my hands today that a real person can see?"** (a DM, a follow-up, a demo link, an answer to a client). If yes, you beat the resistance. If all you did was edit, plan or learn, you fed it.
- **The ratio check:** at the end of the week, compare *hours spent polishing/learning* with *hours spent on outreach/follow-up/client contact*. If polishing is still higher and you have zero clients, you haven't applied the lesson yet.
- **The log check:** in your resistance log, does "what I feared" keep coming out bigger than "what happened"? That's proof the pain was the good kind.

## 5. How this exact example was applied
**Before:**
- n8n workflow "Lead Instant Reply - DEMO" on `https://flow.titanstudy.com`: **Webhook** node (catches the website form) → **AI Agent** node (an OpenAI chat model writes a friendly reply using the business's FAQ) → **Gmail** node (sends the reply) → **Google Sheets** node (logs the lead).
- 16 days spent on it. Honest estimate for a demo: 4 days. Ratio is 4×, so it gets circled.
- What the 16 days actually went into: rewriting the AI Agent system prompt 9 times, adding a Slack alert no prospect asked for, redesigning the sheet columns.
- Outreach messages sent: **0**. One warm lead (a local driving school owner from a Facebook group) had said "send me something" 5 days earlier. No reply yet.
- Written excuse: *"The reply prompt still sounds a bit robotic. I'll send it when it's perfect."* Label: **brain protecting me.** The demo already works end-to-end.
- Stage: **prototype → outreach**, plus **interested lead → follow-up**.

**The method applied:**
- Cost of staying the same: *"In 90 days: still 0 clients, still €0 from the agency, and the driving school lead has gone cold and hired someone else."*
- Smallest scary step: *Today before 18:00, (1) reply to the driving school owner with a 40-second Loom screen recording of the demo answering a fake enquiry; (2) send the same short DM to 5 more local driving schools.*
- Rule: the n8n editor stays closed until both are done.

The actual follow-up message sent:
> "Hey Mark, here's the thing I mentioned: a 40-second video of a bot that replies to your website enquiries in under a minute, day or night, in your tone. [Loom link] Would it be worth a 10-minute call this week to see if it fits how you take bookings?"

**After:**
- 6 messages sent in 35 minutes (after 16 days of "almost ready").
- Log line: *Feared: "he'll say the reply sounds robotic and I'll look like an amateur." Happened: he asked whether it can also handle lesson rescheduling.* That was an unexpected client question, which is the next stage of resistance showing up. Instead of freezing, the student answered: "Yes, I'd add a step that checks your calendar. I'll show you on the call."
- Next resistance point identified: **getting on a sales call and naming a price.** That's the new heavier bar.

## 6. How YOU would apply it
1. Which task in my agency (or on TitanStudy, or in my trading bots) has taken more than **twice** as long as it honestly should, and what step am I avoiding by keeping it open?
2. Is there a lead, a client, or an old contact I've been meaning to message for more than 3 days? What exactly am I afraid they'll say?
3. Is my "it's not ready" a **real blocker** I can name in one sentence, or a feeling?
4. What does it cost me in clients, money or months if I'm in this exact spot in 90 days?
5. What is the 15-minute version of the scary step that I can do **today**, before I open n8n again?

**When this is the wrong tool:** when you actually need rest (burnout makes everything feel like resistance, and pushing through it is not "good pain"); when the step you're avoiding is wrong or risky, for example sending outreach for a demo that's actually broken, or putting real money into a Polymarket bot that hasn't been tested on paper (that hesitation is judgment, not fear); when you're missing one specific skill, in which case learn that one thing with a hard deadline; and when the "pain" is a real red flag from a client, like an unpaid invoice or an unethical request. That one you should listen to, not push through.

## 7. When you want to... stop putting off the scary thing you know you should do
1. Write down everything you're "working on."
2. Next to each one, write how long you've been on it and how long it should really take.
3. Circle anything that's taking way too long.
4. For each circled thing, ask: "What would I have to do *after* this?" That next thing is what you're really scared of.
5. Write your excuse down, then ask: "Is this a real problem, or am I just nervous?"
6. Write what it will cost you if nothing changes for 3 months.
7. Make the scary thing tiny: something you can do in 15 minutes today.
8. Do the tiny scary thing **before** you let yourself go back to the comfortable thing.
9. Write one line: what you thought would happen vs. what really happened.
10. Do it again tomorrow. When that scary thing feels normal, find the next one. That's how you know you're growing.
