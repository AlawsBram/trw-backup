# Multi-Agent Mirage - Guidance Professor, TRW AI-Automation campus (posted by IIIIIIIIIII) (notes)

## The one idea
**A web of AI agents passing work to each other looks impressive, but each step's mistakes multiply, so the whole chain becomes unreliable, slow and expensive.** **Code and fixed logic should decide the path, and AI should only do the small parts that need language: "the AI is the train, never the track."**

## Pointers
- **The mirage:** demos of 4-5 **autonomous agents** (AI models that decide what to do next by themselves) linked in a web: researcher → analyst → manager → writer. It looks like a "digital department", but given to a real client it is a **ticking financial and operational time bomb**.
- **LLMs are probabilistic** (they guess the most likely answer and are never 100% right). Even the best models fail sometimes.
- **Errors compound** (multiply): 4 agents at 90% each = 0.9 × 0.9 × 0.9 × 0.9 ≈ **65.6%**. More than **1 run in 3** comes out broken, made up (a **hallucination**) or in the wrong format.
- **Loops make it worse:** when "Agent 3 tells Agent 2 to try again", success drops "off a cliff". It becomes a coin flip.
- **Context bloat** (the text an AI is fed keeps growing): agents don't summarise. They pass whole **context windows** (everything the model is reading) to each other. 2,000 tokens + 1,500 of feedback = 3,500, and it keeps growing every turn. (A **token** is roughly ¾ of a word, and you pay per token.)
- **Problem 1, the budget spiral:** a run that should cost a fraction of a cent racks up a big bill because agents argue in a loop (for example over formatting).
- **Problem 2, the "4-second attention wall":** users expect a reply in about 4 seconds. Agent loops take **30-60 seconds**. The user thinks it froze and leaves.
- **The fix is a deterministic pipeline** (deterministic = same input → same path every time). Break the job into **micro-steps** and **validate every AI output before the next step is allowed to run**.
- **Step 1, force structured outputs:** an AI never passes chatty text to the next step. It outputs **strict JSON** (a fixed list of labelled fields like `{"subject":"maths"}`).
- **Step 2, use non-AI conditional logic:** route with IF/Switch nodes and variable checks. Check data with **string matching, regex** (text-pattern rules) **or database lookups**, **not an "auditor agent" guessing**.
- **Step 3, isolate context windows:** pass the next AI **only the JSON fields it needs**, not earlier agents' conversation. This gives low cost, flat **latency** (waiting time), and a model that isn't distracted by its own old output.
- **Golden rule of scale:** if an **if-else, a JavaScript Code block or a filter** can do it, **never use AI for it**. Save AI for **reading messy text, interpreting it, and writing/synthesising**.
- **The goal** is an **ironclad engine** that behaves the same every single time, not a complicated-looking AI playground. Clean the canvas, cut the loops, protect your **margins** (profit per job).

## Explained like you're 15
Picture a school group project passed between four friends by text message. Friend 1 reads the task, Friend 2 does the research, Friend 3 "checks" it, Friend 4 writes it up. Each friend is pretty good and gets their bit right 9 times out of 10. That sounds fine, but the project only comes out right if *all four* get their bit right. Multiply it out and the project is right only about 2 times in 3. One bad link spoils everything after it.

Now it gets worse. Instead of sending a short summary, each friend forwards the *entire* group chat to the next. Friend 3 doesn't like something and sends it back to Friend 2 with a long rant, and they argue. The chat gets longer and longer, everyone is paying for phone data, and the teacher has been waiting an hour. That is an agent loop: big token bills, and a user staring at a loading spinner for 60 seconds before giving up.

The smart version is a **worksheet with boxes**. The teacher (code) decides the order. Friend 1 fills in exactly three boxes: subject, topic, level. Before anyone else starts, the teacher checks those boxes with simple rules: "is the subject one of the six allowed words? is the box empty?" Friend 2 only gets those three boxes, not the whole chat, and writes the answer. Nobody sends work back and forth, and nobody's job is "guess if the others were right", because the teacher's rule sheet does that.

So the friends (the AI) still do the clever writing, but the worksheet and the teacher (code) set the path. Anything a rule can check, like counting words or checking a list, the teacher does in a split second for free. That's the lesson: AI is the train, code is the track.

## The things to hunt
1. **Chains of AI steps:** count how many AI calls run one after another, multiply their success rates, and cut or gate any chain that lands under about 80%.
2. **Agent-to-agent loops** ("reviewer sends it back to writer"): replace them with one AI call plus a code check plus a fallback message.
3. **"Auditor/manager" agents:** any AI whose job is judging another AI's output or picking the next step. Swap it for a Code/IF/Switch node.
4. **Free-text handoffs:** any AI output that feeds the next node without being strict JSON checked by `JSON.parse` and allowed-value lists.
5. **Fat context:** any node passing `{{ $json }}`, full chat history or a previous model's whole reply instead of only the needed fields.
6. **Slow or expensive runs:** check the n8n Executions tab for runs over ~4 seconds or with token counts far above normal.
7. **AI doing a code job:** routing, maths, date checks, "is it empty", keyword matching. If a rule can do it, delete the AI.
