# Build - Harness tools for "Smart Model. Dumb Harness"

IDEA lesson, so the build is reusable assets you can use today.

| File | What it is |
|------|-----------|
| `prompt_lint.py` | A harness linter. Flags weak wording, contradictions, emotional bloat, missing hard rules and a missing self-check. Python 3 only, no installs, no API key. |
| `harness-audit-checklist.md` | The 5-pass manual audit to run on any system prompt. |
| `examples/titan-tutor-BEFORE.txt` | A realistic weak TitanStudy tutor prompt (12 lint problems). |
| `examples/titan-tutor-AFTER.txt` | The same tutor rewritten as clean "code" (lints CLEAN). |
| `test-inputs-titan-tutor.md` | 5 test messages + pass criteria to prove the rewrite works. |

## Run it
```bash
python3 prompt_lint.py examples/titan-tutor-BEFORE.txt   # 12 problems, exit code 1
python3 prompt_lint.py examples/titan-tutor-AFTER.txt    # CLEAN, exit code 0
python3 prompt_lint.py path/to/your_prompt.txt
```

## Limits (be honest with yourself)
The linter catches *wording* problems with simple pattern matching. It cannot tell if your rules are the *right* rules,
and it can miss contradictions phrased in unusual ways. Always finish with the 5 real test inputs.
