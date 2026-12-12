# HOW-TO - Clean your agent's context before you blame the model
Applying "Your Agent Might Be Fine. Its Context Is the Problem." to the TitanStudy AI tutor (the n8n agent behind titanstudy.com's tutor chat).

## 1. What problem this solves
**Are you facing this?** The TitanStudy AI tutor gave a student the full answer straight away, even though the prompt says "guide step by step". Or it answered a maths question in Spanish because a memory said the student "once wrote in Spanish". Or it got slower and more expensive as the chat got longer, and by message 30 it forgets what the student asked. Your first thought is "I need a smarter model". The lesson says: **check what the tutor can see first.** It may be digging through a 1,600-token prompt full of repeated rules, 12 tools, 40 old messages and 12 retrieved documents on Macbeth and refunds, just to help with one quadratic equation.

**This IS the fix when** the agent's quality drops as chats get longer, it uses the wrong tool, it follows a rule meant for a different situation, it mixes up topics, or it ignores rules that are buried in a long prompt.

**This is NOT the fix when** the context is already small and clean and the model still cannot do the task (for example multi-step maths the model gets wrong even with a one-line prompt). Then you need a better model or a better architecture (splitting the job into steps), which was the previous lesson. It is also not the fix when the needed information is *missing* altogether. If the course notes for a topic were never uploaded, cutting context will not help. Add the right data.

## 2. Before you start
- **Your n8n instance** at flow.titanstudy.com, with the tutor workflow and some past executions to inspect. n8n docs: https://docs.n8n.io/advanced-ai/
- **Python 3** (free, https://www.python.org/downloads/) to run the auditor in `build/main.py`. Nothing to install: `requirements.txt` is empty on purpose.
- **A token counter** if you want exact numbers (optional): https://platform.openai.com/tokenizer, or the auditor's estimate of about 4 characters per token.
- **10 real student questions** from past chats, to use as your test set.
- **Cost:** no money, no new API key, no new server. You only re-run your existing tutor (which already uses your model's API key) to test.

## 3. Step-by-step
1. **Collect your test set.** Copy 10 real student questions from past tutor chats into a note. Include 2 or 3 long chats where things went wrong. For each one, write down what a good answer looks like (for example "asks the student to find two numbers, does not reveal x = -2, -3").
2. **Score the current tutor.** Run the 10 questions through the tutor with the **current model**. Mark each one pass or fail. Write down the score, such as 6/10.
3. **Take a context snapshot.** In n8n, open **Executions**, then a recent tutor run, then the **AI Agent** node. Copy into `my_context.json` (see `build/README.md`): the system message, each tool's name and description, the chat history from the memory node, the chunks returned by the vector store, and the student's question.
4. **Run the preflight.** Run `python3 build/main.py my_context.json`. Look at the token breakdown first: which part is biggest? Usually it is the history.
5. **Pass 1: Instructions.** Delete repeated rules. Pick one side of any contradiction ("short" vs "detailed"). Move situation-specific rules out of the main prompt: billing and refunds go to a separate support agent, and each subject's rules go only to that subject's branch. Keep 1 to 3 examples that match the job.
6. **Pass 2: Tools.** For this agent node, keep only the tools a maths-help step needs. Merge duplicate tools. Rewrite each description as "Use when X. Input Y. Returns Z."
7. **Pass 3: History.** In the memory sub-node (**Simple Memory** or **Postgres Chat Memory**), set **Context Window Length** to about 5 exchanges. Keep a running summary of older chat (see section 5) and pass it in as one line. Do not send raw tool outputs from old turns.
8. **Pass 4: Memories.** Only inject memories that match the subject of the question: year group and exam board always, the rest only when they are on-topic.
9. **Pass 5: Retrieval.** In the vector-store tool node, lower **Limit** (top-k, meaning how many search results come back) from 12 to 3. Filter by subject metadata if your notes have it.
10. **Re-test.** Run the same 10 questions with the **same model**. Compare the scores. Switch models only if the cleaned-up version still fails.
11. **Save the checklist.** Put `build/context-preflight-checklist.md` in your monthly routine, and in every client's retainer.

## 4. Testing
- **For the tool:** `python3 build/main.py build/sample/titanstudy_tutor_before.json` should print **Score 0/100, BURIED** at about 18,100 tokens. The `..._after.json` file should print **100/100, LEAN** at about 525 tokens. If you see those, the auditor works.
- **For your real tutor:** good looks like a **higher pass score on the same 10 questions with the same model**, and fewer tokens per call. You can see the token count in the n8n execution data, or in your AI provider's usage dashboard.
- **The question to ask yourself:** *"If I took away any one more piece of this context, would the tutor get worse?"* If the answer is "no" for some pieces, you have not finished cutting. Also ask: *"Did I change only the context and keep the model the same?"* If you changed both, you cannot tell what fixed it.

## 5. How this exact example was applied
**Project:** the TitanStudy AI tutor workflow in n8n. A **Webhook** node receives the student's message from titanstudy.com, an **AI Agent** node answers, and a **Respond to Webhook** node sends the answer back.

**Before** (the snapshot is in `build/sample/titanstudy_tutor_before.json`):
- **System message:** about 1,640 tokens. It contains 21 rules pasted 3 times, rules for billing, refunds, parents, Spanish/French/German, chemistry, history essays and Macbeth, plus 10 long example dialogues. "Keep answers short but thorough and detailed when needed" contradicts itself.
- **Tools on the AI Agent:** 12, including `search_notes`, `lookup_notes` and `search_course_notes` (three tools doing one job), `issue_refund` with the description "Refund", and `translate` with "Translate".
- **Simple Memory:** no sensible window, so 43 messages are sent every turn, including 13 old raw search results of about 12,000 tokens.
- **Memories:** 12, including "Student's favourite colour is blue" and "Student once wrote in Spanish".
- **Supabase Vector Store tool:** Limit 12, which returns chunks on photosynthesis, refund policy, Macbeth and the Cold War for a quadratics question.
- **Auditor:** `Score 0/100 -> BURIED`, about 18,125 tokens per call.

**After** (`build/sample/titanstudy_tutor_after.json`):
- **Workflow shape:** Webhook, then a **Switch** node on the subject the student picked (maths / science / English / support). Each route has its own small **AI Agent** node.
- **Maths agent system message (about 150 tokens):**
  ```
  You are Titan, the AI tutor on TitanStudy.com, helping a UK secondary-school student with MATHS.
  Goal: help the student solve the problem themselves.
  - Guide one step at a time. Ask the student to try each step before you reveal the next.
    Only give the full answer if they ask twice or are stuck after 3 tries.
  - Be encouraging and calm. British English. Maths in LaTeX.
  - Keep each reply under 120 words.
  - If the question is not about maths, say you will hand them to the general helper.
  Example:
  Student: "Solve x^2 + 7x + 10 = 0"
  Tutor: "Nice one. Which two numbers multiply to 10 and add to 7? Have a go."
  ```
- **Tools:** 2. `search_course_notes` ("Use when you need the TitanStudy explanation of a maths method... Returns up to 3 note chunks.") and `create_practice_question` ("Use AFTER the student solves the problem..."). Refunds and billing moved to the support route.
- **Postgres Chat Memory:** Context Window Length set to 5. Every 10 messages, a small **Basic LLM Chain** node writes a 2-line summary ("Student revised photosynthesis, understood it. No open maths questions.") into the student's row. The summary is passed in as a single system line.
- **Memories:** 3, filtered to the question's subject: "Year 10, AQA", "struggled with equation homework", "prefers short answers".
- **Vector Store tool:** Limit 3. Only the "Quadratics: factorising" and "Quadratic formula" chunks come back.
- **Auditor:** `Score 100/100 -> LEAN`, about 525 tokens per call. That is about **35 times less context**, with the same model. The model now sees the step-by-step rule clearly instead of finding it among 60 others.

## 6. How YOU would apply it
1. If I printed everything my agent sees for one question, how much of it actually helps with **that** question?
2. Is any rule in my prompt written twice, or does any rule contradict another? Which rules apply to situations this agent never handles?
3. How many tools does this agent node have, and could a stranger tell from the descriptions alone when to use each one?
4. Does my chat history grow forever? Are old raw tool results still in it?
5. When did I last re-test the same questions **after cutting context but before changing the model**?

**When this is the wrong tool: if the context is already small and clean and the agent still fails, the problem is the model's ability or the architecture (try splitting the task into steps, or a stronger model). If the agent lacks the information it needs, add the missing data instead of cutting. If a task really does need the full document (for example "summarise this whole 30-page contract"), do not trim the document. Trim everything around it instead. And do not spend hours trimming a one-off script that already works.**

## 7. When you want to... make your AI helper smarter without paying for a smarter AI
1. **Step 1:** Write down 10 real questions people asked your AI helper, and what a good answer looks like.
2. **Step 2:** Test the helper on them and count how many it gets right.
3. **Step 3:** Look at *everything* the helper is given each time it answers: its instructions, its list of buttons it can press (tools), the old chat, the notes it remembers, and the documents it looks up.
4. **Step 4:** Throw away anything that is repeated, off-topic or out of date. Keep only what it needs for this kind of question.
5. **Step 5:** Replace the long old chat with a short summary ("we already covered X").
6. **Step 6:** Have it look up 3 documents instead of 12.
7. **Step 7:** Test the same 10 questions again with the same AI. If the score went up, you are done. Only if it is still bad, try a different AI.
8. **Step 8:** Do this check again every month, because the clutter grows back.
