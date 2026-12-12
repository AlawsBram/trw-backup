# HOW-TO - Score every automation by ROI before you build (or keep) it
Applying Vanity Automation to your self-hosted n8n automations at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** Your n8n canvas at flow.titanstudy.com has grown. There are workflows with AI Agent nodes, five HTTP Request nodes, branching IF logic, maybe a fancy one that summarises quiz stats into a weekly report. They looked great when every node turned green. But now you get error emails, an OpenAI key runs out of credit, a Google token expires, and you lose an evening fixing a workflow that saves you... ten minutes a week. Meanwhile the boring, painful jobs (answering the same tutoring questions, chasing people who signed up but never booked, copying data by hand) are still being done by you.

**This is the fix when:** you are deciding what to build next, deciding which existing workflows to keep, or pitching an automation to a client and need to prove it's worth paying for.

**This is not the fix when:** the workflow is a learning exercise you built on purpose to practise a skill (that's fine - just don't confuse it with a business asset), or the task is about safety/compliance where getting it right matters more than time saved (for example, backups of your database - rare, but losing them is a disaster).

## 2. Before you start
- **No money, no API key, no server needed** for the method itself. It's maths and honesty.
- **The ROI calculator** in this folder: `build/index.html` - open it in any browser (double-click). Works offline, nothing is sent anywhere.
- **The checklist**: `build/roi-gate-checklist.md` - copy it into your notes app.
- **Your n8n instance** (you already self-host it) to look at real run counts: open flow.titanstudy.com → **Overview / Executions** tab. Docs: https://docs.n8n.io/workflows/executions/
- **Optional:** n8n's built-in **Public API** to pull execution counts automatically. On self-hosted n8n this is free; you create a key under **Settings → n8n API**. Docs: https://docs.n8n.io/api/
- **Optional:** a free Google Sheet (https://sheets.google.com) to keep a running "automation ledger" (a list of every workflow with its numbers).

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes.

1. **List every workflow.** Open flow.titanstudy.com, go to the workflows list, write each name in a sheet (one row each). Also add a row for every *idea* you've been planning to build.
2. **Pass 1 - Frequency.** For each row, write how many times the task happens **per week**. For existing workflows, check the **Executions** list (filter by workflow) - don't guess.
3. **Pass 2 - Minutes per run.** How long would the task take a human **by hand**, once? Be honest. "Copy one row into a sheet" is 1 minute, not 10.
4. **Pass 3 - Hourly value.** Whose time is it? Yours (pick a real number - what you could earn tutoring or doing client work per hour), or a client staff member's (ask: "What's the hourly rate of the person doing it?").
5. **Pass 4 - The cost side.** Write down:
   - **Build hours** (already spent, or estimated).
   - **Fix hours per month** - count the times you opened the workflow to repair it last month. Check failed runs in Executions (they show in red).
   - **Running cost per month** - OpenAI/API spend, paid services.
6. **Pass 5 - Run the numbers** in `build/index.html` (or by hand):
   - Hours saved per month = runs per week × 4.33 × minutes per run ÷ 60
   - Value saved per month = hours saved × hourly value
   - Net per month = value saved − (fix hours × hourly value) − running cost
   - Payback months = (build hours × hourly value) ÷ net per month
7. **Pass 6 - Sort into three buckets:**
   - **Engine** (net per month clearly positive, payback under ~3 months) → keep / build it, and make it robust.
   - **Simplify** (positive but fragile) → cut nodes, remove agents that aren't needed, replace AI with plain rules where possible.
   - **Vanity** (net per month zero or negative, or payback over 12 months) → deactivate it, or don't build it. Let a human do it.
8. **Pass 7 - Find the bleeding neck.** Sort the sheet by "hours by hand per week" (high to low). The top row that isn't automated yet is your next build. Nothing else gets built until that one is done.

## 4. Testing
Ask yourself these, and you should be able to answer each with a **number**, not a feeling:
- "How many hours a month does this save, and what's that worth in money?"
- "How many hours a month did I spend fixing it?"
- "If I deleted it tomorrow, who would notice, and how much would it cost them?"

**You did it right if** every workflow on your list has a bucket (Engine / Simplify / Vanity), at least one workflow got deactivated or simplified, and your *next* build is the one with the most hours-by-hand, not the most interesting tech. **You did it wrong if** you kept everything, or your top priority is the one using the newest model.

## 5. How this exact example was applied
*Illustrative worked case - the numbers below are realistic examples, swap in your own from the Executions page.*

**Before (vanity):** a "Weekly TitanStudy Insights" workflow:
`Schedule Trigger (Mondays)` → `Postgres / HTTP Request (pull quiz results)` → `AI Agent (OpenAI Chat Model) "analyse trends"` → second `AI Agent "write commentary"` → `Code` → `IF (any drop > 10%?)` → `Google Sheets` + `Gmail` + `Telegram`.
14 nodes, 2 agents, 4 services. It runs **once a week**. Doing it by hand (open the dashboard, glance at the numbers) takes about **10 minutes**.
- Saved: 1 × 4.33 × 10 ÷ 60 ≈ **0.7 hours/month** → at £20/hr ≈ **£14/month**.
- Fixing: Google OAuth token expired once, the agent once invented a "38% drop" that didn't exist → ~**2 hours/month** = £40. Plus ~£3 OpenAI.
- **Net: about −£29 a month.** Negative ROI. Verdict: **Vanity → deactivate.** Replace with a saved dashboard view you look at on Monday.

**After (engine):** the bleeding neck in TitanStudy is often the boring stuff - e.g. new sign-ups and tutoring enquiries that need a reply and a follow-up. Say 15 enquiries a day, 6 minutes each to read, check the student's level and reply = **1.5 hours a day, ~45 hours a month**.
Simple, sturdy workflow:
`Webhook` (from the titanstudy.com sign-up/contact form) → `Google Sheets: Append Row` (log the lead) → `OpenAI` (one call, one prompt: *"Using the student's year group and subject, write a 3-sentence friendly reply recommending the matching TitanStudy quiz set and offering a free trial session. Do not invent prices or dates."*) → `Gmail: Send` → `Wait (2 days)` → `IF (booked?)` → `Gmail: follow-up`. Plus one `Error Trigger` workflow that emails you if anything fails.
- Saved: ~45 hrs/month × £20 ≈ **£900/month**, minus ~1 hr fixing and ~£2 API ≈ **£878 net**. Built in ~8 hours (£160) → **payback in about 5-6 days**.
- Fewer nodes than the vanity one, no multi-agent chain - and it is worth ~60× more.

## 6. How YOU would apply it
1. Which of my n8n workflows would nobody notice if I switched it off for a month?
2. Which job do I (or a client) still do by hand every single day, and how many hours a week does it eat?
3. For my last build: did I write down runs × minutes × hourly rate **before** I opened the canvas, or after (or never)?
4. How many of my nodes/agents could be removed or replaced by a plain rule without losing anything real?
5. When I pitch a client, can I say "this gives you back X hours and £Y a month" in one sentence?

**When this is the wrong tool: don't run pure ROI maths on things you build to learn (practice projects are allowed to be silly), on safety-critical jobs that run rarely but would be a disaster if missed (backups, payment reconciliation for your trading bots, security alerts), or when the main value is speed/quality rather than hours (e.g. an instant reply that wins a lead a slow human would lose - there, count the extra money won, not the minutes saved).**

## 7. When you want to... stop building cool-looking stuff that doesn't actually help
1. Before you build any automation, write down three numbers: how often the job happens, how long it takes by hand, and what that person's hour is worth.
2. Multiply them to get how much the job costs each month.
3. Write down how long the automation will take to build and how much time you'll spend fixing it each month.
4. If fixing + building costs more than the job itself, don't build it. Do it by hand.
5. Look for the boring job that eats the most hours every day. Build that one first, as simply as you can.
6. Every few months, look at your old automations. Switch off the ones that cost more than they save.
7. When you talk to a client, talk about hours and money saved - never about how many boxes or AIs are in your workflow.
