# Build - what's in here

This was an IDEA lesson (energy management), so the build is two things you can use today:

| File | What it is | How to use |
|---|---|---|
| `n8n/workflow.json` | **Quiet Hours Alert Router** for flow.titanstudy.com. Error Trigger + Webhook → Code (classify urgency by keywords and work hours) → IF → Telegram now, or queue in workflow static data → Schedule Trigger 08:30 → one Telegram digest. | Import in n8n, add Telegram credential + chat ID, edit hours/keywords in "Classify Urgency", set timezone, Activate, then set it as the *Error workflow* in your other workflows. Full steps in `../HOW-TO.md` section 3. |
| `energy-shutdown-checklist.md` | Printable daily fuel check, work-block rules, poison-thought dump, 3-minute shutdown ritual, weekly throttle review. | Print it. Run section D every day when you stop work. |

Tested: the JSON parses, and the "Classify Urgency" code was run in Node against three fake alerts at Sunday 21:40 - a Sheets rate-limit info alert and an n8n error were queued, "TitanStudy site down" was routed to send now.
Not tested: a live import into n8n and real Telegram sends (needs your bot token and chat ID).
