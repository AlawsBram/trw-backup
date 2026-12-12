# HOW-TO - Fix your agent's handoffs before you buy a bigger model
Applying "Your Agent Is Not Stupid" to the student's Polymarket research and trading bot pipeline.

## 1. What problem this solves
**Are you facing this?** Your Polymarket research bot has one step that searches the news and a second step that decides "buy YES / buy NO / skip". The decisions feel random. It said "strong YES" on a market that was obviously going NO, and when you open the logs, the research step only passed on one line: *"Sentiment looks bullish, most sources agree."* Your first thought is "switch to the most expensive model" or "add 30 more rules to the prompt".

This lesson is the fix when the system has **more than one step** (agents, n8n nodes, or Python functions that call an LLM - a large language model, the AI that writes text) and **information is lost between the steps**. It is also the fix when your prompt has grown into a wall of rules and the agent got worse, not better.

It is **not** the fix when there is only one single LLM call with nothing passed in or out, when the model plainly cannot do the task at all (for example asking a tiny local model to do hard maths), or when the input data itself is wrong (a broken price feed is a data bug, not a handoff bug).

## 2. Before you start
- **Python 3.8 or newer** - free, https://www.python.org/downloads/ (to run `build/main.py`, the handoff checker).
- **The files in `build/`** of this lesson folder - nothing to install, `requirements.txt` is empty on purpose.
- **Your bot's logs** - you need to see what each step actually passed to the next. If you do not log it yet, step 2 below adds that.
- **Polymarket Gamma API** (free, no key, read-only market data) - docs: https://docs.polymarket.com - only if you want to rebuild the example exactly.
- Cost: **no money, no API key, no server** for the checker itself. Re-running your bot to test uses whatever LLM API key your bot already has.

## 3. Step-by-step
1. **Draw the graph.** On paper, draw a box for every step that calls an AI or a tool (e.g. `fetch market` -> `researcher` -> `analyst` -> `decider` -> `place order`) and an arrow for every handoff. Mark any arrow that loops back. If there are none, write "no plan B".
2. **Log every arrow.** Make each step write what it passes on to a file, e.g. `handoffs/<market-slug>-<time>.json`. This file is your **shared state** (a common memory every step and you can read later).
3. **Look at 5 real bad decisions.** For each, open the handoff files and ask: did the next step have the evidence, the raw tool output, the errors, the list of what was already checked, and what was uncertain? Write down which were missing.
4. **Run the checklist.** Go through `build/handoff-audit-checklist.md` for every arrow. Any "No" on questions 1-5 means the baton is empty.
5. **Change the handoff format, not the model.** Paste the block from `build/handoff-prompt.md` at the end of the sending agent's prompt so it returns structured JSON (findings with evidence, tool_results, errors, paths_tried, open_questions, status, next_suggested_paths). Paste the "receiving" block at the start of the next agent's prompt.
6. **Add a gate.** Before the next step runs, check the handoff with `audit()` from `build/main.py`. Score under 70 = send it back to the first agent once with the list of problems.
7. **Add a plan B arrow.** If `status` is `partial` or `failed`, route to a second path (another data source, a retry with a different search, or "skip this market and flag for me") instead of continuing with a weak answer.
8. **Put the prompt on a diet.** For every rule and example in the prompt, ask "did this fix a real failure in the last month?" If not, delete it. Re-test on the same 5 markets. Keep the cut if results are the same or better.
9. **Only now** - if it still fails with a clean baton and a lean prompt - try a stronger model on that one step.

## 4. Testing
- Run `python3 build/main.py build/example_bad.json` - it must print **Score: 0/100 -> FAIL** with 9 problems. Run it on `example_good.json` - **100/100 -> PASS**. That proves the checker works.
- Run it on your **own** saved handoffs from before and after step 5. Good result: before scores are low (missing evidence, no paths_tried), after scores are 70+.
- Re-run the bot on the **same 5 markets** from step 3. Good result: the analyst now quotes specific evidence, says what it is unsure about, and the obvious mistakes are gone or flagged as "partial".
- The self-check question: **"If I handed this exact file to a smart human analyst with no other info, could they make the decision and check the reasoning?"** If no, the baton is still empty, and no model upgrade will fix it.

## 5. How this exact example was applied
Project: the student's Polymarket research pipeline. Market: *"Fed cuts rates at next FOMC meeting?"* priced at 0.62 YES on the Gamma API (`GET https://gamma-api.polymarket.com/markets?slug=...`).

**Before** - the researcher agent ran a news search, a Gamma API price fetch and a CME FedWatch scrape (which failed with HTTP 403 - "forbidden", the site blocked the bot). It passed this to the analyst (`build/example_bad.json`):
```json
{"from_agent": "researcher", "to_agent": "analyst",
 "task": "Will the Fed cut rates at the next meeting?",
 "summary": "Searched the news. Sentiment looks bullish for a cut, most sources agree. Probably YES.",
 "status": "done"}
```
The analyst cannot see that the futures data failed, cannot see the one Fed member who argued against a cut, and reads "done" and "probably YES" as a fact. Auditor: **0/100 FAIL**. The tempting fix (bigger model) changes nothing: the info is simply not there.

**After** - researcher prompt ends with the `handoff-prompt.md` block, and it returns `build/example_good.json`: two findings each with source + raw quote + confidence (CPI +0.1% vs +0.3% expected, confidence 0.9; a dissenting speaker quote, 0.7), all three tool results including the failed `fedwatch_scrape` with `ok: false`, `errors: ["fedwatch_scrape returned HTTP 403 - futures-implied probability is UNKNOWN"]`, `paths_tried`, two `open_questions`, `status: "partial"`, and two `next_suggested_paths`. Auditor: **100/100 PASS**. Because status is `partial`, the plan B branch runs: try another futures data source, check the FOMC voter list. The analyst's prompt actually got **shorter** - the 20 lines of "be careful about bias, always consider both sides" were removed, because the structured evidence does that job.

## 6. How YOU would apply it
- When my bot made its last bad call, **what exactly did the deciding step see?** Have I actually opened that file, or am I guessing?
- Which arrow in my system passes **only a summary**? What raw output, errors or "already tried" info is thrown away there?
- Where do tool outputs and errors **live** after a step ends - shared state I can read, or gone with the chat?
- What does my system do when the first investigation **fails** - loop, branch, flag me, or just keep going with a guess?
- Which lines of my prompt were written for an older model or a bug I fixed months ago - and what happens if I delete them?

**When this is the wrong tool:** when you have a single one-shot prompt with no steps to hand off between (then just improve the context you give it); when the raw data is wrong or stale (fix the data source, e.g. the price feed, first); when the task is genuinely beyond the model you use and you have already proven the handoffs are complete; or when the "agent" is a simple fixed rule (like "sell if price > 0.95") that needs no AI at all - then remove the AI instead of improving its handoffs.

## 7. When you want to... make a team of AI helpers stop making dumb mistakes
1. Write down each AI helper in your system and who passes work to whom.
2. For one mistake it made, look at exactly what the last helper was given. Not what you think it got - the real text.
3. If it only got a short "it looks like X" note, that is the problem. It needs the proof, the failed attempts, what was already checked, and what is still unsure.
4. Tell the first helper to always hand over a full "report card" in a fixed shape (use `build/handoff-prompt.md`).
5. Check each report card with `build/main.py`. If it scores low, send it back once.
6. If a helper gets stuck, give it another route to try instead of letting it guess.
7. Cut old rules from the instructions that do not fix a real problem you have seen.
8. Only if it still fails after all that, pay for a smarter AI.
