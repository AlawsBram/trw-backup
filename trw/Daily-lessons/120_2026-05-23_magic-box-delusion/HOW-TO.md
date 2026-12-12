# HOW-TO - Turn a "magic box" request into one small, winnable automation
Applying Magic Box Delusion to your AI-Automation agency client work (discovery calls, proposals and first builds).

## 1. What problem this solves
**Are you facing this?** You're on a call with a prospect - a small online shop, a dental clinic, a coaching business - and they say *"We just want an AI that does all our customer service."* You feel the pressure (and the money) to say yes. Or worse, you already said yes: now you're on revision number seven, the bot keeps giving wrong refund answers, the client is annoyed, and you can't tell if the problem is your prompt or their business.

This lesson is the fix when:
- a client wants AI to replace a whole job or department;
- the client can't clearly explain how the job is done today;
- a build keeps "failing" even though your workflow is technically fine (the inputs are the problem).

It is **not** the fix when the client already has a clean, written process and tidy data and just needs it built - then skip the audit theatre and build. It's also not a sales closing technique; it's a way to pick the right job so the sale *stays* closed.

## 2. Before you start
All free, no money, no API key, no server needed for the method itself:
- **A notes doc** - Google Docs (https://docs.google.com) or any text editor, to write the client's process.
- **A spreadsheet** - Google Sheets (https://sheets.google.com) to list their steps and score bottlenecks.
- **The assets in this lesson's `build/` folder**:
  - `build/process-audit-questionnaire.md` - questions to ask on the call.
  - `build/automation-readiness-scorecard.md` - score whether a task is ready to automate.
  - `build/expectation-reset-script.md` - word-for-word lines for the "magic box" moment.
  - `build/index.html` - open it in any browser (double-click, works offline) to score a task and get a go/no-go.

Only for the actual first build (Step 9 onward) you'd need: your self-hosted n8n (https://flow.titanstudy.com) and an OpenAI API key (https://platform.openai.com/api-keys, pay-as-you-go, costs pennies for email sorting) - or the client's own key.

## 3. Step-by-step
1. **Catch the trigger phrase.** Any version of "plug AI into this", "handle ALL of our…", "replace our team" = magic box alert. Don't quote a price yet.
2. **Say stop, kindly.** Use the opener from `expectation-reset-script.md`: "Before I write any code, show me exactly how a human does this today."
3. **Run the process audit.** Walk through `process-audit-questionnaire.md`. Make them describe ONE real ticket/email from arrival to done. Write each step as **"When X happens -> person does Y -> using Z"**.
4. **Mark the "Dave" steps.** Every step that sounds like "she just knows" or "depends" gets a red flag. Those either become written rules or stay with a human.
5. **Find where the truth lives.** For every answer the process needs (refund policy, prices, delivery times), write down where it is stored. If it's in more than one place or in someone's head, that's a **data cleanup task**.
6. **List the tasks and count volume.** In a sheet: task name, how many times per week, minutes each, how rule-based it is. Multiply to get hours per week.
7. **Score each task** with the scorecard (or `build/index.html`). You're looking for **high volume + clear rules + clean data + low damage if wrong**.
8. **Pick ONE bottleneck.** The highest scorer that passes the readiness gate. Typical winners: *sort/label incoming emails*, *answer "where is my order?"*, *log leads into the CRM*.
9. **Sell that, not the box.** Proposal = Phase 1 (clean the knowledge base + build the one tool), one clear success number, a short timeframe. Phases 2-3 are "after we prove it works".
10. **Build the track, then the train.** Do the data cleanup first (one refund-policy doc, de-duplicated contacts), then build the single workflow.
11. **Measure, show, expand.** After 2 weeks, show the number. Use that win to sell the next bottleneck.

## 4. Testing
Ask yourself these after a discovery call:
- Could a stranger do this job by reading only my written steps? (If no, the SOP isn't done.)
- Is every fact the AI needs stored in **exactly one** place?
- Is my Phase 1 a single task I can describe in one sentence, with one number that proves it worked?
- If the AI gets it wrong, is the damage small and easy to catch?

If you get four "yes" answers, you did it right. Any "no" = go back to Steps 3-5 before building. In `build/index.html`, a result of **"GO"** means build; **"FIX FIRST"** means do cleanup work (which you can also charge for); **"NOT YET"** means don't automate this task.

## 5. How this exact example was applied
**The prospect (sample case):** an online phone-case shop. Owner: "Our 2 support staff are drowning. We want an AI agent that handles all customer service so we can let them go."

**Before (amateur version):** Proposal: "Custom AI customer service agent, £2,500 + £500/month." Build: an n8n workflow with **Gmail Trigger -> AI Agent (OpenAI Chat Model) -> Gmail Reply**, with the system prompt *"You are the customer service agent for CaseCo. Answer all customer emails helpfully."* Result: the bot promised 60-day refunds (the real policy is 30 - but an old Google Doc said 60), told someone their order had shipped when it hadn't (it had no access to order data), and the client asked for revisions every day.

**The audit found:**
- Refund policy in 3 places (website footer, a Google Doc, a 2024 Slack message) - they disagreed.
- ~60% of the ~400 weekly emails were "where is my order?"; staff answered by opening Shopify, copying the tracking link, pasting a reply. ~3 min each = **~12 hours/week**.
- Refund decisions relied on the senior staff member's judgement ("Dave" step) - stays human.

**After (operator version):**
- **Phase 1a - clean the track:** one "CaseCo Policies" Google Doc, signed off by the owner; old versions deleted.
- **Phase 1b - one tool:** an n8n workflow on flow.titanstudy.com:
  1. **Gmail Trigger** - new email in support inbox.
  2. **Text Classifier** node (with **OpenAI Chat Model**, gpt-4o-mini) - categories: `order_status`, `refund_request`, `product_question`, `other`.
  3. **Switch** on the category.
  4. `order_status` -> **Code** node pulls the order number with a regex -> **HTTP Request** to the Shopify Admin API `GET /admin/api/2024-10/orders.json?name=%23{{order}}` -> **Gmail** "Reply" with a fixed template containing the real tracking link. No order number found -> falls to "other".
  5. Everything else -> **Gmail** "Add Label" (`AI/Refund`, `AI/Product`, `AI/Other`) so staff see a sorted inbox.
  6. **Google Sheets** "Append Row" - logs every email + category, so accuracy can be checked.
- **Classifier instruction used:** *"Classify the customer email into exactly one category. order_status = the customer asks where their order is, when it ships or for tracking. refund_request = asks for money back, return or exchange. product_question = asks about a product before or after buying. other = anything else or unsure. If unsure, choose other."*
- **Success number:** % of "where is my order" emails answered automatically and correctly; hours saved per week.
- **Outcome to pitch:** ~12 hours/week back, staff kept (not fired), refunds still human. Phase 2 (draft replies for product questions using the cleaned policy doc) is sold only after the log shows the classifier is accurate.

## 6. How YOU would apply it
1. On my last sales call, did I quote a price before I saw how the job is done today?
2. For the automation I'm building right now, can I write the client's process as "when X -> do Y" steps without guessing?
3. Is the data my workflow reads (sheet, CRM, inbox, docs) clean and single-source, or am I hoping the AI will "figure it out"?
4. Is my offer one sharp tool with one success number - or a vague "AI system" that does everything?
5. Which step in this process depends on someone's gut feeling, and have I left it human?

**When this is the wrong tool:** if the client already has a written SOP, clean data and a clearly scoped single task, don't drag them through a long audit - just confirm it in 10 minutes and build. And if the business problem is not a process problem at all (bad product, wrong pricing, no customers), no audit or automation will fix it - say so honestly and walk away rather than selling an engine for a car with no wheels.

## 7. When you want to... make sure an AI project actually works for a business
1. Step 1: When someone says "just add AI and fix everything", don't agree yet.
2. Step 2: Ask them to show you how a person does the job today, one step at a time, and write it down.
3. Step 3: Circle the steps where someone "just knows" what to do - those stay with a person for now.
4. Step 4: Find every fact the job needs (like the refund rule) and put each fact in one single place.
5. Step 5: Look at all the little jobs and pick the one that happens most often and has the clearest rules.
6. Step 6: Build a tool that does only that one job, and does it perfectly.
7. Step 7: Count how much time or money it saved and show them.
8. Step 8: Once they trust it, pick the next job and repeat.
