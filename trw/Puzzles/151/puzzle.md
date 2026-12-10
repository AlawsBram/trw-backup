# Puzzle #151

- author: Andrei N
- date: 2026-06-30
- msg_id: 01KWCKCYBXNZ4X27TPZYGAGHKP

Puzzle me this #151: Today you are challenged to build a mini error tracking system

You must:
- Create a Supabase table for error events
- Build a simple dashboard with no authentication
- Create an API endpoint that receives error reports
- Store error message, stack trace, page URL, browser, severity, and timestamp
- Show all errors in the dashboard
- Group repeated errors by message
- Count how many times each error happened
- Mark errors as New, Investigating, Resolved, or Ignored
- Highlight Critical and High severity errors
- Show the latest occurrence for each error
- Let the dashboard user filter by severity and status

Here’s your clue: Treat errors like incidents, not random logs. The API collects failures, the database stores the evidence, and the dashboard helps developers spot repeated problems before users start screaming.
