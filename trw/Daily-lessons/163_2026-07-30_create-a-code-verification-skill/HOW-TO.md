# HOW-TO - Make your AI coding agent prove its work before you merge it
Applying *Create A Code Verification Skill* to **TitanStudy (titanstudy.com), your tutoring and quiz website**.

## 1. What problem this solves
**Are you facing this?** You ask Claude Code to "add a retry-wrong-answers button to the quiz results page". It works for ten minutes, then says *"Done! All tests pass ✅"*. You deploy. Then a student messages you: the button is hidden under the score card on their phone, and the login page is now acting weird. It turns out the agent also "tidied up" an auth file it was never asked to touch. The tests did pass, because no test covers mobile layout or the bit it deleted. It never lied. It just marked its own homework.

This gets worse the more you lean on agents: several tasks a day, maybe two agents at once, and you can't re-read every line yourself.

**This is the fix when:** an AI agent writes or edits code in a real project that real users (or real money) depend on, and "it says it's done" is currently your only check.
**This is NOT the fix when:** you're throwing together a one-off script or a 20-line experiment you'll delete tomorrow. Running an 8-step audit on that is a waste of time. It also doesn't replace writing good tests. It *runs* your tests and points out where they are missing.

## 2. Before you start
All free. **No money, no extra API key, no server.**
- **Claude Code** (the AI coding agent you already use): https://docs.anthropic.com/en/docs/claude-code. Skills docs: https://docs.anthropic.com/en/docs/claude-code/skills. Subagents docs: https://docs.anthropic.com/en/docs/claude-code/sub-agents
- **Git** (tracks every change to your code): https://git-scm.com. Your TitanStudy code needs to be in a git repo with a `main` branch.
- **Python 3** (already on your server) for the scope checker.
- **For the browser check (recommended for TitanStudy):** Playwright MCP, a free tool that lets Claude open and click a real browser: https://github.com/microsoft/playwright-mcp. Add it with `claude mcp add playwright npx @playwright/mcp@latest`.
- The ready-made files in this lesson's `build/` folder: `verify-work/SKILL.md`, `verify-work/scripts/scope_check.py`, `agents/code-auditor.md`.

## 3. Step-by-step
1. **Open your TitanStudy repo** in a terminal: `cd ~/titanstudy` (or wherever it lives) and check `git status` is clean.
2. **Copy the skill and auditor in:**
   ```bash
   mkdir -p .claude/skills .claude/agents
   cp -r /root/trw/Daily-lessons/163_2026-07-30_create-a-code-verification-skill/build/verify-work .claude/skills/
   cp /root/trw/Daily-lessons/163_2026-07-30_create-a-code-verification-skill/build/agents/code-auditor.md .claude/agents/
   echo "verification-report.md" >> .gitignore
   ```
3. **Make it mandatory.** Add a "Definition of done" block to TitanStudy's `CLAUDE.md` (the file Claude reads at the start of every session). It says: "Before saying any task is complete or opening a pull request, you MUST run `verify-work` and show the report. Only PASS counts. After 3 failed rounds, stop and escalate to me." The exact text is in `build/README.md`.
4. **Tell the skill your real check commands.** In `CLAUDE.md`, list them, for example: `npm test`, `npx tsc --noEmit`, `npm run lint`, `npm run build`, `npm run dev` (port 3000). The skill uses these in Step 4. Without them it has to guess.
5. **Always work on a branch.** Every task starts with `git checkout -b feature/retry-wrong-answers`. The skill compares the branch against `main` to see exactly what changed.
6. **Give the agent a real task description, written down.** For example a GitHub issue, or a paragraph you paste in. The skill turns *that text* into the checklist, so vague in means vague out.
7. **Let it build, then verify.** When it says it's finished, type `/verify-work` (or it will start by itself because of `CLAUDE.md`). It will:
   1. quote your original request
   2. write the acceptance checklist and the list of files it expects to touch
   3. run `scope_check.py`
   4. run the tests, type check, lint, build and `npm audit`
   5. open the page in Playwright at phone and desktop width, click the button, trigger an error
   6. hand everything to the `code-auditor` subagent, without its own opinion attached
   7. fix and repeat, at most 3 rounds
   8. write `verification-report.md`
8. **Read the report, not the chat message.** Only merge on **PASS**. On **FAIL - ESCALATE**, the report tells you exactly what's still broken, which is your starting point.

## 4. Testing
- **Quick test of the checker:** on a TitanStudy branch, make one harmless edit to a file outside the task (say add a blank line to the login page) and run
  `python3 .claude/skills/verify-work/scripts/scope_check.py --base main --allow "src/app/quiz/**"`.
  Good output: `"result": "REVIEW"`, that file listed under `"out_of_scope"`, exit code 1. Undo the edit, run again, and you should get `"result": "CLEAN"`, exit 0.
- **Test the whole skill with a planted bug:** ask the agent for a small change, then before verifying, secretly break something it should catch (delete the error message on a failed quiz submit). A working setup ends in **FAIL**, or fixes it and explains how in the auditor section. If it says PASS anyway, your checklist or browser step is too weak.
- **Signs it's working:** every PASS report has pasted test output, at least one screenshot path for UI work, and a filled-in "Independent auditor" section. A report with "tests pass" and no output pasted is a failed report.

## 5. How this exact example was applied
**Task (GitHub issue on TitanStudy):** *"On the quiz results page, add a 'Retry wrong answers' button. It starts a new quiz with only the questions the student got wrong. Hide it if they scored 100%. Must work on mobile."*

**Before (no skill):** the agent's whole "verification" was:
> "I've added the RetryWrongButton component to the results page and updated the quiz store. All 42 tests pass. Ready for PR! ✅"

What it hid: it also edited `src/lib/auth/session.ts` (removed a "session expired" check while "cleaning up"), the button shows even at 100%, and on a 390px phone screen it sits underneath the sticky score bar.

**After (with `verify-work`):**
- **Checklist built from the issue:** (1) button visible on results page when score < 100%, (2) hidden at 100%, (3) clicking it starts a quiz with only the wrong questions, (4) usable at 390px width, (5) no files outside `src/app/quiz/**`, `src/components/quiz/**`, `tests/quiz/**` changed.
- **`scope_check.py --allow "src/app/quiz/**" --allow "src/components/quiz/**" --allow "tests/quiz/**"`** returned `REVIEW`: `src/lib/auth/session.ts` out of scope, 47 lines removed. The agent could not justify it and reverted it.
- **Step 4:** `npm test` showed 42 passed, `tsc` clean, `npm run build` OK. All green, and still not done.
- **Step 5 (Playwright):** loaded `/quiz/algebra-1/results` at 390px. The screenshot showed the button covered by the score bar, so line 4 failed. A perfect-score run still showed the button, so line 2 failed.
- **Step 6 (`code-auditor`):** independently flagged line 2 (`RetryWrongButton.tsx` has no `score === total` check) and an edge case nobody wrote down: a quiz with 0 wrong answers but skipped questions creates an empty retry quiz.
- **Round 2:** fixes made, a test added for the 100% case and the empty case, then re-verified.
- **Final `verification-report.md`:** `Result: PASS, Rounds used: 2/3`. All 5 lines CONFIRMED, with file:line evidence and two screenshots (`retry-390.png`, `retry-1280.png`). The auditor found no unresolved issues. Under "Not run": `npm audit` found 1 moderate advisory in an existing dev dependency, not caused by this change.

What you got: the auth bug and the mobile bug were caught *before* a student saw them, and you merged by reading a 1-page report instead of the whole diff.

## 6. How YOU would apply it
- When my agent last said "done" on TitanStudy, what **evidence** did I actually see: pasted test output, a screenshot, or just a ✅?
- Do my tasks have a **written request** the skill can turn into a checklist, or do I give vague one-liners like "fix the quiz page"?
- What can only be **seen, not tested** on my site (mobile layout, error messages, the AI tutor chat box), and is the browser step actually set up to check it?
- Which parts of my code would hurt most if an agent quietly edited them (login/payments on TitanStudy, order-sizing and API keys in my Polymarket bot), and are those **outside** my usual `--allow` paths so they always get flagged?
- Is the auditor really **independent**, or am I feeding it the builder's "looks great" summary?

**When this is the wrong tool:** skip it for throwaway scripts, quick experiments, one-off data pulls, and for n8n workflows you build by clicking in the editor (there's no git diff or test suite to check, so test those with real executions instead). Don't let it stand in for thinking either. If you never wrote down what "done" means, the checklist will be guesswork, and a confident PASS on the wrong goal is worse than no report. And for trading-bot changes that touch real money, a PASS is only the minimum: still paper-trade or dry-run before going live.

## 7. When you want to... make sure the AI actually finished the job properly (the plain-English version)
1. **Step 1:** Before the AI starts, write down clearly what you want, like a to-do note.
2. **Step 2:** When the AI says "finished", don't believe it yet.
3. **Step 3:** Turn your note into a short list of "this must be true" checks, e.g. "the button shows up on a phone".
4. **Step 4:** Look at what files it changed. Anything it changed that you didn't ask for is suspicious, so make it explain or undo it.
5. **Step 5:** Run your automatic tests and make it show you the results, not just say "they passed".
6. **Step 6:** If it's something people see, actually open the page, on a phone-sized screen too, and click things.
7. **Step 7:** Get a *second*, separate AI to check the work, without telling it the first one thinks it's great.
8. **Step 8:** If it still fails after 3 tries at fixing, stop and look yourself.
9. **Step 9:** Only call it done when you have a short report showing proof for every item on your list. The ready-made files in `build/` do all of this for you once copied into your project.
