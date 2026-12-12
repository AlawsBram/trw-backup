# HOW-TO - Make a second AI agent check your AI's code before you ship it

Applying The Code Auditor Agent to **TitanStudy** (titanstudy.com), using a new quiz results page as the example.

## 1. What problem this solves
**Are you facing this?** You ask Claude Code to add a feature to TitanStudy. It says "Done! Everything works." You deploy it. Then a student messages you because the results page is blank on their phone. Or the "retry" button repeats every question. Or you find the AI quietly changed a file in the login code it had no reason to touch. You end up re-checking everything by hand, which defeats the point of using AI.

This lesson fixes that. You write down what "done" means **before** the AI starts. Real checks (tests, build, safety scans) run after every attempt. A **second agent with fresh context** (it never saw the first agent's chat) reviews the changes and tries to reject them. Retries are capped at 3. Then you get a notification instead of a token bill.

**This is the fix when** the AI is writing or changing code in a real project with tests or a build step, especially code that users or money depend on (TitanStudy pages, trading bots, client projects).
**It is not the fix when** you are doing a 5-minute throwaway script, or when the problem is that you don't yet know what you want. The auditor can only check against criteria you have already written.

## 2. Before you start
All free apart from whatever Claude plan you already pay for:
- **Claude Code** (the terminal AI coder): https://docs.claude.com/en/docs/claude-code/overview. It is logged in on your server already. No extra API key is needed because the script calls the `claude` command.
- **Git** (tracks every change so you can see the diff): https://git-scm.com/downloads. It is already installed.
- **Python 3.9+**: https://www.python.org/downloads/. It is already installed, and no pip packages are needed.
- The files in `build/` of this lesson: `main.py`, `auditor_prompt.md`, `.claude/agents/code-auditor.md`, `examples/titanstudy.audit.config.json`.
- *Optional:* your self-hosted n8n at https://flow.titanstudy.com for the "it failed, tell me" ping. No new server is needed.

No money, no new API key, no new server.

## 3. Step-by-step
1. **Commit first.** In your TitanStudy repo run `git add -A && git commit -m "before quiz results page"`. Now the diff will show only the new work.
2. **Copy the config.** `cp build/examples/titanstudy.audit.config.json ~/titanstudy/quiz-results.audit.json`.
3. **Write the definition of done.** Edit `task` and `done_means`. Every line must be something you could tick yes or no, like "shows score as X / Y". Avoid lines like "looks nice". Always keep "tests, lint, typecheck, build pass" and "no secrets / no unrelated files".
4. **List the real checks.** In `checks`, put the commands your project actually has. Look in `package.json` under `"scripts"`. If you have no tests yet, at least use `npm run build` and `npx tsc --noEmit`.
5. **Fence the work.** In `allowed_paths`, list only the folders this feature should touch, for example `app/quiz/*` and `components/quiz/*`. Any change outside them fails automatically.
6. **Set the budget.** Use `"max_attempts": 3`.
7. **(Optional) Set up the alarm.** In n8n, create a workflow: **Webhook** node (POST, path `code-audit-failed`) -> **Telegram** node (or **Send Email**). Use the message `{{$json.body.title}}` plus the first part of `{{$json.body.report}}`. Activate it and put the production URL in `notify_webhook`.
8. **Run it.** `python3 /root/trw/Daily-lessons/161_2026-07-27_the-code-auditor-agent/build/main.py --config ~/titanstudy/quiz-results.audit.json`.
9. **Read the result.** Exit 0 means `EVIDENCE.md` was written, with every check and every criterion ticked. Now you test it by hand in the browser and deploy. Exit 1 means `ESCALATION.md` was written: read the last failing check, fix the task or criteria, and re-run.
10. **Day-to-day shortcut.** Copy `build/.claude/agents/code-auditor.md` into `~/titanstudy/.claude/agents/` and add an `ACCEPTANCE.md` to the repo. Then, in any normal Claude Code session, finish with: *"Before telling me it's done, use the code-auditor agent. Fix what it finds, max 3 rounds, then stop and report."*

## 4. Testing
- **Prove the auditor bites.** In a scratch branch, add `const KEY = "sk-ant-aaaaaaaaaaaaaaaaaaaaaaaaaa"` to a file and run with the `--skip-builder` flag. You must see `FAIL no-secrets-in-diff` and `verdict: REJECT`. If it approves, something is wrong.
- **Prove the fence works.** Touch a file outside `allowed_paths`. `only-allowed-files-changed` must fail.
- **Good output looks like:** `PASS tests / PASS lint / PASS typecheck / PASS build / PASS no-secrets-in-diff / PASS only-allowed-files-changed`, then `verdict: APPROVE`, then `APPROVED on attempt N. Proof written to .../EVIDENCE.md`. In `EVIDENCE.md`, every criterion should have a `[x]` plus a file:line as proof.
- **Self-check question:** *"Could I send EVIDENCE.md to a client and would they believe the work is finished without asking me anything?"* If not, your criteria are too vague.

## 5. How this exact example was applied
**Project:** TitanStudy, new page `/quiz/[id]/results`.

**Before (the usual way):** You prompt Claude Code with *"add a results page after a quiz with a retry button"*. It writes 4 files and says "Done, works great". Problems you would find only later:
- the retry button replays all questions, not just the wrong ones
- a logged-out visitor can open `/quiz/123/results` and see someone's score
- the page is blank while loading
- it also "tidied up" `lib/auth.ts`

None of this showed up because the same agent wrote and judged it, and nobody said what "done" meant.

**After (with the auditor loop):** `examples/titanstudy.audit.config.json` holds 8 done-criteria. Among them: *"'Retry wrong questions' starts a quiz with ONLY the wrong questions; hidden at 100%"* and *"A logged-out visitor is redirected to /login"*. The checks are `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build`. `allowed_paths` is limited to `app/quiz/*`, `components/quiz/*`, `lib/quiz*` and tests.
- *Attempt 1:* the build passes, but `only-allowed-files-changed` FAILS (`lib/auth.ts`). The auditor also marks "logged-out redirect" as not met, because it can find no redirect in the diff. That text becomes the builder's next prompt: *"Fix exactly these problems (do not start over)"*.
- *Attempt 2:* the auth file is reverted and a redirect is added in `app/quiz/[id]/results/page.tsx`. All checks are green. The auditor APPROVES with evidence like `app/quiz/[id]/results/page.tsx:12 - redirect('/login') when no session`.
- You get `EVIDENCE.md`. If it had failed 3 times, the n8n **Webhook** -> **Telegram** workflow on flow.titanstudy.com would have pinged you with `ESCALATION.md`.

## 6. How YOU would apply it
- Before my next Claude Code task, can I write 5 to 8 yes/no lines for "done"? If I can't, do I actually know what I want?
- Which TitanStudy folders should this change be allowed to touch, and which (auth, payments, `.env`) must it never touch?
- What checks does my project really run today? If the answer is "none", my first job is adding `npm run build` and one test.
- For my Polymarket bots, would a wrong change lose real money? Then the auditor criteria must include "no order sizes or private keys changed" and "dry-run mode still default".
- Could I sell this to an agency client as "every change comes with a proof report", and charge more for it?

**When this is the wrong tool: when the task is tiny or throwaway (a one-off data script, a quick experiment), when you don't yet know what "done" looks like (go and design it first), or when there are no checks at all and you are not willing to add any. In that last case the auditor is only giving an opinion, not evidence. It also does not replace you clicking through the page yourself before a big launch. It is a filter, not a final sign-off on taste or business logic.**

## 7. When you want to... make sure the AI's code actually works before you trust it
1. Save your project as it is right now (a git commit), so you can see exactly what the AI changes.
2. Write a short checklist of what "finished" means. Each line must be something you can answer yes or no.
3. Let the AI build the thing.
4. Run your project's automatic checks: do the tests pass, does it build, are there no passwords or keys in the code, did it only change the files it was meant to?
5. Ask a **different** AI, one that did not write the code, to compare the changes against your checklist and look for reasons to say no.
6. If anything fails, give the exact failure back to the builder AI and let it fix just that.
7. Repeat at most 3 times. If it still fails, stop and send yourself a message with what went wrong.
8. If it passes, keep the report. It is your proof (and your client's) that the job is done.
