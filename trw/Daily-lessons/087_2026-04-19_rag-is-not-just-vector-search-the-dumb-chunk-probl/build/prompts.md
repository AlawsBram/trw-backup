# Real RAG prompts and settings - TitanStudy AI tutor

Copy-paste pieces for the three layers. These replace the rule-based stand-ins in `main.py`
when you build it for real in n8n (flow.titanstudy.com).

---

## Layer 0 - Tag every chunk when you upload it (metadata)

Every chunk you put in the vector database (a database that finds text by *meaning*) gets these
fields. No tag = it does not go in.

| field        | allowed values                                   | why                                         |
|--------------|--------------------------------------------------|---------------------------------------------|
| `category`   | `billing`, `syllabus`, `faq`, `blog`, `howto`    | refund questions never pull biology notes   |
| `plan`       | `all`, `free`, `premium`, `quizpack`             | a Premium user never gets quiz-pack rules   |
| `year`       | e.g. `2026`                                      | filter out old policies / old specs         |
| `status`     | `active`, `archived`                             | archive instead of deleting, filter it out  |
| `exam_board` | `aqa`, `edexcel`, `ocr`, `any`                   | AQA students never get Edexcel definitions  |
| `subject`    | `biology`, `chemistry`, `maths`, ..., `any`      | "osmosis" in chemistry notes stays out      |
| `source`     | file name or URL                                 | so the tutor can say where the answer came from |

In n8n: **Default Data Loader** node -> Options -> **Metadata** -> add each field above.

### Optional auto-tagger prompt (if you have hundreds of old docs)
```
You label study and policy documents for the TitanStudy knowledge base.
Read the document and return ONLY this JSON, nothing else:
{"category": "billing|syllabus|faq|blog|howto",
 "plan": "all|free|premium|quizpack",
 "year": <4-digit year the content is valid for, or the year written in it>,
 "status": "active|archived",
 "exam_board": "aqa|edexcel|ocr|any",
 "subject": "<lowercase subject or any>"}
If the document says it is old, replaced, "legacy" or "no longer examined", status is "archived".
If you are not sure about a field, use "any" (or "archived" for status) - never guess "active".

DOCUMENT:
{{ $json.text }}
```
A human checks the output for anything marked `billing` before it goes live.

---

## Layer 1 - Query rewriter (cheap fast model, temperature 0)

```
You turn a student's message into a search query for the TitanStudy knowledge base.
You do NOT answer the question.

Student profile: plan={{ $json.plan }}, exam_board={{ $json.exam_board }}, subject={{ $json.subject }}
Last 6 chat messages:
{{ $json.history }}
New message: {{ $json.message }}

Return ONLY this JSON:
{"query": "<a precise search phrase using the words the official documents would use,
             e.g. 'premium subscription refund eligibility and cancellation process'>",
 "category": "billing|syllabus|faq|howto",
 "needs_answer_from_docs": true|false}

Rules:
- Replace vague words ("the thing", "that", "it") with what the chat history shows they mean.
- Use official words: refund (not "money back"), required practical (not "the potato thing").
- If the message is just "hi" or "thanks", set needs_answer_from_docs to false.
```

The **filter** is NOT chosen by the AI. It is built in a Code node from the logged-in student's
real account data, so a student cannot talk their way into another plan's rules:
```js
// n8n Code node: "Build metadata filter"
const s = $('Get student profile').first().json;
const r = $json; // rewriter output
return [{ json: {
  query: r.query,
  filter: {
    status: 'active',
    category: r.category,
    plan: [s.plan, 'all'],
    exam_board: [s.exam_board || 'any', 'any'],
    year_gte: 2026,
  }
}}];
```

---

## Layer 2 - Metadata filter in the vector store

- **Supabase Vector Store** node -> Operation *Get Many* (or *Retrieve Documents* as a tool) ->
  Options -> **Metadata Filter**: `status = active`, `category = {{ $json.filter.category }}`, ...
- Pull **20** chunks here, not 5. The re-ranker will cut it down.
- Range filters (year >= 2026) and "one of" filters (plan in [premium, all]) are easiest with a
  Supabase SQL function (`match_documents` with a `filter jsonb` argument) or Qdrant payload filters.
  The simple n8n Metadata Filter does equals-only, so store `status` and use `archived` for anything old.

---

## Layer 3 - Re-ranker

**Option A (best): Cohere Rerank.** Free trial key at https://dashboard.cohere.com/api-keys
- In n8n: turn on **Rerank Results** in the vector store node and attach the **Reranker Cohere** sub-node, or
- HTTP Request node: `POST https://api.cohere.com/v2/rerank`
  ```json
  {"model": "rerank-v3.5",
   "query": "{{ $json.query }}",
   "documents": {{ JSON.stringify($json.chunks.map(c => c.pageContent)) }},
   "top_n": 3}
  ```
  Then a Code node keeps only results with `relevance_score >= 0.3` (tune this on your own test questions).

**Option B (no extra account): LLM judge prompt**
```
Question: {{ $json.query }}
Below are numbered text chunks. Score each 0-10 for how DIRECTLY it answers the question
for a {{ $json.plan }} student on the {{ $json.exam_board }} exam board.
10 = answers it fully, 0 = off-topic or for a different plan/board.
Return ONLY JSON: [{"n": 1, "score": 7}, ...]

{{ $json.chunks.map((c,i) => `[${i+1}] ${c.pageContent}`).join('\n\n') }}
```
Keep chunks scoring 7+. Max 3.

---

## Final tutor prompt rule (the safety net)
Add this to the TitanStudy tutor system prompt:
```
Answer ONLY from the CONTEXT below. If the CONTEXT is empty or does not answer the question,
say: "I'm not 100% sure about that - please check with support@titanstudy.com" (for billing)
or "Let's check your textbook / ask your teacher on that one" (for study questions).
Never use refund rules, dates or definitions from memory.
```
