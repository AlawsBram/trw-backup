# Puzzle #158

- author: Andrei N
- date: 2026-07-07
- msg_id: 01KWXVGF84V5XR764ZE8H8B6W4

Puzzle me this #158: Today you are challenged to build a JWT inspector dashboard

You must:
- Let the user paste a JWT token
- Split the token into header, payload, and signature
- Decode the header and payload
- Show whether the token structure is valid or invalid
- Display key claims such as issuer, subject, audience, issued at, and expiry
- Show whether the token is expired or still active
- Add an expiry countdown if the token has an exp claim
- Let the user copy the decoded payload
- Save recent inspected tokens in localStorage
- Let the user clear inspection history

Here’s your clue: Treat the JWT as three encoded parts, not one random string. Decode safely, inspect the claims, and make the token readable without pretending you can verify the signature unless a secret or public key is provided.
