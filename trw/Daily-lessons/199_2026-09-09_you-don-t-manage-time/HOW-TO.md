# HOW-TO - Sort your agency day into the 4 boxes and protect your outreach

One line: Applying **You Don't Manage Time** to **your AI-Automation agency work** (client outreach, lead follow-ups, building and selling AI systems).

## 1. What problem this solves
**Are you facing this?** You meant to send 20 outreach messages today. Then you answered Discord pings and checked whether your n8n workflows were still green. You tweaked your agency website's hero section again, watched two "AI news" videos and tidied your Notion. Now it's 11pm and you've sent 3 messages. You say "I just don't have time for outreach." Meanwhile your pipeline (your list of possible clients and where each one is in the sales process) is empty, and that's why no money is coming in.

**This is the fix when:** you have enough hours, but they leak into low-value tasks. The important, growth-building work (outreach, follow-ups, demo prototypes, skill practice) keeps getting pushed to "tomorrow".

**This is NOT the fix when:** you truly have no free hours (school plus a job plus family duties take your whole day). Then you need to cut commitments, not re-sort them. It's also not the fix when you don't know *how* to do the task. If you skip outreach because you don't know what to write, the problem is skill, not priority. Go to the outreach lessons first.

## 2. Before you start
- **Pen and paper**, or any notes app. That's enough.
- **Optional:** the ready-made board in this folder: `build/index.html`. Open it in any browser (Chrome, Firefox, Edge). It works offline and saves your tasks in your own browser.
- **Optional:** a free calendar to block your Box 2 time: Google Calendar https://calendar.google.com
- **Optional (for Box 3 automation later):** your self-hosted n8n at flow.titanstudy.com, which you already run.
- **Cost:** no money, no API key (a secret password that lets a program use a paid service), no server needed.

## 3. Step-by-step
1. **Brain-dump (5 min).** Write down *every* task in your head for today and this week: client work, outreach, DMs to answer, things to learn, things you "should" fix. One line each. Don't sort yet.
2. **Tag each task with two questions.**
   - *Important?* Does it move money, a client result, or your skills forward? If you never did it, would your agency be worse off in a month? Yes means **important**.
   - *Urgent?* Is there a real deadline today, or a real person or system that breaks if you wait? Yes means **urgent**. A buzzing phone is **not** a deadline.
3. **Drop them into the 4 boxes.**
   - Important + Urgent → **Box 1: DO**
   - Important + Not urgent → **Box 2: SCHEDULE**
   - Urgent + Not important → **Box 3: DELEGATE / BATCH / AUTOMATE**
   - Neither → **Box 4: DELETE**
4. **Do Box 1 first.** Fix the broken client workflow. Prep for the sales call. Nothing else until these are done.
5. **Put Box 2 on the calendar as fixed blocks.** For example: "Outreach 9:00–10:00, 20 messages" and "Follow-ups 10:00–10:30". Treat them like a client meeting you can't cancel. After Box 1, go **straight back** to these blocks.
6. **Batch Box 3 into one slot.** Answer DMs and notifications together, for example in one 20-minute window at 17:00. Note any Box 3 task you do more than 3 times a week. That's an automation candidate.
7. **Delete Box 4.** Cross it out for real. "Change logo" and "reorganise Notion" are gone.
8. **End-of-day check (3 min).** What got done in Box 2? Anything you postponed goes to tomorrow's *first* Box 2 block, and only if you truly couldn't do it.
9. **Weekly (Sunday, 15 min).** Do the same brain-dump for the whole week. Block Box 2 time for every weekday before the week starts.

## 4. Testing
Ask yourself at the end of each day:
- **"Did my Box 2 block happen, yes or no?"** If outreach or follow-ups didn't happen 2 days in a row, your blocks aren't protected. Make them earlier in the day.
- **"How much of today went to Box 3 and Box 4?"** Make a rough guess. If it's more than Box 2, your tags are too generous. You're calling things "urgent" just because they're loud.
- **After one week:** count outreach messages sent and follow-ups done. Compare with the week before. More messages and the same hours means it worked.
- **The honest test:** when you say "I don't have time for X", can you point to the Box 4 task that took X's place? If you can, the lesson has landed.

## 5. How this exact example was applied
A real-feeling agency Tuesday, before and after.

**Before (no matrix). The to-do list in the order things grabbed attention:**
1. Reply to Discord / Telegram notifications
2. Check if the n8n lead-scraper workflow ran (it did)
3. Redo the agency logo (version 5)
4. Watch a "new AI agent tool" video
5. Fix client's broken n8n workflow: the **Gmail Trigger → OpenAI → Google Sheets** chain stopped logging leads
6. Sales call with a dental clinic at 15:00 (prep)
7. Send 20 cold outreach messages
8. Follow up with the 6 leads who opened last week's email
9. Build a demo of an **AI receptionist** (an AI that answers a business's messages and books appointments) for the dental clinic
10. A friend asking "which is better, Make or n8n?"

Result: items 1–4 done, item 5 done late, the call was rushed, and items 7–9 were "tomorrow" again.

**After (the matrix):**

| Box | Tasks | What you do |
|---|---|---|
| **1. DO** (important + urgent) | #5 fix the client's Gmail Trigger → OpenAI → Google Sheets workflow (open the failed execution in n8n's **Executions** tab, read the error on the failing node, fix it, re-run). #6 prep for the 15:00 dental call | Morning, first thing |
| **2. SCHEDULE** (important, not urgent) | #7 20 outreach messages, #8 6 follow-ups, #9 AI receptionist demo | Calendar blocks: 10:30–11:30 outreach, 11:30–12:00 follow-ups, 16:00–17:30 demo build |
| **3. BATCH / AUTOMATE** (urgent, not important) | #1 notifications, #2 checking whether the workflow ran, #10 friend's question | One 20-min slot at 18:00. For #2: add an n8n **Error Trigger** node to the workflow that sends you a **Telegram** message only when a run fails, so you never manually check "is it green?" again. For #10: send them a link or a 1-line answer. |
| **4. DELETE** | #3 logo v5, #4 AI tool video | Gone |

**The difference:** before, the two tasks that actually make future money (#7, #8) got zero minutes. After, they get a protected 90 minutes, and the Box 3 "is my workflow alive?" habit turns into a 2-node automation (**Error Trigger → Telegram**) that removes it for good.

## 6. How YOU would apply it
1. Look at your last 3 days. **What Box 2 task (outreach, follow-ups, a demo, practice) slid every single day?** That's your first protected calendar block.
2. **Which "urgent" thing do I react to most?** Discord pings, email, checking bot or workflow status? Could I batch it into one slot or build an n8n alert so I only hear about it when it matters?
3. **What do I do that *looks* productive but brings no clients and no skill?** (Logo, website polish, new-tool tourism, Notion.) Name it and delete it this week.
4. **Is my Box 1 really Box 1?** Or did I mark it urgent because it was stressful, not because it has a real deadline?
5. **When this week starts, are my Box 2 blocks already on the calendar?** If not, Monday will decide for you.

**When this is the wrong tool:** when you genuinely have no free hours, the matrix only reshuffles an overloaded day. Drop commitments instead. It's also wrong for a real emergency (a live client system down, a trading bot losing money). Just act, don't sort. And don't use it for a 3-item day. If you spend 30 minutes colour-coding tasks you could finish in 20, the matrix has itself become a Box 4 task.

## 7. When you want to... stop feeling like you never have time for the stuff that actually grows your business
1. **Step 1:** Write every job you need to do on one list.
2. **Step 2:** For each one, ask two questions: *Does this really matter?* and *Does this really need doing today?*
3. **Step 3:** Matters and needs doing today: do it first.
4. **Step 4:** Matters but can wait: pick a fixed time for it on your calendar, and show up like it's an appointment. This is where your future clients come from, so guard it.
5. **Step 5:** Doesn't matter but is shouting at you (messages, pings): do them all together once a day, or hand them to someone or something else.
6. **Step 6:** Doesn't matter and isn't needed: don't do it at all.
7. **Step 7:** Each night, check whether your "matters but can wait" time actually happened. If it didn't, move it earlier tomorrow.
