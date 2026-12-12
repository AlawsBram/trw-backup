# HOW-TO - Turn every error into a debug packet the AI can solve

Applying **I'm Stuck Fallacy** to **your self-hosted n8n automations at flow.titanstudy.com**.

## 1. What problem this solves
**Are you facing this?** You open n8n at flow.titanstudy.com and a TitanStudy workflow has a red ❌ in the Executions list. Maybe the quiz-results email never went out, or a webhook returned a **500** (the server crashed while handling the request), or an HTTP Request node says `timeout`. You click into it, see `Cannot read properties of undefined`, and spend the next hour changing things at random. Or you post "my n8n is broken, I'm stuck" in a Discord channel and wait.

**This is the fix when:** something gave you an **error message**, a log or a failed execution, and you have an AI tool open (Claude, ChatGPT, Cursor, Claude Code).

**This is NOT the fix when:** nothing errors but the result is wrong in a way only you can judge, for example the AI tutor's tone feels off to students. That's a design question, not a bug. It's also not the fix when the problem is outside your code: your server is down, a bill wasn't paid, or an API key was revoked. The AI can help you *spot* those, but you have to go and fix them yourself.

## 2. Before you start
- **An AI chat or coding agent.** The free tiers work: [claude.ai](https://claude.ai), [chatgpt.com](https://chatgpt.com), or [Cursor](https://cursor.com) / [Claude Code](https://claude.com/claude-code) if you already use them.
- **Your n8n instance** at flow.titanstudy.com (you already host it, so no extra cost).
- **The n8n docs**: [docs.n8n.io](https://docs.n8n.io), for the level-2 move of pasting docs in.
- **The template in this folder**: `build/debug-packet-prompt.md` (copy-paste prompt) and, optionally, `build/n8n/workflow.json` (an n8n error workflow that builds the packet for you automatically).
- **Cost:** no money and no new API key. The optional error workflow sends email through n8n's **Gmail** node, so you'll connect a Gmail credential in n8n (free). Any email or Telegram node works instead.

## 3. Step-by-step
1. **Don't panic, and don't post "I'm stuck".** Seeing an error just means it's time to put together a packet for the AI.
2. **Capture the error, all of it.** In n8n, go to **Executions**, open the failed run, click the red node and copy the **whole** error panel: the message, the "Error details" and the stack if it's shown. Copy text, not a screenshot.
3. **Capture the context.** Copy:
   - the **failing node's settings or code, plus the node just before it** (the bug often starts one node earlier than the red one) (for a Code node, the whole JavaScript; for an HTTP Request node, the URL, method, headers and body, **with API keys deleted**);
   - the **input data** that node received. Use the "Input" panel and switch it to JSON view, then trim it to one item;
   - a one-line description of **what the workflow is supposed to do**.
4. **Write the ask.** Open `build/debug-packet-prompt.md`, fill in the blanks and paste it into the AI. The important line is: *"Investigate this and tell me exactly why it broke, the exact line or field, and give me the corrected version."*
5. **Apply the fix and run it again.** Use n8n's **"Execute step"** or re-run the execution with the same data. If it fails again, paste the **new** error back into the **same chat**. Don't start over.
6. **Level 2: if the AI guesses or seems unsure** (new n8n version, a niche node, a new API), open the docs page for *that exact node or API*. Copy the relevant section, paste it and say: *"Read these docs, now look at my error, and tell me where I messed up."*
7. **Make it automatic (optional).** Import `build/n8n/workflow.json`, connect Gmail, then in each important workflow go to **Settings → Error workflow** and pick "Debug Packet on Error". From then on, every failure emails you a ready-to-paste packet.
8. **Save the lesson.** When it's fixed, write the cause in one line in the n8n node's **Notes** field, for example "Webhook data lives under body.*", so next time is faster.

## 4. Testing
- **For a single bug:** the workflow runs green with the same input that broke it before, and you can explain *why* it broke in one sentence. If you can't, ask the AI "explain the root cause like I'm 15" before moving on.
- **For the habit:** ask yourself, *"Did I hand the AI the full error, the failing code or node, the input, and (if needed) the docs, before asking a human?"* If any of those four is missing, you haven't done the method yet.
- **For the optional error workflow:** in a test workflow, add a Code node with `throw new Error('test packet');`, set its Error workflow to "Debug Packet on Error", **activate** it (the error workflow only fires on production runs, meaning ones started by a trigger or webhook, not by clicking Test) and trigger it. Within seconds you should get an email with the workflow name, failed node, error message, stack and a link to the execution.

## 5. How this exact example was applied
**The workflow:** "TitanStudy - Quiz Result Email". The website POSTs a finished quiz to `https://flow.titanstudy.com/webhook/quiz-complete`, then:
`Webhook` → `Code (Calculate grade)` → `HTTP Request (AI feedback)` → `Gmail (Send results)`.

**The Code node (before):**
```js
const score = $json.score;
const total = $json.total;
return [{ json: { percent: Math.round(score / total * 100), email: $json.email } }];
```

**The error in Executions:** the Code node goes green (no crash, but its output is `{ "percent": null }`, because `NaN` (Not a Number) shows as null). Then the **Gmail node** goes red with an error that the recipient (`sendTo`) is empty or invalid. The red node isn't where the bug is, which is exactly the kind of thing that keeps beginners stuck.

**Before (the "I'm stuck" way):** a screenshot posted in a help channel saying "n8n quiz email broken, I'm stuck pls help". Forty minutes of waiting and random edits.

**After (the debug-packet way):** pasted into Claude:
> I self-host n8n. Workflow: Webhook → Code → HTTP Request → Gmail. It should email a student their quiz percentage.
> **Full error:** (whole error panel pasted)
> **Failing node:** Gmail "Send results" (settings pasted, sendTo = `{{ $json.email }}`). **Node before it:** Code node "Calculate grade" (code pasted, its output was `{ "percent": null }`)
> **Input it received (JSON):** `{ "headers": {...}, "params": {}, "query": {}, "body": { "score": 7, "total": 10, "email": "student@example.com" } }`
> Investigate this and tell me exactly why it broke and give me the fixed code.

**The AI's answer:** n8n's **Webhook node puts the POST data inside `body`**, so `$json.score` is undefined. It should be `$json.body.score`. Because `score` and `total` were undefined, `percent` became `NaN` and `email` was empty, which is why Gmail had no `sendTo`. Fixed code:
```js
const { score, total, email } = $json.body;
return [{ json: { percent: Math.round(score / total * 100), email } }];
```
Total time: about 2 minutes. **Level 2 in the same case:** when the AI first wasn't sure where the Webhook node puts data, the fix was to paste the [Webhook node docs](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/) and say "read these, now look at my input JSON". That settled it.

## 6. How YOU would apply it
- When something on TitanStudy or in n8n broke this week, how long did I spend before I gave the AI the **full** error? Was it more than 10 minutes?
- Do my messages to the AI include **all four parts**: full error, failing code or node, input data, and what it's supposed to do?
- Which of my tools does the AI often get wrong (new n8n nodes, the Polymarket CLOB API, a niche crypto exchange)? Do I have their **docs pages bookmarked** so I can paste them in quickly?
- Do my important n8n workflows have an **Error workflow** set, or do I only find out about failures when a student complains?
- Am I using the AI only to **build**, or also to **investigate**?

**When this is the wrong tool: if there's no error and the system works but you don't like the result (a design or taste decision), if the error contains secrets you haven't removed (API keys, passwords, student personal data), or if it's live money on the line (a trading bot placing real orders) and you'd be blindly pasting AI-rewritten code without understanding and testing it first. In those cases, think, clean the data first, or test on paper or with small amounts before you trust the fix.**

## 7. When you want to... fix something that broke without getting stuck
1. **Step 1:** Something shows an error. Take a breath. This is normal.
2. **Step 2:** Copy the *entire* error message as text, every line.
3. **Step 3:** Copy the piece that broke (the code or the n8n node settings) and the data that went into it. Delete any passwords or keys.
4. **Step 4:** Paste it all into your AI and write: "This is supposed to do X. Here's the error and the part that failed. Tell me exactly why it broke and how to fix it."
5. **Step 5:** Try the fix. If there's a new error, paste that into the same chat.
6. **Step 6:** If the AI seems confused about the tool, find the tool's official help page, paste it in, and say "read this, then look at my error again."
7. **Step 7:** Only ask a human after you've done all of that, and send them the same packet, not just "I'm stuck".
