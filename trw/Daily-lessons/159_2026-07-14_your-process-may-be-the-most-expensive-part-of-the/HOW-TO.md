# HOW-TO - Fix your coding-agent process before you switch models

Applying *Your Process May Be the Most Expensive Part Of The Model* to **your Polymarket and crypto trading bots and research tooling**.

## 1. What problem this solves
**Are you facing this?** You ask Claude Code (or Codex) to "add a stop-loss to the Polymarket bot" and it rewrites half the order logic. Or it invents a new config format, or quietly changes how your private key is loaded. You spend an hour fixing it, then see a post saying "Model X one-shots everything" and start thinking about cancelling your subscription. In a trading bot this is worse than annoying. One bad edit to order sizing or key handling can lose real money.

**This is the fix when:** the agent is capable, but its output misses what you meant, breaks things it shouldn't touch, or needs lots of rounds of correction.

**This is NOT the fix when:** the model really can't do the task at all (for example it doesn't support a tool you need), your bot's *strategy* is the thing losing money (that's a trading problem, not a coding one), or you're paying for a tier that is truly too small for how much you use it.

## 2. Before you start
- **Your existing coding agent**: Claude Code (https://docs.claude.com/en/docs/claude-code/overview) or OpenAI Codex (https://openai.com/codex/). Use the subscription you already have. **No new subscription.**
- **Git** (free, version control, which saves every version of your code): https://git-scm.com/downloads
- **A GitHub account** (free) for pull requests: https://github.com. Install the GitHub CLI `gh` (free) for opening PRs from the terminal: https://cli.github.com
- **The templates in `build/`** of this lesson folder: rules file, task brief, auditor agent, model-routing sheet, scorecard.
- **Costs:** no money, no new API key, no new server. Your bot keeps whatever keys and server it already uses. The auditor runs inside the agent you already pay for.

## 3. Step-by-step
1. **Stop the switch.** Write down the last 3 bot tasks where the agent let you down. For each, ask: was my instruction specific? Did it have the files? Usually the answer is no.
2. **Put the bot repo on git with a protected `main`.** In the bot folder: `git init` (if it isn't a repo yet), commit everything, push to a **private** GitHub repo. Check `.env` and key files are in `.gitignore` first.
3. **Create the rules file.** Copy `build/CLAUDE.md.template` to the repo root as `CLAUDE.md` (Claude Code) or `AGENTS.md` (Codex). Fill in your real folders, how keys load, the order-placing function, the risk limits and the naming style. Keep it under ~150 lines and commit it.
4. **Install the auditor.** Copy `build/auditor-agent.md` to `.claude/agents/auditor.md` in the repo. Claude Code then has a sub-agent called `auditor` that only reviews. For Codex, paste its body as your review prompt in a fresh thread.
5. **For every new task, fill in the brief.** Use `build/task-brief-template.md`: goal, files, data/structure, an existing example to copy, the DO-NOT-CHANGE list, edge cases, and the "done" test.
6. **Pick the model with the routing sheet** (`build/model-routing.md`). Use a small or fast model for log messages, renames, README text and a new CLI flag. Use the strongest reasoning model for order execution, position sizing, key handling, API auth or anything touching money.
7. **Branch first, always.** `git checkout -b feat/stop-loss`. Tell the agent: "Work only on this branch. Do not commit to main."
8. **Run the build session** with the brief pasted in. Let it finish.
9. **Open a PR.** `git push -u origin feat/stop-loss`, then `gh pr create --fill`. Now every changed line is on one page.
10. **Audit in a fresh context.** New thread: "Use the auditor agent. Requirements: <paste brief>. Review `git diff main...feat/stop-loss`." Fix what it finds (it reports, it doesn't fix). Re-audit if the fixes were big.
11. **You decide.** Read the PR yourself, run the bot in **paper / dry-run mode** (fake trades, no real money), then merge.
12. **Score it.** Add one row to `build/scorecard.md`: requirements missed, correction rounds, % of code that survived review. After ~10 tasks you have real data on whether your *model* or your *process* is the weak link.

## 4. Testing
Ask yourself these after each task:
- **Could a stranger build this from my brief alone, without asking me a single question?** If not, the brief was vague.
- **Did the diff touch anything on my DO-NOT-CHANGE list?** That should be zero times.
- **Did the auditor run in a separate thread** with the original requirements, rather than the builder grading itself?
- **Did anything reach `main` without a PR?** That should never happen.
- **Is my scorecard improving?** Over 2 weeks, you want fewer correction rounds and fewer missed requirements. If those numbers improve with the **same model**, the lesson worked. If they stay bad even with excellent briefs, *then* you have real evidence for trying another model.

## 5. How this exact example was applied
**Project:** the Polymarket bot (Python, using the `py-clob-client` library to talk to Polymarket's CLOB, its central limit order book API). *The folder and function names below are a typical layout. Swap in your bot's real paths when you write your own `CLAUDE.md`.*

**Before - the prompt actually sent:**
> add a stop loss to the bot

What happened: the agent made a new `stop_loss.py`, polled prices with a fresh `requests` loop instead of the existing websocket feed, changed `place_order()`'s signature (which broke two other strategies), and hard-coded a 10% threshold. Three correction rounds, about 90 minutes, and it still sold with a market order on a thin book.

**After - the brief (from `build/task-brief-template.md`):**
> **Goal:** Add a per-position stop-loss to the Polymarket bot.
> **Files to read first:** `CLAUDE.md`, `bot/positions.py`, `bot/orders.py`, `bot/feeds/ws_prices.py`, `config/settings.yaml`.
> **Data:** Positions are `Position` dataclasses in `bot/positions.py` (`token_id`, `side`, `size`, `avg_price`). Prices come from the existing websocket feed. Do NOT add polling.
> **Copy this pattern:** the take-profit logic in `bot/exits/take_profit.py`. Build `bot/exits/stop_loss.py` the same way.
> **Behaviour:** If mid-price falls `stop_loss_pct` (from `settings.yaml`, default 0.15) below `avg_price`, place a **limit** sell via the existing `place_order()` at best bid minus 1 tick. Log it with the existing `log_trade()`. If the order book has less than `size` on the bid side, sell what fills and log a warning.
> **DO NOT CHANGE:** `place_order()` signature, key loading in `bot/auth.py`, `take_profit.py`, any file in `strategies/`.
> **Done when:** `pytest tests/exits/` passes, including a new `test_stop_loss.py` with a triggered case, a not-triggered case and a thin-book case. A dry run (`python -m bot --paper`) logs a simulated stop-loss.
> **Model:** strongest reasoning model (this touches money).

Then on branch `feat/stop-loss`, a PR, and a fresh thread running the `auditor` agent with the brief plus `git diff main...feat/stop-loss`. The auditor flagged one real issue: the stop-loss could fire twice if two websocket ticks arrived before the order was acknowledged, so it needed a "pending exit" flag. Fixed, re-audited, paper-tested, merged.

**Result:** 1 correction round instead of 3, zero do-not-touch files changed, and the double-sell bug was caught *before* it could cost money. Same model and same subscription as before.

## 6. How YOU would apply it
- When I last felt like switching models, did I have any numbers (missed requirements, correction rounds), or just a demo I saw?
- Which of my repos (bot, research scripts, TitanStudy, n8n code nodes) has no CLAUDE.md / AGENTS.md yet, and what do I keep re-explaining to the agent there?
- Which files in my bot are "money or keys", where only the strongest model and always an audit are allowed?
- Am I using my most expensive model on tasks a fast model would do just as well?
- Has the agent ever written straight to `main` on something that runs live?

**When this is the wrong tool:** for a throwaway one-off script (a quick CSV clean-up, a 20-line data pull you run once), a full brief + branch + PR + auditor is overkill, so just ask and check the output. It's also the wrong lens when the agent truly lacks a capability you need. If your scorecard shows good briefs still failing repeatedly on the same kind of task, that's real evidence and a fair reason to test another model. And it won't fix a losing trading strategy: a perfectly coded bad strategy still loses money.

## 7. When you want to... get much better code out of the AI you already pay for
1. Don't jump to a new AI just because people online are hyping it.
2. Write a "house rules" note for each project that tells the AI how your project is laid out. Save it as `CLAUDE.md` so the AI reads it every time.
3. When you ask for something, be very exact: what to build, which files, an example to copy, what NOT to touch, and how you'll know it's finished.
4. Use the cheap, fast AI for small easy changes. Use the smartest AI for anything involving money, passwords or security.
5. Let the AI work on a copy of your code (a branch), not the real thing.
6. When it's done, ask a *different* AI chat to act as a strict checker and find mistakes, using your original request as the checklist.
7. Look at the changes yourself, test with fake money, and only then put them into the real code.
8. Keep a little score sheet: how many times did you have to fix things? Watch that number go down.
