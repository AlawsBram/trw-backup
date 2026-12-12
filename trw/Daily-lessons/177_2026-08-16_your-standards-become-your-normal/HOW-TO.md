# HOW-TO - Raise your agency work standards and lock them in until they're normal

Applying **Your Standards Become Your Normal** to **your AI-Automation agency work (client outreach, lead replies, and the quality of what you send to businesses)**.

## 1. What problem this solves
**Are you facing this?** You tell yourself "I'm doing outreach every day", but when you look back at the week you sent DMs on Monday, Tuesday and maybe Friday. A lead replied on Wednesday evening and you answered on Thursday afternoon. A demo workflow you showed a prospect had a node that errored, and you thought "fine, I'll fix it later". Three days later it's still broken. None of it feels like a big deal, but added up it *is* your agency: slow, patchy, and "fine".

This lesson fixes the gap between **what you say you do** and **what you actually accept from yourself**. It works by making your real standard visible, picking a higher minimum, and repeating it until it stops feeling like effort.

**It IS the fix when:** you already know what to do (outreach, follow-ups, testing before sending) but you do it inconsistently.
**It is NOT the fix when:** you don't know *how* to do something yet (e.g. you've never written a cold outreach message, so learn that first). It's also not the fix when the real problem is a broken offer or the wrong target niche. Sending more of a bad message daily just makes you fail faster. And it isn't the fix when you're truly burnt out or ill. Raising standards is about consistency, not about grinding yourself into the ground.

## 2. Before you start
- **The tracker in this folder:** `build/standards-tracker.html`. Open it in any browser (double-click it). It's free, needs no account, no API key and no server, and saves to your browser only.
- **The written contract:** `build/standards-contract.md`. Fill it in once (any text editor, or paste it into Google Docs: https://docs.google.com).
- **Your outreach history:** wherever you send DMs or emails (Instagram, X, email, LinkedIn). You need this to count what you actually did last week.
- **Optional: a free Google account** for a Google Sheet (https://sheets.google.com), if you'd rather track there.
- **Optional automation:** your self-hosted n8n at **flow.titanstudy.com** plus a Telegram bot (free, made with @BotFather in Telegram: https://core.telegram.org/bots#how-do-i-create-a-bot) to send yourself a nightly "did you hit your standard?" ping. It costs nothing extra because you already run the server.

Total cost: **£0 / $0.**

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes plus a simple tracking habit.

1. **Write your "said" standards.** In `standards-contract.md`, list 4-6 things you *claim* you do for the agency. Examples: "outreach every day", "reply to leads fast", "test every demo before sending", "fix broken workflows quickly".
2. **Measure your "real" standards (last 7 days).** Open your DMs, email and n8n execution list. Fill the "Actual last week" column with hard numbers: days with outreach (e.g. 3/7), average lead reply time (e.g. about 20 hours), demos sent untested (e.g. 1 of 2), and the oldest unfixed error (e.g. 4 days).
3. **Name the gap honestly.** Write one line per row: "My real standard is ___, not ___." For example: "My real standard is outreach 3 days a week, not daily."
4. **Pick ONE or TWO standards to raise, not all six.** Raising everything at once creates too much friction and you'll quit. Pick the ones closest to money. For an agency that's usually **daily outreach** and **lead reply speed**.
5. **Make the new minimum specific and checkable.** "Do more outreach" is bad. "**20 personalised DMs every day, before 12:00, including weekends**" is good. "**Reply to every lead within 3 hours during 08:00-22:00**" is good. Rule of thumb: a stranger should be able to check yes or no.
6. **Set it as the floor, not the dream.** The standard is the *minimum* you'll accept on your worst day. If you can only hit 20 DMs on a bad day, make it 20, not 60.
7. **Load them into the tracker.** Open `build/standards-tracker.html`, add each standard, and tick it every night. Be honest. A fake tick turns "lying to yourself" into your normal.
8. **Expect the friction (days 1-14).** It will feel like extra effort. That's the sign it's working, not a sign it's wrong. Don't wait for motivation; do the minimum anyway.
9. **Don't renegotiate during the week.** You're only allowed to change a standard on your weekly review day (e.g. Sunday), never in the moment when you're tired.
10. **Weekly review.** Each Sunday, look at the tracker's "Real standard" number per item. If it's 7/7 for 3 weeks running and feels easy, that's now your normal. **Raise it one notch** (20 to 30 DMs, 3h to 1h replies) or add the next standard from your list.
11. **Optional: automate the nightly check.** In n8n, build Schedule Trigger (21:30 daily), then Telegram node: "Did you hit 20 DMs and every lead answered within 3h? Reply Y/N." It's a nudge so you can't "forget" to check.

## 4. Testing
For an idea lesson, the test is honest questions, checked against numbers:

- **"If someone read my DMs and email from the last 14 days, what would they say my standard is?"** If their answer matches the standard you wrote, you did it right. If it doesn't, your written standard is still just a goal.
- In the tracker, a standard you've really locked in shows **13-14 / 14 days** hit. Anything around 9-10/14 means your *real* standard is still the old one.
- **The "does it feel normal?" check (after about 3-4 weeks):** do you still need to psych yourself up to do your outreach block? If not, it has become your normal. If you still dread it every single day, the number may be too high or the time slot is wrong, so adjust it on review day.
- **The "does slack look wrong now?" check:** when you notice a lead waiting 10 hours, do you feel it's *off*? That discomfort means your baseline has moved up.

## 5. How this exact example was applied
**Project: the student's AI-Automation agency (client outreach and lead handling).** The numbers below are an illustrative worked example of the method. Replace them with your own real counts in step 2.

**Before (the "said vs did" audit):**

| Area | What I said | What last week actually showed | Real standard |
|---|---|---|---|
| Outreach | "Every day" | DMs sent on Mon, Tue, Fri (about 15 each) | 3 days/week, about 45 DMs |
| Lead replies | "Fast" | 2 leads, answered after 19h and 26h | Next day |
| Demo quality | "Professional" | Sent a Loom of an n8n lead-capture demo with a red error on the HTTP Request node visible | "Good enough, errors and all" |
| Fixing problems | "Straight away" | My own n8n "Lead Intake" workflow failed on Thursday (Google Sheets node, expired credential), still unfixed Sunday | 3+ days |

**The decision:** raise two standards, outreach and lead replies. Write them as checkable floors:
1. **20 personalised DMs every day before 12:00, 7 days a week.** (Personalised means one line referencing their business, so no copy-paste spam.)
2. **Every lead reply answered within 3 hours (08:00-22:00).**

Plus one "hygiene" rule, because it's cheap: **any failed n8n execution on flow.titanstudy.com is fixed or switched off the same day.**

**Supporting setup on flow.titanstudy.com (optional):**
- Workflow "Standards nightly check": **Schedule Trigger** (every day 21:30) then **Telegram** node (Send Message to your own chat ID) with the text: `Standards check: 20 DMs before 12:00? Every lead answered < 3h? Any red executions left? Open the tracker and tick honestly.`
- Turn on an **Error Trigger** workflow: **Error Trigger** then **Telegram** node with `Workflow {{$json.workflow.name}} failed: {{$json.execution.error.message}}`. That way problems can't sit there silently for 3 days.

**After (week 4 of the tracker, what "good" looks like):**

| Standard | Week 1 | Week 4 |
|---|---|---|
| 20 DMs before 12:00 | 5/7 days, felt like a grind | 7/7, done without thinking about it |
| Leads answered < 3h | 3 of 4 | 6 of 6 |
| Red n8n executions fixed same day | 1 of 2 | all |

Week-4 review decision: outreach now feels normal, so **raise it to 30 DMs/day** and add the next standard: **"every demo is run end-to-end with test data before a prospect sees it."**

## 6. How YOU would apply it
- **What do I *say* I do for my agency every day, and what would my last 7 days of DMs prove I *actually* do?**
- **What's the slowest I've replied to a lead or client this month, and am I OK with that being my normal?**
- **What's broken right now (a workflow, a bot, a page) that I've known about for 3+ days and keep stepping around?**
- **What's the last thing I sent to a prospect that I knew wasn't my best, and what would my new floor for "sendable" be?**
- **Which ONE standard, if it became effortless over the next month, would make me the most money?**

**When this is the wrong tool: don't use "raise your standards" to cover up a skill gap, a bad offer, or a bad niche. If 30 DMs a day get zero replies, the message or the target is the problem, and doing more of it daily won't fix that. Don't raise ten standards at once either: you'll fail several, and "failing standards" becomes the new normal. It's also wrong when you're exhausted or ill. A standard is a sustainable floor, not a punishment, so protect sleep, school and health first. And it's the wrong frame for your trading bots' risk rules. Those need fixed limits from testing, not "push harder".**

## 7. When you want to... do the important stuff every day without needing to feel like it
1. Write down what you *tell yourself* you do (like "I message 20 businesses a day").
2. Look back at last week and count what you *really* did. That real number is your true level.
3. Pick one or two things to improve. Choose the ones that bring in money.
4. Turn each one into a clear rule anyone could check, like "20 messages before lunch, every day".
5. Make the rule small enough that you can do it even on a bad day.
6. Tick a box every night saying whether you did it, and be honest.
7. For the first two weeks it will feel annoying. That's normal. Do it anyway and don't wait to feel motivated.
8. Only change the rule on Sundays, never when you're tired in the moment.
9. Once you've done it every day for about 3 weeks and it feels easy, it's your new normal. Make it a bit harder, or pick the next thing.
