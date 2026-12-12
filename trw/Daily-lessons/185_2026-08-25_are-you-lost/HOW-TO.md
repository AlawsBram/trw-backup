# HOW-TO - Rewind to your last proven step and take the next one

Applying **Are You Lost** to **your AI-Automation agency path (niche -> demo -> lead finder -> outreach -> calls -> client)**.

## 1. What problem this solves
**Are you facing this?** You've watched a pile of campus lessons. You have a half-built lead finder in n8n at flow.titanstudy.com, a Google Sheet with 14 rows in it, a draft outreach message you never sent, and you've just spent two evenings looking at how to build a slick agency website and a voice-agent demo. You open your laptop and honestly can't say what you should do today. Every new lesson makes it worse.

**This is the fix when:** you feel busy but stuck, you have many half-finished things, you came back after a break, or you jumped ahead in the course.

**This is NOT the fix when:** you know exactly what the next step is and you're just avoiding it (that's discipline, not being lost), or when a specific technical error is blocking you (e.g. an n8n node throwing a 401 error) - then you debug or ask for help with that error directly.

## 2. Before you start
- A pen and paper, or any notes app. That's it.
- Optional: the checklist in this lesson's `build/` folder - `build/rewind-checklist.md` (print or copy it) and `build/index.html` (open it in any browser by double-clicking; it runs offline).
- Optional, for step 7: your Real World campus chat (https://app.jointherealworld.com) to ask the captains a precise question.
- **No money, no API key, no server needed.**

## 3. Step-by-step
1. **Stop adding input (10 minutes).** No new lessons, videos or threads today until you finish this method. Close the tabs.
2. **Write the ladder.** List the steps of the process in order. For the agency path: (1) chosen niche, (2) working demo/prototype, (3) lead finder returns real leads, (4) a list of 50+ qualified leads, (5) outreach messages actually sent, (6) replies received, (7) calls booked, (8) calls held, (9) first paying client, (10) delivered and paid, (11) "advanced" stuff (website, scaling, fancy features).
3. **Attach proof to every rung.** Next to each step, write the *evidence* that would prove it's done - a link, a screenshot, a number. "I watched it" and "I kind of tried it" are not proof.
4. **Walk backwards from the top.** Start at the highest step you *think* you're on. Can you show the proof right now? No? Go down one rung. Repeat until you hit a step where the answer is a clear yes. That is your **last proven step** (solid ground).
5. **Name the next required action.** Look only at the rung directly above solid ground. Write ONE sentence: "My next action is ___, and it's done when ___."
6. **Park the future.** Anything you were worrying about that sits 2+ rungs higher goes on a "LATER" list. You are not allowed to work on it this week.
7. **Pin down the stuck point.** Ask: *why* didn't I do that next step? Skipped it? Took a break? Got distracted by something shinier? Don't know how? If you don't know how, write one specific question and post it in the help channel.
8. **Execute.** Do the next action today. When it's proven, climb one rung and repeat from step 5.

## 4. Testing
Ask yourself these three questions. If you can answer all three in one sentence each, you did it right:
- "What is my last proven step, and what's the proof?" (a link or a number, not a feeling)
- "What is the ONE next action, and how will I know it's done?"
- "What's on my LATER list that I've stopped worrying about?"

If your answer to the first question contains "I watched", "I sort of", or "I think", you haven't gone back far enough - go down another rung.

## 5. How this exact example was applied
**Project:** the student's AI-automation agency outreach, run on their self-hosted n8n (flow.titanstudy.com).

**Before (feeling lost):**
- n8n workflow "Lead Finder" exists: `Manual Trigger` -> `HTTP Request` (Google Maps / Places API search for "driving schools in Manchester") -> `Code` (clean the results) -> `Google Sheets` (Append Row). It ran once and put 14 rows in the sheet - 9 had no email or website.
- Zero outreach emails sent.
- Current focus: designing an agency landing page and watching advanced lessons on voice agents.
- Feeling: "I don't know what to do, maybe I need a better course on lead-gen."

**The rewind:**
| Rung | Claimed? | Proof right now? |
|---|---|---|
| Advanced website | working on it | not needed yet - **future problem** |
| Outreach sent | no | 0 sent |
| 50+ qualified leads | "kind of" | only 5 usable rows -> **not proven** |
| Lead finder returns real leads | yes | ran once, 14 results, most unusable -> **shaky** |
| Working demo | yes | Loom video of a booking chatbot for a driving school -> **proven** |
| Niche chosen | yes | "driving schools" written down -> **proven** |

**Last proven step:** demo built for a chosen niche (driving schools).
**Stuck point:** the lead finder doesn't produce *usable* leads, so outreach never started. The website problem was three steps in the future.

**After:**
- Next required action written: *"Fix the lead finder so one run gives 50+ driving schools that each have a website; done when the sheet has 50 rows with a website column filled."*
- Concrete fix in n8n: add pagination to the `HTTP Request` node (loop on `next_page_token`), run 5 town searches via a `Split In Batches` / `Loop Over Items` node, add an `IF` node that drops rows where `website` is empty, then `Google Sheets` Append.
- Question posted to the help channel: *"My Places API search only returns 20 results per call - how are people paging through results in n8n?"* (specific, answerable, instead of "I'm lost with lead gen").
- LATER list: agency website, voice-agent demo, retainer pricing.
- Two days later the sheet had 63 usable rows and the student moved up one rung: write and send the first 20 outreach emails.

## 6. How YOU would apply it
- What is the last thing in my agency path I can show *proof* of - a link, a sheet, a number?
- Which steps have I ticked off only because I watched the lesson?
- What am I currently worrying about that only matters 2-3 steps from now?
- Exactly when did I become lost - after a break, after skipping a step, or after jumping ahead?
- What single, specific question would unblock my very next step if I asked a captain today?

**When this is the wrong tool:** if you already know the next step and are simply not doing it, rewinding is just a fancy way to procrastinate - go do the step. If a concrete error message is blocking you (a failing API call, a broken node), skip the soul-searching and debug or ask about that exact error. And if your proven steps show the whole direction is wrong (e.g. 200 messages sent, zero replies), that's a strategy review (niche/offer), not "being lost".

## 7. When you want to... figure out what to do next when you're confused
1. Stop watching new videos for today.
2. Write down, in order, the steps you're supposed to go through.
3. Next to each step, write what would prove you really did it.
4. Start from the furthest step and go backwards until you find one you can really prove.
5. Look only at the very next step after that one.
6. Write it as one sentence: what you'll do and how you'll know it's done.
7. Put everything else you were worrying about on a "later" list.
8. If you don't know how to do that next step, ask someone one clear question about it.
9. Do it. Then repeat from step 5.
