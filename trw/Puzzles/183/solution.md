# Puzzle #183: API Rate Limiter & Usage Control System ("RateWall")

The code is in `solution/`. It needs Node 22.5+ and **no npm install**: it is plain `node:http` plus `node:sqlite` with no dependencies. Run `node server.js` and open the URL it prints (`http://localhost:8183/?token=…`).

## How to run
```bash
cd solution
node server.js            # PORT=8183, DATA=./data, ADMIN_TOKEN=<token> (otherwise one is generated into data/admin-token.txt)
                          # TRAFFIC=0 turns off the background demo traffic
npm test                  # 19 node tests (limiter maths + HTTP integration)
node tools/bench.js       # throughput / fairness benchmark
# headless E2E (needs a fresh server):
DATA=/tmp/rwc ADMIN_TOKEN=check node server.js &
PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/check.py http://localhost:8183 /tmp/rwc
```
On first start the server seeds three plans, eleven endpoints, eight API keys (the ones in the mock-up) and 7 days of usage history. It writes the plaintext demo keys to `data/demo-keys.json`. You can call the protected API like this:
```bash
curl -i localhost:8183/v1/users -H "X-API-Key: rw_live_…"     # also: Authorization: Bearer …, or ?api_key=
```

## Architecture
| File | Role |
|---|---|
| `lib/limiter.js` | A pure UMD module shared by the server, the tests and the dashboard. It contains: the **GCRA** (token bucket) step `gcra()`; the atomic multi-limit `decide()`; a read-only `peek()`; `effectiveLimits()` (plan + admin override); endpoint pattern matching; `compareAlgorithms()`, which replays the same arrivals through a fixed-window counter, a sliding-window log and GCRA. |
| `lib/service.js` | The in-memory hot path: keys (looked up by SHA-256 hash), plans, endpoints, limiter state, monthly counters, in-flight counters and auto-block strikes. `admit()` is the per-request pipeline. Also holds the admin operations (create/rotate/revoke/block/enable/override/reset) and the read models (overview, key detail, live rate, decision latency). |
| `lib/store.js` | SQLite schema plus a **write-behind queue**. The request log, violations, per-minute usage buckets, monthly counters, limiter state and last-used times are flushed in one transaction every 200 ms and on shutdown. Decisions never wait for the disk. |
| `lib/seed.js` | Demo plans, endpoints, keys and seeded history (`usage_bucket.seeded=1`, plus matching violation rows). |
| `server.js` | Three parts: the protected demo API `/v1/*`; the admin API `/admin/api/*` (token, SSE stream); the static dashboard. Also the burst simulator and the background traffic generator. Both send **real HTTP requests to the server itself**, using a loopback-only HMAC impersonation header so the server never needs the plaintext keys. |
| `public/` | Vanilla JS dashboard (`app.js`) with SVG charts (`charts.js`), in a dark layout modelled on the mock-up. Nothing to build. |

**Tables:** plans, api_keys (hash + display prefix only), endpoints (per-plan limit + concurrency JSON, cost), overrides, limiter_state, usage_month, usage_bucket (key × endpoint × minute: allowed / limited), requests, violations, events (audit history), settings.

## The rate-limiting algorithm (the clue)
- **GCRA, the token-bucket equivalent.** Each limit stores one number, the theoretical arrival time (TAT). Take a limit of L requests per period P, so T = P / L. A request costing c is allowed if `max(TAT, now) + c·T − P ≤ now`. If it is allowed, `TAT := max(TAT, now) + c·T`. This gives a burst of up to L at once, then a smooth refill of one token every T. "Remaining" and "time until full / next token" fall straight out of the TAT.
- **Every request is decided before it is processed.** The check happens before the body is read or the handler runs. The check and the charge are one synchronous step with no `await` between them, so simultaneous requests are serialised by the event loop and there is no window to race through.
- **All-or-nothing multi-limit decisions.** Each request is checked against several limits at once:
  - the key's per-minute, per-hour and per-day buckets (charged `cost` units);
  - the endpoint's own per-minute limit for the key's plan;
  - the monthly quota;
  - the endpoint's concurrency cap.

  If any of them rejects, **nothing is charged**, so rejected requests do not eat other windows.
- **Changing a limit mid-window** (plan change or override) re-expresses the tokens already used in the new interval. A change never refunds tokens or double-charges.
- **Proof that bursts cannot bypass the limit:**
  - Test: 1,000 truly simultaneous requests on a Free key (60/min) → **exactly 60 × 200 and 940 × 429**.
  - All 1,000 requests are tracked, and all 940 violations are recorded.
  - The dashboard's "Why not just a counter?" panel shows the boundary attack. A fixed-window counter lets 2 × L through within 2 seconds. GCRA and the sliding log let through L.

## How each requirement is met
| Requirement | Implementation |
|---|---|
| Dashboard | Shows KPIs, requests by plan (donut), request volume vs rate-limited (dual-axis line), busiest endpoints, the API key table, burst simulator, recent violations, quota usage with live reset countdowns, and top offenders. It refreshes live over SSE. |
| API keys per user/app | Create a key with name, owner, plan and live/test environment. The secret is shown **once** and only its SHA-256 is stored. Keys can be edited, change plan, rotate their secret, or be revoked. |
| Plans Free/Pro/Enterprise with different limits | Free: 60/min, 1k/h, 10k/day, 100k/month. Pro: 600, 20k, 200k, 1.5M. Enterprise: 3k, 120k, 2M, 5M. Each plan also has a default concurrency. All of these can be edited on the Plans page and take effect on the next request. |
| Track every request, separately per key | Every `/v1` request goes into the `requests` table (status, limit hit, decision time, IP, source). It is also counted in per-key × per-endpoint × per-minute buckets and in per-key monthly counters. |
| Minute / hour / day limits | Three GCRA buckets per key. |
| Reject over-limit with 429 | Body is `{error:'rate_limited'\|'quota_exceeded', scope, message, retry_after_ms, rate_limit}`, sent with a `Retry-After` header. |
| Remaining allowance in the response | Headers: `X-RateLimit-Limit/-Remaining/-Reset/-Scope`, `RateLimit`, `RateLimit-Policy` and `X-Quota-*`. The body's `rate_limit` field holds every window's remaining count, `reset_in_ms` and `reset_at`, plus the quota. |
| Show when the limit resets | `reset_at` is in every response. The dashboard shows each window's "full in …", "next token" time and the quota reset countdown. |
| Real algorithm, decided per request | GCRA (described above). Benchmarked at 0.1M+ decisions/s per core even on this loaded VM. |
| Simultaneous-request bypass prevention | Synchronous check-and-commit, tested with 1,000 parallel sockets. |
| Different limits per endpoint, stricter for expensive ones | Each endpoint has a **cost** (units charged to the key buckets: reports 10, export 25, analytics 5, payments 3, orders/search 2, others 1), a **per-plan per-minute limit** (for example `/v1/reports` is 5/30/120, while the light endpoints only have the key limit), an optional **per-plan concurrency cap**, and can be **unavailable on a plan** (`/v1/export` on Free → 403 `plan_forbidden`). All of this is editable on the Endpoints page. Login is stricter (10/30/100 per minute) to limit brute force. |
| Admins temporarily increase/decrease limits | Overrides can multiply the plan limits (×0.1 … ×100) or set exact per-minute, per-hour, per-day and quota values. They have a duration (1 h to 7 d, or no expiry) and a reason. They can be removed early and expire automatically. The history is listed on the Rate Limits page. |
| Monthly quotas | Calendar-month counter per key (UTC). Once it is exhausted the API returns 429 `quota_exceeded` with the reset date. Admins can reset it. |
| Auto-block repeat violators | A **strike** is one second in which the key had rejections, so one burst counts as one incident. The defaults are 20 strikes in 5 minutes → 15-minute block, and 3 auto-blocks in 24 hours → blocked until an admin re-enables the key. All of this is configurable in Settings. Blocked keys get 403 `key_blocked` with `blocked_until`. |
| Re-enable blocked keys | "Re-enable" is available in the key table and in the key drawer. Temporary blocks also lift on their own when they expire. |
| Record every violation | `violations` table: key, endpoint, limit type (minute/hour/day/endpoint/quota/concurrency/blocked/plan/invalid_key/ip), limit value, IP, severity and retry time. The Violations page has filters and CSV export. Unknown-key attempts are recorded too and are themselves rate limited per IP (30/min). |
| Store keys, plans, counters, violation history | SQLite (`data/ratewall.db`). Limiter state and monthly counters survive a restart (this is tested). |
| Usage per key, % of quota | The key table shows used / quota, a % bar, the per-minute limit, status (Active/Warning ≥90%/Blocked/Revoked) and last used. Metrics shows quota by key, and the drawer shows per-endpoint usage. |
| Busiest endpoints, basic metrics | The overview chart, plus total, allowed and rate-limited requests, active keys, average and current request rate, the share of all monthly quotas used, and limiter decision latency p50/p99. |
| Burst testing interface | Pick a key, an endpoint and N requests (up to 2,000), then either fire them all at once or spread them over a duration. Every request is a real HTTP call. The result shows accepted vs 429 counts, one coloured square per request, a breakdown by limit type, a decision timeline, the key's windows before and after, and a per-request table (sent offset, status, limit hit, remaining, Retry-After, latency). |

## Verification
- `npm test`: **19/19 pass**.
  - Limiter: burst = L then refill, per-window remaining/reset, cost weighting, all-or-nothing, quota/concurrency, limit-change conversion, boundary attack, overrides/endpoint matching, speed.
  - Server: 1,000 simultaneous requests → exactly 60, headers/body allowance, per-key isolation, expensive endpoint/plan gating/concurrency, overrides, auto-block → 403 → re-enable, quota 429, invalid-key IP limit, revoke, persistence across restart, simulator, admin auth.
- `tools/check.py` (headless Chromium against a fresh server): **41/41 PASS, 0 JS errors**. It covers:
  - raw API headers and 429s;
  - login;
  - overview widgets;
  - a 500-request burst from the overview;
  - the simulator page and algorithm comparison;
  - an expensive-endpoint burst (concurrency);
  - creating a key in the UI and calling it;
  - search, drawer, ×3 override taking effect (limit 180), manual block → 403 → re-enable → 200;
  - re-enabling the auto-blocked Legacy key;
  - live auto-block;
  - every page;
  - a plan edit applying on the next call;
  - the violations filter;
  - mobile at 390 px with no overflow, plus the menu.

  Screenshots are in `solution/screenshots/`.
- `tools/bench.js` on this (loaded, shared) VM:
  - ~115–145k in-process decisions/s (4 buckets + quota);
  - 1,000 simultaneous HTTP requests on Free → 60 accepted / 940 × 429;
  - 2,000 on Pro → 600 / 1,400;
  - a key flooding with 1,500 requests got exactly its 600 while a well-behaved Free key interleaved with it got 40/40.

## Limits / honest notes
- **Single process.** Atomicity comes from Node's single-threaded event loop and the in-memory state. Running several instances would need the same GCRA step as an atomic shared-store operation, such as a Redis Lua script or a SQLite `BEGIN IMMEDIATE` update. That is not implemented.
- **Seeded demo history.** The 7-day history and this month's starting counters are seeded data, and the dashboard says so. Everything after start-up — background traffic, simulator bursts and your own calls — is decided by the limiter.
- **Token-bucket semantics.** A key can make an L-sized burst and then continue at the refill rate. Within one sliding period, GCRA can therefore admit up to ~2L, while a sliding log never admits more than L. GCRA was chosen for its O(1) memory, and the stacked hour/day windows bound sustained use.
- **Simulated endpoints.** The `/v1/*` endpoints are demo handlers with simulated latency (used to exercise the concurrency caps).
- **Admin authentication** is a single shared token. There are no admin user accounts or roles.

## Tips for similar puzzles
- Decide and commit in one synchronous function, and charge every applicable limit only when *all* of them pass.
- Strike-count auto-blocks per second (per incident), not per rejected request. Otherwise a single burst of 500 instantly blocks the key.
- Burst tests that take longer than T (P / L) let a token refill mid-burst. Freeze the clock in exact-count tests, or allow `+elapsed/T`.
- Use `step="any"` on decimal `<input type=number>` fields. `step=0.1` with `min=0.01` silently blocks submitting "3".
