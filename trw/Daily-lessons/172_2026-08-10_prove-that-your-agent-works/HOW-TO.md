# HOW-TO - Prove your agent works with a scorecard
Applying *Prove That Your Agent Works* to your AI-Automation agency work: lead-qualification agents you build and sell to business clients.

## 1. What problem this solves
**Are you facing this?** You built a lead-qualification agent in n8n for a client, such as a dental group or a roofing company. You tried it on 4 or 5 companies, it looked fine, and you told the client "it's pretty accurate". Two weeks later they complain: the same lead is in their CRM twice, a franchise gym was marked "qualified", and somebody had to quietly fix records by hand. You have nothing to show them except "it worked when I tested it". When you pitch the next client, you can't prove anything either.

**This is the fix when** an agent makes several decisions in a row (research, rules, CRM writes) and someone pays you for its results, or will.
**It is not the fix when** the task is a single fixed step (for example "send a Slack message when a form is submitted"). There's nothing to judge there, so a normal test run is enough. It also doesn't fix a badly designed agent by itself. It only shows you where the agent is bad.

## 2. Before you start
- **Python 3.8 or newer** (free): https://www.python.org/downloads/ (already installed on most Linux and Mac machines).
- **The scorer in this lesson's `build/` folder:** `main.py`. It only uses Python's built-in libraries, so you don't need to `pip install` anything.
- **A spreadsheet** to build the answer key: Google Sheets (https://sheets.google.com), free. Export it as CSV.
- **Your agent:** for example your self-hosted n8n at flow.titanstudy.com (docs: https://docs.n8n.io/advanced-ai/).
- **Cost:** the scorer needs **no money, no API key and no server**. The only cost is running your agent on the test cases, which calls whatever AI model it uses (cents per run; the sample averages about $0.14).

## 3. Step-by-step
1. **Write down what "success" means before testing.** Open `build/success-definition-template.md` with the client and turn each requirement into a yes/no check: right company, right decision maker, each qualification rule, correct tools, exactly one CRM write, no human fix.
2. **Get real cases with known answers.** Ask the client for 30-50 past leads they already judged by hand, including ones they **rejected** (about a third of the set). For each lead, write a row in `cases.csv`: `case_id, company_domain, expected_company, expected_qualified, expected_decision_maker, notes`.
3. **Make the agent log every run.** At the end of the n8n workflow, add a **Code** node that builds one JSON object per run: `run_id, case_id, version, output {company, qualified, decision_maker}, trace [{tool, args}...], human_corrected, cost_usd`. Save it with a **Google Sheets → Append Row** node or a **Read/Write Files from Disk** node (one line per run in `runs.jsonl`). You can get the trace from the AI Agent node's intermediate steps (turn on *Return Intermediate Steps* in its options). Cost = tokens used × the model's price.
4. **Run every test case through the agent.** Feed `cases.csv` in with a **Manual Trigger → Read/Write File (or Google Sheets) → Loop Over Items → (your agent sub-workflow)** chain.
5. **Score it:**
   `python3 main.py --cases cases.csv --runs runs.jsonl --label "v1" --out report`
6. **Read the "Runs to inspect" list** in `report/scorecard.md` and open those traces. This is where you find repeated research, skipped rule checks and duplicate writes.
7. **Save the first scorecard as your baseline:** copy `report/scorecard.json` to `baseline_v1.json`.
8. **Every time you change the prompt, model, tools or workflow,** re-run all the cases and score again with `--baseline baseline_v1.json`. If the script exits with code `1`, something got worse. Fix it before you ship.
9. **Grow the test set** from 50 to 100, 200 and then 500 cases as the system matures. Every time a real lead goes wrong in production, add it as a new case.
10. **Show the client the scorecard.** Put the one-line answer from the bottom of the template into your report or monthly update.

## 4. Testing
Run the sample first so you know the tool works:
```bash
cd build
python3 main.py --cases sample/cases.csv --runs sample/runs.jsonl \
  --baseline sample/baseline_v1.json --label "v2 (new prompt)" --out sample/report
```
Good output looks like this: a JSON block of numbers (`"qualification_accuracy": 91.7`, `"cost_per_successful_lead": 0.28`), then `REGRESSION DETECTED` listing 5 metrics and exit code `1`, plus a `sample/report/scorecard.md` that names runs **r02, r05, r06, r09** with the reason for each. If you see that, the scorer works.

**The question to ask yourself:** *"If the client asked 'does it work?' right now, could I answer with 5 numbers from at least 50 real cases, and could I name the worst run and why it failed?"* If either answer is no, you're not done.

## 5. How this exact example was applied
**The project:** an agency lead-qualification agent in n8n (flow.titanstudy.com). The chain is **Webhook → AI Agent node** (tools: **HTTP Request** for web search, **HTTP Request** page scraper, a **Code** node `check_rules`, and **HubSpot → Create Contact** as `crm_create`) **→ IF qualified → Slack** message to the client.

**Before:**
- Tested on 4 companies. All looked right.
- Pitch line: *"It's pretty accurate, we tested it."*
- After a prompt change from v1 to v2, the only check was spot-testing 2 companies. "Looks even better," so it was shipped.

**After (the sample data in `build/sample/`):**
- Answer key of 12 local businesses (`cases.csv`), including 4 that **should** be rejected: too small, no online booking, franchise, wrong industry.
- Every run logged with its trace in `runs.jsonl`, then scored with `main.py`.
- The v2 scorecard:

| Metric | v1 baseline | v2 |
|---|---|---|
| Qualification accuracy | 83.3% | **91.7%** ↑ |
| False positives (bad leads let in) | 20% | **25%** ↓ |
| Duplicate CRM writes | 0% | **8.3%** ↓ |
| Wasted repeated tool calls | 3% | **8.9%** ↓ |
| Human correction rate | 16.7% | **25%** ↓ |
| Cost per successful lead | $0.25 | **$0.28** ↓ |

- The headline accuracy went **up**, so spot-checking would have shipped v2. The scorecard showed 5 metrics got **worse**. The trace list explained why:
  - **r05:** skipped `check_rules` entirely and wrote a phone shop with no booking system into the CRM.
  - **r06:** called `crm_create` twice, which made a duplicate.
  - **r09:** scraped `/team` three times, then picked "Rachel Ellis" when the right person was the sales director "Mark Ellis".
- Fixes to the v2 prompt this points to: *"You MUST call check_rules before any crm_create. Call crm_create at most once per company. Never scrape the same URL twice. The decision maker is the person responsible for buying sales/marketing tools, not just anyone with the company surname."* Then re-run and compare again.
- New pitch line once the fixed version scores well (fill in your real numbers; these are the lesson's example figures): *"On your own past leads, it qualifies 94% correctly, needs a human fix 6% of the time, and each good lead costs about 18 cents. We re-test it every time we change anything."*

## 6. How YOU would apply it
1. For the agent I'm building or selling right now, can I write the definition of **one successful run** as 5-6 yes/no checks?
2. Where can I get **50 real cases with known answers**, and do at least a third of them need to be **rejected**?
3. Does my n8n workflow log the **trace** and the **cost** of every run, or only the final answer?
4. What's my **cost per successful result**, counting what I spent on failed runs too?
5. The last time I changed a prompt or model, did I **re-run the full test set** and compare, or did I spot-check and hope?

**When this is the wrong tool:** for a simple fixed automation with no AI decisions (form → sheet → email), a full eval suite is overkill. A single test run is enough. It's also the wrong first step if the client hasn't agreed what a "good lead" is yet. Settle the rules first, otherwise your answer key is a guess. And for a one-off $200 job, a 20-case check is plenty. Save the 100-500 case suite for serious clients and systems that run every day.

## 7. When you want to... show someone your AI helper really does its job
1. **Step 1:** Write a short list of what "done right" means, as yes/no questions. ("Did it pick the right company? The right person? Follow the rules? Save it only once? Need fixing by a human?")
2. **Step 2:** Collect lots of real examples where you already know the right answer. Start with about 50 and include plenty that should be turned down.
3. **Step 3:** Let the helper work through every example. Write down what it answered, every step it took, whether someone had to fix it, and how much it cost.
4. **Step 4:** Compare its answers to the right answers and count. You get percentages like "right 94% of the time, fixed by a human 6% of the time, 18 cents per good result."
5. **Step 5:** Look closely at the ones it got wrong, and at the ones where it got the right answer in a messy way. Those show you what to fix.
6. **Step 6:** Every time you change the helper, run all the examples again and check the numbers didn't drop.
7. **Step 7:** When someone asks "does it actually work?", show them the numbers.
