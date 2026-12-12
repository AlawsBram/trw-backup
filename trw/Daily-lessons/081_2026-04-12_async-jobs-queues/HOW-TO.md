# HOW-TO - Move slow AI tasks into a background queue
Applying Async Jobs & Queues to TitanStudy's AI study-pack generator (titanstudy.com plus n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** A student on titanstudy.com clicks "Make my study plan". The page spins, then after about 30 seconds shows an error, or a blank screen. In n8n you see the execution actually *finished* a minute later, so you paid for the AI answer, but nobody ever saw it. The student clicks again, and you pay twice. When you demo it to a parent or a client, it dies live on screen.

**This IS the fix when:** a task takes more than about 10 seconds. Examples: an AI tutor writing a long study pack, marking a whole essay, generating a 20-question quiz, summarising a big PDF, or a trading bot crunching a week of Polymarket history for a research report.

**This is NOT the fix when:** the answer is quick (a one-line tutor reply, a database lookup, a short chat message). For chat-style replies, **streaming** (showing words as they arrive) is the better tool. Also not the fix if the task is slow because your code is broken. A queue hides slowness, it doesn't cure bugs.

## 2. Before you start
- **Your n8n**: https://flow.titanstudy.com. You already self-host it, so it costs nothing extra. Docs: https://docs.n8n.io
- **Supabase** free plan, which holds the queue table: https://supabase.com. It's free with no card needed.
- **Anthropic API key** for Claude: https://console.anthropic.com. This one **costs money**. It's pay per use, roughly a few cents per study pack.
- A text editor (VS Code: https://code.visualstudio.com) and a browser.
- The files in `build/`: `index.html`, `n8n/workflow.json`, `supabase_jobs.sql`.

**Money / keys / server summary:** the demo page needs nothing (open it, it works). The real version needs **one paid API key (Anthropic)**, **one free account (Supabase)**, and **the n8n server you already have**.

## 3. Step-by-step
1. **Feel the problem first.** Open `build/index.html` by double-clicking it. Click **"Generate (BAD: wait at the till)"**. The page locks up and shows a 504 after 12 s. This is the lesson's broken demo.
2. **See the fix.** Click **"Generate (GOOD: queue + buzzer)"** two or three times fast. Each one gets a job ID instantly, the badges go `queued` → `processing` → `done`, and you can answer quiz questions the whole time. Click a done job to read it.
3. **Make the queue table.** In Supabase, create a new project, then open **SQL Editor**, paste `build/supabase_jobs.sql`, and click **Run**. You now have a `jobs` table. Think of it as the order slips on the kitchen rail.
4. **Point the workflow at your project.** Open `build/n8n/workflow.json` in VS Code and use find/replace to change `https://YOUR-PROJECT.supabase.co` to your Supabase Project URL (Project Settings → API).
5. **Import it.** In n8n go to **Workflows → Import from File** and pick `workflow.json`. You'll see three lanes:
   - **Top lane (the cashier):** `Webhook: New Study Pack` → `Make Job Ticket` → `Queue: Insert Job` → `Respond: 202 Got It`. Then it carries straight on into the worker.
   - **Middle lane (the manager):** `Every 2 Minutes: Sweep Queue` → `Queue: Oldest Queued Job` picks up anything left behind.
   - **Worker (the chef):** `Claim Job` → `Did We Win The Claim?` → `Claude: Write Study Pack` → `Extract Study Pack Text` → `Queue: Mark Done`. On error it goes to `Queue: Mark Failed` instead.
   - **Bottom lane (the buzzer):** `Webhook: Job Status` → `Queue: Read Job` → `Shape Status` → `Respond: Status`.
6. **Add credentials.** In any `Queue:` node, create a **Supabase API** credential (Host = Project URL, Service Role Secret = service_role key). Select it in all `Queue:` nodes and `Claim Job`. In `Claude: Write Study Pack`, create a **Header Auth** credential with Name `x-api-key` and Value = your Anthropic key.
7. **Activate** the workflow (toggle, top right). Production webhooks only work when it's active.
8. **Connect the page.** In `index.html`, untick **Demo mode**, type `https://flow.titanstudy.com`, and click GOOD. On the real titanstudy.com you copy the same idea: one `fetch` to submit, then a 3-second `setTimeout` loop on the status URL. The `submit()`, `poll()` and `render()` functions in `index.html` are ready to copy.
9. **Hunt for other slow buttons.** Go through every place your site or n8n calls an AI and waits. Anything over 10 s gets the same treatment: ticket, queue, worker, status.

## 4. Testing
Run this in a terminal:
```bash
curl -s -w '\nHTTP %{http_code} in %{time_total}s\n' -X POST https://flow.titanstudy.com/webhook/titan/study-pack \
  -H 'Content-Type: application/json' \
  -d '{"student_name":"Test","subject":"GCSE Maths","exam_date":"2027-05-20","weak_topics":"fractions"}'
```
**Good output:** `{"jobId":"job_m4x9...","status":"queued",...}` and `HTTP 202 in 0.2s`. That's well under 1 second, even though Claude takes a minute.

Then run `curl -s 'https://flow.titanstudy.com/webhook/titan/study-pack-status?id=<jobId>'` every 20 s. You should see `queued` → `processing` → `done` with a markdown study pack in `result`. In Supabase → Table Editor → `jobs`, the row should show `finished_at` filled in.

**Break it on purpose:** put a wrong API key in the Header Auth credential and submit again. The job must end as `failed` with an error message. If it stays `processing` forever, something is wrong.

**Self-check question:** *"If the student closes the tab right after clicking, will their study pack still exist in the database five minutes later?"* If yes, you did it right.

## 5. How this exact example was applied
**Before (synchronous):** TitanStudy's "Make my study plan" button called one n8n Webhook set to *Respond: When Last Node Finishes*. The chain was Webhook → OpenAI/Claude node → Respond. Claude needed about 60 s to write 5 sections plus 10 questions, but the browser, Cloudflare proxy or Vercel front end gave up at about 30 s → **504**. The answer was produced and paid for, then thrown away. Students clicked again and doubled the cost.

**After (async queue)**, all in `build/n8n/workflow.json`:
- `Webhook: New Study Pack` (POST `/webhook/titan/study-pack`, Response Mode = *Using 'Respond to Webhook' node*)
- `Make Job Ticket` (Code node) checks the fields and makes `job_<time>_<random>`
- `Queue: Insert Job` (HTTP Request → Supabase REST `POST /rest/v1/jobs`) saves `status: queued`
- `Respond: 202 Got It` (Respond to Webhook, code 202) returns `{ jobId, statusUrl }` in about 200 ms
- `Claim Job` (HTTP `PATCH /rest/v1/jobs?id=eq.X&status=eq.queued`) changes the row to `processing`. Only one run can win the claim, so a job is never cooked twice.
- `Claude: Write Study Pack` (HTTP Request → `POST https://api.anthropic.com/v1/messages`, model `claude-opus-5-5`, timeout 5 min, retries twice) with the real prompt:
  > System: *"You are TitanStudy's AI tutor. You write clear, encouraging, realistic revision plans for teenage students. Use simple language. Output GitHub-flavoured markdown only."*
  > User: *"Write a personalised 5-section study pack for {name}. Subject: {subject}. Exam date: {date}. Weak topics: {weak_topics}. Hours available per week: {hours}. Sections: 1) Where you are now, 2) Week-by-week plan up to the exam, 3) The weak topics explained simply with one worked example each, 4) 10 practice questions with answers at the end, 5) Exam-day checklist."*
- `Extract Study Pack Text` → `Queue: Mark Done` saves the markdown. Errors go to `Queue: Mark Failed` with the reason.
- `Webhook: Job Status` (GET `/webhook/titan/study-pack-status?id=...`) is what the page polls every 3 s.

**Result:** no more 504s. The student sees "Generating…" with a badge, can practise quiz questions meanwhile, and the pack survives a closed tab. Failures are visible, can be retried, and are never silently charged twice.

## 6. How YOU would apply it
- Which button or n8n flow of mine makes someone **wait more than 10 seconds** for an AI answer?
- If the connection dropped halfway, **where would the result end up**? In the database, or nowhere?
- Does every job end as **`done` or `failed`**? Or can it get stuck as "processing" with nobody noticing?
- Could a double-click or a retry make the AI run **twice for the same request** (double cost, double Polymarket order)?
- For my agency clients: which "AI report" or "lead research" feature I'm selling would **break live in a demo** at 30 seconds?

**When this is the wrong tool:** when the task is quick (under a few seconds), adding a queue just adds moving parts and delay. Call it directly. When the user wants to watch the answer appear word by word (a tutor chat), use **streaming** instead. When a trading bot must act within milliseconds on a price, a queue's extra delay is a cost, not a fix. And when the real problem is a slow, buggy prompt or a giant input, fix *that* first (shorter prompt, smaller chunks, faster model). A queue only hides the wait.

## 7. When you want to... stop a slow AI button from crashing the page
1. **Step 1:** Notice which button makes people wait a long time for the AI.
2. **Step 2:** Change it so that clicking just **writes the request down** in a list and immediately says "Got it, your number is 47."
3. **Step 3:** Have a separate helper (your n8n workflow) **read the list**, do the slow AI work in the back, and **save the answer** next to number 47.
4. **Step 4:** Let the page **check every few seconds**: "Is number 47 ready?" Meanwhile the person can keep using the site.
5. **Step 5:** When it says "ready", **show the answer**. If it says "failed", show a **Try again** button.
6. **Step 6:** Test it by **closing the page** right after clicking. Come back later. If the answer is still there, it works.
