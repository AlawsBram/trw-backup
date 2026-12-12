# HOW-TO - Get yourself unstuck on any problem without waiting to be told

Applying **Being Resourceful Is a Superpower** to **your self-hosted n8n automations at flow.titanstudy.com**.

## 1. What problem this solves
**Are you facing this?** You open an n8n workflow on flow.titanstudy.com - say the one that emails students their TitanStudy quiz score - and a node is red. The error says something like `Cannot read properties of undefined (reading 'email')`. Your first thought is "I don't know how to fix this." You close the tab, or you paste a vague "my workflow is broken, help" into the campus chat and wait. A day later it's still broken and you've learned nothing.

This lesson is the fix when you are **stuck and the answer is findable** - a broken node, an API you've never used, an unfamiliar client request, a concept you don't get yet. It gives you a repeatable way to move instead of freezing.

It is **not** the fix when the problem is genuinely outside your control (n8n's servers are down, an API provider changed its rules, a client hasn't sent you the login). Then the resourceful move is to note it, work on something else, and follow up - not to dig for hours. It's also not a reason to refuse help: asking someone who knows is often the fastest correct move.

## 2. Before you start
All free. **No money, no API key, no server needed** for the method itself (you already have your n8n server).
- Your n8n instance: https://flow.titanstudy.com - especially the **Executions** tab (the list of past runs with the exact data each node received and sent).
- n8n documentation: https://docs.n8n.io
- n8n community forum (search before you ask - most errors have been hit before): https://community.n8n.io
- Google: https://www.google.com
- A free AI chat (for example Claude at https://claude.ai) - used as a *coach*, not as a replacement for your brain.
- The TRW campus: the lessons, the students, the captains and the support channels.
- The stuck protocol from this lesson: `build/stuck-protocol.md` (checklist + question template + AI coach prompt + stuck log).

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes. Do them in order.

1. **Say the shift out loud.** Replace "I don't know how" with "How can I find out?" Write that question at the top of a note.
2. **Name exactly what you don't understand (1 sentence).** Not "the workflow is broken" but "the Send Email node can't find the student's email field." If you can't write one sentence, read the error again until you can.
3. **Break it into pieces.** List the chain: *trigger → data in → each node → data out*. Mark the first piece that goes wrong. Everything before it works; ignore it.
4. **Look at the real data.** In n8n, open **Executions**, click the failed run, click the red node, and look at its **INPUT** panel. Is the field you expect actually there? Spelled the same? Nested inside something else?
5. **Research for 15 minutes, max.** In this order: the error message word-for-word in Google → https://docs.n8n.io for that node → https://community.n8n.io → campus lessons. Write down what you find, even half-answers.
6. **Experiment small.** Change one thing at a time, then click **Execute step** on that single node (use **Pin data** on the trigger so you don't need to re-trigger the whole workflow). Note what each test showed.
7. **Use AI as a coach, not a crutch.** Paste the error + the input data + what you tried into the **AI coach prompt** in `build/stuck-protocol.md`. It asks you guiding questions and explains, instead of just handing you a fix to copy.
8. **Still stuck after ~30-45 minutes total? Ask a person - properly.** Use the question template: goal, what you expected, what happened (exact error + screenshot), what you already tried, your best guess. This is the smart move, not a failure.
9. **Connect the dots and confirm you understand.** Once it works, write one sentence: "It broke because ___, and the fix works because ___."
10. **Log it.** Add a line to your stuck log (in `build/stuck-protocol.md`). That log is your compounding - next time the same kind of problem takes 2 minutes.

## 4. Testing
For an idea lesson, test yourself with these questions after each stuck moment:
- **Did I move within 5 minutes of getting stuck**, or did I freeze/wait?
- **Can I write the problem in one sentence?** If not, I skipped step 2.
- **Can I explain *why* the fix works** to a 15-year-old without looking? If not, I outsourced the thinking.
- **If I asked someone, could they answer in one message** without asking me follow-up questions? If they had to ask "what did you try?", my question was lazy.
- **Is it in my stuck log?** No log, no compounding.

If you answer yes to all five, you did it right. Practical proof: over a few weeks, your "time from stuck to unstuck" in the log should shrink.

## 5. How this exact example was applied
**The workflow:** "Quiz score email" on flow.titanstudy.com.
`Webhook` (TitanStudy posts a finished quiz) → `Code` (builds the score message) → `IF` (score ≥ 70%?) → `Send Email` (congrats or "here's what to revise").

**Before (not resourceful):**
- The `Send Email` node shows red: `Cannot read properties of undefined (reading 'email')`.
- Student's reaction: "I don't know how to fix n8n errors." Posts in chat: *"my n8n email workflow is broken pls help"*. Waits a day. A captain replies "what's the error? what did you try?" Another day passes.

**After (using the stuck protocol):**
1. *How can I find out?* - written at the top of a note.
2. One sentence: "The Send Email node can't find `email` on the data it receives."
3. Pieces: Webhook ✅ (it ran) → Code ✅ (green) → IF ✅ → Send Email ❌. So the problem is the data *reaching* Send Email.
4. Executions → failed run → Webhook node output shows the data is at `body.student.email`, not `email`. The Code node returned `{ score, message }` and **dropped the student's details** - so by the time it reached Send Email there was no email at all.
5. Google "n8n Code node lost fields" → docs page on the Code node explains it returns *only* what you return.
6. Experiment: change the Code node's return from
   ```js
   return [{ json: { score, message } }];
   ```
   to
   ```js
   const s = $input.first().json.body.student;
   return [{ json: { score, message, email: s.email, name: s.name } }];
   ```
   Pin the webhook data, click **Execute step** on Code, then on Send Email → green, email arrives in the test inbox.
7. One sentence: "It broke because the Code node only passes on what you return, so the email field was lost; adding it back to the return fixes it."
8. Stuck log line: `2026-12-12 | n8n Code node dropped fields | checked input panel → only returned fields pass on | 25 min`.

Total time: ~25 minutes, zero waiting, and the student now understands how data flows between n8n nodes - which will save them on every future workflow and every client build.

If they *had* needed help, the post would have been:
> **Goal:** send quiz-score emails from n8n. **Expected:** Send Email gets the student's email. **Happened:** `Cannot read properties of undefined (reading 'email')` (screenshot). **Tried:** checked Executions - webhook has `body.student.email`, Code node output doesn't. **Guess:** my Code node is dropping fields - how do I keep them?

That gets a one-message answer.

## 6. How YOU would apply it
- **What am I stuck on right now** (in n8n, TitanStudy, my trading bots, or client outreach) that I've been "waiting" on? What's the first thing I could try in the next 5 minutes?
- **Can I state the problem in one sentence** - and which exact piece of the chain is the first one that fails?
- **Which resource haven't I touched yet** - the Executions data, the docs, the forum, the campus lessons, a captain?
- **When I last used AI or asked for help, could I explain the answer back?** Or did I just paste it in?
- **What's in my stuck log** - and is my time-to-unstuck getting shorter?

**When this is the wrong tool: when the blocker isn't knowledge but something outside your control (a server outage, a client who hasn't replied, an account still under review), more digging won't help - log it, follow up, and work on something else. It's also wrong to grind alone for hours on something a captain could answer in 30 seconds, or on something risky (like live trading bot money or a client's production system) where a wrong experiment costs real money - there, ask an expert first and test on a copy.**

## 7. When you want to... get unstuck on your own (the plain-English version)
Step 1. When you think "I don't know how," change it to "how can I find out?"
Step 2. Write down, in one sentence, the exact thing you don't get.
Step 3. Split the problem into small parts and find the first part that goes wrong.
Step 4. Look at what's actually happening there (the real error, the real data).
Step 5. Spend up to 15 minutes searching: Google the exact error, read the instructions for the tool, check if someone else asked the same thing.
Step 6. Try one small change at a time and see what happens.
Step 7. If you use AI, ask it to explain and guide you, not just give the answer.
Step 8. If you're still stuck, ask a person - say what you wanted, what happened, and what you already tried.
Step 9. When it works, explain to yourself in one sentence why.
Step 10. Write it down so next time is faster.
