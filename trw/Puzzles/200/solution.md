# Puzzle #200: SlotWise, a Smart Appointment Scheduler

## Solution

There are no dependencies and no build step. Open `solution/index.html`. It works from `file://` or any static server (for example `python3 -m http.server`). Data is saved to `localStorage` (key `slotwise.v1`). Tabs stay in sync through the `storage` event. **⤓** exports everything as JSON and **↺ Demo** reloads the demo week.

| File | Purpose |
|---|---|
| `solution/engine.js` | Scheduling engine with no UI (UMD). The page and the tests share it. |
| `solution/index.html` | Booking panel, weekly/day calendar, explanations, utilisation, waiting list, Optimise Day and the Setup editor |
| `solution/tests/engine.test.cjs` | 13 node tests (`node --test solution/tests/engine.test.cjs`) |
| `solution/screenshot-*.png` | Headless Chromium captures: week view, optimise proposal, waiting-list offer, mobile |

### Demo data
- **4 staff with different hours.** Ava (Mon–Fri 9–17, lunch, Thursday dentist), Ben (Tue–Sat 10–19, Friday training), Chloe (8–14, tea break), Dan (Wed–Sun 12–20).
- **6 services, 15–90 min**, each with its own list of staff who can do it. Massage and Facial also need the single **Treatment Room**.
- **64 bookings across the week.** Tuesday is deliberately messy so Optimise Day has work to do. Friday is fully booked for haircuts and has 3 people on the waiting list.

### The algorithm (`engine.js`)
1. **Free time is computed, not drawn.** For each staff member and day:
   `free = shifts − breaks − unavailable periods − every booking padded by the buffer on both sides`.
   A booking is valid only if it fits completely inside one free interval. That one rule covers working hours, breaks, overlaps and buffers. Services that need a room run the same subtraction on that room's day, and the booking must fit both at once.
2. **Candidate starts.** Each free interval is long enough or skipped. The candidates are every grid step (5/10/15/30 min, configurable) **plus both interval edges** (start flush, end flush). The edge starts are the ones that avoid gaps.
3. **Scoring each candidate.** A lower penalty is better, shown to the user as a 0–100 score. The gaps the booking would leave before and after it are classified like this:
   - **flush** (0 min): −10. If both sides are flush ("fills a gap exactly"), another −10.
   - **dead**: another booking in that gap would need its own buffer next to this one, so the usable length is `gap − buffer`. If that is shorter than the **shortest service this staff member can do**, the gap can never be sold: **+60 + gap minutes**.
   - **usable**: +8. If it splits an open block into two usable pieces, +10.
   - Outside the customer's morning/afternoon/evening preference: +40.
   - A room left with a dead sliver: +10 per side.
   - Only when the customer has **no staff preference**: + utilisation × 12 (load balancing) + 1.5 per extra skill (keeps generalists free for work only they can do).
   - Ties go to the earlier time.
4. **Recommendations** are the top 3 after a diversity filter (no near-duplicate starts with the same person). Each one lists its reasons in plain English, for example: "Starts right after the 10:40 consultation (+10-min buffer) — no idle time", or "Leaves a 15-min gap after that can't hold any service (Ben's shortest is 15 min + 10 buffer)". The full list of valid starts sits underneath, grouped by staff. Starts that would create a dead gap are hidden by default and shown in amber when "show gap-makers" is ticked.
5. **"Why can't I book here?"** Click any empty spot on the calendar. `explainTime()` gives one verdict per staff member, checked in this order: not trained → not working that day → before the shift starts or runs past the end → runs into a break or unavailable period → overlaps a booking or a held offer → inside the buffer → no free room. Bookable but gap-making times are flagged as such. This puts the puzzle's clue into practice: an empty-looking hour is often blocked by duration, buffer or room.

### Feature checklist
- [x] Weekly calendar with staff lanes per day and working, off, break, unavailable, booked, held and dead-gap shading. A Day view adds a lane for the Treatment Room. Recommended slots appear as dashed ghosts on the calendar.
- [x] Multiple staff with different hours, multiple services with different durations and their own staff lists. All of it can be edited in **⚙ Setup**: hours per weekday (split shifts allowed), daily break, durations, skills, room requirement, buffer, grid step, flex window, and unavailable periods.
- [x] The customer picks a service, a preferred day, a time of day and a staff member (or no preference, in which case staff are **auto-assigned** to the tightest fit).
- [x] Every valid slot is calculated on each render. Results update immediately after any booking, cancellation, reschedule, setting change or optimisation.
- [x] No overlaps. Configurable buffer. Breaks and unavailable periods respected. Mixed durations. Tiny gaps avoided and explained.
- [x] **Reschedule.** The appointment's own time counts as free while it is being moved. The freed old slot is offered to the waiting list.
- [x] **Cancel.** The slot is free again straight away and offered to the waiting list.
- [x] **Utilisation per staff member per day**: booked, held, buffer and dead minutes, largest free block, plus a team total. The day headers show booked % and dead minutes.
- [x] Responsive layout: 3 columns on desktop, 2 on laptop, 1 on mobile (Day view by default, lanes scroll sideways).
- [x] **Bonus: waiting list.** When a day has no slot, the customer is offered "Join the waiting list" along with the next available days.
- [x] **Bonus: automatic offer on cancellation.** The engine walks the waiting list in join order and skips people who don't fit (wrong service length, staff, time preference). The first compatible person gets the slot as a **held** booking that nobody else can take. **Decline** passes it to the next compatible person; **Accept** confirms it.
- [x] **Bonus: two resources.** Massage and Facial need a staff member **and** the Treatment Room. Chloe and Dan can never both use it at once, and the room is buffered too.
- [x] **Bonus: Optimise Day.** Only bookings marked ↔ flexible are re-placed, each within ±60 min of the time the customer originally asked for (the anchor doesn't drift). A booking changes staff only if it was made with no staff preference. The method is greedy re-insertion: the first ordering is longest-first, then 300 seeded random orderings with a little exploration, and the best is kept by day cost (`dead min × 2 + extra fragments × 6 − largest free block / 30`). The current arrangement is always a candidate, so the result is never worse. You see a proposal (calendar ghosts plus a before/after list) and choose whether to apply it. Demo Tuesday: dead gaps 10 → 0 min, fragments 11 → 7, cost 68 → 19, 5 moves.

### Verification
- `node --test solution/tests/engine.test.cjs`: **13/13 pass**. Covered:
  - free-interval maths
  - an "empty hour" that can't be booked, with the explanation text (buffer, lunch, past finish)
  - a property test over 40 random days and 4 buffer sizes, checking for overlaps, buffer violations, bookings in lunch or outside hours, and room double-booking
  - flush slot preferred over a dead-gap slot
  - exact-fill slot beats a fragmenting one
  - auto-assignment picks the tightest staff member
  - room constraint
  - buffer setting applies immediately
  - cancel → first *compatible* waiting-list entry gets the offer, and decline cascades to the next
  - reschedule with self-overlap
  - utilisation and dead-minute statistics
  - Optimise Day leaves fixed bookings alone, stays inside flex windows, keeps staff preferences and keeps every booking valid
  - the demo week is fully valid and Friday is fully booked
- Headless Chromium (playwright) at 1600×1000 and on a 390 px mobile viewport, with **no JS errors**. Clicking Dan at Wed 12:30 for a massage gives "Overlaps Finn B.'s massage 12:40–13:40", and Chloe's verdict is "Too close to the 11:00 booking — needs 10 min buffer". The Optimise proposal is applied. Cancelling Friday's 15:35 haircut offers it to Bea and skips Amir, who needs a 90-min colour.
