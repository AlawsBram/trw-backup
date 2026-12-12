# HOW-TO - Build your n8n workflows right the first time

Applying **Right First Time vs. First Time Through** to **your self-hosted n8n automations at flow.titanstudy.com**.

## 1. What problem this solves
**Are you facing this?** You build a new n8n workflow in an evening, for example "when a student finishes a TitanStudy quiz, save the score and email them their results". It runs once in the editor, you switch it on and move on. Then over the next week:
- a student emails saying they never got their results,
- you open **Executions** (n8n's run history) and find red failures because a field was empty,
- someone got the email twice,
- you fix it, and two days later a different part breaks.

The workflow was "done" four times. That's high **FTT** (first time through) and low **RFT** (right first time). Each fix costs you more than getting it right once, and a broken automation in front of students or clients damages trust.

**This is the fix when** you're building something that real people or real money will depend on: live TitanStudy automations, client workflows, trading-bot alert flows.
**This is not the fix when** you're just playing around to learn a new node. Throwaway experiments are where FTT-style "try it and see" is fine and even useful. It's also not a reason to spend three days reading before building a 4-node workflow.

## 2. Before you start
- **Your n8n instance** at https://flow.titanstudy.com (you already self-host it, so there's no new server).
- **n8n docs**, free: https://docs.n8n.io. The node pages you'll use most are under https://docs.n8n.io/integrations/builtin/core-nodes/
- **The checklist and log in this lesson's `build/` folder**: `build/rft-preflight-checklist.md` and `build/rft-log.csv`. Open the CSV in Google Sheets (free, https://sheets.google.com) or any spreadsheet app.
- **Cost:** no money and no new API key. It uses the credentials your workflow already has.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method made of thinking passes. Run them on every workflow that will go live.

1. **Write the job in one sentence before opening n8n.** Use this shape: "When ___ happens, take ___, do ___, and the result is ___." If you can't write it, you don't understand the task yet. That is the cheapest place to catch it.
2. **List the inputs and outputs exactly.** Write down the field names the trigger sends (for example `email`, `quizId`, `score`), plus where the result goes (which Sheet, which columns, which email address).
3. **Read the docs for every node you haven't used before, all the way through, once.** Don't skim. The goal is to find the gotchas, for example:
   - The **Webhook** node puts the POSTed data under `$json.body`, not directly in `$json`.
   - The Webhook has a **Test URL** (`/webhook-test/...`) and a **Production URL** (`/webhook/...`). The production one only works once the workflow is **Active**.
   - **Google Sheets "Append or Update Row"** needs a column to match on, otherwise you get duplicate rows.
   This is "the fine line": once you can say what each node takes in and gives out, **stop reading and start building**.
4. **List the edge cases (the unusual inputs that break things) before you build.** Ask: what if a field is empty? What if the same event arrives twice? What if Gmail or Sheets is down? Write each one down with what should happen.
5. **Build it once, with those cases handled.** Use an **IF** node for missing data, a matching column for duplicates, and an **Error Trigger** workflow that alerts you when anything fails.
6. **Test with real-looking data, including the nasty cases.** Send a normal payload, then one with no email, then the same one twice. Use **pinned data** (data n8n saves on a node so you can re-run without triggering again) to repeat tests quickly.
7. **Run the pre-flight checklist** (`build/rft-preflight-checklist.md`). Only switch the workflow to **Active** when every box is ticked.
8. **Log it.** Add a row to `build/rft-log.csv`. If it comes back for a fix later, mark it `came_back = yes` and write what you missed. Your RFT % = workflows that never came back ÷ total shipped × 100.

## 4. Testing
For an idea lesson, the test is a question you ask yourself, plus one number.
- **Before switching on, ask:** *"If this workflow fails at 3am, do I already know how, and have I already handled it?"* If the honest answer is "no idea", you're about to ship FTT.
- **After 2 to 4 weeks, check your RFT %** in the log. Good looks like it rising towards **90% and above** (the lesson's target is 98%), and the "what I missed" column showing *different* mistakes rather than the same one again.
- **Over-correction check:** if a simple 3 to 5 node workflow took more than about twice as long to plan as to build, you've slid into endless absorbing. Cut back the reading step.

## 5. How this exact example was applied
**Workflow:** "TitanStudy quiz results" on flow.titanstudy.com.

**Before (FTT, built in 25 minutes):**
`Webhook (POST /quiz-done)` → `Google Sheets: Append Row` → `Gmail: Send Email` ("You scored {{ $json.score }}!")
- The Sheets and Gmail expressions used `{{ $json.email }}`. The Webhook actually puts the data under `body`, so the fields came through empty and the first emails went out as "You scored !".
- The site was still pointing at the **Test URL**, so nothing ran once the editor was closed.
- Students who refreshed the results page triggered the webhook twice, so they got duplicate rows and two emails.
- When Gmail hit a rate limit, the run failed silently and nobody noticed for days.
- Result: **4 fix sessions** in the first week. This one workflow came back three times.

**After (RFT, about 55 minutes including reading):**
1. One-line job: *"When a student finishes a quiz, save one row per attempt and email them their score once."*
2. Inputs written down: `body.email`, `body.name`, `body.quizId`, `body.attemptId`, `body.score`.
3. Read the Webhook, Google Sheets and Gmail docs once and found the `body` nesting, the Test vs Production URL difference, and Append-or-Update matching.
4. Final workflow:
   `Webhook (POST /quiz-done, Respond: Using "Respond to Webhook")`
   → `Edit Fields (Set)`: `email = {{ $json.body.email }}`, `score = {{ $json.body.score }}`, `attemptId = {{ $json.body.attemptId }}`
   → `IF`: `email` is not empty **and** `score` is a number
     - **false** → `Respond to Webhook` (400, "missing data")
     - **true** → `Google Sheets: Append or Update Row` (match on column `attemptId`, so a repeat doesn't add a duplicate row)
       → `Gmail: Send Email` ("Hi {{ $json.name }}, you scored {{ $json.score }}% on {{ $json.quizId }}")
       → `Respond to Webhook` (200)
   - Separate workflow: `Error Trigger` → `Telegram` (or Gmail) message to you: "Workflow {{ $json.workflow.name }} failed: {{ $json.execution.error.message }}"
5. Tested with pinned data: a normal attempt, no email, and the same `attemptId` twice. The website was switched to the **Production URL** and the workflow set to **Active**.
6. Logged in `rft-log.csv`. **0 fix sessions** in the following weeks.

It took 30 minutes longer up front and saved about 3 hours of fixes, plus the students' trust.

## 6. How YOU would apply it
- Before I touch n8n, can I write this workflow's job in **one sentence**, including what "done" looks like?
- Which node in this build am I using for the **first time**, and have I actually read its doc page, or just guessed from the name?
- What are the **three inputs most likely to break this** (empty, duplicate, service down), and where in the workflow is each one handled?
- Looking at my last 5 workflows, **which ones came back for fixes**, and is it the same mistake every time?
- Am I still reading because I **don't understand yet**, or because I'm nervous to start? If it's the second, build now.

**When this is the wrong tool: when you're experimenting to learn (a sandbox workflow nobody depends on), when you're making a quick one-off throwaway (for example, pulling a list once by hand), or when you genuinely can't know the answer without trying, such as testing which outreach subject line gets replies. In those cases fast "first time through" attempts are the method. RFT is for things that go live and stay live. Using it on everything turns into the endless-reading trap the lesson warns about.**

## 7. When you want to... stop having to fix the same thing over and over
1. **Step 1:** Before you start, say in one sentence what you're making and what "finished" looks like.
2. **Step 2:** Read the instructions for the parts you haven't used before, start to finish, once.
3. **Step 3:** Stop reading as soon as you could explain to a friend how it works.
4. **Step 4:** Write down the three ways it could go wrong, and plan what should happen for each.
5. **Step 5:** Build it once, with those three things covered.
6. **Step 6:** Try it with normal input and with weird input before anyone else uses it.
7. **Step 7:** Keep a simple list of what you've finished and tick anything that came back broken. Try to make that list have fewer ticks every week.
