# Build - Win-or-Learn kit

This is an IDEA lesson, so the "build" is a reusable kit you can use today:

- `win-or-learn-log.csv`: open it in Google Sheets (File → Import) or Excel. Add one row per attempt. Only ever type WIN or LEARN in the result column (you can add a Data validation dropdown in Sheets to force it). Two example rows from agency outreach are included; delete them when you start.
- `reassess-checklist.md`: the 10-minute thinking pass to run on every LEARN row.

Optional upgrade later: an n8n Schedule Trigger node (every Sunday) → Google Sheets node (read the log) → IF node (any LEARN row with an empty `next_change_ONE_thing`?) → Telegram/Email node that reminds you to finish the reassess. That way no failure is left without a lesson.
