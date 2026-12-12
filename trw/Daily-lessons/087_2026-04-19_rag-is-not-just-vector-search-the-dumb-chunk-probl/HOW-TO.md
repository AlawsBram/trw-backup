# HOW-TO - Turn the TitanStudy tutor's dumb search into a real retrieval pipeline
Applying *Rag Is Not Just Vector Search (The Dumb Chunk Problem)* to the **TitanStudy AI tutor** (titanstudy.com, running on n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** A Premium student asks the TitanStudy tutor "can I get my money back?" and it quotes the old "30 days, no questions asked" policy you dropped ages ago. Or an Edexcel student asks about osmosis and gets the AQA definition and the AQA required practical. In an exam, those are different wordings, so they lose marks. Or someone types "how do I do the thing with the return" and the bot explains how to *return to your last quiz*. The AI sounds confident every time, and it's wrong every time. It isn't being stupid. You handed it the wrong pages.

**This IS the fix when:** your bot answers from your own documents (policies, syllabus notes, FAQs), and those documents come in **versions** (old and new), **types** (billing vs study), or **audiences** (Premium vs free, AQA vs Edexcel), and wrong answers cost you refunds, trust or marks.

**This is NOT the fix when:** the bot is wrong because the *document itself* is wrong or missing (fix the content first), when you only have a handful of short pages (just paste them all into the prompt, no RAG needed), or when the problem is tone or personality (that's the system prompt, not retrieval).

## 2. Before you start
- **To try the demo right now:** Python 3.9+ (already on your server, or free from https://www.python.org/downloads/). Run `build/main.py`. **No money, no API key, no server, no installs.**
- **To build it for real in n8n:**
  - Your self-hosted n8n at flow.titanstudy.com (you have it). Docs: https://docs.n8n.io/advanced-ai/
  - **Supabase** free tier as the vector database (Postgres + pgvector): https://supabase.com. Needs a free account, **no card**. Setup guide: https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.vectorstoresupabase/
  - An **embeddings model** (turns text into number-lists so the database can compare meaning). Either OpenAI `text-embedding-3-small` (needs an OpenAI API key; costs pennies) or **free** via Ollama `nomic-embed-text` on your own server (https://ollama.com/library/nomic-embed-text).
  - A **cheap fast chat model** for the rewriter (e.g. Claude Haiku or GPT-4o-mini). This needs an **API key** with that provider. Cost is a fraction of a cent per question.
  - **Cohere** for re-ranking. Free trial API key at https://dashboard.cohere.com/api-keys (rate-limited, fine for testing). API docs: https://docs.cohere.com/reference/rerank. If you don't want another account, use the LLM-judge prompt in `build/prompts.md` instead.
- All prompts, the tag list and the filter code are in `build/prompts.md`.

## 3. Step-by-step
1. **See the problem with your own eyes.** In the build folder, run `python3 main.py --demo`. For each question, compare the DUMB list (an old 2022 policy, a 2016 spec, the wrong exam board) with the REAL list (one correct chunk).
2. **List your documents.** Write down every file the tutor reads from: refund/billing pages, FAQs, syllabus notes per board, blog posts. Put a `year` and `status` (active/archived) next to each. Anything replaced = `archived`.
3. **Decide your tags.** Use the table in `build/prompts.md`: `category`, `plan`, `year`, `status`, `exam_board`, `subject`, `source`. Keep it short. Only add a tag if you will actually filter on it.
4. **Re-upload with tags (ingestion workflow).** In n8n, make a workflow: **Google Drive Trigger** (or **Read/Write Files from Disk**) -> **Supabase Vector Store** node (operation *Insert Documents*) with these attached: an **Embeddings** sub-node, a **Default Data Loader** sub-node (Options -> **Metadata**: add each tag), and a **Recursive Character Text Splitter** (chunk size ~800, overlap ~100). Delete the old untagged rows first so nothing untagged survives.
5. **Add the rewriter (layer 1).** In the tutor chat workflow, right after the **Chat Trigger**/**Webhook** node: a **Postgres** or **Supabase** node gets the student's profile (plan, exam board). Then a **Basic LLM Chain** node with the cheap model and the rewriter prompt from `prompts.md` outputs `{"query": ..., "category": ...}`. Add a **Structured Output Parser** so the output is always JSON.
6. **Build the filter (layer 2).** A **Code** node ("Build metadata filter", code in `prompts.md`) makes the filter from the **logged-in account data**, never from what the AI guessed. Then a **Supabase Vector Store** node (*Get Many*, limit **20**) with **Metadata Filter** set from that object. Always include `status = active`.
7. **Re-rank (layer 3).** Either switch on **Rerank Results** on the vector store node and attach **Reranker Cohere**, or use an **HTTP Request** node to `POST https://api.cohere.com/v2/rerank` with `model: rerank-v3.5`, `top_n: 3`. Then a **Code** node drops anything with `relevance_score` below ~0.3.
8. **Feed only the survivors to the tutor.** Your main **AI Agent** / tutor node gets the 1-3 surviving chunks as CONTEXT. Add the safety rule from `prompts.md`: *answer only from CONTEXT; if it's empty, say you're not sure and point to support*. Add an **IF** node before it: if zero chunks survive, skip the AI and reply with the "check with support" message.
9. **Log it.** Write the question, the rewritten query, the chunk IDs used and the answer to a Supabase/Postgres table. When a student complains, you can see exactly which chunk misled the bot.

## 4. Testing
- **Demo:** `python3 main.py --demo` should show, for all 4 questions, the REAL side ending with exactly one line marked `<-- the right answer`, and no `BAD` or `NOISE` lines after re-ranking.
- **Your own question:** `python3 main.py "whats the deal with cancelling" --plan premium` should put `refund-2026-premium` at the top. The Premium-upgrade chunk only just survives in second place, because the rule-based re-ranker is weaker than a real one like Cohere. Run it and you'll see why layer 3 is worth paying for.
- **Live n8n version:** make a 15-question test sheet: 5 lazy billing questions ("money back?", "the cancel thing"), 5 syllabus questions for *each* board, and 5 **trap questions** where an old document matches the words better than the new one (e.g. "is it 30 days for a refund?"). Run each through the chat. **Good =** every answer uses the current, correct-board chunk (check the log table), and the trap questions get the 2026 rule, not the old one. Anything outside your documents gets the "not sure, ask support" reply instead of a guess.
- **Self-check question:** *"If I delete the AI and just read the chunks that reached the final prompt, would they on their own give the right answer for THIS student?"* If yes, retrieval is fixed. Any leftover mistakes are in the prompt.

## 5. How this exact example was applied
**Project: the TitanStudy AI tutor answering billing and syllabus questions.** (The worked case is the `build/` demo with 13 realistic TitanStudy chunks. You can run it now.)

**Before (basic RAG):** Chat Trigger -> Supabase Vector Store (top 5, no filter) -> tutor.
Premium student, chat history "I bought the Premium plan 3 days ago", asks **"what's the refund policy"**. The top 5 sent to the AI were:
```
0.518  refund-2022            year=2022  archived   <- "full refund within 30 days, no questions asked"
0.182  refund-2026-premium    year=2026  premium    <- the real rule
0.160  refund-blog            year=2024             <- about EXAM BOARD fees, not TitanStudy
0.090  refund-2026-quizpack   year=2026  quizpack   <- different product
```
The *old* policy ranks highest because its words match best. The tutor tells the student "30 days, no questions asked", and they now expect a refund you don't give.

**After (real RAG):**
1. *Rewriter* (Basic LLM Chain, cheap model): `"what's the refund policy"` + history -> `"premium subscription refund policy"`, category `billing`.
2. *Filter* (Code node, from the account): `{status: active, year >= 2026, category: billing, plan: [premium, all]}` -> only 2 chunks are visible. The 2022 policy and the exam-fee blog can't be seen.
3. *Re-rank*: `refund-2026-premium` 0.75 vs `billing-2026-premium-upgrade` 0.50. The upgrade chunk is dropped for being far behind the best one.
4. The tutor sees one chunk and answers: *"On Premium you can get a full refund within 7 days of your first payment if you've used fewer than 3 tutor sessions. Cancel from Account > Billing."* That's correct.

Same story for syllabus: an **Edexcel** student asking "explain osmosis and the potato practical" used to get the **AQA** definition first, plus a **2016** spec and a **chemistry** note. After filtering by `exam_board: [edexcel, any]`, `subject: biology` and `status: active`, they get only the Edexcel 2026 definition ("net movement of water molecules ... lower solute concentration to higher") and the Edexcel *core practical*.

## 6. How YOU would apply it
- Which of my tutor's documents have an **older version** still sitting in the database, and would the old one **out-match** the new one on wording?
- If I read the exact chunks my tutor used for its last 10 answers, how many were **for the wrong plan, board or year**?
- Is the raw student message going **straight into search**, or does something translate "the thing with the return" into the words my documents actually use?
- Are my filters built from **account data the student can't change**, or from the AI's guess?
- What does my bot do when **nothing good is found**? Does it say so, or improvise?

**When this is the wrong tool:** if your whole knowledge base is a few pages, skip RAG and paste it all into the prompt. It's simpler and has nothing to mis-retrieve. If you need exact live numbers (a student's quiz score, today's Polymarket price, an order status), don't use RAG at all. Query the database or API directly with a tool call, because vector search is for *finding text*, not *looking up facts that change every minute*. And if the source documents are wrong, no pipeline will save you. Fix the content first.

## 7. When you want to... make your chatbot stop giving answers from the wrong page
Step 1. Make a list of every page your bot reads from.
Step 2. On each page, write a little label: what year it's from, what it's about (money stuff or school stuff), and who it's for (which plan, which exam board). If a page is old and replaced, label it "old".
Step 3. Tell the search: "Never pick pages labelled old. Only pick pages that match this student's plan and exam board." Take that from their account, not from what they type.
Step 4. Before searching, have a small cheap AI turn the student's messy question into a clear one using proper words, like "Premium refund rules" instead of "the thing with the return".
Step 5. Let the search bring back about 20 pages, then have a checker score which ones really answer the question. Keep only the best 2 or 3.
Step 6. Give only those few pages to the main AI. Tell it: "Answer only from these. If they don't answer it, say you're not sure and send them to support."
Step 7. Try it with lazy questions and trick questions, and check which pages it actually used.
