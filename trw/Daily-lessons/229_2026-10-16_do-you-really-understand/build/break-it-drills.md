# Break-It Drills for n8n (flow.titanstudy.com)

The lesson's test: *"Remove the tutorial, change one variable, something breaks - can you figure it out, explain why, and rebuild it?"* These are ready-made "one variable" changes.

**Rules**
1. **Only on a duplicated, inactive copy** (`...` menu → Duplicate → name it `PRACTICE - ...`).
2. **Write your prediction first.** Which node breaks, what you'll see, why.
3. **Fix it for 15 minutes without tutorials or AI.** Allowed: clicking nodes in the execution to see INPUT/OUTPUT, and https://docs.n8n.io.
4. **Write one sentence: why it broke.**

Use "Pin data" on the trigger (or paste test data into the Webhook test) so you can re-run quickly.

---

## Level 1 - one small change

| # | Change this | What it trains | Hint (only read after you've tried) |
|---|---|---|---|
| 1 | In the test data, rename `score` → `quizScore` | How expressions find data | Old expression points at a field that's gone. Often returns empty, **not** an error - a silent bug. |
| 2 | Delete the **Edit Fields (Set)** node and reconnect around it | Why each node exists | Later nodes that used fields by their *new* names, or `$('Edit Fields')`, now can't find them. |
| 3 | Send the score as text `"75"` instead of number `75` | Data types | The IF node compares by type; check its "Convert types where required" option. |
| 4 | Call the production URL `/webhook/quiz-result` while the workflow is **inactive** | How webhooks work | Production URL only listens when the workflow is active; `/webhook-test/` only while you click "Listen for test event". |
| 5 | In the Gmail node change `{{ $('Edit Fields').item.json.email }}` to `{{ $json.email }}` | What `$json` really means | `$json` = data coming into *this* node. After the LLM node, that's the AI's text - the email isn't there. |

## Level 2 - harder

| # | Change this | What it trains | Hint |
|---|---|---|---|
| 6 | Send **3 quiz results in one request** (an array) | Items - n8n runs each node once per item | Does each student get their own email? Look at how many items each node outputs. |
| 7 | Rename a column header in the Google Sheet ("Score" → "Result") | How the Sheets node maps columns | Mapping by column name now points at a column that no longer exists. |
| 8 | Make the IF node's false branch empty and send a passing score | Branches and "no output" | Nothing after the IF runs. Is that what you want? Should passing students get an email too? |
| 9 | Remove the chat model from the LLM node / break the API credential | Error handling | Find the error in the Executions list. Where would you add an Error Trigger workflow so you'd *know*? |
| 10 | Put `"answers"` in as a long nested list and ask the LLM to mention the wrong answers | Working with nested data | How do you reach `body.answers[0].correct`? What does the LLM actually receive? |

## Level 3 - client-style
11. **Change the requirement, not the data:** "The tutor also wants a Telegram message for any score under 40." Add it without any tutorial.
12. **Explain-it drill:** record a 2-minute voice note explaining the whole workflow to a tuition-centre owner. Listen back - every "erm, it just kind of..." is a gap.

---

## Drill log
| Date | Workflow | Drill # | Prediction right? (Y/N) | Fixed alone? (Y/N) | Why it broke (one line) |
|---|---|---|---|---|---|
| | | | | | |
