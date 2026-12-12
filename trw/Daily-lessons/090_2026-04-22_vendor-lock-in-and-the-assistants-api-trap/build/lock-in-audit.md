# Vendor Lock-In Audit (fill in for every AI system you own or sell)

Score each line: **0** = we own it, **1** = partly, **2** = only the vendor has it. Total over 6 = locked in, fix the 2s first.

| # | Question | Where to look | Score |
|---|----------|---------------|-------|
| 1 | **Memory**: is every chat message saved in OUR database before/after the model call? | Assistants "threads", `previous_response_id`, ChatGPT custom GPTs, n8n "Simple Memory" node (lives in n8n RAM and is lost on restart) | |
| 2 | **Files/knowledge**: do we keep the original files AND our own chunks + embeddings? | OpenAI "vector stores"/file search, Custom GPT knowledge uploads | |
| 3 | **Prompts**: is the system prompt in our code/repo, not only in a vendor dashboard? | Assistant "instructions" field, Playground presets | |
| 4 | **Tools**: does our own server run the tool and just pass the result to the model? | Vendor-hosted code interpreter, vendor-only tool formats | |
| 5 | **Provider switch**: can we change AI company by editing ONE setting (env var / n8n variable)? | Hard-coded model names, vendor SDK calls spread across files | |
| 6 | **Fallback**: if the main provider is down for 6 hours, does a second one answer automatically? | n8n node "On Error" setting, try/except around the API call | |
| 7 | **Export**: can we export all user data as plain JSON/CSV in under 10 minutes? | Database export, `python main.py export` | |
| 8 | **Price shock**: if the vendor doubled its price tomorrow, could we move within 24 hours? | Answer honestly - it's the sum of 1-7 | |

**Total:** ___ / 16

## Fix order
1. Memory first (users' history is the hardest thing to rebuild).
2. Then files, then prompts.
3. Then put the provider behind one switch, and add a fallback.

## One-line client pitch (agency use)
"Your AI system will keep its memory and data on infrastructure you own, so if any AI company raises prices, has an outage or shuts a product down, we swap the model in minutes and your customers never notice."
