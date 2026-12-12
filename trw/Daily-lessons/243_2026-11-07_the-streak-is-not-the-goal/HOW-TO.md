# HOW-TO - Swap your outreach streak for an outcome scorecard

Applying *The Streak Is Not The Goal* to **your AI-Automation agency client outreach** (finding businesses and selling them AI systems).

> Source note: the lesson is a 92-second audio clip with no transcript in the folder. This guide comes from the title and Pope's usual message, applied to your outreach.

## 1. What problem this solves
**Are you facing this?** You've been sending outreach (DMs, cold emails, Loom videos) to local businesses "every single day". You can say "I'm on day 40". But you have almost no replies, maybe one call, zero clients. Some days you send 3 lazy messages at 11pm just so the day "counts". You feel busy and disciplined, but your bank account and your client list haven't changed.

**This is the fix when** you're consistent but stuck. Effort is there, results aren't, and you've been measuring the effort instead of the result.

**This is NOT the fix when** you aren't showing up at all. If you've sent 5 messages in a month, you don't have a "streak trap" problem. You have a "do the work" problem. Build the streak first, then use this. It's also not the fix if your numbers are already climbing. Don't tinker with something that works.

## 2. Before you start
- **A spreadsheet:** Google Sheets (free, https://sheets.google.com) or just the CSV file in `build/outreach-scorecard.csv`. Open it in Sheets via *File → Import*.
- **Your outreach history:** your DM inbox / sent email folder for the last 14 days.
- **The checklist:** `build/weekly-streak-check.md` (in this lesson folder).
- **Cost:** no money, no API key, no server. 20 minutes once a week.
- Optional later: you can automate the counting in your self-hosted n8n (flow.titanstudy.com). Not needed to start.

## 3. Step-by-step
1. **Count the past honestly.** Go back through the last 14 days of outreach. For each day write: messages sent, replies, positive replies (they're interested), calls booked, clients closed. Put it in the scorecard.
2. **Mark the "streak-only" days.** For each day add a Y/N in the `quality_effort` column. Y = you researched the business and personalised the message. N = you sent copy-paste just to keep the streak alive. Be brutal.
3. **Find your real number.** Pick ONE outcome number that matters most right now. For a new agency that's usually **calls booked per week**. That is now your main score. The streak is just a helper number.
4. **Compare the two lines.** Did "days in a row" go up while "calls booked" stayed at zero? If yes, the method is broken, and more volume of the same thing won't fix it.
5. **Diagnose one cause.** Read your last 10 messages as if you were the business owner. Ask: is the **targeting** wrong (wrong businesses), the **offer** vague ("I do AI automation"), or the **message** weak (long, about you, no clear next step)? Pick the single biggest one.
6. **Run one test for 7 days.** Change only that one thing. Example: replace "I build AI automations" with one specific result, like "I set up an auto-reply that answers your missed calls by SMS in 30 seconds". Keep everything else the same so you know what caused the change.
7. **New rule for the streak:** a day only counts if it was a **quality** day (Y in step 2). Rather do 5 good messages than 30 junk ones. If you miss a day, write "missed" and start again the next morning. No guilt spiral.
8. **Every Sunday, run the checklist** in `build/weekly-streak-check.md` and decide: keep the change, or test a different one.

## 4. Testing
Ask yourself, every Sunday:
- **"If my streak counter vanished today, could I still prove I made progress this week?"** If the answer is only "I showed up", you've slipped back into streak-chasing.
- **"Did my main outcome number (calls booked) go up compared with last week, or did I at least learn WHY it didn't?"**

Good looks like: the scorecard shows reply rate (replies ÷ messages sent) going up, even if you send fewer messages, and you can name the one change that caused it.

## 5. How this exact example was applied
**Before** (what a stuck student's tracker looks like):

| Week | Days in a row | Messages sent | Replies | Calls booked |
|------|---------------|---------------|---------|--------------|
| 1 | 7 | 140 | 2 | 0 |
| 2 | 14 | 150 | 1 | 0 |

The streak looks amazing: 14 days, 290 messages. Reply rate: 3 out of 290 ≈ **1%**. Calls: **0**. Message used:

> "Hey! I run an AI automation agency and help businesses save time with AI. Would you be open to a quick chat?"

**Diagnosis:** the offer is vague ("save time with AI"), and it's about *you*, not them. 8 of the 14 days were marked N for quality (copy-paste sent at night to "keep the streak").

**After** (the one change: a specific offer aimed at one niche, dental clinics, sent only on quality days):

> "Hi Dr. Patel, I called your clinic at 6:40pm yesterday and got voicemail. Most clinics lose 2–3 new-patient bookings a week that way. I set up a system that texts missed callers back within 30 seconds with a booking link. Want me to send a 60-second video of how it would work for you?"

| Week | Days in a row | Messages sent | Replies | Calls booked |
|------|---------------|---------------|---------|--------------|
| 3 | 5 (missed 2) | 45 | 6 | 2 |

The streak "broke" twice. Fewer messages. But reply rate went from 1% to **13%** and calls went from 0 to **2**. That's the lesson: the streak got worse and the business got better.

(Optional automation for later: in n8n, a **Schedule Trigger** node every Sunday → **Google Sheets** node reading the scorecard → **Code** node computing reply rate and calls per week → **Telegram** or **Gmail** node sending you "Streak: X days. Calls booked: Y. Reply rate: Z%". That puts the outcome number in front of you instead of the streak.)

## 6. How YOU would apply it
- What number am I proudest of right now, and is it an **activity** number or an **outcome** number?
- In the last 14 days, how many days did I do the minimum just so the day "counted"?
- If I had to cut my daily outreach in half, which messages would I keep? Why am I sending the others at all?
- What is the ONE thing in my offer, targeting or message I'll change and test this week?
- When I last missed a day, did I bounce back the next morning or drift for a week?

**When this is the wrong tool:** when you haven't built the habit yet (under ~2–3 weeks of real consistency), when your outcome numbers are already climbing, or when results naturally take a long time to show (e.g. learning a skill like n8n, where there's no weekly "close" to measure). Then the streak really is the best thing to track for now. Don't use "the streak isn't the goal" as an excuse to skip days. The lesson is to **raise the bar on what counts**, not lower it.

## 7. When you want to... stop fooling yourself that being busy means winning
1. Write down what you actually want (for example: "get my first paying client").
2. Write down what you've been counting (for example: "days in a row I sent messages").
3. Look at the last two weeks. Did the thing you want get closer? Yes or no.
4. If no, doing more of the same won't help. Change one thing about *how* you do it.
5. Only count a day if you did it properly, not a lazy version just to tick the box.
6. If you miss a day, don't panic. Start again tomorrow. The result matters, the number doesn't.
7. Every Sunday, check: did the thing I want move? Keep what worked, change what didn't.
