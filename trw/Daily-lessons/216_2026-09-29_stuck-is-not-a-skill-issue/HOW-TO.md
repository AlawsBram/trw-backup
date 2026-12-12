# HOW-TO - Get unstuck on a broken automation in under an hour
Applying "Stuck is not a skill issue" to your self-hosted n8n automations at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** You've got an n8n workflow on flow.titanstudy.com (say, the one that's supposed to email a student their quiz score) and it's been red for two days. You've clicked Execute over and over, changed random settings, pasted the whole thing into ChatGPT, and you're getting close to giving up on it. Or you've posted "my workflow is broken, anyone?" in the campus chat and nobody replied.

**This is the fix when** you're on one step and not moving, you can't say exactly what's wrong, or you're about to ask for help.

**This is not the fix when** the cause is something outside your control and you already know it (the n8n server is down, your API account is out of credit, a service is having an outage). Then there's nothing to break down. Go fix the account, or wait for the outage to end. It's also not a reason to skip resting when you're truly exhausted. A tired brain debugs badly, so sleep and come back.

## 2. Before you start
- **Your n8n instance**: flow.titanstudy.com (you already self-host it). The **Executions** tab is your main tool. It shows what every node received and sent on each run. Docs: https://docs.n8n.io/workflows/executions/
- **A screenshot tool**: Windows `Win+Shift+S`, Mac `Cmd+Shift+4`. Free, built in.
- **A free AI chat** to sanity-check your thinking: https://claude.ai or https://chatgpt.com
- **The n8n community forum** for errors nobody in the campus has seen: https://community.n8n.io
- **The worksheet and question builder** in this lesson's `build/` folder (`stuck-worksheet.md` and `index.html`, which opens offline in any browser).

No money, no API key and no extra server needed. This is a way of thinking, plus the tools you already have.

## 3. Step-by-step
1. **Name the stuck.** Write one sentence: "I'm stuck on ___ and have been for ___." If it's over a day, you're officially in "time won't fix this" territory.
2. **Write the next result, and only that.** Not "the whole automation works". The **one** next output, e.g. "The Gmail node sends one email to the address that came in through the webhook." Forget every step after it for now.
3. **Find where it breaks.** Open **Executions**, click the failed run, and go node by node from left to right. The **first** node with a red border, or the first node whose output looks wrong, is where it breaks. It doesn't matter where you *think* the problem is. The first wrong output is where it is.
4. **Copy the exact error.** Click the red node, copy the full error text, and take a screenshot of its **Input** and **Output** panels side by side.
5. **Break it down further.** Ask "what does this node need, and what is it actually getting?" Compare the input data with what the node's settings expect, field by field. Most n8n errors turn out to be a mismatch here (wrong field name, empty value, wrong data type).
6. **Try ONE fix at a time.** Change one thing and run it again. Write down what you changed and what happened. If you change three things at once, you won't know which one did anything.
7. **Ask AI properly.** Paste the error, the input JSON and the node settings, and ask: "What's the most likely cause, and how do I test that?" Then test it (back to step 6).
8. **If you're still stuck after roughly 30–60 minutes on this one step, ask a human using the 5-part question:** lesson/goal → how far you got → exact error and screenshot → what you tried → what AI said. Use `build/index.html` to fill it in.
9. **Once it's fixed, write one line in a "solved" log** (cause → fix). This is the brain training the lesson talks about. Next time you'll spot it in 2 minutes.

## 4. Testing
You did it right if you can answer **yes** to all of these:
- Can I say the **next result** in one sentence?
- Can I name the **exact node** where it first goes wrong?
- Do I have the **exact error text** copied, not a vague description of it?
- Could a stranger read my help message and start helping **without asking me a single question back**?

For the automation itself: success is a green execution where the node that failed before now shows the output you wrote down in step 2.

## 5. How this exact example was applied
**The workflow:** "TitanStudy quiz result → email the student".
`Webhook` (POST from titanstudy.com when a quiz is submitted) → `Set` (build subject + score text) → `Gmail` (Send a message).

**Before (stuck mode):**
> "my quiz email workflow doesn't work, it's been broken since tuesday, I tried redoing the gmail credentials twice. help??"

Two days gone, credentials redone for nothing, no reply in the chat.

**Applying the lesson:**
- *Next result:* "The Gmail node sends one email to the student's address from the webhook."
- *Where it breaks:* In Executions, `Webhook` is green and `Set` is green, but `Set`'s output shows `to: ""` (empty). `Gmail` is red with **`Invalid email address`**.
- *Breaking it down:* So Gmail itself is fine. It just got an empty address. The email field in the `Set` node used the expression `{{ $json.email }}`. But the Webhook's output shows the data is nested: `{ "headers": {...}, "body": { "email": "sam@example.com", "score": 8 } }`. The email lives at `body.email`, not at the top level.
- *One fix:* change the expression to `{{ $json.body.email }}` (and `{{ $json.body.score }}` for the score). Run again → all three nodes green, and the email arrives.
- *Solved log line:* "Gmail 'Invalid email address' → upstream field was empty → Webhook data sits under `body` → use `$json.body.x`."

**After (if it had still been stuck, the question would have read):**
> **Goal:** n8n workflow on flow.titanstudy.com that emails a student their quiz score.
> **Got to:** Webhook and Set both run green. Gmail (Send a message) fails.
> **Error:** `Invalid email address`. Screenshot of Set output attached: `to` is empty.
> **Tried:** re-connecting Gmail credentials (no change), hard-coding my own email in `to` (that works, so Gmail is fine).
> **AI said:** check the expression path. I tried `$json.email`, still empty.

Anyone could answer that in one reply. The credentials (where the two days went) were never the problem.

## 6. How YOU would apply it
- Which of my workflows or projects has been "nearly working" for more than a day, and what's the **one** next result it needs?
- Do I know the **first** node or line where the output goes wrong, or am I guessing?
- Have I been changing several things at once? What's the **single** next thing to test?
- If I posted my last help request again, could someone help without asking me anything back?
- Am I waiting for something (a reply, a mood, "more time") that I could replace with a 20-minute focused attempt right now?

**When this is the wrong tool: if the problem isn't actually a problem yet, because you haven't started and are just planning, then start building instead of breaking things down. If you already know the cause and it's out of your hands (outage, billing, API access you're waiting on), log it, switch to another task, and stop debugging. And if you're stuck because you're exhausted, no breakdown will beat a night's sleep.**

## 7. When you want to... stop being stuck on something
Step 1. Write down what you're stuck on and how long it's been.
Step 2. Write down the very next small thing that should happen. Only that one thing.
Step 3. Find the exact spot where it goes wrong. Look at what actually happened, don't guess.
Step 4. Copy the exact error message and take a screenshot.
Step 5. Try one small fix. See what happens. Write it down.
Step 6. Repeat step 5 a few times. Ask an AI with the error pasted in if you need to.
Step 7. Still stuck? Ask a person, and tell them: what you want, how far you got, the exact error, what you tried, and what AI told you.
Step 8. When it's fixed, write one line about what the cause was. Then move on to the next small thing.
