# HOW-TO - Close every help-loop you open

Applying *What happens if you ask for help and do nothing* to your self-hosted n8n automations at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** You post in the campus chat: "my n8n webhook works in testing but returns 404 when TitanStudy's quiz page calls it." A captain replies in 10 minutes with the fix. You say "thanks, legend 🙏"... and then you don't touch that workflow for a week. Instead you start a new Telegram-bot workflow, watch a 40-minute video on vector databases (a special kind of database AI tools use to search text by meaning), and tidy up the colours of your node sticky-notes. A week later the quiz results still go nowhere, and you're in the chat asking a *new* question.

This **is** the fix when:
- you have answers sitting in chats, DMs or notes that you never applied;
- you feel busy every day but your projects don't actually change;
- you keep starting new workflows while old ones stay half-broken.

This is **not** the fix when:
- you applied the solution and it didn't work. That's a real technical problem. Go back with exact error messages and screenshots;
- you truly can't do it yet because you're missing something real (no server access, no API key, the client hasn't replied). Write down what you're waiting for and set a date to check again;
- you're burned out or ill. Rest is not procrastination.

## 2. Before you start
- **Nothing to pay for. No API key. No server.**
- Somewhere to keep a list. Pick one:
  - the ready-made tracker in this lesson: `build/index.html`. Open it in any browser and it saves on your own computer (it uses the browser's localStorage, a small private storage box on your machine);
  - or the paper/markdown version: `build/close-the-loop-log.md`;
  - or a free Google Sheet: https://sheets.google.com
- Your chat history: the TRW campus chats, your DMs, and any AI chats (ChatGPT / Claude) where you asked for help.
- For the worked example: your n8n editor at https://flow.titanstudy.com and the n8n Webhook node docs: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/

## 3. Step-by-step
This is a thinking-and-doing method, not a build. Do it once now (the "clean-up pass"), then make steps 6 to 8 a habit.

1. **Collect the open loops (15 min).** Scroll back 14 days through every chat where you asked for help. For each question that got an answer, write one row: *date, what I asked, the answer I got, who helped.*
2. **Mark the status of each row.** Use only three labels: **Applied + reported** (closed), **Applied, not reported** (half-open), **Not applied** (open).
3. **Interrogate every open one.** Write one honest sentence answering: *"Why didn't I do it?"* Then judge it: **valid** (blocked by something real outside you) or **not valid** (I got distracted, it felt boring, I started something shinier).
4. **Name the disguise.** For each "not valid", write what you did *instead*. That's your procrastination pattern (e.g. "started a new workflow", "watched tutorials", "asked a different question"). Seeing the pattern written down is the point.
5. **Shrink and schedule.** Pick the single open loop that matters most for money or users. Cut it into a fix you can finish in **one sitting (under 60 minutes)**. Put it in your calendar for today or tomorrow, as the *first* thing you work on.
6. **Execute: one problem only.** While you work on it, you are not allowed to open a new workflow, a new tutorial, or ask a different question. If something new pops up, write it on a "later" list and keep going.
7. **Report back.** Go to the same chat thread and post: *what you did, what happened, a screenshot.* Two lines is enough. Even "it worked, thanks" counts.
8. **Daily rule from now on.** Every time you ask for help, add a row to the log *immediately* with a deadline (default: 48 hours). Don't ask a new question while you have more than 2 open loops.

## 4. Testing
Ask yourself these, and be honest:
- **"Can I point to the exact thing that changed because of the help I got?"** A workflow that now runs, a page that now works, a message that got sent. If the answer is "I understand it better now", you haven't closed the loop.
- **"Did the helper hear back from me?"**
- **"Is my open-loop count going down week to week?"** After one week of the daily rule, you should have **2 or fewer** open loops and zero older than 48 hours.
- **"What did I do *instead* last time, and did I catch myself doing it this time?"**

If you can answer yes to the first two for your top loop, you did it right.

## 5. How this exact example was applied
**Project:** the TitanStudy quiz-results automation on self-hosted n8n.

**The setup:** When a student finishes a quiz on titanstudy.com, the page sends the score with a POST request (a way for a website to send data to another server) to an n8n workflow:
`Webhook` (POST `/quiz-result`) → `Google Sheets` (Append Row to the "Quiz Results" sheet) → `Gmail` (Send a "your score" email to the student).

**The question asked in chat (Day 1):**
> "My webhook works when I click 'Listen for test event' but the live quiz page gets a 404. Help?"

**The answer received (Day 1, 10 minutes later):**
> 1. The **Test URL** (`/webhook-test/quiz-result`) only works while the editor is listening. Live sites must call the **Production URL** (`/webhook/quiz-result`).
> 2. The Production URL only works when the workflow is switched to **Active** (published) in the top-right of the editor.
> 3. Because n8n is behind your reverse proxy (a front-door server that passes web traffic to n8n), set the environment variable `WEBHOOK_URL=https://flow.titanstudy.com/` in your Docker setup and restart. Otherwise n8n shows `http://localhost:5678/...` URLs.

**BEFORE (what actually happened, Day 1 to Day 8):**
| Day | What got done | Moved the needle? |
|---|---|---|
| 1 | Said thanks. Started a new "Telegram daily-quiz bot" workflow | No |
| 2–3 | Watched tutorials on AI Agent node + vector stores | No |
| 4 | Re-arranged nodes and sticky notes in 3 old workflows | No |
| 6 | Asked a *new* question in chat about Telegram bot rate limits | No |
| 8 | Captain checks in: "did the webhook fix work?" Answer: "haven't got to it yet" | — |

Quiz results lost that week: every single one. Students got no score emails.

**Running the method on it:**
- Step 3 reason written down: *"It felt like boring config work and the Telegram bot was more exciting."* That's **not valid.**
- Step 4 disguise named: *"I start new workflows when an old one needs boring fixes."*
- Step 5 shrunk to one 30-minute sitting:
  1. Add `WEBHOOK_URL=https://flow.titanstudy.com/` to the n8n service in `docker-compose.yml`, run `docker compose up -d`.
  2. Open the workflow, copy the **Production URL**, paste it into the quiz page's `fetch()` call in place of the `/webhook-test/` URL.
  3. Toggle the workflow **Active**.
  4. Take one test quiz on the live site.

**AFTER (Day 9):**
- Live quiz submit → n8n **Executions** list shows a green "Succeeded" run; a new row appears in "Quiz Results"; the score email lands in the test inbox.
- Report-back posted in the same chat thread:
  > "Fixed ✅ Was using /webhook-test/ and the workflow wasn't active. Also set WEBHOOK_URL. Live quiz → Sheet → email all working. Screenshot attached. Thanks!"
- Logged in the tracker as **Closed**. The Telegram bot went onto the "later" list, to be started only once open loops ≤ 2.

The fix took **30 minutes**. The procrastination took **8 days**.

## 6. How YOU would apply it
1. Which answers am I sitting on right now that I said "thanks" to and never used?
2. What did I build, watch or ask *instead* this week, and was any of it the thing my project needed next?
3. Which single open loop, if closed today, would get TitanStudy users or agency clients something that works?
4. Is my "reason" something outside me (no access, waiting on someone), or just my mood?
5. Who helped me last, and have they heard how it went?

**When this is the wrong tool: if you DID apply the fix and it failed, you don't need more self-discipline. You need better debugging, so go back with the exact error, logs and what you tried. It's also wrong when the blocker is real and outside you (waiting on a client, a missing key, a host outage), or when you are actually exhausted. Don't turn rest or real blockers into guilt. And don't let the log itself become the new procrastination: if you spend 2 hours making the tracker pretty, that's the same trap again.**

## 7. When you want to... actually finish things people help you with
Step 1: Think of every time someone helped you in the last two weeks.
Step 2: Write each one on a list.
Step 3: Next to each one, write "done" or "not done".
Step 4: For each "not done", write the real reason you didn't do it. Be honest.
Step 5: Pick the most important "not done" one.
Step 6: Make it small enough to finish in one go, less than an hour.
Step 7: Do it first thing tomorrow, before anything else.
Step 8: Don't start anything new while you do it.
Step 9: Tell the person who helped you how it went.
Step 10: From now on, each time you ask for help, write it on the list straight away and finish it within two days.
