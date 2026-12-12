# ROI Gate - answer before you open n8n

Copy this for every new automation idea (yours or a client's). If you can't fill a line with a number, you're not ready to build.

## A. The two questions (ask the client, or yourself)
- [ ] How many times does this task happen? ____ per day / week / month
- [ ] What is the hourly rate of the person doing it? ____ per hour
- [ ] How many minutes does it take by hand, once? ____
- [ ] How many people do it? ____

**Monthly cost of the task by hand** = times per month × minutes ÷ 60 × hourly rate × people = ____

## B. The cost of automating
- [ ] Build hours: ____  × my hourly value = ____
- [ ] Expected fix hours per month (keys expire, webhooks change, AI hallucinates): ____
- [ ] API / tool cost per month: ____
- [ ] Number of nodes / agents / outside services: ____ (each one is a new way to break)

## C. Verdict (use build/index.html or do it by hand)
- [ ] Net per month = task cost − (fix hours × my rate) − API cost = ____
- [ ] Payback = build cost ÷ net per month = ____ months
- **ENGINE** (net > 0, payback ≤ 3 months) → build it, simply, with an Error Trigger.
- **SIMPLIFY** (net > 0, payback 3–12 months, or upkeep > 1/3 of value) → only build a stripped-down version.
- **VANITY** (net ≤ 0 or payback > 12 months) → don't build. Let a human do it.

## D. Does it pass at least ONE of these?
- [ ] Directly makes money
- [ ] Saves a large amount of time (hours per week, not minutes per month)
- [ ] Removes a major bottleneck that slows the whole business

If none are ticked → **delete the canvas.**

## E. Simplicity check (before you ship)
- [ ] Could any AI Agent node be one plain OpenAI call, or an IF/Switch rule?
- [ ] Could any node be removed without losing real value?
- [ ] Is there an Error Trigger workflow that tells me when it breaks?
- [ ] Can I explain the result to a client in one sentence of hours and money, with zero tech words?

## F. Monthly review of existing workflows (flow.titanstudy.com → Executions)
- [ ] Runs last month: ____   Failed runs: ____   Hours I spent fixing: ____
- [ ] Still net positive? If not → deactivate.
