# Puzzle #68

- author: Andrei N
- date: 2026-03-25
- msg_id: 01KMJE34NFN2FCWWEN8ZFK9K2K

Puzzle me this #68: Today you're challenged to build an internal n8n operator that audits your instance and reports real security risks.

You must:
- Trigger a full security audit on a schedule.
- Pass the audit output into an AI node for analysis.
- The AI must ignore false positives where count = 0.
- The AI must generate a clear, human-readable report.
- You must extract only the final report text from the AI response.
- You must send the report to an external channel (e.g. Telegram, Email).
- The workflow must not break if the AI response structure changes slightly.
- Report must be on 
Database
Credentials
Filesystem
Instance
Nodes

Here's your clue: Prompt the AI to act like a strict security analyst and extract only content[0].text from the response.
