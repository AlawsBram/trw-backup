# Puzzle #187

- author: Andrei N
- date: 2026-08-23
- msg_id: 01M0R7PNNR7RM5MAK9FQ7RRR40

Puzzle me this #187: Today you are challenged to build the Call Queue view for a cold-calling tracker, the single screen that answers "who do I call next" across hundreds of leads without ever scanning a spreadsheet.
The queue must:
- Pull only leads whose call sequence is active and whose next scheduled attempt date is today or earlier
- Group the list by day-in-sequence (Day 1, Day 3, Day 5, Day 7) rather than by lead name or source table
- Sort overdue leads ahead of on-time ones inside each group, and visually mark overdue rows so they can't be missed at a glance
- Show a live total count of leads due (e.g. a header or nav badge) that updates the moment a lead is worked and drops out of the queue
- Let the user filter the visible list down to a single day-group without a full page reload
- Handle the zero-leads case cleanly, it should read as "caught up," not a blank or broken screen
Here's your clue: split this into two layers, one query decides which leads qualify (active, due date on or before today), and a separate presentation-layer pass buckets and orders them by day and overdue status. Don't push grouping or overdue styling into the query; that's data versus display. Compare due dates as date-only values, with no time component, so anything due today reads as due, not overdue.
