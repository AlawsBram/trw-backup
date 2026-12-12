# Rag Is Not Just Vector Search (The Dumb Chunk Problem) - Guidance Professor, TRW AI-Automation (notes)

*Lesson type: BUILD (it teaches how to build a retrieval pipeline). It's a short lesson, about 3 minutes. It names the three layers but doesn't show screens. The build folder fills in the how.*

## The one idea
**Dumping PDFs into a vector database and grabbing the top 5 matches isn't a knowledge base. It's a slot machine. Real RAG is a pipeline: rewrite the question, filter by tags, then re-rank. All three happen before the main AI sees a single word.**

## Pointers
- **RAG** (Retrieval-Augmented Generation: the AI looks things up in your documents first, then answers) is being sold as "upload 100 PDFs and your AI is a genius". That is a **myth**.
- **Basic RAG** = user question -> search the **vector database** (a database that finds text by *meaning*, not exact words) -> grab the **top 5 chunks** (small cut-up pieces of your documents) -> feed them to the AI.
- The **dumb chunk problem**: those chunks come with **no context**. One is a **refund policy from 4 years ago**. Another is for a **different product line**. The AI gets a pile of messy text that contradicts itself and **confidently gives a wrong answer** based on a 2022 document that should not even be active.
- Treating the database like **"magic dust"** is what wrecks your output. It isn't the AI's fault. It's how you fed it.
- **Real operators build agentic retrieval** (retrieval with smart steps that think, not one blind search). **Real RAG is a pipeline, not a search bar.**
- It needs **three layers** before the main AI sees any data:
- **Layer 1: Query rewriting.** **Users are lazy.** They type things like "how do I do the thing with the return?" Searching that exact phrase returns **garbage**.
  - Put a **fast, cheap AI model** in front of the database.
  - It **reads the chat history**, works out they mean a *premium subscription*, and **silently rewrites** the search to "premium subscription return process and refund eligibility".
  - Now the search **hits the right targets**.
- **Layer 2: Metadata filtering.** This is how you **stop the AI from using old information**.
  - When you upload a document, **tag it** with **metadata** (labels about the text: **date, category, access level**).
  - When the search runs, it is **forced to search only matching tags**, e.g. only documents tagged **2026**. That's a **hard filter**.
  - An outdated 2022 policy becomes **invisible**. **"It cannot hallucinate what it can't see"** (hallucinate = make up wrong facts confidently).
- **Layer 3: Re-ranking.** Vector databases are **great at finding similar text** but **terrible at judging if it's useful**.
  - Take the **top 20** chunks the database found. Pass them through a **re-ranking model** (a model whose only job is to score how well each chunk **actually answers this exact question**).
  - It **throws away the noise**, so only the **best, most precise context** reaches the final prompt.
- **Amateurs**: dump files in a bucket, run one basic search, **pray**.
- **Operators**: a strict multi-step pipeline. **Rewrite -> tag + filter -> re-rank.**

## Explained like you're 15
Picture a huge school library with no librarian. You walk in and shout "the thing about the return!" A robot runs off, grabs the five books whose covers look most like your words, and dumps them on your desk. One is a 2022 rulebook that got replaced years ago. One is about a totally different club. One is a blog post. You're in a hurry, so you read the top one and believe it. That's basic RAG: the robot is fast, but it's grabbing books for how they look, not because they're right.

Now give the library three upgrades. First, a **helpful librarian at the desk** (query rewriting). They've been listening to your conversation, know you have a Premium membership, and write down what you really mean: "Premium membership refund rules." Now the robot is looking for the right thing.

Second, **stickers on every book's spine** (metadata): the year, the topic, who it's for. Old books get a red "ARCHIVED" sticker, and the robot is told: "Only fetch books with a 2026 sticker, Billing topic, for Premium members." The old rulebook is still on a shelf somewhere, but the robot literally can't pick it up. You can't be fooled by a book you never get handed.

Third, before anything reaches your desk, an **expert checker** (re-ranking) skims the 20 books the robot brought back and asks one question of each: "Does this actually answer *their* question?" Seventeen go back on the shelf and you get the three that matter. Same library, same robot, but now the answer you read is the right one.

## The things to hunt
1. **Untagged chunks.** Any document in your knowledge base with no date, category or access-level tag. Each one can sneak in.
2. **Old versions sitting live.** 2022 policies, old exam specs or past prices that are still searchable. Tag them `archived` and filter them out. Don't trust the AI to "notice" they're old.
3. **Raw user text going straight into search.** If nothing rewrites "the thing with the return" before the vector search, add a cheap rewriter step.
4. **Top-5 straight into the prompt.** If you take the first few similar chunks with no scoring step, pull ~20 and re-rank down to the best 2-3.
5. **Filters the user can talk their way around.** Build the plan, board and access filters from the logged-in account data, not from what the AI guesses.
6. **No "I don't know" path.** If nothing survives filtering and re-ranking, the bot should say it isn't sure and send them to a human, not make something up.
7. **Testing only easy questions.** Test with lazy, vague, slangy questions and with "trap" questions where an old document matches better than the current one.
