# Puzzle #180 — Feature Flag & Progressive Rollout Engine

**Solution:** `solution/`, a Node 22 app with no npm dependencies (`node:http` + `node:sqlite`, or Supabase through PostgREST).
The dashboard follows the mock-up: a flags table with toggles, rollout bars, audience, impressions/conversions and Kill Switch; a "Test User Access" card; "Rule Logic Preview"; Rollout Analytics; bucket-distribution donut; Targeting Rules; Flag Details; and Change History.

```bash
cd solution
npm start                       # http://localhost:8180  (SQLite in data/flags.db; seeded on first start)
# Supabase: run supabase/schema.sql in the SQL editor, then
SUPABASE_URL=https://<project>.supabase.co SUPABASE_SERVICE_KEY=<service_role key> npm start
npm test                        # 27 tests on SQLite; 35 when the SUPABASE_* vars are set (store + e2e also run on Postgres)
PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/ui_check.py http://localhost:8180   # headless UI check
```
Options: `PORT`, `DATA` (SQLite dir), `RESET=1` (wipe + reseed), `NO_SEED=1`, `ADMIN_TOKEN` (protects the admin API; the SDK API uses per-environment SDK keys).

## How the requirements are met

| Requirement | Where / how |
|---|---|
| ≥5 flags | Seed: New Checkout, Smart Search, AI Assistant, Referral Program, Beta Dashboard (killed), One-click Reorder; plus 3 environments, 4 segments and about 2.4k users with 56k historical exposures. You can create more from **+ Create Flag**. |
| Instant enable/disable | Each row has a toggle (per environment). The write reloads the in-memory snapshot and pushes over SSE to the dashboard and SDK streams. |
| 10/25/50/100% rollouts | Each rule and "Everyone else" has its own %. There are quick buttons for 0/10/25/50/100. |
| Deterministic assignment | `lib/core.js`: `bucket = murmur3_32(salt + "." + userId) % 100`, where the salt defaults to the flag key so each flag buckets independently. There is no `Math.random` (a test greps for it). The same UMD file runs on the server, in the browser and in local-evaluation SDKs. The Test Console's **Refresh ×20** proves the result is stable. |
| Same bucket when % changes | A user is in iff `bucket < percent`, so a user who is in at 10% is still in at 25/50/100. The **Bucket stability check** shows users lost on increase = 0. Recorded assignments count `bucket_changes` (must stay 0) and access `flips`. |
| Specific users | Each environment has "always on" and "always off" user lists. |
| Groups (beta / premium / internal…) and multiple rules | Ordered rules (drag to reorder) with AND-ed clauses on groups, id, email, country, plan, app_version (semver ≥/≤), platform, or reusable **segments** (include/exclude lists + clauses). The first matching rule decides, with its own %. |
| Internal always; premium/beta first; remaining users get a % | Seeded New Checkout: Internal 100% → Premium 50% → Beta 25% → everyone else 25%. Because all tiers share one bucket per user, the sets are nested: everyone in the general rollout is also in the premium and beta tiers. |
| Global kill switch | Works at flag level across every environment and overrides targeting, individual targets and internal users. The reason is recorded (it can be made mandatory in Settings) and pushed to SDK streams within a second (an e2e test checks this). Releasing it restores the previous targeting. |
| Testing interface | The **Test User Access** card on the flags page and the full **Test Console** take a user ID, group chips, email/country/platform/version and presets. There is also a batch matrix (many users × all flags) and a bucket calculator. |
| Explain why | Each decision returns a reason code, a plain-English explanation naming the rule, %, bucket range and the user's bucket, and an expandable step-by-step trace (kill → enabled → targets → each rule's clauses → `murmur3("salt.id") % 100 = 34 < 50`). |
| Record exposures | `POST /api/sdk/evaluate` (and the console with "record") queues exposures (time, env, flag, user, value, reason, rule, group, bucket, source). Writes are batched and flushed every 250 ms. Exposures are shown on each flag's Exposures tab, per user, and in Metrics. |
| Count users per rollout group | `ff_assignments` stores the current assignment per env/flag/user. "Users per rollout group" shows Targeted / Internal users / Premium early access / … / Everyone else (in rollout) / Not served, plus a bucket histogram and a searchable assigned-user list. |
| Config stored in Supabase | `supabase/schema.sql` has tables plus one plpgsql function per operation (`ff_save_config`, `ff_set_kill`, `ff_record`…), so a change and its history row commit in one transaction. RLS is on with no policies, and only `service_role` can execute. `lib/store-supabase.js` calls the functions via `/rest/v1/rpc`. SQLite is the zero-setup fallback with the same API. |
| History of every change | Every write (config, kill, details, archive, segments, envs, settings) records actor, time, env, human-readable change lines ("Rollout updated 10% → 25%", "Rule added"…) and before/after JSON. The **Audit Logs** page has filters and a detail modal with a diff and **Revert**. |
| Progressive 10 → 25 → 50 → 100 | **Progressive rollout** tab: start a plan (stages and interval). A scheduler advances due stages, and you can also Advance / Roll back / Pause / Remove. When several server instances run, an optimistic version check means a stage advances exactly once (tested with two engines). |

Extras:
- Optimistic concurrency on edits: a stale editor gets 409 plus a "changed by X" banner, and the editor isn't clobbered by live updates.
- Impact preview before saving ("+402 gain access, −0 lose").
- Experiments read-out (conversion on vs off, with significance) and a traffic simulator that goes through the real SDK path.
- Environments with SDK keys, and an SSE SDK stream with a live demo client.
- Integrations page with curl and JS snippets.
- Archive, ⌘K search, and a mobile layout.

## Layout
- `lib/core.js`: murmur3, bucketing, rule/segment evaluation with trace and explanation, pseudo-code preview, impact, config diff, plan state machine.
- `lib/service.js`: the engine. It holds a snapshot plus version polling (for multiple instances), batched exposure writes, the progressive scheduler, and change events.
- `lib/store-sqlite.js` and `lib/store-supabase.js` share one driver API. Supporting files: `supabase/schema.sql`, `lib/seed.js`, `server.js` (admin API, SDK API, SSE, static files).
- `public/` holds the dashboard: `app.js`, `charts.js` (hand-written SVG) and `style.css`.
- `tests/` holds the core, store-contract and e2e tests. `tools/` holds `ui_check.py`, `pg-local.sh` (local Postgres 17 + PostgREST standing in for Supabase) and `pgsql.js`.

## Verification (2026-12-11)
- **Core tests: 10/10.** They cover:
  - murmur3 known-answer vectors;
  - uniformity over 20k users (within ±1.5% at 10/25/50%);
  - no user loses access from 10 → 100%;
  - rule precedence and nested tiers;
  - explanations and trace;
  - segments, the plan state machine and the history diff.
- **Store contract: 8/8 on SQLite and 8/8 on real Postgres 17 + PostgREST.** They cover:
  - snapshot and versions;
  - a stale version write is rejected;
  - history in the same transaction;
  - kill-switch idempotence;
  - duplicate key → 409;
  - exposures, assignments, flips and `bucket_changes`;
  - segments;
  - two engines advancing a due stage exactly once.
- **E2E: 9/9 with real server processes, on both drivers.** They cover:
  - SDK key → 401;
  - 10 → 25 → 50 → 100 over HTTP: monotonic, identical buckets, a history row per step;
  - toggle off/on and a stale toggle → 409;
  - multi-rule targeting with explanations and pseudo-code;
  - kill switch pushed over the SDK SSE in under 1.5 s across environments, with the reason in history;
  - exposures and group counts, with 0 bucket changes after a % increase;
  - revert;
  - a second instance picks up changes and gives identical decisions.
- `npm test`: 27/27 on SQLite, 35/35 with the Supabase env set.
- Headless `tools/ui_check.py`: **49/49 PASS, 0 JS errors**, on both the SQLite and Supabase servers. Screenshots are in `solution/screenshots/`.

## Fixed this cycle
The previous cycle built the app but left no tests or solution.md. This cycle:
- `ff_reset` used `TRUNCATE … RESTART IDENTITY`, which fails for `service_role` (it doesn't own the sequences). Postgres caught this; SQLite hides it.
- Test files ran in parallel against one shared database, so they now run with `--test-concurrency=1`.
- Toggles no longer send a possibly stale version. A toggle is an idempotent "set enabled", merged server-side.
- The `.info` tooltip-icon CSS class collided with `.banner.info`, which squashed every info banner to 10 px bold text.
- The default icon for new flags is now the flag icon.
- The UI check now reads `location.hash` instead of the cached `pg.url`, and can be re-run against the same database.

## Limits
- I didn't test against a hosted Supabase project because there are no credentials on this VM. The Supabase driver was verified against Postgres 17 + PostgREST with Supabase-like roles (`tools/pg-local.sh`).
- The admin API uses a single shared `ADMIN_TOKEN` rather than per-user auth. The actor name comes from the `X-Actor` header.
- The Experiments significance figure is a simple two-proportion z-test, not a full stats engine.
