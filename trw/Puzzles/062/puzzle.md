# Puzzle #62

- author: Andrei N
- date: 2026-03-18
- msg_id: 01KM0DTFEE42TR4NMPR0FR64C6

Puzzle me this #62: Today you are challenged to build a form that remembers returning users and pre-fills their data.

The form must:
- Save user input locally (name, email, etc.)
- Detect if the user has visited before
- Automatically pre-fill the fields on return
- Allow the user to overwrite/update their data

Here’s your clue:
Use localStorage to store form data on submit or input change, then on page load check if data exists and inject it back into the fields.
