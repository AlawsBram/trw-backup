# Puzzle #149

- author: Andrei N
- date: 2026-06-28
- msg_id: 01KW6R3TNPK4CGP7NVFXRZ945Z

Puzzle me this #149: Today you are challenged to build a mini webhook manager

You must:
- Create a Supabase table for webhooks
- Build a simple dashboard with no authentication
- Let the dashboard user create webhook endpoints
- Generate a unique webhook URL for each endpoint
- Allow webhooks to be enabled or disabled
- Build an API endpoint that receives incoming webhook requests
- Store every received request in the database
- Display the request payload, headers, response status, and timestamp
- Show a delivery history for each webhook
- Allow the dashboard user to replay or delete webhook logs

Here's your clue: Treat webhooks like event listeners. The dashboard manages endpoints, incoming requests should be stored before processing, and every delivery should leave behind an audit trail that can be inspected or replayed later.
