# Async Jobs & Queues - TRW AI-Automation Guidance Professor (notes)

## The one idea
**A slow AI task must never be done while the user's browser waits on the line. Drop it into a queue, hand back a ticket number straight away, and let a background worker do the heavy lifting.**

## Pointers
- **The failure:** the client clicks "Generate 5-page report", watches a spinner for 30 s, then sees **504 Gateway Timeout** (the server in the middle gave up waiting). It broke because of an **architecture mistake** (how the parts are wired together), not a typo.
- **Root cause:** treating a big AI generation like a **simple database query**. A database answers in about **50 milliseconds**. An LLM (large language model, like ChatGPT or Claude) writing a long report or reading a giant CSV can take **45 seconds to 2 minutes**.
- **Synchronous** (one-step-at-a-time: ask, then wait, then get the answer, all on one open connection) is what beginners learn. It's fine for fast things and breaks for slow AI.
- **Serverless hosts** (Vercel, Netlify: services that run your code only when someone calls it) cut the connection after roughly **10 to 15 seconds** with no answer. They assume something crashed. That cut is your 504.
- **Asynchronous jobs and queues** are the fix. The **queue** is a waiting list of tasks. A **job** is one task on it.
- **The flow:**
  1. The front end (the page the user sees) sends the request.
  2. The back end (your server) puts the task in the queue and **replies immediately**: "Got it, task ID 12345". This takes milliseconds, so there's no timeout.
  3. The UI (user interface) shows a **progress bar or "Generating" badge**, and the user can go to other pages.
  4. A **background worker** (a separate process that only does queued jobs) takes the task, waits as long as the AI needs, and **saves the result to the database**.
  5. The front end finds out it's done, either by **polling** (asking "done yet?" every few seconds) or by a **webhook** (the server calls you when it's done).
- **Decouple** (separate) the heavy lifting from the user interface. That's the difference between a **brittle prototype** and an **enterprise-grade app**.
- **Amateurs** make users stare at a spinner and hope. **Operators** build async pipelines that never freeze.
- Transcript note: the lesson is short (about 3 min) and gives no code. The table, retry and sweeper details in the build come from me, not the lesson.

## Explained like you're 15
Picture a busy burger place. You order a fancy burger that takes 15 minutes to cook. The bad way: the cashier makes you stand at the till staring at the kitchen until it's ready. Everyone behind you is stuck. After a while the manager loses patience and shouts "Next!" (that's the 504 error). You leave with nothing, and the burger they were cooking goes in the bin.

The good way: the cashier writes your order on a slip, clips it to the kitchen rail, and hands you a buzzer with number 47. That takes 5 seconds. You go sit down, scroll your phone, grab a drink. The line keeps moving. In software, the slip on the rail is the **queue**, the buzzer number is the **job ID**, and the cashier answering instantly is the server replying "got it" in milliseconds.

Back in the kitchen, the chef (the **background worker**) takes the next slip and cooks for as long as it needs. Nobody is holding the till open, so nobody gets shouted at. When the burger is done, the chef puts it on the counter (saves it to the **database**) and the buzzer goes off. Your phone either keeps glancing at the buzzer (polling) or the buzzer vibrates on its own (webhook).

If the chef burns it, the slip goes back as "failed" and they cook it again. You never had to stand there. That's the whole lesson: **take the order fast, cook in the back, buzz when ready.**

## The things to hunt
1. **Any button that calls an AI and waits for the full answer on the same request.** If it can take more than about 10 s, it needs a queue.
2. **Spinners with no job ID behind them.** If the user refreshes, is their work lost? If so, it isn't saved as a job.
3. **504 or "function timed out" errors** in Vercel, Netlify or n8n logs. Each one is a task that should have been queued.
4. **Webhooks that make the caller wait** (for example an n8n Webhook set to "When last node finishes" in front of a slow LLM step). Switch to "Respond immediately" or a Respond to Webhook node placed *before* the slow part.
5. **Results that only exist in memory.** The worker must **save to the database**, so a crash or closed tab doesn't lose a paid-for AI answer.
6. **No failed state.** Every job should end as `done` **or** `failed` with a reason, never stuck as "processing" forever.
7. **Polling with no limit.** The front end should stop checking after a sensible time and offer a Retry button.
