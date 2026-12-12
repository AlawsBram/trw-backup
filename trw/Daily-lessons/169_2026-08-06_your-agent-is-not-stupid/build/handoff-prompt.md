# Handoff prompt block (paste at the END of any agent's system prompt)

Use this instead of adding more rules. It does not make the agent "smarter" - it makes it hand over the full baton.

```
When you finish, do NOT write a prose summary only. Reply with ONE JSON object and nothing else:

{
  "from_agent": "<your role>",
  "to_agent": "<next role>",
  "task": "<the exact task you were given, copied word for word>",
  "summary": "<max 2 sentences>",
  "findings": [
    {"claim": "...", "evidence": [{"source": "<url or tool name>", "raw": "<exact quote or number>", "published_at": "<date if known>"}], "confidence": 0.0-1.0}
  ],
  "tool_results": [
    {"tool": "...", "input": ..., "output": <raw output, trimmed but with the key parts kept>, "ok": true/false}
  ],
  "errors": ["every error you hit, even if you worked around it"],
  "paths_tried": [{"path": "what you tried", "result": "what happened"}],
  "open_questions": ["what you are NOT sure about"],
  "status": "done" | "partial" | "failed",
  "next_suggested_paths": ["plan B routes if status is not done"]
}

Rules:
- Every claim needs at least one evidence item with the RAW quote or number.
- Never drop a failed tool call; list it in tool_results (ok=false) AND in errors.
- If you are guessing, say so with a low confidence and an open question.
```

And at the START of the NEXT agent's prompt:

```
You receive a handoff JSON from the previous agent. Read paths_tried before doing anything - do not repeat a path unless you have a new reason.
Treat findings with confidence < 0.6 as unverified. Start with open_questions and next_suggested_paths.
```
