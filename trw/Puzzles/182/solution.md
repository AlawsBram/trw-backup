# Puzzle #182: Background Job Queue & Worker System

**Code:** [`solution/`](solution/). Zero dependencies: Node 22 (`node:http`, `node:sqlite`, `child_process`), vanilla JS dashboard.
**Store:** Supabase (Postgres, through PostgREST RPC) when `SUPABASE_URL` + `SUPABASE_SERVICE_KEY` are set. Otherwise a local SQLite file with the same API.
**Verified:** 34 node tests pass on SQLite (6 core, 19 store-contract, 9 end-to-end with real worker processes). The same 19 store tests and 9 e2e tests also pass against **real Postgres 17 + PostgREST 12** loaded with `supabase/schema.sql`. The headless dashboard check passes 30/30 with 0 JS errors.

![Overview under load](solution/screenshots/00-overview-under-load.png)

## How it works (the clue: submit → id → leave; crash-safe; never three times)

```
 app / dashboard ──POST /api/jobs──▶ server.js ──INSERT (pending)──▶ Supabase / SQLite
        ◀── 202 {id} + Location ──┘   (no work done in the request)        ▲
                                                                           │ claim / heartbeat / step / complete / fail
          worker.js × N (separate OS processes, any host) ─────────────────┘   each = ONE DB transaction
          server.js also runs: supervisor (spawns/replaces workers), reaper, scheduler, SSE dashboard feed
```

- **Submit.** `POST /api/jobs` validates the request, writes the row as `pending` plus a `created` event, and returns **202** with the job id and a `Location` header. In the UI check this took 14 ms. Optional `Idempotency-Key` (header or field): a repeated submit returns the original job (200, `duplicate: true`).
- **Claim.** A worker calls `claim(worker, freeSlots)`. In Postgres (`jq_claim`) this is `SELECT … ORDER BY priority, run_at, created_at FOR UPDATE SKIP LOCKED`, then `UPDATE … WHERE lease_token = old`. The UPDATE sets `running`, the owner, `attempts+1`, a **new fencing token**, and `lease_expires_at = now + lease`, and inserts an `attempts` row. In SQLite it is the same statement pair inside `BEGIN IMMEDIATE`. Two workers cannot win the same job. The tests check this with 16 parallel claimers racing for 40 jobs (each job claimed once), and with a burst of 80 jobs across 3 processes.
- **Heartbeat lease.** Every 1.5 s a worker extends the leases it holds, matched on `(id, token)`. If a token no longer matches, the job has been given to someone else: the store reports it as lost and the worker aborts its local run.
- **Crash detection and recovery.** The reaper runs in the server and, with jitter, in every worker, so recovery never depends on one process. It marks workers dead when they miss heartbeats for longer than the lease. Jobs whose lease expired go back to the queue with `token+1`; the attempt is recorded as `abandoned`. If that was the final attempt, the job goes to the DLQ.
- **Exactly-once effects.** "Never execute three times" is enforced on the effects, not on the code path. Each handler sends anything visible to the outside through `ctx.step(key, …)`: an email into the outbox, a batch of imported rows plus its checkpoint, publishing a report or image. That call is a transaction that:
  1. only commits while the caller still holds the current token;
  2. runs at most once per `(job, key)` (primary key on `effects`).

  So a zombie worker (e.g. frozen with SIGSTOP, then woken) gets `lease_lost` on its next step, and its `complete()` is rejected and logged as `stale_rejected`. A worker that takes over skips steps that already ran, and Import Data resumes from its checkpoint.
- **Retries.** A failed attempt waits `base × 2^(attempt−1)`, capped per type, with ±20% jitter. For example, Send Email waits 2 s → 4 s → 8 s → 16 s before reaching max attempts. Non-retryable errors (SMTP 550, missing template, …), the last allowed attempt, or a crash on the final attempt send the job to the **Dead Letter Queue**. Handlers also have per-type timeouts.
- **Rate limits per type.** Each type has a `max_running` cap across the whole fleet, a `rate_per_min` limit on starts, and a pause switch. The claim query skips blocked types, so a flood of one type leaves slots for the others. The test with 5 Import jobs and 1 Email on a 10-slot worker gets 2 imports (the cap) plus the email. In Postgres the claim takes a transaction-level advisory lock so the per-type counts stay exact when claims run concurrently.
- **Worker concurrency.** Each worker has N slots. You can change them live per worker (applied on the next heartbeat), set the default for new workers, and set the fleet size; the supervisor keeps that many processes alive. Graceful stop (SIGTERM) drains: it finishes or *releases* in-flight jobs without counting the attempt.

## Requirements → where

| Requirement | Implementation |
|---|---|
| Dashboard to create jobs | Create Job modal: type, priority, env, delay, max attempts, count (bulk up to 1000), idempotency key, JSON payload, **failure scenario** (flaky / always fail / permanent / crash worker / hang). The ▾ menu has one-click demos (×50 burst, high-priority burst, flaky, →DLQ, crash, hang). |
| 4 job types | `lib/handlers.js` does real work: **Send Email** (renders and commits to an outbox), **Generate Report** (aggregates rows into a downloadable CSV), **Process Image** (generates pixels, applies grayscale/blur/sharpen/sepia, writes a real PNG shown in the drawer), **Import Data** (validates rows, inserts in batches with a checkpoint). |
| Unique job id | 12 random hex characters (like the mock-up), primary key, re-rolled on collision. |
| Stored before processing | The row is inserted as `pending` in the 202 request. Workers only ever claim stored rows. |
| 6 states | pending, running, completed, retrying, failed, cancelled (+ `in_dlq` flag). |
| Workers continuously claim | `worker.js` claim loop (poll with jitter, immediate re-claim while busy), separate processes. |
| No double processing | SKIP LOCKED + conditional token UPDATE; fencing tokens on every write; `/api/integrity` checks that live attempts never overlap and no email went out twice. |
| Concurrent jobs | Slots per worker × workers. The screenshot shows 12/12 slots busy. |
| High/Normal/Low, higher first | `ORDER BY priority, run_at, created_at`. Tested. |
| created/started/completed + duration | `created_at`, `started_at` (first), `last_started_at`, `completed_at`/`finished_at`, `duration_ms` (successful attempt), `total_exec_ms` (all attempts), queue wait, and per-attempt start/end/duration. |
| Auto-retry, growing delay, max attempts | Exponential backoff per type (editable on Job Types, schedule preview `2s → 4s → 8s → 16s → DLQ`). |
| DLQ: inspect + manual retry | DLQ page (bulk select, Retry all, Discard) + drawer with every attempt, error, payload and history. Retry resets attempts and keeps the full history. |
| Cancel pending | Row menu / drawer / bulk / `POST /api/jobs/:id/cancel`. Only allowed for pending or retrying jobs (409 otherwise). |
| Detect crashed workers / return abandoned jobs | Heartbeats + lease expiry + reaper. Tested with a **real** `process.exit` mid-import, a **real SIGKILL** from the dashboard, and a **SIGSTOP** zombie that later wakes up. |
| Configurable concurrency limits | Per-worker slots (live), default slots, fleet size, per-type `max_running`. |
| Rate limits per type | `rate_per_min` + `max_running` + pause; Workers page shows Open / At cap / Rate limited. |
| Active workers + current jobs | Overview side panel + Workers page: slot bar, each held job with progress, attempt and remaining lease, heartbeat age, pid, log tail, Freeze / Unfreeze / Stop / Kill / Start worker. |
| Queue depth per priority | Bar chart (filter by type), plus waiting / ready now / backing off counts and the age of the oldest ready job. |
| Complete execution history | `events` table: created, started (worker, token), retry_scheduled (error + delay), recovered, released, stale_rejected, effect_skipped, dead_lettered, manual_retry, cancelled, completed. Shown as a timeline in the drawer. |
| Metrics | Metrics page: completion rate, failure rate (failed + abandoned), average processing time, retry count, current queue size; executions over time; avg/p95 time; per-type table. KPI cards compare with yesterday. |

Extras: recurring **Schedules** (each slot fires exactly once: conditional UPDATE + idempotency key), environment filter (production/staging), **Alerts** (queue depth, dead workers, failure rate, oldest wait, DLQ), live updates over SSE, optional `API_TOKEN` bearer auth, a mobile layout, and 24 h of seeded history so the charts are not empty.

## Run

```bash
cd solution
node server.js                 # http://localhost:8182  (SQLite in ./data, 4 workers, demo traffic)
# env: PORT, DATA, WORKERS=n, NO_SEED=1, NO_TRAFFIC=1, API_TOKEN=secret

# Supabase: run supabase/schema.sql in the SQL editor, then
SUPABASE_URL=https://xyz.supabase.co SUPABASE_SERVICE_KEY=<service_role key> node server.js
# extra workers on any machine that can reach the same store:
SUPABASE_URL=… SUPABASE_SERVICE_KEY=… node worker.js --name box-2 --concurrency 8

npm test                                         # 34 tests (SQLite)
eval "$(tools/pg-local.sh start)" && npm test    # + the same store/e2e suites on local Postgres + PostgREST
PLAYWRIGHT_BROWSERS_PATH=… python3 tools/ui_check.py   # headless dashboard check (server running)
```

API: `POST /api/jobs` (202), `POST /api/jobs/bulk`, `GET /api/jobs?status&type&priority&q&env&dlq&limit&offset`, `GET /api/jobs/:id` (job + attempts + events + effects + outbox), `POST /api/jobs/:id/cancel|retry`, `POST /api/dlq/retry-all`, `POST /api/dlq/:id/discard`, `GET /api/overview`, `GET /api/metrics`, `GET|PATCH /api/types[/:type]`, `GET|PUT /api/settings`, `GET|POST /api/workers`, `POST /api/workers/:id/stop|kill|pause|resume|concurrency`, `GET|POST|DELETE /api/schedules`, `GET /api/events`, `GET /api/integrity`, `GET /api/stream` (SSE).

## Files

- `lib/core.js`: shared rules (UMD, also loaded by the browser): states, priorities, type defaults, backoff, blocked-type check, validation, ids.
- `lib/store-sqlite.js` / `lib/store-supabase.js` + `supabase/schema.sql`: the two drivers. The Postgres side is 45 functions, so every operation is one transaction. RLS is enabled with no policies, and only `service_role` may execute the functions.
- `worker.js`: claim loop, slots, heartbeats, timeouts, lease-loss abort, graceful drain, chaos hooks for demos and tests.
- `server.js`: HTTP API, worker supervisor (fork, auto-restart, kill/freeze/stop), reaper, scheduler, SSE, demo traffic.
- `lib/handlers.js`: the four job types. `lib/png.js`: PNG encoder. `lib/seed.js`: 24 h of history.
- `public/`: dashboard (`index.html`, `app.js`, `charts.js` SVG charts, `style.css`).
- `tests/`: core / store contract (both drivers) / e2e. `tools/`: `pg-local.sh` (throw-away Postgres + PostgREST), `pgsql.js` (minimal Postgres wire client used to load the schema), `ui_check.py`.

## Screenshots

`solution/screenshots/`: 01 overview, 02 create job, 03 job drawer (PNG output, timeline), 04 crash recovered (abandoned → resumed from checkpoint, batch effects once), 05 jobs, 06 workers, 07 job types, 08 DLQ, 09 metrics, 10 schedules, 11 settings, 12 alerts, 13 mobile.

## Limits / honest notes

- Not tested against a hosted Supabase project (no credentials on this machine). It was tested against real Postgres 17 + PostgREST 12.2 with Supabase-style roles, which is the same RPC path the hosted service uses.
- Delivery is at-least-once for the *code* and exactly-once for *committed effects*. A handler that calls an external API outside `ctx.step` could repeat that call after a crash. That is why every effect in the demo handlers goes through a step.
- In Postgres the claim function serializes claims with an advisory lock so per-type caps and rate limits stay exact. That is fine for hundreds of claims per second; a far larger fleet would need sharding by type.
- The seeded history has lower volume than live demo traffic, so the newest bucket of the 24 h chart jumps up.
- The "Operator / Administrator" user is decorative: there is no login. With `API_TOKEN` set, every `/api` call needs `Authorization: Bearer …`; open the dashboard once as `/?token=…` and it remembers the token.
