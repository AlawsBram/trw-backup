# HOW-TO - Take your AI tutor's memory back and make the model swappable
Applying Vendor Lock-In And The Assistants API Trap to the TitanStudy AI tutor (titanstudy.com, running through n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** A student opens the TitanStudy tutor the night before an exam and gets an error because OpenAI is having an outage. Or OpenAI raises its prices, or emails you that the endpoint your tutor uses is being retired. That really happened: OpenAI announced in 2025 that the Assistants API would shut down in August 2026. Or you want to try Claude or DeepSeek for cheaper or better explanations, but you can't, because every student's chat history lives inside OpenAI "threads" (conversation storage on OpenAI's servers) or inside n8n's in-memory "Simple Memory", which gets wiped whenever n8n restarts.

**This is the fix when** your app's memory, files, prompts or tools only exist inside one AI company's product, or when changing the AI company would mean rewriting code.

**It is not the fix when** the answers themselves are bad. That's a prompt problem, not an architecture (overall system design) problem. It's also not worth it for a throwaway test you'll delete next week, or a one-shot job with no memory (like "summarise this text once"), because there's no state to lose.

## 2. Before you start
- **Python 3.9+**, free: https://www.python.org/downloads/. You need it to run `build/main.py`. Nothing to `pip install`.
- **Your self-hosted n8n** at flow.titanstudy.com, which you already have. Docs for the memory node: https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.memorypostgreschat/
- **Postgres** (a free database), for production memory. If n8n runs in Docker, you can add a `postgres` container next to it: https://hub.docker.com/_/postgres. To try things out first, `main.py` uses SQLite (a database stored in a single file), which needs no server at all.
- **API keys**: none for the offline test. For real answers you need a key from **at least one** provider, and ideally two so one can back up the other:
  - OpenAI: https://platform.openai.com/api-keys
  - Anthropic: https://console.anthropic.com/
  - DeepSeek: https://platform.deepseek.com/

  These cost a small amount per use, and DeepSeek is the cheapest.
- **Money**: the method and the test cost nothing. Real AI calls cost cents, which you already pay today.

## 3. Step-by-step
1. **Run the audit.** Open `build/lock-in-audit.md` and score the TitanStudy tutor on all 8 questions. Write down every line that scores 2 (only the vendor has it).
2. **Find where the memory lives.** Open the tutor workflow in n8n. Look for the **OpenAI** node with the "Message an Assistant" operation (that's Assistants API threads), or for **Simple Memory** attached to the **AI Agent** node (that's n8n RAM). Either one means you don't own the history.
3. **Create your own memory table.** Run `build/postgres_schema.sql` on your Postgres, or for n8n just let the **Postgres Chat Memory** node create its table on first run.
4. **Move the prompt home.** Copy the tutor instructions out of the OpenAI dashboard (the Assistant "Instructions" box) into the AI Agent node's **System Message**, and also keep a copy in a file you control.
5. **Make the model a plug.** Swap the vendor-specific part for a general one. In n8n that means AI Agent + a **Chat Model** sub-node. In code it means one `call_llm(provider, ...)` function, as in `main.py`. Read the provider name from one setting: `LLM_PROVIDER` in the environment, or an n8n environment variable read with `{{ $env.LLM_PROVIDER }}`.
6. **Add a backup.** Connect a second chat model as the fallback (recent n8n AI Agent versions have an "Enable Fallback Model" option), or set `LLM_FALLBACK=anthropic` in `main.py`.
7. **Own the files.** If the tutor uses uploaded worksheets or past papers, keep the originals in your own storage. Chunk them and store the embeddings (number lists that capture meaning) in your own vector store, for example Postgres + pgvector, or n8n's **Postgres PGVector Store** node. Don't keep them only in an OpenAI vector store.
8. **Export once.** Check that you can dump every student's history to JSON (`python3 main.py export --session <id>`, or a Postgres `SELECT`). If you can export it, you own it.

## 4. Testing
- **Offline proof:** `cd build && python3 main.py selftest`. Good output looks like this:
  ```
  ! openai failed: missing environment variable OPENAI_API_KEY
  SELFTEST PASSED: primary failed, fallback answered, all 6 messages kept in our own DB.
  ```
  This shows that the "main provider" broke, the backup answered, and none of the conversation was lost.
- **Live swap test:** Ask the tutor a question with `LLM_PROVIDER=openai`. Change it to `anthropic`, then ask "What did I just ask you?" If it answers correctly, the memory is yours.
- **n8n test:** Chat with the tutor, restart the n8n container, then chat again with the same session ID. The tutor should still remember. With Simple Memory it would have forgotten.
- **Self-check question:** *"If I deleted my OpenAI account right now, what would I lose besides the ability to make calls?"* The right answer is "nothing".

## 5. How this exact example was applied
**Before:** the TitanStudy tutor workflow on flow.titanstudy.com ran like this:
`Webhook (POST /tutor)` → `OpenAI` node, *Message an Assistant*, with assistant ID `asst_...` and the thread ID kept in the browser → `Respond to Webhook`.
- The tutor rules ("explain step by step, ask a check-question, don't give homework answers") lived only in the Assistant's Instructions box on platform.openai.com.
- Every student's conversation lived in OpenAI threads.
- Swapping to Claude meant losing all history, and the Assistants API being shut down meant rebuilding everything.

**After:**
`Webhook (POST /tutor)` → `AI Agent` node:
- **System Message:** "You are TitanStudy's AI tutor. Explain things simply, step by step, for a secondary-school student. Ask one short check-question at the end so the student proves they understood. Never just hand over homework answers - guide the student to them."
- **Chat Model:** `OpenAI Chat Model`, with an `Anthropic Chat Model` connected as the fallback model.
- **Memory:** `Postgres Chat Memory`, table `n8n_chat_histories`, Session ID = `{{ $json.body.student_id }}:{{ $json.body.topic }}`, Context Window Length = 20.

Then `Respond to Webhook`.

The same logic as plain code is in `build/main.py`:
- `save_message()` writes every turn to our database.
- `load_history()` pulls back the last 20 messages.
- `call_llm()` sends them to whichever provider `LLM_PROVIDER` names (OpenAI, Anthropic or DeepSeek; DeepSeek uses the same Chat Completions format as OpenAI).
- The reply is saved back to our database.

**Result:** on an OpenAI outage day, the fallback answers and students notice nothing. Moving the whole tutor to DeepSeek to cut costs is one changed setting, and every student's history comes along.

## 6. How YOU would apply it
- Where does each TitanStudy student's chat history physically live right now: my database, n8n's memory, or OpenAI's servers?
- If OpenAI went down during exam season, would the tutor, the quiz generator, and my n8n flows each fail over, or just die?
- Are my tutor prompts saved somewhere I control, or only inside a vendor dashboard?
- In my Polymarket and research tools, is the model name hard-coded in ten places, or behind one function?
- When I sell an AI system to an agency client, can I honestly tell them "your data stays yours and we can switch AI providers in minutes"?

**When this is the wrong tool:** for a quick prototype or demo you'll throw away, a one-off script with no memory, or a feature that only one vendor offers (for example a specific realtime voice model), building an abstraction layer (a "middle layer" that hides which company you use) is wasted effort. Ship it fast, and only own the state once real users or paying clients depend on it. Don't build a giant "supports every AI on earth" framework either. One function, two providers and your own database is enough.

## 7. When you want to... make sure no AI company can break your app
1. Write down every place your app "remembers" something: chats, files, instructions.
2. For each one, ask whether it's stored on your side or the AI company's side.
3. Move everything to your side: chats into your own database, files into your own storage, instructions into your own files.
4. Make the AI company a single setting you can change, like picking a different printer.
5. Set up a second AI company as a backup in case the first one stops working.
6. Test it: switch companies and check that your app still remembers the conversation.
7. If it does, you're free. The AI just does the thinking, and you keep everything else.
