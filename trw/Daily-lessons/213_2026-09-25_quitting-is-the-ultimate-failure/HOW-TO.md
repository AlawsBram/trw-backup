# HOW-TO - Stop quitting your outreach before it has had a fair chance
Applying "Quitting is the Ultimate Failure" to your AI-Automation agency client outreach (selling AI systems to tutoring centres).

## 1. What problem this solves
**Are you facing this?** You sent 15 DMs or cold emails to tutoring centres offering an AI lead follow-up system, got 1 "no thanks" and 14 silences, and now you are thinking: "Tutoring centres are the wrong niche. Maybe dentists. Maybe I should build a chatbot offer instead. Maybe I should learn Make.com instead of n8n." Or you did 80 messages in one wild weekend, then nothing for 10 days. Or you have had "start outreach" on your list for a month and haven't sent message one.

This lesson fixes that: it gives you a **rule** for when you are allowed to change things (only after enough reps over enough time), and a habit of turning each flop into one written lesson instead of a reason to stop.

**It IS the fix when:** your plan is reasonable but you keep stopping, switching, or doing it in bursts. **It is NOT the fix when:** you have actually done the volume (hundreds of messages, weeks of consistency) and the numbers are clearly bad - then the problem is the message, offer or targeting, and you should change *one* of those (that is "reassess", which the lesson approves of). It is also not a reason to keep doing something harmful - for example a trading bot that is losing real money is not something you "endure"; you switch it off and investigate.

## 2. Before you start
- **A tracker.** Either:
  - the tool in this lesson: open `build/index.html` in any browser (no install, works offline), or
  - a free Google Sheet: https://sheets.google.com - copy the columns from `build/outreach-log-template.csv`.
- **The rubric:** `build/quit-gate-checklist.md` (print it or keep it open).
- **Optional:** your self-hosted n8n at https://flow.titanstudy.com if you want a weekly automatic report (see `build/README.md`).
- **Cost:** no money, no API key, no server needed for the main method.

## 3. Step-by-step
1. **Write the mission in one sentence.** Not "get clients" - make it vivid: "Land 3 tutoring centres paying £300/month each for my AI follow-up system by 31 March, so the agency pays for itself." Put it at the top of your tracker. (This fixes failure levels 6 and 7: weak vision and too-small objective.)
2. **Fix ONE setup and freeze it.** One niche (tutoring centres), one offer (AI that replies to parent enquiries within 2 minutes and books trial lessons), one channel (email or Instagram DM), one message script. Write down today's date. You are **not allowed to change any of these** until the Quit Gate in step 5 says so.
3. **Set a daily minimum you can survive on a bad day.** Example: 20 personalised messages per day, 5 days a week. Small enough that you never skip, big enough that it adds up (100 a week). This kills the "one massive week then nothing" pattern.
4. **Log every day, with numbers, not feelings.** Date, messages sent, replies, positive replies, calls booked, and one line: "what I learned today". If a day was zero, log the zero - do not hide it.
5. **Use the Quit Gate before ANY change.** You may only change niche/offer/script when **all** are true (my rule of thumb - the lesson says "enough volume over enough time" but gives no numbers):
   - at least **200 messages** sent on the frozen setup,
   - over at least **3 weeks**,
   - with at least **4 active days in each of those weeks**.
   If not all true, the answer is: *not enough data - keep going.* The `build/index.html` tool does this check for you.
6. **When the gate opens, reassess - don't run away.** Look at the numbers. Change **only one variable** (usually the message first, then the offer, the niche last), freeze the new setup, and restart the count. Switching everything at once is the shiny-object reset the lesson warns about.
7. **Rewrite every failure as data.** Each rejection or bad call gets one line: "This happened → this tells me → next time I will…". A failure without a written lesson is a wasted rep.
8. **Weekly 10-minute review (Sunday).** Read your mission sentence, total the week, answer the checklist in `build/quit-gate-checklist.md`. Then plan next week's minimum.

## 4. Testing
This is an IDEA lesson, so the test is honest questions:
- **"If I want to switch right now, can I show the 200 messages / 3 weeks / 4-days-a-week numbers?"** If no, you did it right only if you kept going.
- **"Does my log have any week of zero followed by a week of 'massive action'?"** Good result: every week is roughly the same size.
- **"For my last 5 rejections, is there a written lesson next to each?"** Good result: yes, and at least one change to the script came from them.
- **"Can I say my mission in one sentence without looking?"**
- In the tool: entering your numbers should show a clear verdict. If it says *KEEP GOING* and you switched anyway, the test failed.

## 5. How this exact example was applied
**Before (the typical pattern this lesson describes):**
- Week 1: sent 12 cold emails to London tutoring centres pitching "AI automation for your business". 0 replies.
- Thought: "Tutoring is dead, try estate agents." Week 2: 8 DMs to estate agents. 1 "not interested".
- Week 3: "Maybe I need a better tool" - spent the week rebuilding the demo in a different platform. 0 messages.
- Feeling: "Outreach doesn't work for me." Total data: **20 messages over 3 different setups.** That is nothing - three restarted learning curves.

**After (applying the lesson):**
- Mission at the top of the sheet: *"3 tutoring centres on £300/month by 31 March."*
- Frozen setup (dated): niche = UK tutoring centres with a contact form; offer = "AI that answers parent enquiries in 2 minutes and books the free trial lesson - built on the same system I run for TitanStudy"; channel = email; script v1 saved in the sheet.
- Daily minimum: 20 emails, Mon-Fri. Leads found from Google Maps searches like "tutoring centre Manchester".
- Week 1: 100 sent, 2 replies, 0 positive. Old me would have switched. Quit Gate: 100 / 1 week → **KEEP GOING.** Lesson logged: "Subject line 'AI automation' looks like spam - test the parent-enquiry angle in the subject."
- Week 2: 100 sent, 4 replies, 1 positive. Week 3: 100 sent, 5 replies, 2 positive, 1 call booked.
- Gate after week 3: 300 messages, 3 weeks, 5 active days each → **OPEN: reassess one variable.** Numbers say: reply rate rose from 2% to 5% after the subject-line fix, so the niche is fine. One change for v2: add a 30-second Loom (a free screen-recording video) demo of the TitanStudy enquiry bot. Niche stays the same.
- Optional automation: in n8n at flow.titanstudy.com, a **Schedule Trigger** node (Sundays 18:00) → **Google Sheets** node (operation: *Get Row(s)*, your outreach sheet) → **Code** node (totals the week and applies the Quit Gate rule) → **Telegram** node (*Send Message* to yourself: "Week 3: 100 sent, 5 replies. Gate: KEEP GOING (240/200 msgs, 2/3 weeks)"). Full details in `build/README.md`.

## 6. How YOU would apply it
1. What goal have I said I "should" do for more than two weeks but never actually started - and what is the smallest first action I can do today?
2. The last time I switched niche, offer or tool, how many real attempts had I made? Was it data, or a feeling?
3. Is my weekly volume steady, or do I swing between "beast mode" and disappearing?
4. Can I picture the end result clearly enough that today's rejection feels small next to it?
5. For my last failure, what exactly did it teach me - and did I change anything because of it?

**When this is the wrong tool:** do not use "never quit" to keep pouring money or time into something the evidence has already judged. If a Polymarket or crypto bot is losing real money, stop it first and analyse later - endurance is not a risk plan. If you have done the full volume (gate open) and the numbers are flat, change one variable instead of grinding the same failing script forever. And if something is hurting your health, school or sleep, stepping back is not the "quitting" this lesson means. The lesson is about not stopping **before** you have real data, not about ignoring data once you have it.

## 7. When you want to... keep going long enough to actually find out if something works
Step 1. Write your goal in one exciting sentence and stick it where you can see it.
Step 2. Pick one way of doing it and write down today's date. Don't change it yet.
Step 3. Choose a small amount you will do every single day, even on a bad day.
Step 4. Each day, write down what you did as numbers, plus one thing you learned.
Step 5. When something goes wrong, write "this taught me ___" - don't stop.
Step 6. Only after lots of tries (like 200) over a few weeks, look at the numbers.
Step 7. If the numbers are bad, change just one thing and start counting again.
Step 8. Remember: falling down is information. Only walking away makes it the end.
