# Puzzle #130

- author: Andrei N
- date: 2026-06-03
- msg_id: 01KT6NTEYTA44C4NBYDGG44J0B

Puzzle me this #130: Today you are challenged to build a feature flag manager for a SaaS app

The app must:
- Show a list of feature flags
- Let the user turn features on or off
- Support rollout percentages for each feature
- Simulate whether a user gets access based on the rollout
- Save flag settings locally so they remain after refresh

Here’s your clue: Treat each feature as a config object. Store enabled state, rollout percentage, and target user data separately, then calculate access from those values.
