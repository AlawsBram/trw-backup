# Bug Dissection Checklist (solution-focused debugging)

From the lesson *Your Brain Gets Better at What You Focus On*. Print it, pin it, or keep it open next to n8n (flow.titanstudy.com), your trading bot logs, or any system that breaks.

## 0. Switch mode (10 seconds)
- [ ] My first thought was: `________________________` (write it down, e.g. "the AI is dumb")
- [ ] Replaced with: **"Where exactly did it fail?"**
- [ ] I will change NOTHING until I've found the failing step.

## 1. Get the real record
- [ ] n8n: open **Executions** → the failed run (not the editor).
- [ ] Python bot / script: open the log file or terminal output for *that* run.
- [ ] Note the time of the failure and the input that triggered it.

## 2. Walk the chain, one step at a time
For each node/step, left to right, tick when its output is correct:

| # | Node / step | Output correct? | Notes |
|---|---|---|---|
| 1 | | ☐ yes ☐ no | |
| 2 | | ☐ yes ☐ no | |
| 3 | | ☐ yes ☐ no | |
| 4 | | ☐ yes ☐ no | |
| 5 | | ☐ yes ☐ no | |

**Origin = the first step with GOOD input and BAD output.** The red node is often just where the damage shows, not where it started.

## 3. The five questions (fill in for the origin step)
1. **What exactly failed?** (error text / wrong value): `________________`
2. **Where did it fail?** (node name): `________________`
3. **Expected input:** `________________` → **Actual input:** `________________`
4. **Expected output:** `________________` → **Actual output:** `________________`
5. **What changed since the last successful run?**
   - [ ] Credential / API key / token expired
   - [ ] Field name or data shape (e.g. data now under `body`, renamed column)
   - [ ] Prompt or model edited
   - [ ] External API changed / rate-limited / returned an error code
   - [ ] Source data changed (empty sheet, new form, different market)
   - [ ] Workflow / code edited by me
   - [ ] Other: `________________`

## 4. Common "it's not what you think" causes
- **"The API is broken"** → often the **authentication** (login/key check) is failing: 401/403 errors, expired token, wrong credential selected on the node.
- **"The AI is stupid"** → often the AI is getting the **wrong context**: an empty `{{ }}` variable, the wrong item, a truncated document, the system prompt not attached. Look at the AI node's INPUT before touching the prompt.
- **"n8n is buggy"** → often a **data path** problem: `$json.topic` vs `$json.body.topic`, or the node is running once per item when you expected once.
- **"It randomly stopped"** → often a **limit**: rate limit, timeout, quota, full disk, or an expired webhook URL.

## 5. Fix with one change at a time
- [ ] Pin the good input on the origin node (n8n: *Pin data*).
- [ ] Change ONE thing → *Execute step* → check output.
- [ ] Still wrong? Undo it, try the next single change.
- [ ] Works → run the whole workflow end to end once.

## 6. Close the loop
- [ ] One-sentence cause: "Node ___ got ___ but expected ___ because ___."
- [ ] Added a row to `evidence-log.md`.
- [ ] Optional guard so it can't silently happen again (an `IF` node that stops on empty fields, an Error Trigger workflow that alerts you).
