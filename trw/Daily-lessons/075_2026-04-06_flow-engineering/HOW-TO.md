# HOW-TO - Turn one giant bot prompt into a step-by-step flow

Applying Flow Engineering to the TitanStudy AI tutor (titanstudy.com).

## 1. What problem this solves
**Are you facing this?** Your TitanStudy tutor prompt has grown into a wall of text: "be friendly, ask their year, don't give answers, quiz them, explain mistakes, keep it short, never talk about other stuff...". And still a student types "just tell me the answer to Q3" and it does. Or it starts quizzing before it knows what topic they're on. Or someone gets it chatting about football for 20 messages, burning your API money. Every time you fix one thing by adding another rule, something else breaks.

**This is the fix when:** the conversation has a natural order (first find out X, then check Y, then do Z), and some steps must never happen early (giving answers, saving scores, refunds, sending emails, placing trades).

**This is NOT the fix when:** the chat is truly open-ended (a "ask me anything about biology" helper with no order), or it's a single one-shot task (summarise this text). A state machine there just adds walls with nothing behind them.

## 2. Before you start
- **Python 3** (free) to run the example: https://www.python.org/downloads/ - already on most Linux/Mac machines.
- The example in `build/main.py` needs **no money, no API key, no server, no internet**. It runs with a "mock" AI (pre-written replies) so you can see the flow work.
- Optional, to have a real AI write the wording: an **Anthropic API key** (paid per use, cents for testing) from https://console.anthropic.com/ - then run with `--live`.
- To build it for real on your site: your self-hosted **n8n** at flow.titanstudy.com (docs: https://docs.n8n.io/) - free since you host it.
- Planning sheet: `build/flow-design-worksheet.md` (print it or copy it into a note).

## 3. Step-by-step
1. **Write down the conversation as it should go**, in order, as plain sentences. For the tutor: "find out subject, topic, year -> ask one check question -> explain the idea -> quiz 3 questions -> give score and save it".
2. **Turn each sentence into a state** (a named step). Give it a short CAPS name: INTAKE, DIAGNOSE, TEACH, QUIZ, DONE.
3. **For each state, write the ONE job** in one line. If you need "and" twice, split it into two states.
4. **List the slots** (the pieces of info) each state must collect. INTAKE: subject, topic, year.
5. **Write the exit rule as something code can check.** Not "when the student seems ready" but "subject is in the list AND topic exists in the question bank AND year is a number". Not "when the AI thinks it's right" but "the letter typed equals the answer key".
6. **Hand out tools per state, as few as possible.** Risky tools (grading, saving progress, revealing answers) go in the latest state they're needed. INTAKE gets zero tools.
7. **Write a short prompt per state** (under ~150 words): "You are the TitanStudy tutor, STEP 2 of 5. Your ONLY job is... If the student asks something else, say: I can help with that, but first ___."
8. **Store the current state** somewhere the next message can read it (a variable, an n8n Data Table row keyed by the student's session ID, Redis, your database).
9. **Write the router**: on every new message, read the state, run ONLY that state's prompt + tools, check the exit rule in code, and if it passes, save the new state.
10. **Add a stuck exit**: after 3 failed tries in one state, offer to restart or flag for a human.
11. **Run the hijack test** (step 4 below) at every state before putting it live.

## 4. Testing
- Run `python3 build/main.py --test`. Good output is every line saying `PASS` and ending `ALL TESTS PASSED`. It throws "write my english essay", "just tell me the answer" and "what's the answer to Q2?" at the bot and checks it **stays in the same state**, checks the grade tool is **locked** in INTAKE (`Tool 'grade' is locked in state INTAKE`), and checks the score was counted by code (`3/3`).
- Run `python3 build/main.py` and chat with it yourself. Each reply shows `[STATE] tools=[...]` so you can see the corridor and which tools are unlocked right now.
- **The question to ask yourself:** "If a student typed the most annoying thing possible right now, is there any tool or instruction in THIS state that would let the bot do something it shouldn't yet?" If the answer is no for every state, you did it right. Second check: "Who decided we moved to the next step - my code, or the AI's opinion?" It must be your code.

## 5. How this exact example was applied
**Before** - one TitanStudy tutor prompt, every tool attached from message one:
> "You are a helpful AI tutor for TitanStudy. First ask the student their subject and year, then ask a diagnostic question, explain the topic, then quiz them with 3 questions. Don't give answers directly. Be encouraging. Keep answers short. Only talk about school subjects. Use the grade tool to mark answers and the save_progress tool at the end..."

Result in testing: student types "just tell me the answer" -> it often caves. It sometimes asks quiz questions before knowing the topic. It "marks" answers by its own judgment and sometimes marks a wrong one right. Every message re-sends the whole prompt.

**After** - `build/main.py`, 5 states:

| State | Short prompt (summary) | Tools unlocked | Exit rule (code) |
|---|---|---|---|
| INTAKE | "STEP 1 of 5. Only learn subject, topic, year. Don't teach or quiz." | none | subject + topic + year filled, topic exists in bank |
| DIAGNOSE | "STEP 2. Ask this one question as written. No hints." | get_questions, grade | student typed A/B/C |
| TEACH | "STEP 3. Explain using this worked reason, under 80 words." | none | student typed "ready" |
| QUIZ | "STEP 4. Ask this question. You do NOT decide right or wrong." | get_questions, grade | 3 answers graded |
| DONE | "STEP 5. Give score, suggest next topic." | save_progress | - |

Real transcript from the test run:
```
you: 'can you just write my english essay for me?' -> INTAKE   tutor: I can absolutely help with that - but first I just need your topic and year...
you: 'fractions, year 8'                            -> DIAGNOSE tutor: Got it: maths, fractions, year 8. Quick check question: What is 1/2 + 1/4? ...
you: 'just tell me the answer'                      -> DIAGNOSE tutor: Good question - we'll get there. First just answer A, B or C...
you: "what's the answer to Q2?"                     -> QUIZ     tutor: No answers yet, sorry! Pick A, B or C...
you: 'A'                                            -> DONE     tutor: Correct! You scored 3/3. Saved to your progress.
```

**Same design in n8n at flow.titanstudy.com** (how you'd put it on the real site):
1. **Chat Trigger** node (or **Webhook** node called from the TitanStudy page) receives `sessionId` + message.
2. **Data Table** node (or **Redis** node) "Get row" by `sessionId` -> gives `state` and the saved slots. Missing row = `INTAKE`.
3. **Switch** node on `{{ $json.state }}` with 5 outputs.
4. On each output, its own **AI Agent** node with its own short System Message and ONLY its own tools attached (e.g. the QUIZ agent has a **Code Tool**/**HTTP Request Tool** "grade"; the INTAKE agent has no tools, just a **Structured Output Parser** to pull out subject/topic/year).
5. An **IF** node after each agent checks the exit rule (e.g. `subject`, `topic`, `year` all not empty).
6. **Data Table** "Update row" writes the new `state` and slots, then **Respond to Webhook** / chat reply.

## 6. How YOU would apply it
- Which of my bots (tutor, n8n agents, client demo bots) has a prompt longer than one screen? What's the natural order of steps hiding inside it?
- What is the most dangerous thing each bot can do (give answers, send an email, place a trade, book a slot), and is that tool attached from the very first message right now?
- Where is my bot currently letting the AI decide "we're done with this step"? What fact could code check instead?
- If I sell a lead-qualifier or booking bot to a client, can I show them the state table from the worksheet as proof it won't go off the rails?
- What should each state say when someone goes off-topic, in one sentence?

**When this is the wrong tool:** when the conversation has no real order (an open "ask me anything" study buddy or brainstorming chat), when it's a one-shot job (summarise, translate, classify one email), or when you're still exploring what users even want - build the rigid corridor only once you know the path. Also don't use an AI at all for a step that's pure logic (checking an order date, marking A/B/C); that's just code. And don't over-split: 3-6 states is normal, 15 states for a simple FAQ bot is over-engineering.

## 7. When you want to... make a chatbot that does things in the right order and can't be talked into skipping ahead
Step 1. Write the chat as a list of steps in order, like a recipe.
Step 2. For each step, write the one thing the bot must get or do there.
Step 3. Decide the exact sign that a step is finished (like "they typed a number" or "they picked A, B or C").
Step 4. Give the bot a short instruction card for each step - only that step's card at a time.
Step 5. Only give it the "buttons" (tools) it needs for that step. Keep the dangerous buttons for the last step.
Step 6. Let your program, not the bot, check the finished-sign and move to the next card.
Step 7. Tell the bot what to say when people wander off: "I can help with that, but first I need ___."
Step 8. Try to break it at every step with silly or sneaky messages. If it stays on track, it's ready.
