# Your Agent Is Not Stupid - TRW AI-Automation daily (author name not shown in the post) (notes)

## The one idea
**When an AI agent fails, the problem is usually not the model's brain but what it gets handed: fix the handoffs, the shared memory and the loops (the "architecture") before you buy a bigger model or write a longer prompt.**

## Pointers
- The usual reflex when an agent fails: **upgrade to the biggest model** or **add another page of instructions**. Often that is the wrong fix.
- The speaker says **Anthropic cut the Claude Code system prompt** (the hidden standing instructions the model reads first) **by about 80%** for its newest models, because the long prompt was **over-constraining** them - old examples and rigid rules were boxing in models that now have better judgment.
- What they did instead: **more relevant context, fewer examples, fewer hard rules**.
- This is **not** "delete 80% of every prompt". It means **prompt length is not a substitute for good architecture** (how the system is wired together).
- A study of AI agents doing **cloud root-cause analysis** (finding why a server system broke) found the **same big failures kept happening** even with **stronger models and better prompts**.
- What actually helped: **better communication between agents**. Think of the system as a **graph** (boxes connected by arrows) **with loops**.
- The classic failure: Agent A investigates, then passes a **vague summary** to Agent B - **no full tool results, no errors, no evidence, no list of paths already tried, no note of what is still uncertain**. Agent B now works on an **incomplete version of reality**.
- A smarter model on top of a bad handoff = **hiring a genius employee but refusing to give them the project files**.
- **Before changing the LLM, inspect the architecture.** Ask:
  - What exactly is **transferred at each handoff**?
  - Can the agent **see what has already been checked**?
  - Are **tool outputs, errors and decisions stored in shared state** (a common memory every step can read)?
  - Does the graph allow an **alternative path when the first investigation fails**?
  - Is the context **useful**, or **full of garbage** - hundreds of old instructions?
- Today's models are **already good enough** to build very capable systems, and the strongest models may become **more restricted, rate-limited and expensive**. Getting more out of cheaper models is a real edge.
- Where the gains really are: **graph engineering, loops, system logic, how agents use tools, how they talk, what they pass between steps**.
- A massive prompt is **most likely not the fix** - it can even **become part of the problem**.

## Explained like you're 15
Picture a relay race. Each runner is an AI agent, and the baton is the information passed from one to the next. When your team keeps losing, the lazy answer is "get a faster runner" (a bigger model) or "shout more instructions at the runners before the race" (a longer prompt). But if you watch the race closely, the real problem is the baton: runner one keeps dropping it, or hands over an empty tube instead of the real baton.

That is what a vague summary between agents is. Agent one did the work - it searched, ran tools, hit errors, ruled things out - and then hands over "looks fine, probably X". All the real stuff (the evidence, the errors, the "I already checked this", the "I'm not sure about that") is left on the track. Runner two, however fast, is now running with nothing in their hand. A world-champion sprinter with an empty tube still loses.

Shouting more rules before the race does not help either. If the coach gives a 20-page rulebook ("always lean left on bend two, never look back"), a good runner gets slower because they are busy obeying rules that do not fit this race. That is the "80% shorter prompt" point: give runners the info they need, not a pile of old rules.

So the fix is to design the handover: decide exactly what goes in the baton (results, errors, evidence, what was tried, what is uncertain), keep a team whiteboard everyone can read (shared state), and have a plan B lane if the first route is blocked (a loop or alternative path). Only after that, if you still lose, think about a faster runner.

## The things to hunt
1. **Vague handoffs** - any step that passes only a short summary instead of the raw tool results, errors and evidence.
2. **No "already checked" list** - the next agent cannot see which paths were tried, so it repeats them or misses gaps.
3. **Hidden uncertainty** - a step states a guess as a fact because there is no field for "not sure about".
4. **Missing shared state** - tool outputs, errors and decisions live only inside one agent's chat and are lost after it.
5. **No plan B path** - when the first investigation fails, the graph just ends or returns a weak answer instead of looping or branching.
6. **Bloated prompts** - long lists of old rules and examples written for weaker models; cut what is not relevant context.
7. **Reaching for a bigger model first** - make "inspect the handoffs" the mandatory step before any model upgrade.
