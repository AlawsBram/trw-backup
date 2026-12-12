# Smart Model. Dumb Harness - TRW AI-Automation Guidance Professor (notes)

## The one idea
**When a top AI model gives you garbage, the model is almost never the problem - your harness (everything you wrap around the model: system prompt, rules, constraints, wording) is.** Write prompts like code: precise, short, and with zero contradictions, and the "stupid" model turns into a powerhouse.

## Pointers
- Scenario: you plug the newest model (GPT-5.5, Claude Opus) into your app, the first test is **garbage**, and you blame the model ("it's nerfed", "it got lazy"). **Wrong diagnosis.**
- **Harness** = everything around the raw intelligence: the **system prompt** (the hidden instructions the model reads before every user message), your **constraints**, and the **exact phrasing of your rules**.
- **A bad harness makes a world-class model look like a confused intern.** Smartness of the model can't rescue bad instructions.
- **Micro-wording matters.** LLMs (large language models - the AI behind ChatGPT/Claude) read instructions **literally**.
  - Weak: *"Try to fix any issues in the text."* -> the model makes a quick, half-hearted pass, misses errors, and stops. It technically **tried**.
  - Strong: *"Ensure all errors are strictly corrected before finishing."* -> a **mandate**, not a suggestion. It pushes the model to reason deeper.
- **Weak words to kill:** *try, maybe, if possible, should, could, feel free, kind of*. They read as optional.
- **The bloat problem:** more words does **not** mean a better prompt. A **3,000-word** prompt full of **emotional language** and **contradictions** confuses the model.
- **Contradictions paralyse the model.** "Always be extremely concise" + "thoroughly explain every detail" -> it can't satisfy both, so it **averages** them into a **boring, generic paragraph** that solves nothing.
- Analogy from the lesson: **a Ferrari with a flat tire** - then complaining it's slow.
- **Intelligence comes from the harness you build, not just the API key** (API key = the password that lets your app use the model) you rent.
- **Treat system prompts like actual code:** **clean, precise, no conflicting logic.**
- **Don't tell the model what it *should* do; give it absolute, unbreakable rules about what it *must* do.**
- **A world-class tool needs a world-class operator.** Stop blaming the model; tighten the harness.
- Honest note: the lesson is short (~2.5 minutes, ~500 words). It gives the principle and two examples, not a full method - the method in HOW-TO.md fills that gap.

## Explained like you're 15
Imagine you hire the best chef in the country for your birthday party. But the note you leave in the kitchen says: "Try to make some food if you get time. Keep it really simple, but also make it a fancy five-course meal. Oh, and I love you, you're amazing, please do your best!!!" You come home and there are sandwiches. The chef isn't bad. Your note was bad. The chef is the **model**; the note is the **harness**.

The word "try" told the chef that making food was optional, so they did the minimum - and technically, they did what you asked. If the note had said "Cook a three-course dinner for 8 people, ready by 7pm, no nuts," you'd get exactly that. AI reads your note even more literally than the chef does. Every soft word ("try", "maybe", "should") is permission to do less.

Then there's the "simple but also fancy five-course" part. Those two orders fight each other. The chef can't do both, so they make something in the middle that is neither simple nor fancy - just meh. That's what an AI does with contradictions: it averages them into a generic answer. And the three paragraphs of "you're amazing, do your best" don't help; they're just more paper to read before finding the actual job.

So the fix isn't hiring a more expensive chef (a newer model). It's writing a better note: short, clear, one job, firm rules, nothing that contradicts anything else. Write the note like a programmer writes code - every line has a reason, and no two lines disagree.

## The things to hunt
1. **Weak verbs** in your prompts: *try, attempt, maybe, if possible, should, could, feel free, ideally*. Replace with *must, always, never, ensure, before finishing*.
2. **Contradictions**: any pair of rules that pull opposite ways (short vs. detailed, friendly vs. strict, "never give the answer" vs. "always help fully"). Pick one, or say exactly *when* each applies.
3. **Bloat**: sentences that don't change the output - flattery, emotional pleading ("this is VERY important to me!!!"), repeated rules, backstory. Delete them.
4. **Vague goals**: "make it good", "be helpful". Replace with a checkable finish line (length, format, what must be included).
5. **Blaming the model first**: before switching to a "smarter" model, re-read your harness and fix it. Only swap the model after the harness is clean and it still fails.
6. **No "done" check**: does the prompt tell the model how to know it has finished (e.g. "before answering, verify every step of the working is correct")?
