# Puzzle #172: PriceEngine, a dynamic pricing engine

**Build:** an engine that recommends price changes for an e-commerce store based on demand, conversion, stock, sales velocity and recent behaviour. It has guard rails, manual approval for major changes, plain-English explanations (Claude optional) and a full history. The dashboard follows the puzzle mock-up.

Everything is in `solution/`. It is plain Node 22 with no dependencies (`node:http`, `node:sqlite`, `fetch`), and the frontend is vanilla JS under a strict CSP.

```bash
cd solution
npm start          # http://localhost:8172  → login admin/demo (manager) or analyst/demo
                   # demo shop: http://localhost:8172/shop
npm test           # 32 tests (engine, service, AI explanation with fake Claude API, real-server HTTP e2e)
# options: ANTHROPIC_API_KEY=... (Claude writes explanations), LIVE_TRAFFIC=0 (quiet demo), RESET=1 (reseed),
#          MANAGER_PASSWORD / ANALYST_PASSWORD, INGEST_KEY (server-to-server events), DB_FILE, PORT
```

The first start seeds **36 products and 28 days of shopping** (~87k events, ~1,850 orders). The seed replays them in time order through the real service: tracked views and add-to-carts, checkouts that decrement stock, derived abandoned carts, three manual price changes, a scheduled analysis 2 days ago followed by manager approvals and a rejection, then today's analysis. Each simulated shopper's buying probability depends on the **current** price, using the category's elasticity. With the live-traffic simulator on, raising a price really does lower conversion.

## The algorithm (the clue: never one signal)

```
events (view+dwell+source, add_to_cart, purchase, abandon) + stock
  -> per product, rolling window W (7d) vs previous W, + recent 3 days:
     views, sessions, add-to-cart rate, conversion (orders/sessions), checkout rate, abandon rate, avg dwell,
     short-visit share, social share, units/day (blend of window + recent), unit trend, days of stock cover, stability
  -> catalogue context: category medians (conversion, ATC rate, abandon rate) + catalogue percentiles (log volume)
  -> demand score 0-100 = 0.3·pct(views) + 0.3·pct(add-to-carts) + 0.4·pct(units/day) ± trend
  -> DIAGNOSIS when interest is high but conversion < 0.6× category:
        price_resistance : normal add-to-cart rate but carts abandoned (≥1.2× category)  -> price IS the problem
        presentation     : few add-to-carts + short visits                               -> fix the page, not the price
        curiosity        : ≥45% social/referral views + ≥45% leave within 8 s             -> curious humans, not buyers
  -> 5 signals in [-1, 1]: demand, conversion (only counts when the diagnosis says it's price-related),
     stock cover (vs low 10 / target 30 / excess 60 days), sales velocity trend, cart abandonment
  -> pricing score = weighted sum (-100..100); confidence = data volume + signal agreement + freshness + stability
  -> direction if |score| ≥ 15, size = max_step × strength × agreement, rounded ($219), clamped to min/max + margin floor
  -> GUARD RAILS: ≥ 2 signals must agree (corroboration) · out of stock · not enough sessions · confidence < 45 ·
     no increase while carts are abandoned at the price · no discount for presentation/curiosity problems ·
     no see-saw (don't reverse a change < 7 days old unless |score| ≥ 60) · at limit
  -> timing: cooldown 72 h since last change, max 4 changes / 30 days  -> recommendation stored as HELD
  -> approval: |change| ≥ 10% (major), confidence < 75 or auto-apply off -> PENDING (manager); else AUTO-APPLIED
  -> impact estimate: constant elasticity per category (stock-capped), weekly units/revenue/profit deltas
```

Results on the seeded catalogue: hot low-stock items go **up** (Oakline +11.9%, which needs approval because it is a major change). Overstocked slow movers go **down** (Harbor Slip-On −14.3%). The price-resistant sneakers/weekender go **down**. The VoltDock charger and Commuter Sling have a presentation problem and the Echo speaker and Coastal shades have curious social traffic, so all four stay at **no change** ("fix page, not price"). The Titan Diver is already at its maximum and the Lumen lamp is out of stock, so neither changes. Recently changed products are **held** by the cooldown.

## Features against the brief

| Requirement | Where |
|---|---|
| Track views, add-to-carts, purchases, abandoned carts | `events` table. `public/tracker.js` sends views (dwell time + traffic source) and add-to-carts in batches (`/api/track`, idempotent ids, rate-limited). The **tracker can't send purchases**: `/api/shop/checkout` records them at the server's price, and stock is decremented in the same transaction (409 when short, whole order rolled back, idempotent order id). Abandoned carts are derived by a sweep: an add-to-cart with no purchase in that session within 30 min. `/api/ingest` (Bearer `INGEST_KEY`) handles server-to-server backfill |
| Stock levels | `products.stock` plus a `stock_moves` ledger (orders, restocks, stock counts). Low/Medium/High/Out is based on days of cover |
| Demand over a selected period | window days setting (3–28) compared with the previous window; the dashboard shows the date range |
| High interest, low conversion | detector `high_interest_low_conversion` plus the 3-way diagnosis above (Analytics → demand vs conversion scatter with the red quadrant) |
| Fast sellers with limited stock | detector `fast_selling_low_stock` (cover ≤ 10 days and above-median velocity) |
| Slow movers with excess inventory | detector `slow_moving_excess` (cover ≥ 60 days or nothing selling, low demand) |
| Pricing score from multiple signals | `lib/engine.js` `recommend()`: 5 weighted signals with editable weights, contribution bars in the drawer |
| Increase / decrease / no change | every product, every run |
| Min and max price per product | Price Rules → per-product table plus bulk "% of current price" tool; also a margin floor (cost × 1.15). Validated: min ≤ max, min ≥ cost, current price inside the limits |
| Don't change too often | cooldown, max changes per 30 days and the no-see-saw rule. They are checked at analysis time **and again at approval** |
| Store original, recommended, reason, confidence | `recommendations`: original_price, recommended_price, change_pct, action, score, confidence, reason, explanation, plus the full JSON snapshot (signals, flags, guards, metrics, impact, limits) |
| Manual approval for major changes | ≥ 10% (setting) or low confidence → Pending. Managers can approve, edit the price (a note is required, and limits and floor are enforced) or reject (reason required). Bulk approve covers minor changes only. Analysts get **403**. A recommendation goes **stale** (409) if the price changed after it was generated. Auto-apply refuses major changes even if called directly |
| Dashboard | mock-up layout: 5 KPIs with sparklines vs the previous period, Pricing Recommendations table (demand score, stock level, conversion, prices, change, confidence ring, action dropdown), Increase/Decrease/No-change filter chips, sort, category filter, AI Pricing Insights (click to filter), Category Performance, Pricing Impact Simulation (revenue / AOV / conversion / profit if all are applied), Recommendation Strategy donut, Recent Activity, sidebar Pricing Impact and Smart Pricing ON card. Other pages: Products (+ drawer: 28-day chart of views/units/price, limits, manual price, restock, history, revert), Recommendations (Open/Applied/Rejected/All, search, bulk), Price Rules (all guard rails plus a **dry-run preview** of what new rules would do), Analytics, History, Settings, Integrations. Live refresh over SSE |
| AI explains each decision in plain English | every recommendation gets an explanation from `lib/explain.js` (rule-based writer, always on). With `ANTHROPIC_API_KEY`, Claude (`claude-opus-5-5`, json_schema output) **rewrites the facts** for open recommendations (queued after each run, or "Explain with AI" in the drawer). It receives only a JSON fact sheet and never decides prices. A fact check rejects any number not in the facts, the wrong direction, or a missing recommended price, and then the rule-based text is kept (tested against a fake Claude API, including the rejection case) |
| Complete history | `recommendations` and `price_changes` are never deleted (superseded / stale / rejected are statuses). `price_changes` records who, when, kind (auto / approved / override / manual / revert), the reason and the linked recommendation. Revert is allowed for the latest change only, once. There is an activity log and a CSV export of every recommendation |

Security: HMAC-signed HttpOnly SameSite=Strict session cookie, roles (analyst / manager) enforced on the server, CSP with no inline script or style, JSON-only bodies, rate limits on login/track/checkout/run/AI, and CSV formula-injection escaping. The public shop API never exposes cost, limits or scores.

## Verification

- `npm test`: **32/32**
  - engine 13: each scenario, corroboration, cooldown/frequency, see-saw, major/minor, caps, floor, impact
  - service 11: seed expectations, tracker can't buy, atomic checkout, abandon sweep, approve/conflict/stale/held/override/revert, supersede, preview
  - explain 4: grounded local text, fact check, fake Claude accept + reject
  - e2e 4: real server process covering roles 401/403, public API, checkout price, ingest key, approve → history → CSV, SSE, rule validation
- `tools/ui_check.py` (headless Chromium against a fresh server): **52/52, 0 JS errors**. It covers login, KPIs, filter chips, insight filter, menu → approve, reject with required reason, drawer (signals, guard rails, explanation), edit price with required note, Run Pricing Analysis, products drawer + floor refusal, rules dry-run + validation + save, analytics, history revert, analyst read-only, storefront view → cart → checkout → stock decremented, and 390-px mobile with no overflow.
- Live-traffic simulator checked: orders keep arriving and the dashboard refreshes over SSE.
- Screenshots are in `solution/screenshots/`.

## Limits / notes

- SQLite only (`node:sqlite`, WAL, `BEGIN IMMEDIATE` transactions). There is no Supabase/Postgres driver this time.
- Elasticities are per-category priors, not estimated from the store's own price experiments.
- The Claude path is tested against a fake API only (no key on the VM).
- No competitor-price signal.
- The demo data is simulated.

## Tips

- Diagnose low conversion before using it as a price signal. The add-to-cart rate, cart abandonment, dwell time and traffic source tell price resistance apart from a bad page or curious visitors.
- Require two agreeing signals. This one rule stops most flea-market behaviour.
- Writing the "stale" status inside the approval transaction gets rolled back by the 409. Persist it after catching the error.
- Seed through the real service in time order so the history (runs, approvals, cooldowns) is realistic.
- `is_mobile` overflow came from a header `.r` toolbar with `margin-left:auto`. Let it wrap on small screens.
