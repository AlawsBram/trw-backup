# Prove That Your Agent Works - TRW AI-Automation Campus daily (notes)

## The one idea
**"It seems pretty accurate" isn't proof. Decide exactly what a successful run looks like, test the agent on lots of real cases, and give the client a scorecard of numbers. That's what makes you stand out from everyone else who just builds agents.**

## Pointers
- Lots of people build **AI agents** now (AI programs that take several steps on their own: they search, decide, call tools and write data). Building one doesn't make you stand out. **Proving it works** does.
- "We tested it a few times and it looks good" is **not data**. "Pretty accurate" doesn't mean anything a client can check.
- **Define a successful run** before you judge one. For a lead-qualification agent:
  - Did it find the **correct company**?
  - Did it find the **right decision maker** (the person who actually says yes to buying)?
  - Did it follow the **client's qualification rules**?
  - Did it call the **correct tools**, or did it create **duplicate records**?
  - How often did a **human have to fix it**?
  - **How much does one successfully qualified lead cost?** The lesson calls this one of the most important.
- Agents are harder to judge than a single prompt. One task can involve **10, 20 or 50 decisions**, and **an early mistake affects every step after it**.
- **Performance gets worse as tasks get longer** and **state** (the pile of information the agent carries from step to step) builds up.
- So **inspect the trace** (the step-by-step log of every tool call the agent made). The final answer can be right while the agent made 3 unnecessary tool calls, repeated the same research twice and nearly wrote wrong data to the CRM (the client's customer database).
- For serious clients, build a **dataset of real cases** (an answer key): **100, then 200, then 500** as the system matures.
- Turn the results into a **simple scorecard**. The lesson's example figures: qualification accuracy **94%**, correct decision makers **50-60%** (whatever yours really is), duplicate rate **1-2%**, human correction rate **6%**, cost per successful lead **$0.18-$0.50**.
- Deliver an **evaluation suite** (a set of automatic tests) alongside the automation. It re-runs the real cases and catches **regressions** (things that used to work but broke) whenever you change the **prompt, the model, the tools or the workflow**.
- When the client asks "does this actually work?", you show **numbers** and don't fall back on "trust me".

## Explained like you're 15
Picture a driving test. Someone says "I've driven round the car park a few times and it felt fine." Nobody hands them a licence for that. The examiner has a checklist: did you check your mirrors, signal, stop at the line, keep to the speed limit, park inside the box? Each item is a pass or a fail. Your AI agent needs the same kind of checklist. "It seemed fine" is the car-park drive. A list of exact checks is the real test.

The examiner also watches **how** you drive. They don't only look at whether you reached the end of the route. If you got there but ran a red light and nearly hit a cyclist, you fail. Reading an agent's trace works the same way. The final answer might be right, but if the agent searched the same website three times and almost wrote the wrong person into the client's CRM, you've found a problem waiting to happen. Longer routes cause more mistakes, and one wrong turn early on sends you down the wrong roads for the rest of the drive.

One test drive also proves very little. You could get lucky on an easy route. So you run the agent on 100, 200 or 500 real routes and write up the results: "passed 94%, needed the instructor to grab the wheel 6% of the time, cost 18p of fuel per successful trip." That's a scorecard. Every time you change something about the car (a new engine is like a new AI model, a new sat-nav is like a new prompt), you put it through the same routes again. Then you know whether it got better or worse before the client finds out the hard way.

## The things to hunt
1. **The vague claim.** Anywhere you or a client say "seems accurate", "works well" or "looks good" with no number behind it.
2. **No written definition of success.** Is there a yes/no checklist for one correct run (right company, right decision maker, rules followed, correct tools, no duplicates, no human fix)?
3. **Too few test cases.** Did you test on 3 hand-picked examples, or on a real answer key of 50+ cases that grows to 100-500?
4. **Right answer, ugly trace.** Repeated research, unnecessary tool calls, skipped rule checks, near-misses on CRM writes.
5. **Duplicate or wrong writes.** The same lead created twice, or a lead that should have been rejected saved to the CRM anyway.
6. **Unknown cost per good result.** Total spend (failed runs included) divided by the number of fully correct results.
7. **No regression check.** After changing the prompt, model, tools or workflow, did you re-run the full test set and compare with the last scorecard?
