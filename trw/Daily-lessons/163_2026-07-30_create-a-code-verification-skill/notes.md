# Create A Code Verification Skill - TRW AI-Automation campus daily lesson (notes)

*(The transcript names no speaker, so no author is given. The transcript is short, about 4 minutes, but it lays out a full method.)*

## The one idea
**When an AI agent says "done", that is a claim, not proof. Once your project gets big, give it a fixed, reusable verification skill (a saved set of instructions the agent must follow every time) that checks the work against the original request, runs the real tests, looks at the real screen, and brings in a *second* agent to judge the work, so you end up with evidence and not just "trust me".**

## Pointers
- As apps get **more complex**, letting the coding agent **check its own work** becomes **dangerous**.
- What goes wrong when an agent says "complete":
  - it **misunderstood a requirement**
  - it **lost context** (forgot earlier parts of the conversation or task)
  - it **changed unrelated files**
  - **tests pass but the page is visually broken**
  - it **quietly skipped a check** because it couldn't run it
- Multiply that by **dozens of issues and several agents** and you don't have a coding problem any more, you have a **verification problem**.
- The fix is a **dedicated verification skill**, a **mandatory** step every time an agent finishes an issue or prepares a **pull request** (a request to merge new code into the main project).
- The skill runs in this order:
  1. **Read the original issue / task description.**
  2. **Turn it into an acceptance checklist** (a list of "this must be true for the job to count as done"). It checks **what was actually asked for**, not whether the code "looks reasonable".
  3. **Inspect the branch and changed files** (a branch is a separate copy of the code where the new work happens): were **unrelated files touched**? Were **new dependencies** (outside code libraries) added? Was anything important **deleted by accident**?
  4. **Run the project's real checks**: **unit tests**, **integration tests**, **type checks**, **build**, **security checks**, whatever your project has.
  5. **For UI work, open it in a real browser.** A successful build does **not** prove a button works, the layout is **responsive** (fits phones and laptops), or **error messages show up**.
  6. **Call a separate auditor agent.** The agent that built it **should not be the only judge**, because agents are **biased toward their own work**.
- **Loop limit:** if the fix-and-recheck cycle **fails 3 times**, return **FAIL** and **escalate** (hand it up) to a human or another agent.
- **PASS** only means: an **evidence-based report** exists, **every acceptance item is confirmed**, and the **independent auditor found no unresolved issues**.
- The new goal: not "the agent **says** it's finished" but "**we have proof** it's done properly".
- Build it **once** as a **reusable skill** inside the project, instead of typing casual "please check your work" instructions each time.

## Explained like you're 15
Think of a kid doing homework and then marking it themselves. They say "all done, all correct!" and they believe it. But they read question 4 wrong, they rubbed out part of question 2 by accident, and the graph they drew is upside down even though the numbers are right. They aren't lying. They just can't see their own mistakes, because they're marking with the same brain that made them.

A good teacher doesn't take the kid's word for it. The teacher goes back to the **original question sheet** and writes down what a full answer needs (that's the acceptance checklist). Then they check the kid didn't scribble over other pages (unrelated files changed), run the answers through the answer key (the tests), and actually **look** at the graph instead of just checking the numbers (opening the page in a browser). For anything important, a **second teacher** moderates the marking, because the first one might be soft on their own class.

If the kid redoes the homework three times and it's still wrong, the teacher stops sending it back and **flags it to a parent** (escalate to a human). If it's right, the homework gets a stamp **plus** the marked answer sheet showing *why* it's right. That's the evidence report.

The verification skill is that teacher's marking routine written down once, so every piece of homework, from every kid (every agent), gets marked the same strict way, every time.

## The things to hunt
1. **Agent says "done" with no evidence.** No test output, no screenshot, no checklist means it isn't done.
2. **Missed or misread requirements.** Rewrite the original task as a checklist and tick each line against the actual code.
3. **Scope creep in the diff (the list of changes).** Files changed that have nothing to do with the task.
4. **Surprise new dependencies** added to `package.json` / `requirements.txt`.
5. **Accidental deletions.** Large removed blocks, deleted files, removed checks or error handling.
6. **Skipped checks.** A test or build the agent "couldn't run" and never mentioned. Make it say so out loud.
7. **"Builds fine, looks broken."** For anything on screen: load it in a browser, try it on mobile width, click the button, trigger the error message.
8. **Self-grading.** The builder agent is not allowed to be the final judge. Use a separate auditor.
9. **Endless fix loops.** Cap at 3 failed attempts, then escalate to a human.
