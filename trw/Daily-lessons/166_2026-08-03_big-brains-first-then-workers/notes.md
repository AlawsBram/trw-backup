# Big Brains First Then Workers - IIIIIIIIIII (notes)

## The one idea
**Use your strongest (most expensive) AI model only to *think* - plan, argue, and write crystal-clear task tickets - then hand each ticket to the cheapest model that can do it.** The big brain is the architect; the smaller models are the builders who never have to guess what you meant.

## Pointers
- **Never start with "go change the files."** Every new feature, bugfix, update or even a small tweak starts with a **planning session**, not a coding session.
- Planning uses a **strong model** (the lesson names Claude Fable 5 or OpenAI GPT-5.6). It is not used to write every line of code - only to **think**.
- In the planning session you: **explain the problem**, **give all the context**, **discuss different approaches**, and **challenge your own first idea**.
- **Don't accept the first answer.** Go back and forth for several prompts and actually read what's on screen.
- A finished plan must cover: **risks**, **dependencies** (things this change relies on), **affected parts of the app**, **edge cases** (weird inputs or situations that break things), and **how the work will be verified**.
- Then the planner writes **GitHub issues** (to-do tickets inside your code repo). Each issue holds:
  - **what** must change and **why**
  - the **expected behaviour** after the change
  - **files or systems** that may be affected
  - **acceptance criteria** (the exact conditions that mean "done")
  - the **checks** that must pass, often as a **checklist**
- Goal: the issue is so clear that **the worker model does not have to guess**.
- The planner also **recommends a model per issue**: Sonnet for straightforward work, Opus for complex work or work needing lots of context (or the OpenAI equivalents).
- Why: **token management** (tokens = the units AI usage is billed and limited by). One model for everything either wastes money or under-powers hard tasks.
- Execution: for **each issue**, open a fresh CLI session (command-line AI coding tool, e.g. Claude Code or Codex CLI) **with the recommended model** and run the issue (the author uses a `/goal` command).
- Each issue gets its **own branch** (a separate copy of the code to work on safely) -> implemented -> **verified** -> merged into **dev** (testing branch).
- Only when **every issue is done and verified** does dev get merged into **main** (the live branch).
- Recap: **big brains brainstorm, plan, write issues, pick models -> workers implement one issue each.**

## Explained like you're 15
Think about building a house. You would not hand a pile of bricks to ten workers and say "make a house." First you pay an **architect** - expensive, smart, slow - to sit with you, argue about where the kitchen goes, spot that the ground floods in winter, and draw proper blueprints. The architect doesn't lay bricks. That would be a waste of a very expensive person.

The architect's blueprints get split into **job cards**: "Plumber: put a sink here, pipe runs along this wall, done when water flows and nothing leaks; inspector checks it." Each card says what, why, where, and how you'll know it's finished. The architect also says who should do each job: a labourer can paint a fence, but the wiring needs a qualified electrician. You don't pay electrician rates for painting.

Then each worker takes **one card**, does it in their own corner of the site so they don't break anyone else's work (that's the branch), and an inspector signs it off before it joins the main build (dev). Only when every card is signed off do the family move in (main goes live).

With AI coding it's the same: the big model is the architect, the GitHub issues are the job cards, the smaller models are the workers. Skip the architect and your workers build a wonky house fast - and you pay to tear it down.

## The things to hunt
1. **Jumping straight to code** - did you tell an agent to "fix it" before any plan existed? Stop and plan first.
2. **Accepting the first plan** - did you push back at least once, ask for alternatives, and ask "what could go wrong?"
3. **Missing plan sections** - check the plan names risks, dependencies, affected files, edge cases and how it will be verified. Any blank = not ready.
4. **Vague tickets** - could a model that has never seen your chat finish the issue without asking a question? If not, rewrite it.
5. **No acceptance criteria or checklist** - every issue needs a clear "done means..." list.
6. **One model for everything** - are you burning the top model on renames and typo fixes, or using a weak model on something risky?
7. **Working straight on main** - every issue gets its own branch, merges to dev, and only a fully verified dev goes to main.
