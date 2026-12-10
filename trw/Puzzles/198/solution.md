# Puzzle #198 — Smart Delivery Route Planner ("RouteWise")

**Status: DONE.** All 22 requirements are in. 16 node tests pass, and a headless Chromium run (`tests/headless_check.py`) shows 0 JS errors.

## Run it
- Open `solution/index.html` in a browser. It works from `file://` with no build step and no API key. Leaflet 1.9.4 is vendored in `solution/vendor/`. Map tiles are OpenStreetMap with a dark CSS filter. If you are offline, planning still works on a blank map.
- Tests: `node --test solution/tests/engine.test.js`
- A London demo day loads on first open: 14 stops, entered in a messy order on purpose. Press **Optimise route**, then **Compare routes**.

## Files
| File | What it is |
|---|---|
| `solution/engine.js` | Distance matrix, route scoring, nearest-neighbour baseline, cheapest insertion, simulated annealing, 2-opt/or-opt/swap local search, exhaustive search. It is a UMD module, so the browser and the node tests run the same code. |
| `solution/demo.js` | Demo depot (Vauxhall) and 14 London deliveries with time windows, package counts and priorities |
| `solution/index.html` | The app: map, delivery table, settings, optimiser log, comparison, van animation, itinerary, CSV export and print |
| `solution/tests/engine.test.js` | 16 tests |
| `solution/screenshot-*.png` | Original route, optimised route with comparison, low capacity with reloads and the van, optimiser log, mobile |

## Requirement → where
| Requirement | How |
|---|---|
| Interactive map, add stops, markers | Leaflet. Click **+ Add delivery**, then click the map; a dialog asks for address, window, packages, priority and service time. Markers can be dragged to move a stop. **+5 random stops** adds more. |
| Reorder manually / drag a stop and recalculate | Drag a row in the Deliveries table. The route is rescored at once. By default the dragged stop is pinned at its new position and the rest is re-optimised around it. Untick the option for a purely manual order. |
| Distance between every location | `buildProblem` makes an n×n matrix: haversine distance × road factor (1.35), with time = km ÷ average speed (28 km/h). Both are settings. |
| Own optimisation algorithm | See below. No libraries. |
| Route on map, numbered stops | Blue legs with direction arrows. Orange dashed legs are depot reload trips. Pins show the delivery order; the border colour is the priority, a red fill means late, 🔒 means locked. |
| Total distance and driving time | Header cards. The itinerary also splits out driving time, waiting time and finish time. |
| Priority | low / normal / high multiply lateness cost by 1 / 2 / 4. High-priority stops also get a small "serve early" cost. |
| Time windows `09:00-11:00` | Typed per stop and validated. Arriving early means waiting for the window to open. Arriving late costs minutes late × late penalty × priority. |
| Capacity and package counts | If the next stop won't fit in the van, the driver returns to the depot and reloads (15 min) first, so the load can **never** exceed capacity. Reload trips cost distance, so the optimiser groups stops into as few trips as possible. A single delivery bigger than the van is flagged as infeasible and skipped, with a warning. |
| Lock stops | 🔒 per row. A locked stop keeps its **position** in the route. The optimiser only permutes the free stops among the free positions. |
| Compare original vs optimised; savings | The comparison card shows the original entry order, the nearest-neighbour route and the planned route: km, time, late stops, reloads and score, plus km/% and time saved. **Compare routes** also draws the original route as a grey dashed line. |
| Itinerary | Arrive and depart times, window status (on time / waits N min / N min late), van load, trip number and leg km. Exports to CSV and prints. |

## The algorithm (answer to the clue)
The cost of a route is the cost of the **whole journey**, not of the next hop:

`score = km×1 + working minutes×0.5 + Σ minutes late × late penalty(3) × priority(1/2/4) + 0.03 × start time of high-priority stops + 10⁶ × infeasible stops`

`optimise()`:
1. **Exhaustive search** when 8 or fewer stops are free. This gives the provably best order.
2. Otherwise, **multi-start search**: the current order, nearest neighbour, cheapest insertion (hardest stops first: high priority, tightest window), and 3 random orders.
3. Each start goes through **simulated annealing** (moves: reverse a segment, relocate a stop, swap two stops; up to 60k iterations) and then **local search** (2-opt, moving segments of 1–3 stops, swap) until nothing improves.
4. The best result wins. The current order is always one of the candidates, so optimising can never make the route worse.

All moves work on the list of free stops only, which is how locked stops stay in place. `cost()` is a fast version of `evaluate()`; a test checks that both give the same score on 50 random routes.

**Demo result:** original 161.7 km, 12 h 32 min, 8 stops late → nearest neighbour 79.7 km, **7 stops late** → RouteWise 67.3 km, 6 h 36 min, **0 late** (58% shorter, 356 min saved). This shows the clue in action: nearest neighbour looks clever but ignores the time windows.

## Tests (16, all pass)
Haversine accuracy · window parsing · matrix symmetry and road factor · `cost()` equals `evaluate()` · matches the brute-force optimum on 5 random 8-stop cases (heuristic path forced) · never worse than nearest neighbour across 10 random 25-stop cases (strictly better in at least 8) · never worse than the original order · locked stops don't move (optimiser and nearest neighbour) · capacity never exceeded and reloads inserted · oversized delivery flagged · late window fixed by the optimiser · early arrival waits · high priority costs 4× low for lateness · a high-priority stop moves earlier · demo savings · 40 stops optimise in under 5 s.
