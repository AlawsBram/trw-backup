# HOW-TO - Swap "lessons finished" for real-world progress
Applying *Its Not Just the Courses* to your AI-Automation agency (client outreach, lead-gen and selling AI systems to businesses).

## 1. What problem this solves
**Are you facing this?** You've been in the AI-Automation campus for weeks. Your course bar is climbing, your notes folders (like this one) are full, you've built cool things on your own n8n at flow.titanstudy.com - but you have **zero agency clients**, no discovery calls booked, and no money in from the agency. Every evening you think "I'll start outreach once I finish the next module." That's the trap this lesson is about.

**This IS the fix when:** you already know enough to take one real step (build a demo, send 20 messages, take a call) and you keep choosing another lesson instead.

**This is NOT the fix when:** you genuinely don't know the next step at all (e.g. you've never seen how outreach works) - then watch *that one* lesson, and only that, and go apply it the same day. It's also not an excuse to skip learning forever; it's about *when* you learn, not *whether*.

## 2. Before you start
- **No money, no API key, no server needed.** This is a method plus a tracker.
- A spreadsheet: **Google Sheets** (free) - https://sheets.google.com - or just open `build/objection-log.csv` in any spreadsheet app.
- The weekly scorecard in `build/weekly-real-world-scorecard.md` (copy it each week).
- Optional: any free AI chat (Claude at https://claude.ai or ChatGPT at https://chatgpt.com) to run `build/learn-next-prompt.md` on your feedback log.
- Optional later: your self-hosted n8n (flow.titanstudy.com) if you want to automate the logging - not required.

## 3. Step-by-step
1. **Take your honest stock-check (10 min).** Write two lists: "What I know how to do now" (e.g. build an n8n lead-capture flow, write a cold DM, find leads on Google Maps) and "What I have actually *done* with it in the real world" (messages sent, calls, demos, clients). The gap between the two lists is your to-do list.
2. **Pick ONE niche and ONE offer.** Don't wait for the "perfect" one. Example: *"AI assistant that answers parent questions and books trial lessons for local tutoring centres."* You already know this world from TitanStudy, so you can talk to them like an insider.
3. **Build the prototype only to "demo-able".** Stop the moment you can show it working on a 2-minute screen recording. Don't polish.
4. **Set a real-world quota for the week.** For example: 20 outreach messages per day for 5 days = 100 contacts. Put it in the scorecard *before* the week starts.
5. **Pause the course on purpose.** Tell yourself: "This week is apply-week. I only open a lesson if a real prospect hands me a problem I can't solve." This is allowed - the lesson says a week or two away from lessons is completely fine.
6. **Log every piece of feedback.** Every reply, objection ("too expensive", "we already have a receptionist", "does it work with our booking system?"), question and no-reply goes into `objection-log.csv` the same day.
7. **End-of-week review.** Fill the scorecard: contacts, replies, calls, demos, clients, money. Then sort the log by objection - anything that appears **3+ times** is your next lesson.
8. **Now go back to the course - with a target.** Watch only the lesson(s) that fix your top repeated objection or blocker. Watch it while holding the real quotes from your log. Then go straight back to step 4 next week.

## 4. Testing
Ask yourself at the end of each week:
- **"If someone deleted my course progress bar, could I still prove I made progress this week?"** If the only proof is lessons finished, you didn't do it right.
- **"Can I name the exact real-world problem that made me open each lesson I watched?"** If a lesson had no real problem attached, it was probably the trap.
- Good result looks like: scorecard numbers above zero in the outside-the-course rows, an objection log with real quotes in it, and a "next lesson" chosen *because of* the log.

## 5. How this exact example was applied
**Project:** your AI-Automation agency, niche = local tutoring centres (borrowing your TitanStudy know-how).

**Before (the trap):**
- Week activity: finished 9 lessons in the outreach and sales modules, wrote 9 `notes.md` files, rebuilt an n8n workflow twice to make it "cleaner".
- Outreach sent: 0. Calls: 0. Clients: 0. Money: £0/$0.
- Plan for next week: "Finish the objection-handling module so I'm ready."

**After (applying the lesson):**
- Prototype frozen at demo-able: an n8n workflow on flow.titanstudy.com - **Webhook** node (receives a parent's question from the website chat) -> **AI Agent** node (answers using the centre's prices and timetable, pasted into its system prompt) -> **Google Calendar** node (books a free trial slot) -> **Gmail** node (sends confirmation). Recorded a 2-minute Loom of it working with a fake "Bright Minds Tutoring" centre.
- Leads: 100 tutoring centres pulled from Google Maps searches like "tutoring centre Manchester", saved in a Google Sheet.
- Outreach: 20 short emails/DMs a day: *"Hi [Name], I built a small AI assistant that answers parent enquiries 24/7 and books trial lessons straight into your calendar. Here's a 2-min demo on a sample centre: [link]. Worth a quick chat?"*
- End of week numbers: 100 sent, 9 replies, 3 calls, 1 demo booked, 0 clients yet.
- Objection log shows: "Parents want to talk to a real person" x5, "How much?" x3, "We use TutorCruncher for bookings" x2.
- **Next lesson chosen from data:** the objection-handling lesson - now watched specifically to answer "parents want a real person". New angle written straight after: *"It doesn't replace you - it answers the 9pm messages you'd otherwise miss, then hands hot leads to you by text."* Also noted: learn the TutorCruncher API next, because 2 real prospects need it.

The difference: same course, same objection lesson - but now it's solving a real problem from 5 real people.

## 6. How YOU would apply it
- What do I already know how to do that I have **not** used on a single real person yet?
- If I count only things that happened **outside** the course this week - messages, replies, calls, demos, clients, money - what is my number?
- Which objection or question have I heard **3 or more times**? Is my next lesson aimed at that, or at something random?
- Am I opening this lesson to solve a real problem, or to avoid sending the message I'm scared to send?
- What is the smallest real-world action I can take in the next 60 minutes?

**When this is the wrong tool:** when you are at true zero knowledge on the next step (you literally don't know what outreach is or how to open n8n) - then watch the single lesson you need first, and then apply. It's also wrong as an excuse to ignore fundamentals the course flags as essential (like not breaking platform rules or not overpromising results to a client), and it's wrong when a client project is live and you're stuck - then targeted learning *is* the real-world action, so go learn exactly that piece fast.

## 7. When you want to... know if you're actually getting better at your side business (plain-English version)
1. Step 1: Stop counting how many videos you've watched. That number doesn't pay you.
2. Step 2: Write down what you already know how to do.
3. Step 3: Pick one thing from that list and do it for real with real people this week - make the demo, send the messages, take the calls.
4. Step 4: Every time someone says "no", "too expensive", or asks a question, write it down exactly.
5. Step 5: At the end of the week, count: people contacted, people who replied, calls, customers, money.
6. Step 6: Look at what people said most often. That is the one thing you go learn next.
7. Step 7: Learn just that, then go straight back to doing it for real. Repeat every week.
