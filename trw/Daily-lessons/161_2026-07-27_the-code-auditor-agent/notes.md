# The Code Auditor Agent - TRW AI-Automation campus (notes)

*Author's name is hidden in the source data, so it is given as the campus. Lesson type: **BUILD** (a working agent system). Audio about 5 minutes; the transcript is short but clear.*

## The one idea
**The agent that wrote the code should never be the only one who decides it is good. Give it a written definition of "done", a second agent with fresh eyes whose job is to reject the work, and a hard limit on retries. Then you get proof the work is finished, not just a promise.**

## Pointers
- One agent that **writes** code is useful. An agent that writes, **checks**, finds its own mistakes and **fixes them before showing you** is much better.
- A **loop** (doing the task again and again) is not "repeat until it works". **Every new attempt must use the information from the last failed attempt** (the error, the failing test, the reviewer's notes).
- What a good coding loop looks like: write code -> start the app -> open it in a browser -> **screenshot** and compare to the design -> run **tests, linter** (a tool that flags sloppy or risky code), **type checks** (checks that data types match) and the **build** -> **re-read the original task** and compare every requirement -> any failure becomes **feedback** for the next try.
- Claude Code, Codex and similar tools already do this. Anthropic recommends it: **clear target, tests and visual checks, separate reviewer agents, keep going when checks fail**.
- **Three rules for loops:**
  1. **Define what "done" means.** Not "build a login page" but **acceptance criteria** (a checklist of measurable things that must be true): user can log in, wrong password shows the right error, loading state works, works on phone screens, tests pass, **no secrets exposed**, **no unrelated files changed**.
  2. **Independent verification.** The builder is **biased** toward its own work. Use an **auditor agent with fresh context** (it never saw the builder's chat). It reads the task, inspects the **diff** (the list of changes: old lines in red, new lines in green), runs the checks, and **actively looks for reasons NOT to approve**.
  3. **Set a budget.** For example **3 repair attempts**. Still failing? **Stop and escalate**: notify yourself with the failing checks, what fixes were tried, and the next actions. Otherwise the agent burns **tokens** (the units AI usage is paid in) repeating the same mistake.
- **Add checkpoints** along the way so you can see progress and roll back.
- **Business angle:** you stop selling "an agent that writes code" and start selling **"a system that produces evidence the work was done properly"**. That is more professional and worth more to clients.

## Explained like you're 15
Think of doing your maths homework. If you mark your own homework, you will "see" the answer you meant to write, not the one you wrote. Your brain is biased toward your own work. That is the builder agent marking its own code. It nearly always thinks it did fine.

So you bring in a strict teacher who did not watch you do it. The teacher has the **answer sheet** (the definition of done), looks at **exactly what you wrote** (the diff), runs the sums on a **calculator** (tests, linter, build) and is actively trying to find what is wrong. A wrong answer is not a disaster. It goes back to you with a note: "Question 4: you forgot the minus sign." The next attempt has to fix *that* problem. You do not just copy the same work out again.

But the teacher will not let you redo it forever. After three tries, they stop and phone your parents with your marked work, what you tried and what to do next. That is the **budget** and the **escalation**. It stops the AI wasting money going round in circles.

Last, what you hand in is not just "trust me, it is done". It is a **marked paper with ticks next to every question**. That is what clients pay more for: proof, not promises.

## The things to hunt
1. **Vague tasks with no finish line.** Does every coding job you give an AI have a written list of measurable "done" criteria? If not, the agent cannot know when to stop.
2. **Self-marking.** Is the same chat that wrote the code also the one saying "looks good"? Add a separate, fresh-context reviewer.
3. **Dumb loops.** Does each retry get the actual error or failing test from the last try, or does it just "try again"?
4. **No budget.** Is there a hard cap (for example 3 attempts) and a notification when it is hit, or can it loop and burn tokens forever?
5. **Hidden damage.** Check the diff for **secrets** (API keys, wallet private keys), **unrelated files changed**, and **tests deleted or weakened** just to make them pass.
6. **No evidence.** Do you or your client get a report showing which checks passed, or just "done!"?
