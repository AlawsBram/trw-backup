# Puzzle #176 — OpsAgent AI: an AI Operations Agent that checks the rules before it touches Stripe

**Solution folder:** `solution/` (zero-dependency Node 22: `node:http` + `node:sqlite`, vanilla JS dashboard).
Supabase + **pgvector** is the production store. A local SQLite driver with identical behaviour lets it run with no setup.

```bash
cd solution
npm start                       # http://localhost:8176  — sign in as any demo user, password "demo"
# Settings → "Reset demo data" (admin) replays 7 demo requests so the dashboard looks like the mock-up.

# Supabase (pgvector): run supabase/schema.sql in the SQL editor, then
STORE=supabase SUPABASE_URL=https://<project>.supabase.co SUPABASE_SERVICE_KEY=<service-role key> npm start
# Optional: ANTHROPIC_API_KEY (Claude field extraction), SLACK_WEBHOOK_URL, STRIPE_SECRET_KEY,
#           GMAIL_ACCESS_TOKEN, GOOGLE_SHEETS_TOKEN + GOOGLE_SHEET_ID (live connectors instead of sandbox).
```

## How it works (the clue: rules first, then a plan, then a human)

```
request ─▶ injection screen ─▶ embed (384-d) ─▶ pgvector top-k ─▶ procedure (+ policies as context)
        ─▶ extract fields (local validators; optional Claude fills gaps only) ─▶ missing? ask staff
        ─▶ dry-run read-only lookups ─▶ plan from the procedure's playbook ─▶ approvals/risk/time/cost shown
        ─▶ staff clicks Run ─▶ per step: lease-claim → permission guard → render+validate input
                               → approval bound to exact input hash → execute (idempotency key)
                               → auto-retry transient → on failure: classified recovery plan
```

* **Procedures are data, not prompts.** Each procedure is markdown, with a machine-readable ` ```playbook ` block that holds fields, checks, steps, approval rules and `allowed_tools`. It is chunked by section and embedded into `ops_chunks.embedding vector(384)` (HNSW, cosine). The `ops_match_chunks` RPC returns the top chunks. The best procedure doc is chosen and shown with its similarity score and the matching policy chunks. The agent never invents steps: the plan *is* the playbook. Below a similarity of 0.2 the request is **escalated**, and the agent does not act.
* **Embeddings are local.** They use hashed lexical features, char 4-grams and a concept/synonym layer ("money back" → refund). So no external model is needed, and SQLite (brute-force cosine) and pgvector rank chunks identically (tested).
* **"This procedure applies because"** lists live policy checks (✓ / ✗ / ? "checked during execution"), re-evaluated as data arrives:
  * a `block` failure stops the task (e.g. already refunded, invoice paid);
  * an `approval` failure escalates a specific step (e.g. order older than 30 days, final notice);
  * an `info` failure is just shown.
* **Extraction** uses deterministic extractors (IDs, money, email, customer linking against the DB, account field + new value, severity, dates). Every value goes through `coerceField`. Required fields that a lookup can derive (customer and email from the order) are never asked. Truly missing ones put the task in **Needs Info** with typed questions; invalid answers are rejected.
* **Before running**, KPI cards show the request type, a **risk score** (factors listed), the **estimated time** (tool latencies plus expected approval wait), the **estimated cost** (Claude tokens at configurable prices plus per-step platform cost), and how many steps need approval. To make these accurate, read-only lookups are dry-run during planning, so a £1,248 order is known to need a manager before Run. Nothing with side effects runs until someone clicks **Run**.

### Safety layers
| Threat | Defence |
|---|---|
| Tool outside permissions | The action must be in the procedure's `allowed_tools` **and** enabled in Tool Permissions. This is checked at planning (plan → *Blocked*) **and again at execution** (revoked mid-run → step *Blocked*, recovery = escalate, retry refused). Playbooks referencing unknown or unlisted tools are rejected at ingest. `stripe.payout` / `supabase.delete_customer` exist but are disabled. |
| Sensitive action | Effective approval = the strictest of: Tool Permission mode, high-risk guard, procedure rule (e.g. refund > £250 → manager), policy-check escalation, injection flag, and amount > £5,000 → **admin**. |
| Approval abuse | Role order is staff < manager < admin. **Separation of duties**: you cannot approve your own request. A reason is required to reject. The approval stores the **exact input + hash**; if the input changes afterwards, approval is requested again. |
| Bad tool input | Mini JSON-schema validator: types, formats, enums, `maximum`, no extra properties, control characters, and channel/sheet allowlists. Plus business guards: emails only go to addresses on file, and a refund must target the order's original charge and be ≤ the refundable balance. |
| Prompt injection | 11 detectors (override / role / fake system tags / skip-approval / permission / "new rule" / bulk export / secrecy / dictated tool calls / markup / encoded blobs). Flagged sentences are **removed before extraction**, so "refund £500 to their new card" never becomes the amount. Every side-effect step is forced to manager approval, and the risk goes High. Out-of-scope asks (refund to another card, delete data, payouts, bulk email, role changes) are listed as **Declined**. Request text cannot reach procedures, limits or permissions at all: only admin endpoints can change those. KB documents containing injection patterns are **quarantined** (not embedded) until an admin publishes them. Optional Claude sees the request only inside `<untrusted_request>`, can only fill fields (validated, and local values win), and reports embedded instructions. |
| Double execution | Each step has a stable idempotency key (`OP-…:step`), honoured by the Stripe/Gmail/Slack/Sheets connectors, so retries are safe. Steps are **lease-claimed** with an optimistic version check, so two server instances on one DB never run a step twice (tested on both stores). |

### Execution, failures, recovery
* The worker runs steps with simulated latency and streams every event over SSE, so the dashboard updates live.
* **Pause** (the current step finishes, nothing new starts), **Resume**, **Cancel** (pending approvals are cancelled; already-executed side effects are listed as "not reversed automatically"), **Retry** (same idempotency key; a manager is required for high-risk steps), **Skip step** (manager), and **Re-plan**.
* Transient and 429 errors are auto-retried with backoff (2× by default). After that, the task is *Failed* with a classified **recovery plan**:
  * `transient` → retry;
  * `unknown_outcome` (timeout) → **verify by idempotency key**, then continue or retry (no double refund);
  * `validation` → back to Needs Info;
  * `permission` → escalate (retry refused);
  * `business` → review/skip.

  A manager applies it with one click.
* **Integrations** page (admin): failure simulation per tool (outage 503 / rate-limit 429 / timeout *after* the provider acted) for the next N calls, plus viewers for the sandbox outbox (emails, Slack messages, sheet rows, refunds, customers).

### Stored (both drivers)
`ops_tasks` holds the request, fields + provenance, retrieved context (top chunks, candidates, procedure + similarity), plan, checks, risk, estimate, cost, recovery and step outputs, with optimistic `version`. The other tables are:
* `ops_events` — timeline + audit;
* `ops_actions` — every tool call: input, output/error, kind, attempt, ms, idempotency key, sandbox/live;
* `ops_approvals` — role, reasons, exact input + hash, decision, approver, note;
* `ops_docs` / `ops_chunks` — knowledge base;
* `ops_biz` — sandbox business data;
* `ops_users`, `ops_settings`.

All have RLS on with no policies, and access is through the service role.

### Dashboard (matches the mock-up)
* **Sidebar:** Dashboard, New Request, All Requests, My Tasks, Waiting Approval (badge), Procedures, Policies, Knowledge Base, pgvector Status (Healthy), Integrations, Tool Permissions, Action Logs, Users & Roles, Audit Logs, Settings.
* **Top bar:** Cost Today / Actions Today with sparklines, and a notification bell.
* **Request page:** 5 KPI cards. Request Details with extracted fields and their provenance (request / staff / claude), highlighted injections, and Knowledge Base Status. Procedure Retrieved with View Full Procedure (retrieved chunks + full markdown) and the "applies because" checks. Execution Plan with per-step status, approval badges and failure reasons. Execution Timeline with a View Full Log modal (all tool calls and the stored record). Task Controls, Missing Details form, Recovery Plan, Safety Guard, Approvals Required (Approve/Reject with note + exact input), Tools That Will Be Used with risk, and Recent Activity.
* **Other pages:** Knowledge Base has a retrieval tester and add/edit/delete/publish documents (re-embedded atomically). Tool Permissions is an editable action × mode matrix with a column per procedure's allowed tools. Users & Roles lets you add users and change roles (you cannot demote yourself).
* Works on mobile at 390 px.

**Roles:**
* Staff submit and see only their own requests, answer questions, run/pause/cancel their own requests, and cannot approve.
* Managers see everything, approve up to £5,000 and apply recovery.
* Admins additionally manage procedures, permissions, users, settings and simulations.

## Verification
* `npm test` → **31/31** on SQLite: core 10, engine 14, store contract 4, HTTP e2e 3. With the local Supabase stack (`tools/pg-local.sh start` → Postgres 17.12 + **pgvector 0.8.1**, HNSW + PostgREST) it is **35/35**: the store contract also runs on real pgvector, including pgvector ranking == JS cosine, version conflicts, and a two-instance lease test. The e2e suite also passes with `STORE=supabase` (3/3).
* Engine tests cover:
  * a £1,248 refund that needs a manager (staff can't approve, SoD blocks the requester-turned-manager), then completes with exactly one refund and the email sent to the address on file;
  * Needs Info;
  * an injection that cannot drop approvals, inject £500 or redirect the refund;
  * a low-risk run plus auto-run;
  * rejection;
  * policy block / 30-day escalation / admin above £5k;
  * permissions blocked at planning and revoked mid-run;
  * outage → 2 auto-retries → recovery → no duplicates;
  * a timeout after the refund happened → verify → still one refund;
  * plain retry → idempotent replay;
  * an approval invalidated by an input change;
  * pause/resume/cancel;
  * escalation, quarantined document and bad playbook;
  * Claude extraction against a fake Messages API (structured output, `<untrusted_request>`, local values win, cost tracked).
* `tools/ui_check.py` (headless Chromium driving the real UI) → **42/42 PASS, 0 JS errors on both SQLite and Supabase**: dashboard as mock-up, procedure modal, full log, staff create → plan → run → waits, Needs Info, cancel, injection, manager approves → completed, Slack outage → retries → recovery plan → apply → completed, pause/resume, permissions, KB search, procedures, logs, audit, users, settings, mobile. Screenshots are in `solution/screenshots/`.

## Limits / honest notes
* Live connectors (Slack webhook, Stripe REST with Idempotency-Key, Gmail send, Sheets append) are written against the public APIs but are **untested here (no credentials)**. By default everything runs against the sandbox, which lives in the same database.
* Claude extraction was only tested against a fake endpoint (no API key on this VM). The model ID `claude-opus-5-5` and the token prices are configurable assumptions.
* The local embedding is a solid lexical/concept model, not a neural one. Swapping in a hosted embedding model only means changing `embed()` and the vector dimension in `schema.sql`.
* The demo login uses one shared password (`DEMO_PASSWORD`) and HMAC session cookies. Plug in Supabase Auth or SSO for production.
* Building pgvector locally (no system Postgres headers): configure the Postgres 17.12 source with fake `BISON`/`FLEX` env vars, install `src/include`, `pg_config` and the PGXS makefiles, `make` pgvector 0.8.1 with that `pg_config`, then copy `vector.so` + `vector.control` + `sql/vector--*.sql` into the embedded Postgres `lib/postgresql` and `share/postgresql/extension`.
