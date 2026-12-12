# HOW-TO - Turn an empty to-do list into your next moves

Applying *Theres Always Work to Do* to **TitanStudy** (your tutoring and quiz website, titanstudy.com, plus its AI tutor prompts and the n8n flows behind it).

## 1. What problem this solves
**Are you facing this?** You've fixed the bug you planned to fix on TitanStudy, the quiz page loads, no student has emailed you, and it's 4pm. You think "TitanStudy's fine, nothing to do today", and you open YouTube. A week later the site looks exactly the same, no new students have signed up, and you can't say where the week went.

This lesson fixes **idle time you've mislabelled as "done" time**. It gives you a repeatable way to make a new list when the old one runs out, so a quiet day still moves the project forward.

**It IS the fix when:** your planned tasks are finished, you feel "done" before the day is over, you're waiting on someone (a client, a reply, a deploy), or the project feels "finished" but isn't growing.

**It is NOT the fix when:** you're exhausted, ill, or you've already done a long focused day and need sleep or real time with family. The lesson itself says rest is fine **if you own it**. It's also not the fix if your list is *overflowing*. Then the problem is choosing what to do first, not finding more work.

## 2. Before you start
- **No money, no API key, no server.** This is a thinking method.
- A place to write the new list. Any of these work:
  - A plain text file or notebook.
  - **The tool in this lesson's build folder:** open `build/index.html` in any browser (double-click it). It runs offline and saves to your browser only.
  - Free task apps if you like them: Todoist (https://todoist.com) or Notion (https://www.notion.so).
- The checklist: `build/empty-list-protocol.md` (print it or keep it open).
- 15 minutes.

## 3. Step-by-step
1. **Check that the big tasks really are done.** Look at the 1-3 major tasks you planned for today. If one isn't finished, go back to it. This method is for *after* that.
2. **Catch the sentence.** When you think "nothing left to do", stop and say it out loud. Then pick one of two honest versions:
   - "I'm **choosing** to rest now. My next move tomorrow is ___." → write the blank, then rest without guilt. Finished.
   - "I've got time and energy, so let me look again." → go to step 3.
3. **Ask the three questions** about TitanStudy, one line each:
   - What can I **improve**?
   - What's **missing**?
   - What can I **learn or build** right now?
4. **Walk the five verbs.** For each one, write ONE concrete task that would take under 60 minutes:
   - **Organize:** tidy something messy (quiz bank, folders, n8n workflow names).
   - **Optimize:** make something faster, cheaper or better (a slow page, a weak prompt, a flow that fails sometimes).
   - **Document:** write down how something works so future-you (or a helper) doesn't have to work it out again.
   - **Learn:** one skill gap that's holding the project back.
   - **Reach out:** one message to a real person: a student, a parent, a teacher, a possible partner.
5. **Pick one.** Choose the task that most helps students sign up or stay. If you can't tell, pick **reach out**, because that's the one people skip most.
6. **Do it now**, with a timer set for 25-60 minutes.
7. **Log it.** One line: date, verb, what you did, what changed. That log becomes your proof on days you feel you did nothing.
8. **Leave a seed.** Before you stop for real, write the next move at the top of tomorrow's list, so tomorrow never starts empty.

## 4. Testing
Ask yourself at the end of the day:
- **"Did I do anything after my list ended, or did I own a clear choice to rest?"** If the answer is "neither, I just drifted", you skipped step 2.
- **"Can I name 5 things on TitanStudy I could improve right now, in under a minute?"** If you can, the habit is working. If your mind goes blank, you've stopped looking.
- **"Is tomorrow's first task already written down?"**
- After a week: does your log have at least one entry on each "quiet" day? Has at least one entry been a **reach out**?

## 5. How this exact example was applied
**Before:** A Tuesday. You planned to fix the bug where the quiz results page showed the wrong score. It's fixed by 3pm. Your thought: *"TitanStudy's working, nothing else to do."* You stop. Nothing else happens on the site that week.

**After (running the method):**

*Step 2:* "I still have 2 hours and I'm not tired, so I'll look again."

*Step 3, the three questions:*
- Improve: the AI tutor gives answers that are too long. Students on phones scroll forever.
- Missing: when a student fails a quiz, nothing follows up. They just leave.
- Learn/build: I don't know how to send emails from n8n yet.

*Step 4, the five verbs, one task each:*

| Verb | Concrete TitanStudy task (under 60 min) |
|---|---|
| Organize | Rename the n8n workflows at flow.titanstudy.com from "My workflow 3" to clear names like `quiz-submitted → grade → save`. Add tags: `titanstudy`, `prod`, `test`. |
| Optimize | Edit the AI tutor system prompt. Before: *"You are a helpful tutor. Explain the answer to the student."* After: *"You are TitanStudy's tutor for students aged 12-18. Explain in at most 5 short sentences. End with one check question so the student proves they understood. If they're wrong twice, give a worked example instead of repeating yourself."* |
| Document | Write `HOW-QUIZ-GRADING-WORKS.md`: Webhook node receives the quiz → Code node scores it → database node saves the result. Note which credentials each node uses and what to do if the webhook returns a 500 error. |
| Learn | 30 minutes on n8n's Send Email node and the Wait node (docs: https://docs.n8n.io). |
| Reach out | Message 3 students who used the site this month: "What's the one thing that would make TitanStudy more useful before your exams?" |

*Step 5, pick:* the missing follow-up after a failed quiz affects whether students come back, so do that one. It also uses the "learn" item.

*Step 6, do it:* in n8n, add to the existing quiz flow: **Webhook** (quiz submitted) → **IF** node (`score < 50%`) → **Wait** node (1 hour) → **Send Email** node: *"Tough quiz! Here are the 3 topics you missed, plus a 5-minute practice set: [link]"*. Test it with a dummy student account.

*Step 7, log:* `2026-09-24 | Optimize+Learn | Added low-score follow-up email to quiz flow | Failed students now get a practice link 1h later.`

*Step 8, seed:* tomorrow's first task is "Send the 3 reach-out messages."

**Result:** a "finished" Tuesday afternoon produced a new feature, a better tutor prompt idea, and tomorrow's first task, instead of nothing.

## 6. How YOU would apply it
- When did I last say "nothing to do" about TitanStudy, my bots, or my n8n flows? What did I actually do with that time?
- If a stranger used titanstudy.com for 5 minutes, what's the first thing that would annoy them? Is it on my list?
- Which of the five verbs do I always skip? (For most builders it's **document** and **reach out**.)
- Am I waiting for something (a reply, a client, a market to move on Polymarket) and calling it "nothing to do"? What could I build while I wait?
- When I rest, do I own it ("I'm choosing to stop"), or do I pretend I'm finished?

**When this is the wrong tool:** Don't use this when you're actually burnt out, unwell, or have already done a full, hard day. Then the honest move is to rest and own it, and inventing more tasks just wears you down. Don't use it as a reason to pile up busywork (renaming files for the fifth time) instead of the one hard task you're avoiding. "There's always work" means *useful* work, not *any* work. And don't use it to keep fiddling with a trading bot's settings when the right move is to leave it alone and let it collect data.

## 7. When you want to... keep making progress after your to-do list runs out
**Step 1.** Finish the important things you planned today first.

**Step 2.** When you catch yourself thinking "I'm done, nothing left", stop and decide honestly: am I *choosing* to rest, or did I just stop looking?

**Step 3.** If you're choosing to rest, fine. Write down tomorrow's first job, then go and rest without feeling guilty.

**Step 4.** If you still have time and energy, ask: what could be better, what's missing, and what could I learn or make right now?

**Step 5.** Write one small job for each of these five words: **tidy up, improve, write down how it works, learn, message someone.**

**Step 6.** Pick the one that helps your project most (if unsure, message someone), and do it for up to an hour.

**Step 7.** Write one line saying what you did. Then write tomorrow's first job so you never start the day with an empty list.
