# Puzzle #201: QueueSmart, a Smart Queue Management System

## Solution

There are no dependencies and no build step. Open `solution/index.html` (the staff console). From there, the **📺 Public screen** button opens `solution/display.html` (the waiting-room screen). Both pages work from `file://` or any static server (for example `python3 -m http.server`).

| File | Purpose |
|---|---|
| `solution/engine.js` | Queue engine with no UI. The console, public screen, simulator and tests all share it. |
| `solution/index.html` | Staff console (live queue, staff desks, explanations, overload banner) plus the **Simulation lab** tab |
| `solution/display.html` | Public waiting-room screen. Shows tickets only and updates live via BroadcastChannel and the `storage` event. |
| `solution/tests/engine.test.cjs` | 11 node tests (`node --test solution/tests/engine.test.cjs`) |
| `solution/screenshot-*.png` | Headless Chromium captures of the console, public screen and lab |

### Ranking algorithm (Smart score)

Every waiting customer is re-scored on each clock tick and after every arrival, completion, no-show or cancellation. Hover a score in the queue to see its full breakdown.

| Component | Points | Why |
|---|---|---|
| Waiting time | `wait × rate`, where `rate = 1 + 2·(10/(est+10) − 0.4)`: ~1.5/min for a 5-min job, ~0.65/min for a 45-min job | Slowdown-aware: a minute of waiting costs a 5-minute customer more than a 45-minute one. |
| Appointment due (inside a 5-min window before the slot) | +50, then +1.5/min past the slot | Booked customers are seen on time. If we run late, they climb fast. |
| Appointment arrived early | 0 bonus, treated as a walk-in until the slot | An early arrival cannot jump ahead of people already waiting. |
| Appointment arrived more than 10 min late | Loses appointment status and becomes a walk-in | |
| Urgent | **flat** +50 that never grows | Urgent cases go near the front but cannot keep climbing. |
| Short-job efficiency | `12·10/(est+10)` (~8 pts for a 5-min job, ~2 for 45 min) | Throughput |
| Fairness ageing | Past 45 min: +3/min extra | Steep ramp, so nobody waits for ever. |
| **Overtake guard** | Once a customer has been overtaken 3 times by later arrivals that the same staff member could have served instead: +200 | The hard guarantee that priority customers cannot keep pushing a normal customer back. |

**Staff assignment.** Ranked customers are matched in order to free staff whose skills cover the service. The engine picks the staff member with the lowest learned duration estimate plus a small penalty per skill. That keeps generalists free and explains why a lower-ranked customer is sometimes called first: the people ahead need a service that desk can't do.

**Wait-time projection.** This is a forward simulation. Each on-shift staff member gets a "free at" time (now plus the estimated time left on the current customer). The ranked list is walked in order and each customer is given the eligible staff member who frees up first. The output is a position, an estimated wait and the likely desk.

**Learning.** Each service has an adaptive EWMA: α = max(0.15, 1/(n+2)), so it learns fast at first and stays steady later. Each staff member also has a speed factor (actual ÷ service mean). Every completed service updates both, and the console shows learned against default times plus the mean absolute error of the predictions.

### Feature checklist

- [x] Live queue, add customers (name, phone, service, walk-in/appointment, urgent), arrival time recorded
- [x] 5 services with different durations (5, 8, 20, 30 and 45 min), 4 staff with different skill sets (one held in reserve)
- [x] My own ranking algorithm with a per-customer score and a breakdown tooltip
- [x] Waiting time, appointment/walk-in status and urgent cases all in the score, plus the fairness guards above
- [x] Best available staff assigned automatically (can be turned off). **Call next** per desk; **Serve** per customer.
- [x] Recalculates on every arrival, leave, finish and clock tick
- [x] Estimated wait, position and likely desk for every waiting customer
- [x] A **"Next to be served — and why"** panel showing the components, the runner-up and the score gap. Every assignment logs a reason in plain English.
- [x] Staff can mark customers Serving, Completed, No Show or Cancelled. Booked appointments can be checked in or marked No Show, and are marked No Show automatically 20 min after the slot.
- [x] Actual service duration tracked, and learned estimates improve future waits
- [x] Public screen shows ticket, service, position, estimated wait and desk calls (flashing on a new call). It never shows names or phone numbers, and a test enforces this.
- [x] Demo day: 64 customers (48 walk-ins with morning and lunch peaks, 16 booked appointments with early/late arrivals and about 8% no-shows), run on a sped-up clock (1–180×)
- [x] **Bonus:** appointments with expected times, shown in an "Upcoming appointments" list
- [x] **Bonus:** overload detection (Normal / Busy / Overloaded) from the longest projected wait against a 45-min target, demand against capacity over the last 60 min plus booked appointments in the next 60 min, and services no on-shift staff can do
- [x] **Bonus:** staffing recommendation. The engine tries each reserve staff member against a projection and recommends the best one ("Bring Leo on shift now — longest wait 73 → 36 min", with a one-click button). If no reserve is enough, it works out how many extra staff would meet the target. The lab adds an hour-by-hour staffing plan at 80% utilisation.
- [x] **Bonus:** Simulation lab runs FCFS, Shortest-job-first, Strict priority and Smart on *identical* generated days. It averages N days (20 days × 4 algorithms takes under 1 s) and covers 14 metrics, including walk-outs from impatience, P90 and max wait, urgent and appointment service levels, the most times one person was overtaken, and Jain's fairness index. It also draws a queue-length chart and a wait-distribution chart, and can optionally call reserve staff automatically when overloaded.

### Simulation findings (20 days, 64 customers, 3 staff)

The table below is from the lab with seed 42. Smart is **not** best on every metric:

| | FCFS | SJF | Strict priority | Smart |
|---|---|---|---|---|
| Avg wait | 14.4 | **11.5** | 12.4 | 13.1 |
| P90 wait | 42.9 | 42.0 | **37.0** | 39.7 |
| Urgent avg wait | 9.5 | **5.5** | 6.4 | 6.3 |
| Appointments on time | 55% | 58% | 66% | **67%** |
| Most overtakes of one person | **0** | 3.0 | 2.0 | 2.2 |

- On average days, SJF has the lowest average wait and strict priority matches Smart.
- Smart's advantage is that it **stays bounded under abuse**. In the test with a never-ending stream of urgent quick jobs, strict priority leaves a normal customer waiting for ever. Smart serves them after at most 3 overtakes, in under 30 min.
- SJF and strict priority have no such guarantee.

### Verification

- `node --test solution/tests/engine.test.cjs`: **11/11 pass**. Covered: no starvation (Smart) against starvation (strict priority), early and late appointment rules, skill-based assignment, estimator learning, projection order, public-screen privacy, overload detection with a reserve-staff recommendation, a full simulated day with at least 50 customers where every customer ends served, walked out or no-show, and a save/load round-trip.
- In headless Chromium (playwright), the console, public screen and lab load with **no JS errors**. The demo day runs to 12:30 with the queue, overload banner, recommendation and explanation rendering. The public screen mirrors the console live with no personal data. The lab finishes 20 days × 4 algorithms in about 0.9 s.
