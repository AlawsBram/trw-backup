# Puzzle #150

- author: Andrei N
- date: 2026-06-29
- msg_id: 01KW90G7HCXDJPHY6CVVDN7CH3

Puzzle me this #150: Today you are challenged to build a mini scheduled jobs manager

You must:
- Create a Supabase table for scheduled jobs
- Build a simple dashboard with no authentication
- Let the dashboard user create scheduled jobs
- Configure each job with a title, description, cron schedule, and status
- Allow jobs to be enabled or disabled
- Create an API route that executes scheduled jobs
- Record every execution in a job history table
- Track execution time, duration, and success or failure
- Display the latest execution status in the dashboard
- Show execution history for every scheduled job
- Highlight failed jobs that require attention

Here's your clue: Treat scheduled jobs as background workers. The dashboard defines what should run, while each execution should leave behind a complete history that can be inspected without relying on external logs.
