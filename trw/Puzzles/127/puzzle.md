# Puzzle #127

- author: Andrei N
- date: 2026-05-31
- msg_id: 01KSYCYD2JDAPEYF1W021BG249

Puzzle me this #127: Day 3. Today you are challenged to build a protected settings page for logged-in users.

You must:
- Restrict the settings page to logged-in users only
- Show the user’s profile data after login
- Add a change password form
- Validate the current password before changing it
- Log the user out after password change

Here’s your clue: Treat the settings page like a protected route. No session, no access. Password changes must be verified, hashed, and never stored as plain text, because apparently we still have to say that in 2026.
