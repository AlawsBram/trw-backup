# Puzzle #171: Affinity, a behavioural recommendation engine

**Build:** an e-commerce recommendation engine that tracks how shoppers behave, turns that behaviour into a live interest profile scored on *quality of intent* (not purchases), and uses the profile to personalise a "Recommended for You" section. AI writes the profile summary and helps when data is thin. Anonymous visitors are supported and merged into their customer profile on login. Data is collected responsibly. A "User Behaviour Report" dashboard follows the mock-up.

Everything is in `solution/`. It is plain Node 22 with no dependencies (`node:http`, `node:sqlite`, `fetch`). The frontend is vanilla JS under a strict CSP.

```bash
cd solution
npm start        # http://localhost:8171  -> dashboard, login admin / demo
                 # http://localhost:8171/shop -> Meridian demo store (demo customers maya@ / leo@ / ana@ / sam@ / iris@ / kai@example.com, password demo1234)
npm test         # 33 tests: engine, service, AI (fake Claude API), real-server HTTP e2e
# options: ANTHROPIC_API_KEY (Claude summaries + cold start), LIVE_TRAFFIC=0, RESET=1, SEED_VISITORS, ADMIN_PASSWORD, DB_FILE, PORT, TRACK_RATE, AUTH_RATE
```

On the first start the seed replays **656 visitors, ~1,180 sessions, ~15k events and ~280 orders over 45 days**. Simulated shoppers go through the real service API (track, cart, checkout, register/login + merge), exactly as the browser does. Hidden personas shape their behaviour, but the engine only ever sees events. Shoppers research products across visits, glance at random things by accident, add to cart, remove, and buy later. A live-traffic simulator keeps adding sessions so the dashboard moves.

## The algorithm (the clue: intent quality, not purchases)

Every product-level event is scored on quality, then decayed:

| Signal | Points |
|---|---|
| Product view, **accidental** (< 4 s active and < 25% scroll) | **0.05** |
| Product view, engaged | 1 + 8 × log-curve(**active** time, capped at 5 min) + 2 × scroll depth |
| Return visit (each later *session* with an engaged view, max 3) | +3 |
| Reviews opened | +3 · gallery +0.4 (max 3) · size/variant +1 · CTA (size guide, save) +1.5 · card click +0.5 |
| Add to cart | **+10** · remove from cart −6 · checkout +4 |
| Purchase | +8 to category/brand affinity, product becomes **owned** (no longer recommended) |
| Category click +1.5 · brand/price/category filter +2 · search matching a category/brand +1.5 · "Not interested" −3 + excluded |

- **Decay:** each point is multiplied by 0.5^(age / half-life), with a 7-day half-life by default. Events in the live session get ×1.5.
- **Active time:** the tracker only counts time while the tab is visible and the user did something in the last 30 s, so a forgotten tab doesn't count.
- **Stages per product:** glanced → browsing → considering → high intent → in cart → purchased. Stages use undecayed points, ranking uses decayed points.
- **The clue, measured:** a 5-minute study with 90% scroll + reviews + 2 return visits + add to cart scores **36.4** points. An accidental 3-second open scores **0.05**. That is about **730×** (`intentDemo`, also shown live in *Reports → Intent lab*).

**Profile.** Product scores roll up into category, brand and product-type affinities. Filters and searches add to these directly. The price profile is a weighted p25/median/p75 plus the favourite price band. Data level is cold / warming / established, depending on total intent points vs a threshold (25).

**Recommendations.** For each candidate, the score is a weighted sum of:
- category, brand and type affinity
- price-range fit (scaled by category relevance, so "same price" alone can't pull in unrelated items)
- similarity to high-intent or bought items (type/category/brand/tag content similarity + session co-view)
- "pick up where you left off" for considering / high-intent items
- popularity (log-scaled, weight 0.08)

The personal part is blended with a cold-start fallback (popularity + page context + AI picks) according to data strength.

What keeps irrelevant or already-bought items from dominating:
- purchased items are excluded unless they are consumable (`repurchase_days`), in which case they come back at ×0.6
- in-cart, dismissed and out-of-stock items are excluded
- a fatigue penalty applies to items seen 3+ times without engagement
- the list is re-ranked for diversity (max 4 per category, 2 per brand, at most 2 "resume" items)

Every recommendation carries a reason, such as "You spent 4 min 47 s on it, came back 3×", "Because you liked …", "Matches your interest in Shoes", "In your usual price range", "Picked by AI for your first visit" or "Time to restock?".

**Does it work?** *Reports* runs an offline evaluation. For every order by a returning shopper in the last 30 days, it rebuilds the profile from events **before** that session began and checks whether a purchased item was in the top 8. Items already in the cart don't count. On the seeded store:

| Model | Hit rate |
|---|---|
| Behavioural profile (this engine) | **~80%** |
| Purchase history only | ~38% |
| Popularity | ~36% |

The service test asserts that behaviour wins by more than 15 points.

## Features against the brief

| Requirement | Where |
|---|---|
| Product page views, time on product, scroll depth | `public/tracker.js`: `product_view` row + `engagement` updates every 10 s and on leave (active ms, max scroll % of the product section). Updates are monotonic and only the view's owner can update them |
| Clicks on products, categories, filters, CTAs | `data-track="product\|category\|filter\|cta\|rec"` click delegation (no text, no coordinates) |
| Add / remove / purchase | recorded **server-side** by the cart API (the tracker can't fake purchases). Checkout decrements stock atomically, returns 409 + rollback when stock is short, and order ids are idempotent |
| Repeated visits | sessions are cut after 30 min idle, and revisits are counted per later session with an engaged view |
| Structured storage | SQLite `events` (typed columns + allow-listed props JSON), `sessions`, `visitors`, `orders`, `carts`, `merges`, `customers`. Event types and props are allow-listed, and unknown fields (email, ip, full URL) are dropped |
| Scoring with stronger high-intent weight + time decay | `lib/engine.js` (table above). All weights, the half-life, the mix and the diversity caps are editable in *Settings* and validated (e.g. accidental views must stay ≤ 0.5, cart must outweigh a view) |
| Live customer profile | `/api/me/profile` (shopper's *Your profile* page) and *Users → profile* (dashboard). Both are recomputed on every request from the events, so they update as the shopper browses. The storefront refreshes recs after each tracked batch |
| Favourite categories, brands, price ranges, product types | profile `categories / brands / types / price{band,p25,median,p75}` |
| Recommend from the profile, no purchased/irrelevant domination | `recommend()` (exclusions, fatigue, diversity, low popularity weight); the dashboard shows "Kept out: … (already purchased / out of stock / not interested)" |
| "Recommended for You" | storefront home (8 picks + reason chips + profile line + mode badge personal / blended / cold start / non-personalised), product page (4 picks with page context), ✕ "Not interested" |
| AI profile explanation + help with limited data | `lib/ai.js`: one Claude call (`claude-opus-5-5`, `json_schema`) gets an **anonymous fact sheet** (no ids/emails) plus the catalogue. It returns a 2–3 sentence summary and cold-start categories + product ids. The ids are an enum of in-stock products and are re-validated. The summary is fact-checked: no category/brand/product outside the profile, no numbers outside the facts, no guesses about gender/age. If the check fails, the deterministic local summary is used. Results are cached per profile signature and run asynchronously. Without a key, a local summary and a local cold start (search words / first signals + popular items in those categories) are used |
| Anonymous users | random first-party id in an **HttpOnly** cookie (`rx_aid`, HMAC-signed) set by the server. The server attaches anon id, session and customer, so page scripts can't write into another profile |
| Merge after login | `merge()`: moves only events/sessions/orders that belong to **no** customer yet (a shared device can't leak another customer's history), merges the cart and logs it in `merges`. **Logout rotates** the anonymous id so the next person starts clean |
| Responsible data | consent banner (Essential only / Accept). Nothing is recorded without opt-in, and **Global Privacy Control** defaults to essential. No IP, no user-agent string (device class only), referrer **hostname** only, search text cleaned of emails/phone numbers/long numbers. Shoppers can export (JSON) or delete their data and pause personalisation; orders are kept but unlinked from the device. Raw events are deleted after 90 days (configurable sweep). The dashboard masks emails, and audiences use pseudonymous ids |
| Dashboard like the mock-up | *Overview*: 6 KPIs with sparklines and deltas vs the previous period, User Activity Over Time, Top Traffic Sources donut, Device Breakdown donut, Behaviour Summary, User Interests (quality-weighted), Purchase Funnel, User Segments donut, Top Viewed Products, AI Insights (computed: high-intent users N× likelier to buy, category opportunity, recommendation click conversion), date range 7/14/30, Admin menu, PDF + CSV export (own PDF writer). Also *Users* (search/segment, profile page with score breakdown per signal, recs with reasons, sessions, timeline, merges), *Segments*, *Events* (live over SSE + schema), *Funnels* (with an "engaged view" step, per category), *Products* (glance rate, active time, scroll, return-visit rate, reviews, removes, viewed-with), *Reports* (evaluation + interactive intent lab), *Audiences*, *Settings* |

Security: HMAC-signed cookies (shopper HttpOnly Lax; admin HttpOnly Strict), scrypt customer passwords, strict CSP with no inline script or style, JSON-only bodies with size limits, rate limits on tracking and auth, at most 100 events per batch, and CSV formula-injection escaping.

## Verification

- `npm test`: **33/33**
  - engine 12: view quality, the clue ratio, revisit rules, decay/live boost, cart/remove/purchase, profile shape, exclusions + repurchase, resume vs glance, diversity caps, cold start + AI picks, behaviour vs purchase-only, co-view/segments
  - service 10: consent gating, validation/allow-list, query cleaning, engagement ownership, sessions/sources, atomic checkout, login merge incl. the shared-device case, export/delete/retention, settings validation, a 300-visitor seed where behaviour beats purchases-only and popularity by more than 15 points
  - AI 5: anonymous fact sheet, fact check, fake Claude accept (+ invalid/out-of-stock ids dropped), fake Claude reject → local fallback, AI cold-start picks reaching a new visitor's recs + cache
  - e2e 6: real server process covering cookies/headers, GPC, tracking → live recs, register-merge + logout rotation, export/delete, admin 401 + all APIs + CSV/PDF + settings 400 + SSE
- `tools/ui_check.py` (headless Chromium, fresh server): **58/58 PASS, 0 JS errors**. It covers:
  - consent banner and essential-only mode (nothing recorded), then turning personalisation on
  - cold start, category and brand filter, product page with the live active-time/scroll meter
  - cart, in-cart item excluded from recs, reason chips, "Not interested", Your profile
  - sign-in merge, checkout, sign-out rotation
  - 390 px mobile shop and dashboard with no overflow
  - every dashboard page: KPIs/charts/donuts/funnel/table/insights, 30-day range, PDF/CSV, users search + profile, segments → filtered users, funnel by category, products, audiences, evaluation, intent lab sliders, a live event arriving over SSE, settings invalid/save/persist/reset
- Screenshots are in `solution/screenshots/`.

## Limits / notes

- Claude was only tested against a fake API server; no key is available on this VM. Without a key everything works with the local summary and the local cold start.
- SQLite only (WAL, `BEGIN IMMEDIATE`, savepoints for nested work). Profiles are computed on read from a person's events, which is fine up to thousands of events per person. A large store would cache profile aggregates incrementally.
- The offline evaluation uses current popularity for every model, a small shared leak. Seeded data is synthetic, so the absolute hit rates are illustrative; the ranking of the three models is the point.
