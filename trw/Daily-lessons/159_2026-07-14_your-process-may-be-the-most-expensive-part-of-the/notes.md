# Your Process May Be the Most Expensive Part Of The Model - IIIIIIIIIII (notes)

*(Transcript note: the auto-transcript writes "cloud code" for **Claude Code**, "codecation" for **coding agent**, and "clod.md" for **CLAUDE.md**. These notes use the correct names.)*

## The one idea
**Swapping your coding AI every time a new one goes viral won't fix bad results. The thing you actually need to fix is your process: how you instruct it, what context you give it, which model you pick for each job, and how you check its work.**

## Pointers
- **The Codex vs Claude Code debate:** people say Codex is slower but more deliberate (more often usable in **one pass**), while Claude Code is faster and more interactive but needs more **supervision and correction**. That's handy to know when you pick your **first** subscription. It's not a reason to keep switching.
- **Subscription-hopping trap:** new model drops, a benchmark or flashy demo goes around, you feel behind, you cancel and switch. Then it happens again, and your results never get better.
- **The real cost is usually the process:** even the strongest coding agent turns out bad work when the **instructions are vague** and the **project context is missing**.
- **Vague vs specific:** "build an auth system" is vague. A specific version names the **auth provider**, **how users are stored**, which **roles** exist, which **pages need protection**, and **what happens when someone lacks permission**.
- **Give context:** point it at the **relevant files** and the **database structure**, plus **an existing example** of a similar feature in the project to copy the pattern from.
- **Say what it must NOT change**, and describe **what a successful result looks like** (the "done" picture).
- **Project rules file:** keep an **AGENTS.md** (Codex) or **CLAUDE.md** (Claude Code) with project rules, **architecture** (how the parts fit together), **naming conventions** and dev standards. The agent reads it at the **start of every thread**, so you stop re-explaining the project.
- **Match model size to the task:** cheap or fast models handle text changes, renaming a component, or a simple form. Save the **strongest reasoning model** for **architecture, complex debugging, database changes, user permissions, payments and security-sensitive logic**.
- That's how you get **more value from one subscription** instead of paying for several and using all of them badly.
- **Always review.** Build a separate **auditor agent** with a **code-review skill**. Its *only* job is to inspect and challenge, never to build.
- Feed the auditor **the original requirements + project context + the final result**. It hunts for **bugs, missed requirements, security risks, unnecessary complexity, and changes that break the existing architecture**.
- **Why a separate agent:** the agent that wrote the code is **biased toward defending its own decisions**. A fresh one gives you a second opinion.
- **Use git branches and pull requests even when working alone:** the agent works on a **branch**, never on **main**. When it's done you open a **pull request** (PR: a page showing every change, old vs new), run the auditor on it, and only then **merge**.
- **The auditor doesn't replace your judgment.** It gives you a **repeatable review system** with no extra platform or subscription.
- **Better comparison questions** than "which one writes faster?":
  - How much of the code **survives review**?
  - How many **requirements were missed**?
  - How much **correction** was needed after the first attempt?
- **The opportunity:** learn to give *one* agent the **right instructions, right context, right skill, and right level of supervision**. The model matters, and the process around it matters **way more**.

## Explained like you're 15
Picture a top-level chef you've hired to cook in your restaurant. Telling them "make dinner" gets you something random. Maybe it's good, but it isn't what your customers ordered. So you fire them and hire a celebrity chef everyone's posting about, give *them* "make dinner" too, and get another random result. The chef was never the problem. The order ticket was.

A good ticket reads: "Table 4, chicken pasta, no nuts (allergy), use the house sauce like the one on the menu photo, don't touch the dessert station, and it's done when it's plated hot in 15 minutes." Then you pin a **kitchen rules sheet** on the wall (where things go, what we call each dish, how we plate). Every new chef reads it at the start of each shift, so you never repeat yourself. That sheet is your CLAUDE.md.

You also don't put your best (and priciest) chef on peeling potatoes. The junior cook peels potatoes and the head chef handles the tricky stuff: the wedding cake, the allergy orders, anything that could make someone sick. In code, the "could make someone sick" jobs are payments, permissions, security and database changes.

Last, before any plate leaves the kitchen, a **separate taster** checks it against the ticket. It isn't the chef who cooked it, because chefs always think their own food is fine. Plates wait on the pass (the branch / pull request) until the taster and you both say yes. You judge your kitchen by how many plates get sent back, not by how fast the chef starts chopping.

## The things to hunt
1. **Switching urges:** are you about to change subscriptions because of a demo or benchmark rather than a measured problem with *your* results?
2. **Vague prompts:** does your request name the provider, the data structure, the roles, the exact pages or files, the failure behaviour, an existing example, the do-not-touch list, and the "done" picture?
3. **Missing rules file:** does each project have a CLAUDE.md / AGENTS.md with architecture, naming and standards, or do you re-explain the project every new chat?
4. **Wrong model size:** are you burning the top reasoning model on renames and copy edits, or (worse) a cheap model on payments, keys or permissions?
5. **Self-review:** is the agent that wrote the code also the one saying "looks good"? Add a separate auditor with the requirements in hand.
6. **Working on main:** is the agent editing your live code directly? Move to branch → PR → audit → merge.
7. **Wrong scorecard:** start tracking code survival after review, missed requirements, and correction rounds per task.
