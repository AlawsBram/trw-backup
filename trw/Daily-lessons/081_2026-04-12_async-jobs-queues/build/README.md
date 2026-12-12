# Build - TitanStudy async study-pack queue

This is what the lesson's "buzzer system" looks like in real life, built for **TitanStudy** on the student's own n8n (`flow.titanstudy.com`).

| File | What it is |
|---|---|
| `index.html` | A front-end page you can open by double-clicking. **Demo mode** (on by default) fakes the whole backend inside the browser, so you can see the pattern with no setup. Untick it to talk to the real n8n workflow. It also has a **"BAD: wait at the till"** button that recreates the 504 timeout from the lesson. |
| `n8n/workflow.json` | An importable n8n workflow (17 nodes) with the real queue: intake webhook, Supabase `jobs` table, a worker that calls Claude, and a status webhook. |
| `supabase_jobs.sql` | Creates the `jobs` table (the "ticket rail" in the kitchen). |
| `tools/make_workflow.py` | Rebuilds `workflow.json` if you want to change it in code (`python3 -I tools/make_workflow.py`). |

## How the pieces map to the restaurant

| Restaurant | This build |
|---|---|
| You order at the till | Website `POST /webhook/titan/study-pack` |
| Order slip on the rail | Row in Supabase `jobs` with `status = queued` |
| Buzzer handed to you | `202` response with `{ jobId }`, sent back in milliseconds |
| Chef picks up the slip | `Claim Job` changes `queued` to `processing` (only one run can win) |
| Chef cooks for 20 minutes | `Claude: Write Study Pack` takes 30 to 120 s with a 5-minute timeout. That's fine because nobody is waiting on the line |
| Buzzer flashes | Website polls `GET /webhook/titan/study-pack-status?id=...` every 3 s and sees `done` |
| Burnt steak, remade | Errors go to `failed`, with the reason saved. The page shows a Retry button |
| Manager checks for forgotten slips | `Every 2 Minutes: Sweep Queue` picks up any job still `queued` |

## Setup (about 20 minutes, free)

1. **Supabase** (free): https://supabase.com, then New project, then SQL Editor. Paste `supabase_jobs.sql` and click Run.
   Copy the **Project URL** and the **service_role key** from Project Settings, then API. The service_role key is secret and must never go in the website.
2. **Anthropic API key**: https://console.anthropic.com, then API Keys. You get billed per use. One study pack costs roughly a few cents.
3. **Edit the workflow file.** Open `n8n/workflow.json` in a text editor and use find/replace to change `https://YOUR-PROJECT.supabase.co` to your Project URL.
4. **Import it.** In n8n (`https://flow.titanstudy.com`), go to Workflows, then Import from File, and pick `workflow.json`.
5. **Credentials:**
   - Open any `Queue: ...` node. Under Credential, create **Supabase API** (Host = Project URL, Service Role Secret = the key). Then select it in every `Queue:` node and in `Claim Job`.
   - Open `Claude: Write Study Pack`. Create a **Header Auth** credential with Name `x-api-key` and Value = your Anthropic key.
6. Click **Activate** (top right). Webhooks only answer on the `/webhook/...` URLs once the workflow is active.
7. Open `index.html`, untick **Demo mode**, and put `https://flow.titanstudy.com` in the box. Click **Generate (GOOD)**.

## Testing

```bash
# 1. Submit. This should answer in well under 1 second with a jobId and HTTP 202.
curl -s -w '\nHTTP %{http_code} in %{time_total}s\n' -X POST https://flow.titanstudy.com/webhook/titan/study-pack \
  -H 'Content-Type: application/json' \
  -d '{"student_name":"Test","subject":"GCSE Maths","exam_date":"2027-05-20","weak_topics":"fractions"}'

# 2. Check status a few times (paste the jobId)
curl -s 'https://flow.titanstudy.com/webhook/titan/study-pack-status?id=job_xxx'
# queued -> processing -> done (with "result": "# GCSE Maths study pack ...")
```

What good output looks like:
- Step 1 returns `HTTP 202` in about 0.1 to 0.5 s, even though the AI needs a minute.
- In Supabase, then Table Editor, then `jobs`, you can watch the row move from `queued` to `processing` to `done`.
- If you use a wrong API key on purpose, the row ends as `failed` with the error text. It does not get stuck.

## Notes and limits (honest)
- **Model:** `claude-opus-5-5` with adaptive thinking, `effort: medium`, and the server-side `fallbacks: "default"` option. If Claude declines a request, the API retries it on a fallback model instead of failing. Remove the `fallbacks` line and the `anthropic-beta` header if you don't want that.
- **Stuck jobs:** if n8n restarts in the middle of a job, that row stays `processing`. Fix: add a second sweep that resets `processing` rows older than 10 minutes back to `queued` (`PATCH jobs?status=eq.processing&started_at=lt.<now-10min>`), and stop after `attempts >= 3`.
- **Scale:** this is a simple database-table queue. It's perfect for tens to hundreds of jobs a day. For thousands per minute, run n8n in **queue mode** (Redis plus worker processes, https://docs.n8n.io/hosting/scaling/queue-mode/) or use a dedicated queue (BullMQ, Inngest, Trigger.dev).
- **Push instead of poll:** you could replace polling with a webhook or Supabase Realtime later. Polling every 3 s is simpler and good enough here.
