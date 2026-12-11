# Puzzle #132

- author: Andrei N
- date: 2026-06-05
- msg_id: 01KTC1QV1056Z0KW2WP23VFG0H

Puzzle me this #132: Today you are challenged to build a mini booking system for a service business

You must:
- Create a Supabase table for available booking slots
- Create a Supabase table for bookings
- Build a simple dashboard with no authentication
- Let the dashboard user add available time slots
- Let the dashboard user view submitted bookings
- Build a public landing page for the service
- Build a public booking page where visitors can choose an available slot
- Prevent users from booking slots that are already taken
- Update the slot status after a booking is submitted
- Show booking confirmation after submission

Here’s your clue: Treat availability and bookings as separate data. The dashboard controls which slots exist, the public page consumes those slots, and the booking action should update the database so the same slot cannot be booked twice.
