# Data Reliability - TRW AI-Automation Guidance Professor (notes)

## The one idea
**You can't prompt your way to clean data. Treat every AI reply as broken until code proves it isn't: make the API enforce a JSON schema, and put a cleaner/checker between the AI and anything that uses its output.**

## Pointers
- The setup: an automation turns messy text into fields (name, email, summary). Later steps need those fields in a **fixed, predictable format**, usually **JSON** (a text format for data, like `{"name": "Sam"}`).
- The trap: you write "Return ONLY raw JSON, no markdown, no chatter" in the prompt, run **5 tests**, they all pass, and you ship it.
- In real traffic it breaks:
  - a user types text with **unescaped double quotes** (a `"` inside a value that isn't marked with a `\`, which ends the string early),
  - the **model provider ships a small update**, and the model starts adding "Here's the JSON data you requested" or wraps everything in **markdown backticks** (```` ```json ````).
- Then `JSON.parse` (the code that turns JSON text into usable data) throws a **fatal syntax error**. The pipeline stops, **data is lost**, and the user sees a broken loading screen.
- Normal software is **binary** (all or nothing) about format. One missing `}` and it crashes. It never treats something as "close enough".
- **LLMs are token predictors, not compilers.** They guess the next word piece. They don't check whether the syntax is valid, so over thousands of runs **variance wins**. It's like asking a person to type a 500-line spreadsheet with zero typos.
- ALL CAPS, threats ("or puppies die"), and repeating "JSON ONLY" are a **soft fix for a hard engineering problem**.
- **Defense 1: schema enforcement.** Send a strict **JSON schema** (a blueprint of the exact fields and types) *with* the API request, using features like **structured outputs** or **tool calling** from OpenAI, Anthropic, Voiceflow and others. The API limits which tokens the model can pick, so it **physically can't** add extra text or break the structure, and quotes get escaped properly. **Use it by default on every extraction step.**
- **Defense 2: string cleaners.** If your platform or open-source model can't enforce a schema, put a **small code step right after the AI node**. It **expects** backticks and chatter, strips them off, and keeps only what's between the brackets *before* anything tries to parse it.
- Mindset: **assume every AI string is toxic and malformed until it passes an infrastructure-level filter** (a code check, not a prompt).

## Explained like you're 15
Imagine you run a school cafeteria, and a robot cook makes the sandwiches. A machine after the cook slices each sandwich and boxes it, but it only works if the sandwich is exactly bread-filling-bread. If the cook drops a napkin on top or puts it on a plate, the machine jams and lunch stops for everyone.

Telling the cook "PLEASE, NO NAPKINS, EVER" works most days. The cook isn't a machine, though, so some day it'll add a napkin anyway, maybe because a kid ordered something odd or the cook got a software update. Shouting louder won't fix it. That's prompting.

There are two real fixes. First, give the cook a **mould** shaped like a sandwich so it can't put anything else in the box (that's **schema enforcement**). Second, put a **checker** in front of the slicing machine who takes off any napkin or plate, and sends the sandwich back if it's still wrong (that's the **string cleaner and validator**). The mould stops most problems. The checker catches the rest, like a sandwich that was only half made because the cook ran out of time.

The machine never jams again, because nothing reaches it unless it's been checked. It doesn't matter how well the cook behaves on a given day.

## The things to hunt
1. Every place in your workflows where an AI output goes **straight into `JSON.parse`, a Set node, or a database** with no step in between.
2. Prompts that use **"ONLY JSON", caps, or threats** to control format. Replace them with a real schema (structured outputs, or a tool call with `strict: true`).
3. AI nodes where your provider **supports structured outputs but you aren't using them**.
4. Missing **cleaner steps** after models that can't enforce schemas (local or open-source models, basic AI nodes). Strip ```` ``` ```` fences and isolate the `{...}`.
5. Parsing alone isn't enough. **Check the shape** too: right fields, right types, right counts (e.g. exactly 4 quiz options).
6. Failures that **disappear silently**. A bad reply should take a clear "rejected" path and never save half-broken data.
7. Testing only **5 happy cases**. Test with quotes, emojis, very long input, cut-off replies, and "Sure! Here you go" replies.
