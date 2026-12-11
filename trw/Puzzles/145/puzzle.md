# Puzzle #145

- author: Andrei N
- date: 2026-06-23
- msg_id: 01KVT03694BTDGXBBJYJ372PRF

Puzzle me this #145: Today you are challenged to build a mini URL shortener

You must:
- Create a Supabase table for links
- Build a simple dashboard with no authentication
- Let the dashboard user create a short link from a long URL
- Generate a unique short code for each link
- Build redirect logic so the short URL sends visitors to the original URL
- Track how many times each short link is clicked
- Show total clicks for each link in the dashboard
- Show basic analytics such as created date, last clicked date, and top clicked links
- Let the dashboard user copy the short URL
- Let the dashboard user deactivate or delete a short link

Here’s your clue: Treat each short link like a route stored in the database. The dashboard creates the mapping, the public short route reads the code, redirects the visitor, and updates the click count before sending them to the destination.
