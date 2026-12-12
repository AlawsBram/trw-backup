# HOW-TO - Plan with a big model, build with small ones
Applying **Big Brains First Then Workers** to **your Polymarket trading bot** (adding a safe per-market position cap + kill switch).

## 1. What problem this solves
**Are you facing this?** You open Claude Code in your Polymarket bot folder, type "add a max position limit so the bot can't over-bet", and the agent starts editing five files at once. It forgets that partially-filled orders also count as exposure, it changes the order-sizing function your backtester also uses, and it does all of this on `main`, the branch your live bot runs from. You spend the evening reading a giant diff (the list of changed lines) you don't fully trust, and you burned top-model tokens (the units AI usage is billed in) on renaming a variable.

This method fixes that: one strong model thinks the change through with you and writes small, clear GitHub issues (to-do tickets in your repo); then cheaper models do each ticket on its own branch.

**It is the fix when:** the change touches more than one file, involves money or user data, or you can't explain in one sentence what "done" looks like.
**It is NOT the fix when:** it's a one-line typo, a config value change, or a throwaway experiment script. Planning that costs more time than the change itself is waste - just do it.

## 2. Before you start
- **A GitHub account and repo** for the bot - free: https://github.com/signup. Issues are free on private repos.
- **Git** installed - free: https://git-scm.com/downloads
- **GitHub CLI (`gh`)** so scripts and agents can create issues - free: https://cli.github.com/ then run `gh auth login`.
- **An AI coding CLI** - one of:
  - Claude Code: https://docs.claude.com/en/docs/claude-code/overview (needs a Claude Pro/Max subscription or an Anthropic API key - **this costs money**)
  - OpenAI Codex CLI: https://github.com/openai/codex (needs a ChatGPT plan or OpenAI API key - **costs money**)
- **Python 3** (free, https://www.python.org/downloads/) to run the helper `build/create_issues.py`.
- **No server needed.** Everything runs on your laptop or your VPS where the bot already lives.
- Files ready to use in `build/`: the planner prompt, the issue template, the model-picking rubric, the worker prompt, and the issue-creating script.

## 3. Step-by-step
1. **Make a `dev` branch** if you don't have one: `git checkout main && git pull && git checkout -b dev && git push -u origin dev`. `main` = what the live bot runs. `dev` = where finished work collects first.
2. **Open a planning session with the strongest model.** In Claude Code: start it, then `/model` and pick the top model (Opus / Fable class). Tell it: "Planning only. Do not edit any files."
3. **Paste the planner prompt** from `build/01-planner-prompt.md`, filling in the problem and pointing it at the relevant files (e.g. `@bot/orders.py @bot/risk.py @config.yaml`).
4. **Argue at least twice.** Ask: "Give me 2 other ways to do this and why you'd reject them." Then: "What breaks if the Polymarket API returns an error mid-order?" Read the answers. Change the plan if needed.
5. **Check the plan has all five parts:** risks, dependencies (things it relies on), affected files, edge cases (weird situations), and how it will be verified. Missing one = keep going.
6. **Ask for the issues as JSON** (the format is in the planner prompt). Save it as `plan.json`. Each issue must include what, why, expected behaviour, files, acceptance criteria (exact "done means..." rules), checks, and a recommended model.
7. **Dry-run the script:** `python3 build/create_issues.py plan.json`. It refuses issues with missing fields. Fix them, then run with `--create --repo you/polymarket-bot` to post them to GitHub.
8. **For each issue, one fresh worker session:** `git checkout dev && git checkout -b issue-12-position-cap`, start the CLI, pick the model the issue recommends (`/model sonnet` etc.), and paste `build/03-worker-prompt.md` with the issue number. (The lesson's author uses a `/goal` command for this; if your CLI doesn't have it, the worker prompt does the same job.)
9. **Verify before merging:** run the checks listed in the issue yourself (tests, a dry-run against paper/simulated orders). Tick every box. Then merge the branch into `dev`.
10. **When every issue is merged and `dev` runs cleanly** (e.g. 24h in paper mode), merge `dev` into `main` and restart the live bot.

## 4. Testing
- **The stranger test:** give one issue to a fresh session with no chat history. If the worker asks you a question, or does something the issue didn't mean, the issue was too vague - fix the template use, not just the code.
- **Script test:** `python3 build/create_issues.py build/examples/plan.example.json` should print 3 issues and "All issues valid". Delete the acceptance criteria from one and it should fail with a clear error.
- **Ask yourself:** "Could I explain, for each issue, what done looks like and why this model was picked?" and "Did any worker touch files that weren't listed in its issue?" If yes to the second, the plan missed a dependency.
- **Cost check:** look at your usage page after the task. Most tokens should have gone to the cheaper worker model, not the planner.

## 5. How this exact example was applied
**Project:** the Python Polymarket bot that places orders through the Polymarket CLOB API (the order-book API, via the `py-clob-client` library).

**Before (what usually happened):**
> Prompt to Opus in Claude Code on `main`: "add a max position size so the bot never puts more than $50 in one market"

Result: one 300-line diff across `orders.py`, `strategy.py` and `backtest.py`. Cap counted only filled positions (so 3 open orders of $40 each could still go out), no test, the backtester silently changed behaviour, and it was all on the live branch.

**After (this lesson):**
Planning session with the top model, using `build/01-planner-prompt.md`. After pushback ("what about open unfilled orders?", "what if the balance call fails?") the plan settled on: exposure = filled position + open order value; if exposure can't be fetched, **block the trade** (fail closed); a file-based kill switch. It produced 3 issues (full JSON in `build/examples/plan.example.json`):

| # | Issue | Recommended worker | Why that model |
|---|-------|-------------------|----------------|
| 1 | Add `max_exposure_usd` + `kill_switch_file` to `config.yaml` with validation | Haiku / small model | Mechanical, one file, clear rules |
| 2 | `risk.py`: `current_exposure(market_id)` = position + open orders; `can_place(order)` that fails closed on API error | Sonnet | Logic + tests, but well specified |
| 3 | Wire `can_place()` into `orders.py` before every `post_order`, add kill-switch check, log every blocked order | Opus | Touches live order path, highest risk |

Each went on its own branch (`issue-1-config`, `issue-2-exposure`, `issue-3-wire-in`), was checked against its checklist (unit tests pass, a paper-mode run blocks the 2nd $40 order in the same market, `touch STOP` halts new orders within one loop), merged to `dev`, ran 24h in paper mode, then `dev` -> `main`.

## 6. How YOU would apply it
- What change am I about to make this week that touches money, students' data, or more than two files? That's the one to plan first.
- When I last asked an agent to "just fix it", what did it get wrong that a 10-minute planning chat would have caught?
- If I handed my last issue to a stranger, would they know exactly when they're done?
- Am I using my most expensive model for tasks a cheaper one could do (renames, config, docs)? Or a cheap model on the scariest code?
- Is anything I build going straight to `main`, where the live bot or website runs?

**When this is the wrong tool: tiny, obvious edits (a typo, a single constant, a copy change on a TitanStudy page), quick throwaway research scripts you'll delete tomorrow, and emergencies where the live bot is losing money right now - there you stop the bot first, make the smallest fix, and do the proper plan afterwards. Also skip the full issue ritual if one worker session will finish the whole job in a few minutes; the plan-first habit still helps, the GitHub issues may not.**

## 7. When you want to... get AI to build something big without it making a mess
Step 1. Before anyone writes code, sit down with the smartest AI you have and just *talk* about what you want.
Step 2. Argue with it. Ask what could go wrong and what other ways exist. Don't take its first idea.
Step 3. When you both agree, have it write a short to-do card for each piece: what to change, why, where, and how you'll know it's done.
Step 4. Have it say which AI is good enough for each card - a cheap one for easy cards, a smart one for hard cards.
Step 5. Give each card to its AI, one card at a time, in a separate copy of your project so nothing else gets broken.
Step 6. Check each card's "done" list yourself. Only then add it to your test copy.
Step 7. When every card works together in the test copy, make it the real, live version.
