# Worker Prompt (paste into a FRESH session with the model the issue recommends)

Before pasting: `git checkout dev && git pull && git checkout -b issue-<N>-<short-name>`

---

Complete GitHub issue #[N] in this repo. Read it with `gh issue view [N]` (or here it is: [paste issue]).

Rules:
1. Do **only** what the issue says. Do not touch files outside its "Files" list unless unavoidable - if so, stop and tell me why first.
2. If anything in the issue is unclear, **ask me before coding** instead of guessing.
3. Implement, then run every command in the issue's "Checks" section and show me the output.
4. Go through the acceptance criteria one by one and state PASS/FAIL with evidence for each.
5. Commit on this branch with message `Fix #[N]: <title>`. Do NOT merge, do NOT push to main or dev.

When done, print the filled-in checklist from the issue.
