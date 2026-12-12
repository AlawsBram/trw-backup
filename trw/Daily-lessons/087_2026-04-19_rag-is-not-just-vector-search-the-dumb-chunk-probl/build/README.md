# build/ - Dumb RAG vs Real RAG for the TitanStudy tutor

| file | what it is |
|------|-----------|
| `main.py` | Runnable demo. Same 13 TitanStudy chunks, same questions, searched two ways: dumb (top-5 similar) and real (rewrite -> metadata filter -> re-rank). |
| `knowledge_base.json` | The test chunks, each with metadata tags. Add your own and re-run. |
| `prompts.md` | The real production pieces: tagging table, rewriter prompt, filter Code node, Cohere rerank call, tutor safety rule. |
| `requirements.txt` | Empty on purpose - standard library only. |

## Run it
```bash
python3 main.py --demo
python3 main.py "whats the deal with cancelling" --plan premium
python3 main.py "osmosis potato" --board aqa --subject biology
```
No install, no API key, no server, no money.

## What you should see
For every demo question, the DUMB side shows a 2022 refund policy, a 2016 spec, or the wrong exam
board near the top. The REAL side shows only the one chunk that is right for that student.
That gap is the whole lesson.

## Honest limits
The "vector search" here is TF-IDF word matching, and the rewriter/re-ranker are simple rules, so the
demo runs offline. Real meaning-based search, a real LLM rewriter and Cohere Rerank are better at
messy questions. The pipeline SHAPE is identical - swap each function for the matching piece in `prompts.md`.
