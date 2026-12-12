# HOW-TO - Map your AI automation as a graph before writing any prompt

Applying **Graphs Are The New Prompts** to **the TitanStudy inquiry handler on your self-hosted n8n (flow.titanstudy.com)**.

## 1. What problem this solves
**Are you facing this?** A parent fills in the TitanStudy contact form. Your n8n flow sends the message to one AI node with a huge prompt: "You are TitanStudy's assistant. Work out what they want, check whether they're already a student, answer pricing questions, book trials, deal with complaints, be polite, don't promise refunds..." Most days it works. Then one day it promises a refund it shouldn't, or tells a paying parent to "sign up for a free trial", and you can't tell which part of the prompt went wrong. Every time you fix one thing in the prompt, something else breaks.

**This is the fix when:** one AI call is doing several different jobs, the output has real consequences (money, customers, records), and you need to test it, debug it or explain it to someone else.

**This is not the fix when:** the task really is one step ("rewrite this quiz question to be clearer"). Then a good prompt is enough and a graph is overkill. It also won't fix a single node that writes badly. That's still a prompt problem.

## 2. Before you start
- **Pen and paper**, or **Excalidraw** (free, no account): https://excalidraw.com, for drawing the map.
- **Optional:** **Mermaid Live** (free, no account) if you'd rather type the graph as text: https://mermaid.live. The TitanStudy map is ready to paste in `build/titanstudy-inquiry-graph.md`.
- **Your n8n**, at https://flow.titanstudy.com (self-hosted, already running). If you didn't have it, n8n can be self-hosted for free: https://docs.n8n.io/hosting/
- **The files in `build/`**: `graph-map-template.md` (the node-card checklist) and `n8n/workflow.json` (the ready-made graph).
- **Cost:** no money and **no API key**. The example workflow classifies messages with simple keyword rules so it runs as-is. You only need an OpenAI or Anthropic key later if you swap node 1 for an AI classifier. Running it uses the n8n server you already have.

## 3. Step-by-step
These are the thinking passes, followed by the build.
1. **Write the job in one sentence.** "When someone sends the TitanStudy contact form, reply correctly and quickly, and never let a risky reply go out unchecked."
2. **List every action** the job needs, one per line, as verbs: read message, work out intent, check if they're a student, write reply, check reply, send or hold. Each verb becomes a **node** (a box that does one job).
3. **Find the decisions.** Anywhere you'd say "it depends", draw a **condition** (a diamond with yes/no arrows). Here there are three: *Is the input valid? Is this an existing customer? Does this need a human?*
4. **Draw it.** Boxes and arrows in Excalidraw, from left to right. Mark the **input** (the form) on the left and the **outputs** (reply sent / held for you / rejected) on the right.
5. **Fill in a node card for every box** using `build/graph-map-template.md`. Answer the four questions: *What goes in? What comes out? What exactly happens? What happens when it fails (retry, stop, other tool, or human)?* Any box you can't answer is a gap. Fix it on paper now.
6. **Add a verification box** after anything an AI or template writes, and a **human-approval box** for sensitive cases (refunds, complaints, child safety).
7. **Only now, build it.** In n8n click **Workflows -> Add workflow -> ⋯ menu -> Import from File** and choose `build/n8n/workflow.json`. Every box from your drawing is a node with the same name.
8. **Only now, write prompts,** and only one small prompt per node, for the nodes that need AI. For example, if you swap node 1 for an AI node, its prompt is just: "Classify this message as one of: booking, pricing, homework_help, complaint_refund, safeguarding, other. Reply with only the label."

## 4. Testing
**For the build:** open the **Inquiry In (Webhook)** node, click **Listen for test event**, then send test messages from a terminal (commands in `build/README.md`). What good output looks like:
- `"Can I book another session this week?"` from `sam.parent@example.com` -> `status: auto_reply`, and the reply mentions *GCSE Maths* and *Ms Patel* (it found Sam in the CRM).
- `"How much does it cost?"` from a new email -> `auto_reply` with the pricing link and the free trial.
- `"I want a refund, I was charged twice"` -> HTTP **202**, `status: waiting_for_approval`, `reason: sensitive topic (complaint_refund)`. Nothing is sent automatically.
- A message with a bad email -> HTTP **400** with an error.
Then open **Executions** in n8n. You should see exactly which path each message took.

**For the idea:** ask yourself, *"If this gave a bad answer tomorrow, could I point at the one box that caused it within a minute?"* If yes, you've made a graph. If you'd have to reread a giant prompt, you haven't yet.

## 5. How this exact example was applied
**Before:** one n8n flow: `Webhook -> OpenAI (one big system prompt) -> Gmail Send`. The prompt tried to classify, look up the student, decide the tone, handle refunds and write the reply all at once. Failures were invisible, and a complaint could get an upbeat auto-reply.

**After (`build/n8n/workflow.json`, 14 nodes):**
```
Inquiry In (Webhook, POST /titan-inquiry)
  -> 1 Classify Intent (Code: booking / pricing / homework_help / complaint_refund / safeguarding / other)
  -> Valid input? (IF)  -- no -->  Reject: bad input (Respond to Webhook, 400)
  -> 2 Check CRM (Code mock; swap for Google Sheets "Get Row(s)" filtered by email)
  -> 3 Existing customer? (IF)
        yes -> 4a Draft - existing customer (uses their subject, tutor, plan)
        no  -> 4b Draft - new lead (points to the free trial / quizzes)
  -> 5 Verify Draft (Code: length, greeting, no unfilled {placeholders}, no "guarantee"/"100%"/"refund approved")
  -> 6 Needs a human? (IF: sensitive topic OR failed checks)
        yes -> 7a Queue for Human Approval -> Respond: held for review (202)
        no  -> 7b Respond: send reply (200)
```
The same check that used to live as one hopeful line in a prompt ("don't promise refunds") is now a hard rule in **5 Verify Draft** plus a visible fork in **6 Needs a human?**. To go live, add a **Telegram** or **Gmail** node after **7a** so the approval text pings you, and a **Gmail -> Send** node after **7b**.

## 6. How YOU would apply it
- Which of my n8n flows has one AI node doing more than one job, and what would its boxes be if I split it?
- For each node, can I say in one sentence what goes in and what comes out?
- Where in TitanStudy (refunds, safeguarding, grades, payments) must a human see things before they go out, and is that an actual box in my flow?
- When my trading-bot research tool or a quiz-generator API call fails, does the flow retry, stop, switch tools or ask me, or does it just die silently?
- Could I show this drawing to an agency client or paste it to an AI coding agent and have them understand it with no extra explanation?

**When this is the wrong tool: a one-step task (summarise this, rewrite this question, translate this) just needs a good prompt, and drawing a graph for it is wasted time. It's also the wrong place to start when the flow is fine but one node writes poorly (fix that node's prompt), and for quick throwaway experiments where you're still finding out whether the idea works at all. Map it once it's worth keeping.**

## 7. When you want to... make an AI system that doesn't randomly break
1. Write down, in one sentence, what the whole thing should achieve.
2. List every small job it needs to do. One job per line.
3. Draw each job as a box, and join the boxes with arrows in the order they happen.
4. Wherever the answer is "it depends", draw a fork with a yes path and a no path.
5. For every box, write what goes in, what comes out, and what to do if it breaks.
6. Put a "check it" box after anything the AI writes, and an "ask me first" box for anything risky.
7. Build the boxes one by one (the n8n file in `build/` does this for TitanStudy), and only then write the short instructions each AI box needs.
8. Test it with a normal message, a tricky one and a broken one, and check each one went down the path you drew.
