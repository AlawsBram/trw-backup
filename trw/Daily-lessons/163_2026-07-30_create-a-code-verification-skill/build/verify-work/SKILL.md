---
name: verify-work
description: Mandatory verification before claiming any coding task is done or opening a pull request. Turns the original task into an acceptance checklist, checks the diff for scope creep, new dependencies, deletions and secrets, runs the project's real tests/build, checks UI in a real browser, and gets an independent auditor agent to judge. Use whenever you finish an issue, fix, or feature, or the user says "verify", "check your work", "is it done", or "open a PR".
---

# verify-work

You just finished some code. **Your opinion that it works does not count.** Your job now is to collect **evidence**. You may only say "done" if this skill ends in **PASS**.

Work through the steps in order. Do not skip a step silently. If you cannot run something, write `NOT RUN` and the reason in the report. A skipped check you hide is treated as a FAIL.

## Step 1 - Get the original request
- Find the original task: the issue text, the user's message, or the ticket. Quote it word for word in the report.
- If you only have your own summary of the task, say so. Do not invent requirements.

## Step 2 - Build the acceptance checklist
- Rewrite the request as 3-10 lines that are each **testable**, true or false. Bad: "quiz page works". Good: "Submitting a quiz with 1 wrong answer shows score 9/10".
- Add the hidden must-haves every task has:
  - nothing unrelated was changed
  - no new dependency without a reason
  - no secrets or API keys in the code
  - existing tests still pass
- Write down which file paths the task *should* touch. You need them in Step 3.

## Step 3 - Inspect the diff (what changed)
Run from the repo root (adjust `--base` and the `--allow` paths from Step 2):

```bash
python3 .claude/skills/verify-work/scripts/scope_check.py --base main --allow "path/you/expected/**"
```

For every flag it prints, either **justify it** in one line (for example "package-lock.json changed because I added zod, which the task needs") or **undo it**. Then read the full `git diff` yourself and look for removed error handling, removed checks, commented-out tests, and `TODO`/`console.log`/`print` debug leftovers.

## Step 4 - Run the project's real checks
Use the commands from the project's `CLAUDE.md`, `package.json` scripts, or `Makefile`. Typical ones:

| Check | Node / web | Python |
|---|---|---|
| Unit + integration tests | `npm test` | `pytest -q` |
| Type check | `npx tsc --noEmit` | `mypy .` (if used) |
| Lint | `npm run lint` | `ruff check .` |
| Build | `npm run build` | `python -m compileall -q .` |
| Security | `npm audit --audit-level=high` | `pip-audit` (if installed) |

Paste the **last lines of real output** (pass/fail counts) into the report. "Tests pass" with no output pasted counts as NOT RUN.

## Step 5 - Check it in a real browser (only for anything a user sees)
A green build does not prove the button works.
- Start the app locally (for example `npm run dev`).
- Use the browser tool you have (Playwright MCP, Chrome extension, or `npx playwright screenshot`) to:
  1. load the changed page with no console errors
  2. do the main action from the checklist (click, submit, log in)
  3. trigger at least one **error case** and confirm the message shows on screen
  4. check a **phone width (390px)** and a **desktop width (1280px)** and confirm nothing overlaps or is cut off
- Save screenshots and list their paths in the report.
- If there is no UI change, write "Step 5: no UI change" and move on.

## Step 6 - Independent audit
You built this, so you are biased. Start a **separate** agent (the `code-auditor` subagent if it exists, otherwise a fresh general-purpose subagent) and give it **only**:
- the original request from Step 1
- the checklist from Step 2
- the output of `git diff <base>...HEAD` plus uncommitted changes
- the check output from Step 4 and the screenshot paths from Step 5

Do **not** give it your opinion or tell it the work is good. Ask it to return, for each checklist line, `CONFIRMED` / `NOT CONFIRMED` with the file and line as evidence, plus any bugs it found.

## Step 7 - Fix loop (max 3 rounds)
- If any check failed or the auditor raised an unresolved issue, fix it and go back to **Step 3**.
- Count the rounds. After **3 failed rounds, STOP.** Report **FAIL - ESCALATE TO HUMAN**, with what is still broken and what you tried. Do not keep trying, and do not water down the checklist to make it pass.

## Step 8 - Write the report
Save it as `verification-report.md` in the repo root (do not commit it unless asked) and show it to the user:

```markdown
# Verification report - <task name>
**Result:** PASS | FAIL - ESCALATE TO HUMAN
**Rounds used:** n / 3

## Original request
> <quoted>

## Acceptance checklist
| # | Requirement | Status | Evidence (file:line, test name, screenshot) |
|---|---|---|---|

## Diff check
<scope_check.py result + one-line justification per flag>

## Checks run
| Check | Command | Result | Output (last lines) |
|---|---|---|---|

## Browser check
<what was clicked, widths tested, screenshot paths, or "no UI change">

## Independent auditor
<auditor verdict per line + issues found + how each was resolved>

## Not run / known gaps
<anything skipped and why. Empty only if truly nothing was skipped.>
```

**PASS rules:** every checklist line is CONFIRMED with evidence, every Step 4 check ran and passed (or is honestly marked not applicable), the auditor has no unresolved issues, and every diff flag is justified. Anything less is not PASS.
