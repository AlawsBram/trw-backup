# Latency Trap (TTFT) - TRW Guidance Professor (notes)

## The one idea
**A smart AI system that makes people wait is a broken AI system: users give up after about 4 seconds, so you must design for speed - the first word on screen fast - not just for brains.**
**Use small fast models for small jobs, run independent steps at the same time, and stream the answer so the user sees it moving in under half a second.**

## Pointers
- **The trap:** you build a "masterpiece" chain of 5 agents (classify intent -> search the database -> write a draft -> critique it against guidelines -> finalise). It looks genius in your terminal but takes **45 seconds** in real use.
- **Human attention is unforgiving:** a user waits about **4 seconds** before deciding the app is broken and closes the tab. A perfect answer nobody stays to read is worth zero.
- **"Science fair project, not a business operation"** - impressive to build, useless to customers.
- **Fatal mistake 1 - synchronous chaining** (each step waits for the one before to fully finish). Every step's waiting time **adds up**.
- **Fatal mistake 2 - symmetric compute** (using the same huge, slow flagship model, e.g. a Claude Sonnet or GPT top model, for *every* step). Asking a giant model to sort "billing vs tech support" is like **hiring a brain surgeon to sort your mail**.
- **The metric that matters: TTFT - Time To First Token** (how long until the very first word of the answer appears). Target: the user sees the system **moving within 400 milliseconds** (0.4 s).
- **Fix 1 - micro-model routing:** a tiny, fast model (around **8 billion parameters**, run on fast hardware like **Groq**) reads the message and returns a small **JSON routing tag** (a label like `{"route":"billing"}`) in about **50 ms**.
- **Fix 2 - parallel execution:** if two steps don't depend on each other (e.g. vector-database search *and* pulling account history from the CRM), fire both **at the same time** (asynchronously). Wait time roughly halves.
- **Fix 3 - optimistic UI + streaming:** don't hide work behind a spinner. **Stream** tokens (send each word to the screen the moment it's made) so the user reads sentence 1 while the AI writes sentence 3.
- **Asymmetric compute:** small model for easy jobs, big model only for the hard writing step.
- **Slogan:** *"Intelligence delayed is intelligence denied."* Strip dead weight, stop bloated sequential chains.
- Transcript note: the auto-transcript garbles names ("AJA" = Agent A, B, C...; "Cloud 4.5 Sonic" = Claude Sonnet 4.5; "Grox OPU" = Groq LPU chips; "A-billion" = 8-billion). The ideas are clear despite this.

## Explained like you're 15
Picture a takeaway restaurant. You order at the counter. The slow restaurant does it like this: the head chef personally reads your order to decide if it's pizza or pasta, then walks to the fridge, comes back, then goes to the store room, comes back, cooks the whole meal, tastes it, re-plates it - and only then does anyone even speak to you. You've stood there in silence for 45 minutes. You walk out, even if the food would have been amazing.

The fast restaurant does three things differently. First, a cashier (not the head chef) reads your order and shouts "PASTA!" in one second - that's **micro-model routing**: a cheap, quick helper does the easy sorting, and the expensive chef saves their skill for cooking. Second, one helper grabs ingredients from the fridge *while* another grabs them from the store room at the same time - that's **parallel execution**. Two trips at once instead of one after the other.

Third, the moment cooking starts, they bring you garlic bread and say "your pasta's coming". You're eating while the main dish is still on the stove - that's **streaming**. Food (words) reaching you as it's made instead of all at the end. The meal takes about the same skill, but you never feel ignored, so you stay.

**TTFT** is simply "how long until the first garlic bread hits your table". The lesson says: get that under half a second, or customers leave before they ever taste your cooking.

## The things to hunt
1. **Total wait time** of every user-facing AI flow - time it end to end. Anything over **4 seconds** with a blank screen is a bug.
2. **TTFT** - time from "user hits send" to "first word appears". Aim for **under 400 ms**, or at least instant visible movement.
3. **Chains where every step waits for the last** - list each step and ask "does this really need the previous step's result?" If not, run them in parallel.
4. **Big flagship models doing tiny jobs** (classifying, routing, yes/no checks, extracting a field). Swap them for a small fast model.
5. **Spinners and "please wait" screens** hiding the answer - replace with streaming text or instant status messages.
6. **Extra agents that add little** (e.g. a critique pass that rarely changes anything) - cut them or move them out of the user's waiting path.
