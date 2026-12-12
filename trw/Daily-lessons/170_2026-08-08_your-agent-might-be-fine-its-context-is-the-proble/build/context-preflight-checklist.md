# Context Preflight Checklist

Run this **before** you switch to a bigger model, and again **every month** for each live agent (yours or a client's).
Print it, or copy it into the description of the n8n workflow.

Agent: ____________________   Date: __________   Model: __________

## A. Measure (write the numbers down)
| What | Number now | Target | After cleanup |
|---|---|---|---|
| System prompt length (words; tokens is about words x 1.3) | | under ~1,000 words | |
| Tools the agent can see | | only the ones this step uses (often 2 to 5) | |
| Messages of history sent every turn | | last 6 to 10 plus a summary | |
| Old raw tool outputs still in history | | 0 (keep a one-line result) | |
| Memories injected | | only the ones about this task (3 to 5) | |
| Documents/chunks retrieved (RAG top-k, meaning how many results the search returns) | | 3 to 5 | |
| Total context per call (tokens) | | as small as the task allows | |

Tip: `python3 main.py your_context.json` fills most of this in for you.

## B. The five questions (from the lesson)
1. **Instructions:** which rules does it need *right now*? Cross out rules for other situations, like billing, refunds or other subjects.
2. **Tools:** which tools does it need for *this step*? Remove the rest from this agent node.
3. **Memories:** which memories are actually about this question?
4. **Data:** what should be retrieved? Fewer, better chunks. Does each one mention the topic?
5. **Remove:** what can go without anyone noticing? Remove it and re-test.

## C. Noise hunt
- [ ] No rule is written twice, and no two rules contradict each other ("short" vs "detailed").
- [ ] 1 to 3 examples, all for the job this agent actually does.
- [ ] Every tool description says **when** to use it and **what it returns**.
- [ ] No two tools do the same thing (`search_notes` vs `lookup_notes`).
- [ ] Old tool calls are pruned and older chat is summarized.
- [ ] Retrieved documents are on-topic for the question.

## D. Re-test (same questions, same model)
- [ ] I ran the same 10 test questions before and after the cleanup.
- [ ] Score before: ___/10. Score after: ___/10.
- [ ] Only if the score is still poor after cleanup do I try a different model or change the architecture.

## E. For clients (retainer line item)
"Monthly context audit: prompt size, tool count, memory count and knowledge-base hygiene, with a before/after test score."
