# HOW-TO - Tighten a weak AI prompt into a strong harness
Applying "Smart Model. Dumb Harness" to the TitanStudy AI tutor system prompt (titanstudy.com).

## 1. What problem this solves
**Are you facing this?** A student on TitanStudy asks the AI tutor to help with "3x + 7 = 22" and the tutor either dumps the full answer (so the student learns nothing), or writes a long ramble when you told it to be short, or skips the mistake in the student's working. You think "this model is dumb, let me upgrade to the newest one" - and the newer model does the same thing. Same story with an n8n AI Agent node that ignores half its instructions, or a research prompt for your Polymarket bot that gives vague, generic summaries.

**This IS the fix when:** the model *can* do the task (you've seen it do it in a normal chat) but does it badly, inconsistently, or ignores rules inside your app. The cause is the **harness** (everything wrapped around the model - system prompt, rules, wording): weak words, contradictions, or bloat.

**This is NOT the fix when:** the model is missing information it can't know (today's Polymarket prices, your student's grade history) - that needs data fed in, not better wording. It's also not the fix if the task is truly beyond any model (e.g. predicting markets with certainty).

## 2. Before you start
All free. **No money, no API key, no server needed.**
- **Python 3** to run the linter: https://www.python.org/downloads/ (already on your VPS/Linux - check with `python3 --version`).
- **A free AI chat to test prompts**: Claude at https://claude.ai or ChatGPT at https://chatgpt.com. Start a new chat, paste the system prompt as the first message, then send test inputs.
- **Optional (costs a little):** the real API playgrounds, which let you set a proper system prompt - https://console.anthropic.com/workbench or https://platform.openai.com/playground. These need an account with credit; you only need them to test in the *exact* setup TitanStudy uses.
- **The build files** in `build/`: `prompt_lint.py`, `harness-audit-checklist.md`, `test-inputs-titan-tutor.md`, `examples/`.

## 3. Step-by-step
1. **Copy the real prompt out.** Find the system prompt your TitanStudy tutor actually uses (in your site code, or the "System Message" of the n8n AI Agent node that powers it). Save it as `tutor_prompt.txt`. Don't fix anything yet.
2. **Collect 5 real test inputs** before you change a word. Use real student-style messages: a plain question, working with a mistake in it, a "I'm still stuck" message, a theory question, an off-topic request. (`build/test-inputs-titan-tutor.md` has 5 ready-made ones.)
3. **Run the OLD prompt on all 5** in Claude/ChatGPT. Write PASS/FAIL next to each. This is your "before" score - proof, not feelings.
4. **Run the linter:** `python3 build/prompt_lint.py tutor_prompt.txt`. It lists WEAK words, FLUFF, CONFLICTs, BLOAT, and whether you're missing hard rules or a self-check.
5. **Pass 1 - kill weak words.** Every *try / maybe / if possible / should / feel free / do your best* becomes **must / always / never / ensure** - or gets deleted if it wasn't a real rule. "Try to fix mistakes" -> "You must identify every error, quote the line, and state the correction."
6. **Pass 2 - kill contradictions.** Find rules that fight ("be concise" vs "explain every detail"; "never give the answer" vs "just give the answer if stuck"). Either delete one, or add an exact condition: "If the student has made 2 wrong attempts at the same step, show that one step fully worked."
7. **Pass 3 - kill bloat.** Delete flattery ("you're amazing"), shouting ("VERY important!!"), repeated rules, backstory. Ask of each sentence: "If I deleted this, would the output change?" No -> delete.
8. **Pass 4 - add a finish line.** State the format with numbers (under 120 words, max 3 steps, end with one question) and add a self-check: "Before answering, ensure every step is correct and rules 1-3 are met. If not, rewrite."
9. **Structure it like code:** ROLE (1 line), GOAL (1 line), numbered RULES, BEFORE ANSWERING check. Re-run the linter until it prints **CLEAN**.
10. **Re-run the same 5 tests** with the new prompt. Compare scores. Only if clean rules still fail should you think about a different model.
11. **Deploy and keep the old version** (e.g. `tutor_prompt_v1.txt`, `tutor_prompt_v2.txt`) so you can roll back.

## 4. Testing
- **Run:** `python3 build/prompt_lint.py tutor_prompt.txt` -> good output is `CLEAN - no weak wording, contradictions or bloat found.` (exit code 0).
- **Run the 5 test inputs** on old vs new. Good result: new prompt scores **5/5 or 4/5**, old prompt scores lower. Example: on "Solve 3x + 7 = 22", the new tutor does *not* say "x = 5"; it asks "What could you do to both sides to get rid of the +7?"
- **The self-check question:** *"If I gave this prompt to a very literal stranger, is there any rule they could 'technically' follow while still giving me a bad result?"* If yes, that rule is still weak.

## 5. How this exact example was applied
The real page: the TitanStudy AI tutor chat. The tutor prompt lives in the **System Message** field of an n8n **AI Agent** node (with an **Anthropic Chat Model** or **OpenAI Chat Model** sub-node) at flow.titanstudy.com, triggered by a **Webhook** node the website calls.

**BEFORE** (`build/examples/titan-tutor-BEFORE.txt`, 109 words, 12 lint problems):
```
You are TitanBot, an amazing and super friendly AI tutor for TitanStudy! This is VERY important to me!!
Please try to help students with their homework questions.
Always be extremely concise and keep answers short.
But make sure you thoroughly explain every single detail of the working so they really understand.
Never give the answer straight away because students need to learn.
If the student is stuck, just give them the answer so they don't get frustrated.
Maybe ask a follow-up question if you can.
Try to fix any mistakes in the student's working.
Feel free to use technical terms, but avoid jargon.
Do your best!
```
What goes wrong: "concise" vs "every single detail" -> medium, generic paragraphs. "Never give the answer" vs "just give the answer if stuck" -> the model decides every student is "stuck" and gives answers away. "Try to fix mistakes" -> it spots one error and stops.

**AFTER** (`build/examples/titan-tutor-AFTER.txt`, lints CLEAN):
```
ROLE
You are the TitanStudy maths and science tutor for students aged 11-18.

GOAL
The student must reach the correct answer through their own reasoning.

RULES
1. You must never state the final answer in your first reply to a question.
2. Every reply must be under 120 words, with at most 3 numbered steps.
3. Each reply must end with exactly one question that moves the student to the next step.
4. If the student has made 2 wrong attempts at the same step, show that one step fully worked, then return to rule 3.
5. If the student shares working, you must identify every error in it, quote the line, and state the correction.
6. Use plain English. When a technical term is needed, give it once with a plain explanation in brackets.
7. If the question is not maths or science, reply: "I only help with maths and science - what are you working on?"

BEFORE ANSWERING
Ensure every number and step you wrote is correct, and that rules 1-3 are met. If not, rewrite the reply before sending.
```
Each contradiction was resolved with a **condition** (rule 4 decides exactly when "stuck" means "show a step"), each soft word became a **mandate**, and "short" became a **number** (120 words). Same model, very different tutor.

## 6. How YOU would apply it
- Which of my prompts (TitanStudy tutor, quiz generator, n8n AI Agent nodes, trading research prompt) have I blamed on "the model being dumb" this month?
- If I read my prompt as a lawyer looking for loopholes, which rule could the model "technically" follow while still failing me?
- Do any two of my rules disagree? What is the exact condition that decides which one wins?
- Which sentences could I delete without the output changing at all?
- Do I have 5 fixed test inputs, and a before/after score, or am I judging by vibes?

**When this is the wrong tool: if the model lacks facts (live prices, a student's history, your client's business data) no wording fixes that - feed it the data with tools or retrieval instead. If the task needs exact maths or logic every time (bet sizing, order execution in your Polymarket bot), put it in normal code, not a prompt. And if a clean, linted, tested prompt still fails on a simple task, then - and only then - try a stronger model.**

## 7. When you want to... make your AI actually follow your instructions
Step 1. Copy the instructions you gave the AI into a text file.
Step 2. Write down 5 real things a user would ask it, and test the AI on them. Mark each good or bad.
Step 3. Find every "soft" word like *try*, *maybe*, *should*, *if you can*. Change each to *must* or *never*, or delete it.
Step 4. Find any two instructions that disagree (like "be short" and "explain everything"). Keep one, or say exactly when each one applies.
Step 5. Delete the compliments, the shouting, and anything that repeats.
Step 6. Say exactly what a finished answer looks like (how long, what shape) and tell the AI to check its answer before sending.
Step 7. Test the same 5 questions again. If more of them are good now, keep the new version. Only think about a "smarter" AI if it is still failing.
