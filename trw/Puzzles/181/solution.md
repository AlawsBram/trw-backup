# Puzzle #181: Reliable Webhook Delivery System ("Webhook Engine")

**Status:** done. Code is in `solution/`. It is zero-dependency Node 22 (`node:http`, `node:sqlite`, global `fetch`). Data lives in **Supabase** (Postgres via PostgREST) when `SUPABASE_URL` and `SUPABASE_SERVICE_KEY` are set, and in a local SQLite file otherwise.

```bash
cd solution
node server.js                              # dashboard + API on http://localhost:8181, demo receivers on :8281
# Supabase: run supabase/schema.sql in the SQL editor, then
SUPABASE_URL=https://xxxx.supabase.co SUPABASE_SERVICE_KEY=<service_role key> node server.js
node worker.js w1 & node worker.js w2       # optional extra dispatchers against the same store (DISPATCH=0 = server only serves the API)
npm test                                    # 37 tests (core 10, store contract 15, e2e 12)
```

On the first start the server seeds 7 days of realistic, internally consistent history: 5 endpoints, about 2,400 events and 5,000 attempts. The "Legacy fulfilment" endpoint went down 20h ago and was auto-disabled. After seeding, simulated application traffic keeps flowing at about 20 events per minute; you can turn it off in Settings or with `NO_TRAFFIC=1`.

## How the clue is handled

> *Store every event before attempting delivery, give every event a stable ID, and treat retries as new delivery attempts for the same event.*

1. **Store first.** `POST /api/events` runs one transaction (`ingest`, which is `wh_ingest()` on Supabase). It writes:
   - the event, with a stable ULID `evt_…` and the exact JSON body bytes that will be signed;
   - a payload hash;
   - one **delivery** row per subscribed endpoint, in state `pending`;
   - a status-history row.

   No HTTP request happens until that commit. If the process dies right after, the deliveries are still waiting in the table.
2. **Three levels.** An **event** has one **delivery** per (event, endpoint). Each delivery has many **attempts**. A retry or a manual replay is a new attempt row on the same delivery, carrying the same `webhook-id` (the event ID) and a byte-identical body.
3. **Exactly one sender at a time.** Dispatchers `claim` due deliveries atomically. On Postgres this uses `FOR UPDATE SKIP LOCKED` plus a conditional `UPDATE … WHERE lease_token = ?`; on SQLite it uses `BEGIN IMMEDIATE`. Each claim gets a lease with a time limit and a fencing token.
   - `finish` only changes the delivery if the caller still holds that token. A late or zombie result is recorded but ignored.
   - If a dispatcher dies mid-request, its lease expires. The reaper then marks the attempt `interrupted` and schedules a retry.

## Requirement → where it is

| Requirement | Implementation |
|---|---|
| Dashboard to create/manage endpoints | Endpoints page with cards: health, success %, avg time, queue, failure streak, secret hint. You can create, edit, send a test, disable/re-enable, reveal or rotate the secret, replay failed deliveries and delete. Each endpoint has a drawer with recent attempts and its status history. |
| Destination URL + signing secret | URL validation (http/https, no credentials). A `whsec_<base64>` secret is generated, or you can supply one; the full secret is shown once. **Rotation** keeps the old secret signing for a grace period, so each request carries two `v1,` signatures during that time. |
| Event types | Event Types page: add a type (`resource.action` names are validated), archive types that have history, delete unused ones. Defaults: payment.completed/failed, user.created, subscription.cancelled, invoice.paid, order.shipped. |
| Subscribe to selected types | Per-endpoint checkboxes, or "all events (`*`)". Fan-out only goes to subscribed endpoints (`WH.subscribed`). |
| Unique event ID | `evt_` plus a time-sortable ULID. Deliveries use `dlv_…` and attempts `att_…`. |
| HTTP POST to subscribers | `lib/sender.js`: one POST with a hard deadline covering DNS, connect, headers and body. It never throws; every outcome becomes a result. |
| HMAC signing | `lib/signing.js` follows the **Standard Webhooks** scheme: HMAC-SHA256 over `id.timestamp.body`, sent in the `webhook-id`, `webhook-timestamp` and `webhook-signature: v1,<b64>` headers. A test checks it against the spec's known-answer vector. Settings has a signature verifier, and the docs page includes receiver code. |
| Record status, body, duration per attempt | `wh_attempts` stores status_code, response_body (capped), response headers, request headers, duration_ms, error_kind (timeout/refused/reset/dns/tls), error, trigger (initial/retry/replay/test) and outcome. |
| 2xx = delivered | `WH.classify` / `WH.decide`. |
| Detect failures, timeouts, non-2xx | Covered: timeouts, refused, reset and DNS errors, plus 3xx (not followed), 4xx and 5xx. **410 Gone** is terminal and disables the endpoint. |
| Automatic retries, increasing delays, max attempts | Exponential backoff: 2s, 6s, 18s, 54s, 2m42s (base × factor^n), capped, with ±20% jitter. `Retry-After` is honoured on 429/503. Default is 6 attempts per cycle, then the delivery is marked Failed. All of this is editable in Settings, which previews the schedule. |
| Idempotency key | **Intake:** an `Idempotency-Key` header or `idempotency_key` field is unique in the DB. The same key with the same payload returns the original event (HTTP 200, `idempotent-replayed: true`) and nothing is queued. The same key with a different payload returns 409. **Receiver side:** every attempt sends the event ID as `webhook-id` and `Idempotency-Key`, and the Receiver Lab shows a consumer de-duplicating on it. |
| Pending / Delivered / Retrying / Failed | Delivery states are enforced by a `check` constraint, with a live "Sending" sub-state while leased. An event's status is aggregated from its deliveries. Colour-coded badges appear everywhere. |
| Delivery log per event | Event drawer: payload/body, then per delivery a timeline of every attempt (code, duration, error, request headers, response body), a next-attempt countdown and the full status history. The Logs page lists every attempt with filters for outcome, trigger, type, endpoint and search. |
| Manual replay of failed events | Available per delivery, per event, as bulk "Replay selected" on Deliveries, "Replay all failed" on Retries, and per endpoint. A replay starts a new attempt cycle on the same delivery and event ID. |
| Test webhook | "Send test" sends a sample event (`"test": true`) to that endpoint only, shows the live result and response body, and keeps it out of metrics. |
| Auto-disable on repeated failure | After N consecutive failed attempts (default 10), spanning at least a minimum time (default 1 min), the endpoint is disabled automatically, so a short blip never disables it. Its open deliveries are marked failed. New events are still **stored** (as failed, not sent) so they can be replayed later. A toast and a sidebar status change announce it. |
| Manual re-enable | A "Re-enable…" dialog resets the failure streak and can optionally replay failed deliveries from the last 24h. |
| Store everything in Supabase | `supabase/schema.sql` defines 7 `wh_*` tables and one Postgres function per operation, so each operation is one transaction. RLS is enabled with **no policies**; execute rights are revoked from anon/authenticated, so only the service_role key works. The same API is also implemented for SQLite (`lib/store-sqlite.js`). |
| Metrics | Overview KPIs (total events, delivered %, retrying, failed, avg response time, each vs the previous period), a success-rate line chart (hourly/daily), a status donut, recent deliveries and endpoint health. The Metrics page adds deliveries per period, failure reasons, a response-time trend, attempts vs failed attempts, retry count, duplicates suppressed and a per-endpoint table. |

## Extras

- **Receiver Lab** runs simulated customer services on a second port. Each receiver verifies signatures and de-duplicates on `webhook-id`. You can switch one to healthy, slow, flaky (configurable rate), down, 503 or 429 with Retry-After, hang (forcing a timeout), reset, 410 Gone, or "process then 500" (the retry arrives as a duplicate), and see each receiver's request log.
- **Worker processes** (`worker.js`): any number of dispatchers can run against the same SQLite file or Supabase project. A graceful SIGTERM drains in-flight requests.
- **Per-endpoint concurrency cap**, so one slow endpoint can't use up every slot.
- `/api/integrity` checks these invariants (shown in Settings): no delivered row without a success, no double success under one lease, attempt counts match, no orphaned "sending" attempts.
- Date-range selector (1h/24h/7d/30d), filters and paging on every list, deep links (`#/events/evt_…`, `#/endpoints/ep_…`), mobile layout with a drawer nav, and `API_TOKEN` bearer protection (the dashboard reads `/?token=`).

## Verification

- `npm test` on SQLite: **37/37 pass**.
- With `tools/pg-local.sh start` (a real Postgres 17 + PostgREST 12 standing in for Supabase): the store contract runs on **both drivers, 30/30**, and the **e2e suite passes 12/12 with the server and workers on the Supabase driver**.
- The e2e tests use real processes and real HTTP receivers. They cover:
  - signature verification by the receiver;
  - 500 → timeout → 200 with increasing gaps and identical id/body;
  - max attempts → Failed → replay → Delivered;
  - idempotent intake (202, then 200 replayed, and 409 on a payload conflict);
  - receiver-side duplicates;
  - auto-disable, then events stored but not sent, then re-enable with replay;
  - 410;
  - test webhooks kept out of metrics;
  - **SIGKILL of a worker mid-request** → lease expiry → `interrupted` → another worker delivers;
  - **3 workers × 60 events**, with each `webhook-id` received exactly once;
  - graceful SIGTERM.
- `tools/ui_check.py` (headless Chromium) passes **44/44 with 0 JS errors**, on both SQLite and the Supabase-backed server, including mobile (390px, no overflow). Screenshots are in `solution/screenshots/`.

## Limits / notes

- Not tested against a hosted Supabase project (no credentials here). The schema and driver were tested against real Postgres plus PostgREST, which is what Supabase runs.
- The activity feed and the "duplicates suppressed" counter live in server memory; all delivery data is persistent.
- Retry timing has wall-clock resolution of the dispatcher poll (250ms) and reaper (2s).
