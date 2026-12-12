# HOW-TO - Write your next list when the first one runs out
Applying "Theres Always Work to Do" to TitanStudy, your online tutoring and quiz website (titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You've fixed the bug on titanstudy.com, answered the support emails, and the n8n flows are green. It's 4pm and you think "TitanStudy's fine, nothing else to do today." Then you scroll, game, or start a "research" rabbit hole. A week later the site is exactly where it was: same quiz pages, same tutor prompt, same number of students. Nobody is your boss on TitanStudy, so nobody is going to hand you the next task. If you don't write it, it never exists.

**This IS the fix when** your required tasks are done, you have time and energy left, and you feel "finished" even though the business hasn't grown.

**This is NOT the fix when** you're actually exhausted, it's a planned rest or family block, or your list isn't done yet. In those cases finish the list or rest on purpose. This lesson isn't about grinding 18 hours. It's about being honest about why you're stopping.

## 2. Before you start
- **Nothing to pay for. No API key, no server, no account.**
- A notes app or a text file. Plain markdown works, or a free [Notion](https://www.notion.so) or [Google Docs](https://docs.google.com) page.
- The ready-made menu in this folder: `build/next-move-menu.md` (5 buckets pre-filled with TitanStudy tasks).
- Optional: open `build/index.html` in any browser (double-click it). It's an offline picker that hands you one next move, plus an "honest stop" button. No internet needed.
- Optional, for the reach-out bucket: your TitanStudy Google Search Console ([search.google.com/search-console](https://search.google.com/search-console)) and your n8n at flow.titanstudy.com, both of which you already have.

## 3. Step-by-step
1. **Finish the real list first.** The lesson says rest is only legit once your *major* tasks are done. Tick them off.
2. **Catch the sentence.** When "nothing left to do" pops into your head, stop. Treat it as a signal, not a fact.
3. **Make the honest call (30 seconds).** Ask: "Am I stopping because I *choose* to (family, sleep, planned rest), or because I've stopped looking?" If you're choosing, write one line in your log: `Stopped at 16:10 - chose family dinner. Major tasks done: yes.` Then actually rest, guilt-free. Otherwise go to step 4.
4. **Run the 4 questions on TitanStudy (5 minutes, write the answers down):**
   - What can I **improve**? (e.g. the quiz page with the highest drop-off)
   - What's **missing**? (e.g. no email after a student finishes a quiz)
   - What can I **learn**? (e.g. how to write better tutor-prompt guardrails)
   - What can I **build** right now? (e.g. a "weak topics" summary at quiz end)
5. **Sort the answers into the 5 buckets:** Organize, Optimize, Document, Learn, Reach out. Use `build/next-move-menu.md`. A bucket you haven't touched this week usually holds the most useful task.
6. **Pick ONE move that fits the time you have** (15, 30 or 60 minutes). Small is fine. The goal is momentum, not a giant project.
7. **Do it, then write one line about it** in the "Next-move log" at the bottom of the menu: date, bucket, what you did, result.
8. **Before you close the laptop, write tomorrow's first move.** Then tomorrow starts with momentum instead of a blank page.

## 4. Testing
Ask yourself these at the end of the day:
- "Did I say 'nothing to do', or did I say either 'I chose to stop because ___' or 'next move is ___'?" Only the last two pass.
- "Is there at least one line in my next-move log today that nobody asked me to do?"
- At the end of the week: "Did I touch all 5 buckets at least once?" If one bucket is still empty, that's tomorrow's first move.
- Proof over feelings: after 2 weeks you should be able to point at real changes on titanstudy.com (a better page, a new flow, a written doc, a sent message). If the log is full but the site looks the same, you're picking busywork, so lean towards **optimize** and **reach out**.

## 5. How this exact example was applied
**Before (a typical TitanStudy day):** Fixed a broken quiz answer, replied to 3 parent emails, checked n8n executions at flow.titanstudy.com were all green. 3:30pm: "TitanStudy's sorted, nothing else to do." Rest of the afternoon went on YouTube.

**After (same day, applying the lesson):** At 3:30pm the "nothing to do" thought got caught. Major tasks were done, but there was no family plan, so it was not an honest stop. 5-minute question pass:
- *Improve:* the AI tutor sometimes just gives students the final answer.
- *Missing:* nobody hears from TitanStudy after they finish a quiz.
- *Learn:* how other quiz sites word their score pages.
- *Build:* a follow-up email for quiz finishers.

Sorted into buckets and one move picked per slot:
- **Optimize (30 min):** added one rule to the AI tutor system prompt. Before: `You are TitanStudy's friendly tutor. Help the student with their question.` After: `You are TitanStudy's friendly tutor. Never give the final answer first. Ask the student what they've tried, then give ONE hint. Only show the full solution after two hints or if the student asks for it directly.` Tested it on 3 old student questions.
- **Build (logged for tomorrow, 60 min):** an n8n flow at flow.titanstudy.com: **Webhook** node (the quiz-finished event from the site) → **IF** node (score under 60%) → **Gmail** node sending "here are the 3 topics to revise, plus a link to the matching practice quiz". Written as tomorrow's first move.
- **Document (10 min):** wrote down in a `PROMPTS.md` file why the "hint first" rule was added, so future-you remembers.

Log line written: `2026-08-24 | Optimize | tutor prompt now hint-first | tested on 3 Qs, all gave hints not answers`. One afternoon that would have been lost now has a shipped improvement plus a ready first move for tomorrow.

## 6. How YOU would apply it
- When did I last say "nothing to do" about TitanStudy, and what was actually going on: tired, choosing rest, or just not looking?
- Which of the 5 buckets have I avoided for the longest? (For most builders it's **reach out** and **document**.)
- What's one thing I'm waiting for a student, parent or user to *ask* for, that I could just start now?
- If a competitor quiz site worked on their site for the extra hour I'm about to waste, what would they improve first?
- Did I write tomorrow's first move before stopping today?

**When this is the wrong tool:** when you're running on empty (sick, little sleep, burnt out), when the time is planned for family, school or sleep, or when your core list isn't even done. Inventing new tasks then is just running away from the hard ones. It's also the wrong tool if "finding more work" turns into busywork, like recolouring buttons for the third time or tweaking a trading-bot setting you already tested, just to feel productive. A next move has to make TitanStudy actually better, not only fill the hour.

## 7. When you want to... keep making progress after your to-do list is finished
1. Do the important stuff on your list first.
2. When you catch yourself thinking "I'm done, there's nothing else," pause.
3. Be honest. If you really want to stop for something you value (family, sleep), say so out loud or write it down, then stop without feeling bad.
4. If you're not really choosing to stop, spend 5 minutes asking: what could be better, what's missing, what could I learn, what could I make?
5. Put each answer into one of five boxes: tidy up, make better, write it down, learn, contact someone.
6. Pick one small thing that fits the time you have and do it.
7. Write one line saying what you did.
8. Before you finish, write the first thing you'll do tomorrow.
