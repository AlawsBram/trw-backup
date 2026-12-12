# Build: Context Preflight Auditor + Checklist

What is in this folder:

| File | What it is |
|---|---|
| `main.py` | A context auditor. You give it a JSON snapshot of what your agent sees. It scores the noise and tells you what to cut. Standard library only, with no API key and no internet. |
| `requirements.txt` | Empty on purpose: there is nothing to install. |
| `context-preflight-checklist.md` | A printable checklist for the monthly audit of your own agents and your clients' agents. |
| `sample/titanstudy_tutor_before.json` | A bloated TitanStudy AI tutor context: repeated rules, 12 tools, 43 history messages, 12 memories and 12 documents. |
| `sample/titanstudy_tutor_after.json` | The same tutor after cleanup. |

## Run it
```bash
cd build
python3 main.py sample/titanstudy_tutor_before.json   # Score 0/100, BURIED (~18,100 tokens)
python3 main.py sample/titanstudy_tutor_after.json    # Score 100/100, LEAN (~525 tokens)
python3 main.py sample/titanstudy_tutor_after.json --json   # machine-readable output
```

## Audit your own agent
1. In n8n (flow.titanstudy.com), open an execution of the workflow that has your **AI Agent** node.
2. Copy into a new file `my_context.json` (use the shape at the top of `main.py`):
   - the system message, into `system_prompt`;
   - the tool names and descriptions from the tool sub-nodes, into `tools`;
   - the chat history from the memory node's output, into `messages` (use role `"tool"` for tool results);
   - the retrieved chunks from the vector-store node, into `retrieved_docs`;
   - one sentence describing what the user asked, into `current_task`.
3. Run `python3 main.py my_context.json` and fix the findings marked HIGH first.
4. Re-run your test questions with the **same model**. Compare the results.

## How the scoring works (so you can tune it)
- Tokens are estimated at 4 characters each. This is rough, but good enough to compare before and after.
- The limits are in `LIMITS` at the top of `main.py`.
- Each HIGH finding costs 15 points and each MED finding costs 5. A score of 80 or more is LEAN, 50 to 79 is NOISY, and below 50 is BURIED.
- "Relevance" is a keyword overlap with `current_task`. It is crude: it catches obvious junk (a Macbeth chunk on a maths question) but cannot replace reading the context yourself.
