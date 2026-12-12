# HOW-TO - Put a queue in front of your AI tutor so a crowd can't crash it
Applying Rate Limit Whiplash P1 to TitanStudy's AI tutor (titanstudy.com, powered by n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** A teacher tells their class of 25 to "open TitanStudy and ask the AI tutor about question 3". Everyone clicks **Ask** inside the same ten seconds. On your own laptop the tutor answered in 4 seconds every time. Now half the students see a spinner that never stops, a few get a blank error, and your n8n executions list goes red with `429 Too Many Requests`. Some students' questions vanish completely, so they type them again, which makes it worse.

**This is the fix when:** many people (or many automated triggers) can hit an LLM call at the same moment. That covers a class using the tutor, a quiz generator going off for a whole group, or a client's team all using an agency-built tool on Monday morning.

**This is not the fix when:** one request on its own fails (that's a bad prompt, a wrong API key or a broken node), or your answers are wrong or slow even with a single user. A queue controls *how many calls run at once*. It doesn't make a single call better or quicker.

## 2. Before you start
- **Your self-hosted n8n** at flow.titanstudy.com (already have it). Docs: https://docs.n8n.io
- **A Postgres database** to hold the queue. If your n8n already uses Postgres you can use that server. If not, a free Supabase project works: https://supabase.com (free tier, no card).
- **An LLM API key.** The build uses OpenAI (https://platform.openai.com/api-keys), and you already pay for one if the tutor works today. Check your limits at https://platform.openai.com/settings/organization/limits.
- **Python 3** on any computer to run the load test (standard library only, nothing to install).
- **Cost:** no new money and no new server beyond what you already run. Testing costs a few cents of API usage (15 short answers on `gpt-4o-mini`).
- The ready-made files are in `build/`: `schema.sql`, `n8n/workflow.json`, `loadtest.py`, `README.md`.

## 3. Step-by-step
1. **Find your limit.** Open the OpenAI limits page and write down your RPM and TPM for the model the tutor uses. Pick a "jobs at once" number well under it. **5** is a safe start for small tiers.
2. **Create the queue table.** In Supabase go to **SQL Editor** (or use `psql`), paste `build/schema.sql` and run it. You now have a `tutor_jobs` table with columns `status` (queued / processing / done / failed), `question`, `answer` and `attempts`.
3. **Import the workflow.** In n8n: **Workflows → Import from File** → `build/n8n/workflow.json`.
4. **Connect credentials.** Make a **Postgres** credential and select it on the 5 Postgres nodes. Make a **Header Auth** credential (`Authorization` / `Bearer sk-...`) and select it on **Call LLM (retries on 429)**.
5. **Set your number.** If your safe number isn't 5, change the `5` in the **Claim Up To 5 Jobs** SQL and the batch size on the HTTP node.
6. **Paste your real tutor prompt** into the `system` message inside the HTTP node's JSON body (the current one is a sensible TitanStudy default).
7. **Activate** the workflow. You now have two URLs:
   - `POST https://flow.titanstudy.com/webhook/tutor-ask`, which returns a ticket (`job_id`) straight away
   - `GET https://flow.titanstudy.com/webhook/tutor-status?job_id=...`, which returns the answer once it's ready
8. **Change the website.** Replace the tutor's old "call and wait" code with the `askTutor()` snippet from `build/README.md`. It sends the question, shows "Your tutor is thinking...", and checks the status every 2 seconds.
9. **Turn off the old path.** Disable or delete the old webhook that called the LLM directly. As long as it exists, someone can still trigger the whiplash.

## 4. Testing
- Run: `python3 build/loadtest.py https://flow.titanstudy.com/webhook 15`
- **Good output, submit phase:** all 15 lines say `HTTP 202`, each in a few hundred milliseconds, each with a `job=` ID.
- **Good output, finish phase:** answers come back in waves of about 5, the summary says `failed=0` and `still waiting=0`. Everything should be done within a minute.
- **Check the database:** while it runs, `SELECT status, count(*) FROM tutor_jobs GROUP BY status;` should never show more than **5** in `processing`.
- **Bad signs:** any `HTTP 500` or timeouts in the submit phase (the webhook is still calling the LLM directly), `failed` jobs (open `last_error` to see why), or more than 5 processing at once (wrong number in the claim query).
- **Self-check question:** *"If 100 students clicked Ask right now, would every question be saved, would every student see 'thinking' straight away, and would my API see no more than 5 calls at once?"* If you can answer yes to all three, it's done.

## 5. How this exact example was applied
**Before:** TitanStudy's "Ask the tutor" button sent `POST /webhook/ai-tutor` to n8n. That ran **Webhook (Respond: When Last Node Finishes)** → **HTTP Request (OpenAI chat completions)** → **Respond to Webhook**. Every click was one live OpenAI call, with the student's browser holding the connection open until the answer came back. A class of 25 meant 25 calls in the same second. About 10 came back as 429, the workflow stopped on error, and those students got nothing and lost the question they'd typed.

**After (the `build/` workflow):**
- **Lane 1 (submit):** `Tutor Request (Webhook)` → `Add Job to Queue` (Postgres: `INSERT INTO tutor_jobs ... RETURNING id`) → `Reply: Processing` (202 `{job_id, status:"processing"}`). There's no LLM call in this lane, and it answers in well under a second.
- **Lane 2 (worker):** `Every 5 Seconds` (Schedule Trigger) → `Claim Up To 5 Jobs` (Postgres, using `FOR UPDATE SKIP LOCKED` and only filling free slots, so no more than 5 are ever running) → `Call LLM (retries on 429)` (HTTP Request with **Retry On Fail: 4 tries, 2000 ms apart**, and **On Error: continue (error output)**) → `Save Answer`, or on the error output `Requeue or Mark Failed` (back in line, up to 3 rounds).
- **Lane 3 (status):** `Status Check (Webhook)` → `Look Up Job` → `Reply: Job Status`.
- **Prompt used:** *"You are TitanStudy's friendly AI tutor. Explain step by step for a high-school student, check understanding with one short question at the end, and never just give the final answer to a quiz item."*

**Result:** the same class of 25 gets 25 instant "thinking..." messages. Answers arrive in 5 waves over roughly 30 to 40 seconds, OpenAI never sees more than 5 calls at once, and no question is lost. The worst case is a slower answer, never a lost one.

## 6. How YOU would apply it
- Which of my workflows can a **human or a schedule set off many times at once**? (Tutor, quiz generator, a client's lead-gen form, a Polymarket bot scanning 50 markets.)
- In each one, does the click lead **straight to an LLM call** with nothing in between?
- What is my **real** concurrency and RPM limit, and does my "at once" number sit safely below it?
- If a call fails right now, **where does the user's input go**? Is it saved anywhere, or gone?
- Have I ever **fired 15 requests at the same time** at this system, or have I only tested it one at a time on my own screen?

**When this is the wrong tool: if only one person or one scheduled run ever triggers the workflow, a queue adds parts that can break and doesn't help. Use the HTTP node's built-in retry instead. If the user needs an answer in under a second (live chat autocomplete, say), a queue's extra few seconds hurt, so raise your API tier or stream responses. If your problem is wrong or slow answers with a single user, fix the prompt or the model, because a queue only controls traffic. And don't hand-build a queue for something your provider already batches cheaply, like the OpenAI Batch API for overnight jobs where nobody is waiting.**

## 7. When you want to... stop your AI tool crashing when lots of people use it at once
1. **Step 1:** Remember that testing alone means one request at a time. Real people click together, and the AI company only lets you make a few calls at once.
2. **Step 2:** Don't let the button talk to the AI directly. Let the button only **write the request down in a list** and give the person a ticket number.
3. **Step 3:** Tell the person right away: "Got it, working on it." Their screen never freezes.
4. **Step 4:** Have a helper (a scheduled n8n workflow) take **only a few requests from the list at a time**, as many as the AI company allows, and send those to the AI.
5. **Step 5:** If the AI says "too busy", the helper **waits 2 seconds and tries again** instead of giving up. After a few failed tries, it marks the request as failed so you can see it.
6. **Step 6:** Save each answer next to its ticket number. The website keeps checking "is ticket #42 ready?" and shows the answer when it is.
7. **Step 7:** Test it by sending 15 requests at the exact same moment. If all 15 get answered and none are lost, you're done.
