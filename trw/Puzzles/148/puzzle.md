# Puzzle #148

- author: Andrei N
- date: 2026-06-26
- msg_id: 01KW28JG8P1B2HFC318HTH4DZH

Puzzle me this #148: Today you are challenged to build a mini API key manager

You must:
- Generate secure API keys
- Store API keys in Supabase
- Associate each key with an application name
- Allow keys to be enabled or disabled
- Track when each key was created
- Track the last time each key was used
- Build a simple dashboard with no authentication
- Let the dashboard user regenerate or revoke keys
- Build a protected API endpoint
- Only return data when a valid API key is supplied
- Return an Unauthorized response for invalid or disabled keys

Here's your clue: Treat API keys as identities rather than passwords. Every request should validate the key before executing business logic, while usage metadata should be updated without affecting the response flow.
