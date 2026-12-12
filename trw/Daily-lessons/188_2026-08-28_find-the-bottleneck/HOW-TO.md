# HOW-TO - Find and fix the one thing blocking your agency

Applying **Find The Bottleneck** to **your AI-Automation agency** (selling AI systems to businesses - prototype, leads, outreach, calls, clients).

## 1. What problem this solves
**Are you facing this?** You open your laptop with a free hour and don't know what to do with it. Rebuild the demo? Scrape more leads? Watch another lesson on a new n8n trick? Tweak your outreach DM for the fifth time? You end up doing a bit of everything, and a month later you still have zero clients and no idea *why*.

This lesson fixes that by turning "what should I do?" into a short check: walk your agency stages in order, find the **first** stage where things stop moving, and spend your time only there.

**It IS the fix when:** you feel busy but stuck, you keep learning instead of doing, or you don't know which part of your process is broken.
**It is NOT the fix when:** you already know exactly what's broken and just haven't done the work (then you need discipline, not diagnosis), or when you have so little data (e.g. 8 messages sent) that you can't tell anything yet - then the bottleneck is simply **volume**.

## 2. Before you start
- **A spreadsheet** to count your stages: Google Sheets (free) - https://sheets.google.com - or any notes app.
- **The Bottleneck Finder tool** in this lesson folder: open `build/index.html` in any web browser (double-click it). Works offline.
- **The weekly checklist**: `build/bottleneck-checklist.md`.
- Optional: your self-hosted n8n at flow.titanstudy.com if you later want the counts filled in automatically.

**No money, no API key, no server needed.** Just honest numbers from your last 2-4 weeks.

## 3. Step-by-step
1. **Write down your stages.** Use these (from the lesson): Prototype → Leads → Outreach sent → Replies → Calls/opportunities → Interested/closed → Implemented → Expanding.
2. **Count each stage for the last 2-4 weeks.** How many leads did you collect? How many did you actually message? How many replied? How many got on a call? How many said yes? Use real numbers, not guesses. If you don't know a number, *that* is already a finding - start tracking it.
3. **Walk top to bottom and stop at the first stage that's empty or tiny.**
   - No demo → bottleneck = **build the prototype**.
   - Demo but under ~50 leads → **find leads**.
   - Leads but you sent fewer than ~50-100 messages → **volume** (send more before judging anything).
   - Plenty sent, replies under ~3-5% → **outreach or offer** (see step 4).
   - Replies but few calls → **conversation**: qualification, how you explain value, where they drop off.
   - Calls but no yes → **offer / sales on the call**.
   - A yes but stuck building → **implementation**: understand their business, tweak the system.
   - (Those % numbers are rough rules of thumb to get you started, not from the lesson - adjust once you have your own data.)
4. **Diagnose inside the bottleneck - one suspect at a time.** For "no replies", the lesson names three suspects: **message**, **offer**, **volume**. Change only one per test (e.g. same message, new offer) so you know what worked.
5. **Write one sentence:** "My bottleneck this week is ___, and I'll fix it by ___." Pin it where you'll see it.
6. **Spend most of your work time on that sentence.** Anything else (new tools, new lessons, logo redesigns) goes on a "later" list.
7. **Re-count next week.** If the numbers at that stage improved, the bottleneck has moved - go back to step 3 and find the new one.

## 4. Testing
Ask yourself:
- **"Can I point to one number that shows where things stop?"** If your answer is a feeling ("I think my outreach is bad") and not a number ("120 sent, 1 reply"), you haven't found it yet.
- **"Is this the FIRST broken stage?"** Fixing your sales call script is useless if nobody replies to get on a call.
- **"Did most of my hours this week go into it?"** Check your calendar or commit log honestly.
- **"After a week, did the number at that stage go up?"** Yes → the neck moved, find the next. No → try the next suspect inside the same stage.

## 5. How this exact example was applied
*(Illustrative numbers - replace them with your own.)*
Say the agency offer is an **AI lead-capture + booking assistant for local tutoring centres** - a natural fit since you already built the AI tutor and quiz flows on TitanStudy, so the TitanStudy site itself is your **prototype/demo**.

**Before (a typical month without this lesson):**
| Stage | Count |
|---|---|
| Prototype | Yes (TitanStudy AI tutor demo) |
| Leads | 220 tutoring centres scraped from Google Maps |
| Outreach sent | 140 cold emails |
| Replies | 2 (1.4%) |
| Calls | 0 |
| Clients | 0 |

Time spent that month: building a new n8n workflow for a client who doesn't exist yet, and learning a new vector-database tool.

**Diagnosis with the lesson:** prototype ✔, leads ✔, volume ✔ (140 is enough to judge). First stage that breaks = **Replies**. Bottleneck = **outreach message or offer**. The new n8n workflow and vector-DB study were "painting the bottle".

Looking at the email: it opened with "We build custom AI automation solutions for businesses" - vague, about you, no result. Offer was "a free consultation", which nobody wants.

**After (the fix - one suspect at a time):**
- Week 1, change the **offer** only: *"I recorded a 60-second video of an AI assistant answering parent questions and booking trial lessons for a centre like yours - want me to send it?"*
- Week 2, if replies rise above ~4%, the bottleneck has moved to **Calls**. Now read every reply thread, find where people go quiet, and tighten the qualification questions (how many enquiries a week do they get? who answers them now?).

**Optional automation:** in n8n (flow.titanstudy.com) a **Schedule Trigger** (every Monday) → **Google Sheets** node (read your outreach tracker rows) → **Code** node (count rows per status: sent / replied / call / won, and compute each stage's %) → **Telegram** or **Gmail** node sends you: *"Sent 60, replied 1 (1.7%). Bottleneck: Replies → test the offer."* That way the check happens every week without you remembering.

## 6. How YOU would apply it
- **What stage am I at, honestly** - and what number proves it?
- **What did I spend last week's hours on** - and how much of it was on my bottleneck?
- **If my bottleneck is replies, which suspect am I testing this week** - message, offer or volume - and am I changing only that?
- **What new thing am I learning "because it's next"** that doesn't unblock my stage at all?
- **What would the next bottleneck be** once this one moves - and am I ignoring it until then?

**When this is the wrong tool: when you don't have enough activity to see anything (a handful of messages, one call) - there's no bottleneck to diagnose yet, just do more volume. It's also wrong when the problem is obvious and you're using "diagnosis" to avoid doing the hard, boring work; and wrong for emergencies (a client's live system is broken - fix that first, no analysis needed).**

## 7. When you want to... figure out what to work on so you actually get clients
1. Write down the steps it takes to get a client: have something to show → find businesses → message them → they reply → you talk → they say yes → you build it for them.
2. Count how many you got at each step over the last few weeks.
3. Start at the top. Find the first step where the number is zero or really small.
4. That step is your "blocked pipe". Only work on that this week.
5. If it's "nobody replies", try changing one thing: the message, what you're offering, or how many you send.
6. Next week, count again. If the blocked step got better, find the next blocked step and repeat.
