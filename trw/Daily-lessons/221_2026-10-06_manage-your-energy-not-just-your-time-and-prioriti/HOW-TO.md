# HOW-TO - Stop your automations from stealing your rest

Applying *Manage Your Energy, Not Just Your Time and Priorities* to **your self-hosted n8n automations at flow.titanstudy.com**.

## 1. What problem this solves
**Are you facing this?** You're at dinner, or in bed, and your phone buzzes: an n8n error email, "workflow failed", a webhook timed out. Nothing is on fire - it can wait until morning - but now your brain is in the n8n editor, guessing which node broke. You're physically with your family and mentally debugging, which is exactly what the lesson calls out. The next morning you're foggy and you fix it slower than if you'd just slept.

The fix: a **quiet-hours alert router** - one n8n workflow that catches every alert from your other workflows, lets **truly urgent** ones (site down, payment failed, bot losing money) ping you instantly, and **holds everything else** in a queue that arrives as one calm digest at 08:30.

**This IS the fix when** the thing draining you is a stream of small, non-urgent alerts and the habit of checking "just in case".
**This is NOT the fix when** you're exhausted because of sleep, food or no exercise (no workflow fixes that - see `build/energy-shutdown-checklist.md`), or when your automations are genuinely broken all the time (then fix the workflows in work hours - silencing alerts would just hide real problems).

## 2. Before you start
- **Your n8n** at https://flow.titanstudy.com (already self-hosted - no extra server, no money).
- **A Telegram account** and a free bot:
  - Make a bot with **@BotFather**: https://t.me/BotFather → `/newbot` → copy the **bot token** (a password-like key that lets n8n send messages as your bot).
  - Get your **chat ID** (the number that says "send it to me") with **@userinfobot**: https://t.me/userinfobot → it replies with your ID.
  - n8n Telegram docs: https://docs.n8n.io/integrations/builtin/credentials/telegram/
- **No paid API key**, no new server, no cost.
- The ready-made workflow: `build/n8n/workflow.json` in this folder.

## 3. Step-by-step
**Part A - the thinking pass (10 minutes, pen and paper):**
1. List every alert you got in the last 7 days (n8n error emails, Telegram pings, Discord).
2. For each, ask: "If I learned about this at 08:30 tomorrow instead of now, would anything real be lost?" If no → **can wait**. If yes (money lost, students can't log in, a client's live system down) → **urgent**.
3. Write down your **work hours** (e.g. 09:00-19:00) and the **keywords** that mean urgent (e.g. `site down`, `payment failed`, `stripe`, `login`).

**Part B - install the router:**
4. In n8n: **Workflows → Add workflow → ⋯ menu → Import from File** → pick `build/n8n/workflow.json`.
5. Open both **Telegram** nodes ("Ping Me Now" and "Send Morning Digest") → **Credential → Create new** → paste the bot token. Replace `YOUR_TELEGRAM_CHAT_ID` with your chat ID.
6. Open the **"Classify Urgency"** Code node. At the top, edit `WORK_START`, `WORK_END`, `URGENT_WORDS` to match Part A.
7. Check **Settings → Timezone** on the workflow is *your* timezone (otherwise "quiet hours" will be at the wrong time).
8. **Save** and toggle the workflow **Active** (the queue only remembers items in active/production runs).
9. Hook your other workflows into it. For each important workflow: **Settings → Error workflow → "Quiet Hours Alert Router"**. Now any failure goes to the router, not your inbox.
10. For custom alerts (e.g. "new TitanStudy signup failed to sync"), add an **HTTP Request** node in that workflow that POSTs to the router's production webhook URL `https://flow.titanstudy.com/webhook/quiet-hours-alert` with JSON `{"source":"...","message":"...","level":"info|warning|critical"}`.
11. Turn off n8n's own failure emails / phone notifications for those workflows so the router is the only door.

**Part C - the human side (the part no workflow can do):**
12. At the end of work, run the **shutdown ritual** in `build/energy-shutdown-checklist.md`: write tomorrow's first task, close the n8n tab, say "shutdown complete". Then be 100% wherever you are.

## 4. Testing
- **Off-hours non-urgent test:** outside work hours, run:
  `curl -X POST https://flow.titanstudy.com/webhook/quiet-hours-alert -H "Content-Type: application/json" -d '{"source":"test","message":"weekly report slow","level":"info"}'`
  Good result: **no Telegram ping**. The execution shows "Queue For Morning" with `queued: 1`.
- **Urgent test:** same command with `"message":"TitanStudy site down"`. Good result: **instant Telegram ping** starting with 🚨.
- **Digest test:** open "Every Morning 08:30" and click **Execute step** (or wait). Good result: one message "☀️ Morning digest - 1 item(s)" listing the queued alert. Run it again → nothing sent (queue was emptied).
- **The real test (energy):** after a week, ask yourself: *"How many evenings was I pulled back into work by an alert that could have waited?"* If the answer dropped to zero, and no genuinely urgent problem was missed, you did it right.

## 5. How this exact example was applied
**Before:** Four TitanStudy workflows on flow.titanstudy.com (quiz-result emailer, new-signup → Google Sheet sync, AI tutor feedback logger, weekly report) each sent n8n's default failure email. A Google Sheets rate-limit error hit at 21:40 on a Sunday - harmless, it retried fine - but the phone buzzed during family dinner and the rest of the evening was spent "just checking" the n8n executions list. Monday morning: tired, foggy, slow.

**After:** The **Quiet Hours Alert Router** workflow (`build/n8n/workflow.json`):
- **Error Trigger** ("Any Workflow Failed") - set as the *Error workflow* on all four TitanStudy workflows.
- **Webhook** ("Alert In", `POST /webhook/quiet-hours-alert`) - for custom alerts from HTTP Request nodes.
- **Code** ("Classify Urgency") - urgent if `level` is `critical` or the text contains a word like `site down`, `payment`, `stripe`, `login`; otherwise urgent only during work hours (09:00-19:00, Mon-Sat).
- **IF** ("Send Now?") → **Telegram** ("Ping Me Now") for urgent, or **Code** ("Queue For Morning") which stores it in the workflow's static data (n8n's small built-in memory per workflow).
- **Schedule Trigger** ("Every Morning 08:30") → **Code** ("Build Digest") → **Telegram** ("Send Morning Digest").

Same Sunday 21:40 Sheets error now: silently queued. Monday 08:30 one message: "☀️ Morning digest - 1 item(s): [n8n error] Signup → Sheet sync: 429 Too Many Requests". Fixed in 5 minutes with a fresh head. Meanwhile, if the quiz site's Stripe webhook fails at 23:00, the 🚨 ping still comes instantly - so the rest is safe rest, not "ignoring things and hoping".

## 6. How YOU would apply it
- Which alert last pulled me out of family time or rest - and was it *actually* urgent?
- If my phone were the only way work could reach me after 19:00, what are the **only 3 things** allowed through?
- When did I last "rest" while mentally debugging? What would have let me switch off fully - a written note for tomorrow, a closed tab, a silenced channel?
- Am I in a sprint (a launch, a client deadline) or have I been "sprinting" for months? When is the planned recovery?
- What's my first brain-fog sign (re-reading lines, silly bugs, snapping)? What will I do the moment I notice it?

**When this is the wrong tool:** If your problem is that you sleep five hours, skip meals and never move, a workflow is a distraction - fix the fuel first. If your automations fail every day, don't hide the alerts - spend work hours making them reliable. And if a client is paying you for a live 24/7 system with a real on-call promise, you can't just queue their alerts; agree an on-call window with them instead.

## 7. When you want to... rest properly without your work chasing you
1. **Step 1:** Your brain and body are like a car - they need fuel stops (sleep, food, water, movement) or they break down.
2. **Step 2:** Resting only works if your mind stops too. Being at dinner while thinking about work isn't rest.
3. **Step 3:** Write down which work messages are *truly* emergencies and which can wait until morning.
4. **Step 4:** Set up a helper (the n8n workflow in this folder) that lets emergencies through right away and saves everything else for one morning message.
5. **Step 5:** At the end of each work day, write tomorrow's first task, close your work, and say "done for today".
6. **Step 6:** When you rest, rest fully. When you work, work fully, with short water-and-walk breaks.
7. **Step 7:** After a week, check: fewer evenings ruined, nothing important missed? Then it's working.
