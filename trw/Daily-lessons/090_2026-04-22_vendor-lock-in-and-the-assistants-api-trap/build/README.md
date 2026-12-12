# Build - vendor-independent TitanStudy tutor core

| File | What it is |
|------|-----------|
| `main.py` | Working tutor chat core. Memory saved in **our** SQLite DB, provider picked by `LLM_PROVIDER`, automatic `LLM_FALLBACK`. Standard library only. |
| `postgres_schema.sql` | The same memory table for Postgres in production. |
| `lock-in-audit.md` | 8-question scorecard to run on any AI system (yours or a client's). |
| `requirements.txt` | Empty on purpose: nothing to install. |

## Run it
```bash
python3 main.py selftest                                   # offline, no key: proves the swap + fallback work
LLM_PROVIDER=mock python3 main.py ask --session alex "What is osmosis?"
python3 main.py history --session alex
python3 main.py export  --session alex > alex.json

# real providers (only need the key for the one you use)
export OPENAI_API_KEY=...     ; LLM_PROVIDER=openai    python3 main.py ask --session alex "Quiz me on osmosis"
export ANTHROPIC_API_KEY=...  ; LLM_PROVIDER=anthropic python3 main.py ask --session alex "Was my answer right?"
export DEEPSEEK_API_KEY=...   ; LLM_PROVIDER=deepseek  LLM_FALLBACK=anthropic python3 main.py ask --session alex "Next question"
```
The conversation carries on across providers because the history comes from `tutor_memory.db`, not from any AI company.
