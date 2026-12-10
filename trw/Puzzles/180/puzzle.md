# Puzzle #180

- author: Andrei N
- date: 2026-08-07
- msg_id: 01KZEHGZKBCRH0MQR8PT742CPD

Puzzle me this #180: Today you are challenged to build a Feature Flag & Progressive Rollout Engine. Your goal is to let developers release new features gradually to selected users instead of enabling them for everyone at once.

You must:

- Create at least 5 feature flags
- Allow each feature flag to be enabled or disabled instantly
- Support percentage rollouts such as 10%, 25%, 50%, and 100%
- Assign users deterministically using their user ID so refreshing does not randomly change their access
- Allow specific users to be targeted directly
- Allow user groups such as beta, premium, or internal to be targeted
- Support multiple targeting rules for the same feature
- Let internal staff always receive selected features
- Let premium or beta users receive selected features before everyone else
- Roll the feature out to a percentage of all remaining users
- Add a global Kill Switch that disables a feature immediately
- Build a testing interface where different user IDs and user groups can be entered
- Show whether each tested user receives the feature
- Explain exactly why the user received or did not receive the feature
- Record when users are exposed to each feature
- Track how many users are assigned to each rollout group
- Store feature flag configuration in Supabase
- Keep a history of every feature flag change
- Allow a feature to be progressively rolled out from 10% to 25% to 50% to 100%
- Make sure existing users remain in the same rollout bucket when percentages change

Here's your clue: Do not use Math.random() every time the page loads. Create a stable value from something such as the user ID and feature ID, then convert it into a bucket from 0 to 99. The same user should always land in the same bucket. Otherwise your carefully designed 10% rollout becomes a JavaScript casino.
