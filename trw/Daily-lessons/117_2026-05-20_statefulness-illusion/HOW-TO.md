# HOW-TO - Give your AI tutor a real memory that survives across days and apps
Applying **Statefulness Illusion** to **TitanStudy's AI tutor** (titanstudy.com, run through n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** A student spends Monday evening with the TitanStudy tutor. They say they're in Year 11, they're scared of the maths mock and they can't do completing the square. On Thursday they come back and type "can we carry on from last time?". The tutor answers "Hi! What would you like to study today?" The student feels like a stranger and closes the tab. Or the opposite is happening: you're stuffing the whole chat history into every call, and your API bill climbs with every message while the tutor still misses things said 40 messages ago.

**This is the fix when:** the same person comes back across sessions or devices, and the AI needs to know *who they are* and *what's unfinished*. Examples are tutor chats, support bots and client-facing agents.
**This is NOT the fix when:** the task is a one-shot job with no returning user (summarise this PDF, classify this lead), or you need the AI to look up *documents* (that's RAG, retrieval from a knowledge base, which is a different tool). It's also not needed for a short chat that ends within a few messages. Plain history is fine there.

## 2. Before you start
- **n8n**: you already self-host it at flow.titanstudy.com (free, open source: https://n8n.io).
- **Supabase** free tier (a hosted PostgreSQL database): https://supabase.com. Any Postgres works.
- **An LLM API key**: this build uses Anthropic (https://console.anthropic.com). Claude Sonnet writes the tutor replies and Claude Haiku is the cheap fact extractor. It costs a few cents per student per day at low volume. **This is the only paid thing.**
- **No new server needed.** Everything runs inside your existing n8n.
- The files in `build/`: `n8n/workflow.json`, `schema.sql`, `fact-extractor-prompt.md`, `state-injection-template.md`, `test-requests.sh`.

## 3. Step-by-step
1. **Accept the truth first.** The model remembers nothing. Every call starts from zero. If the AI needs a fact, that fact must be inside *this* call.
2. **Decide what's worth remembering.** For a tutor that's the name, year group, exam board, subjects, goal, weak and strong topics, open items (unfinished promises), preferred explanation style, mood and a 2-sentence summary of the last session. Write it as a fixed JSON shape (see `schema.sql`).
3. **Create the vault.** Run `schema.sql` in Supabase. That gives you one row per **user_id**, the TitanStudy account id, so it's the same on web, WhatsApp or email. Never key memory to a chat or session id.
4. **Import the workflow.** In n8n, Import from File → `build/n8n/workflow.json`. Attach your Postgres credential and a Header Auth credential (name `x-api-key`, value = your API key).
5. **Load before the AI sees anything.** *Load Student State* runs `SELECT state FROM student_memory WHERE user_id = $1`. A new student gets an empty card.
6. **Inject the state.** *Build Injected Prompt* turns the card into a short "STUDENT MEMORY" block inside the system prompt and adds **only the last 3 exchanges**, never the full history.
7. **Answer first.** *Tutor Reply* calls the main model. *Respond to Student* sends the answer back straight away.
8. **Extract facts in the background.** *Extract Facts* sends the old card plus the newest exchange to the cheap model with the rules in `fact-extractor-prompt.md`. It returns the updated card as JSON.
9. **Merge safely and cap.** *Merge & Cap State* keeps old values if the JSON is broken and caps the lists (15 weak topics, 10 open items). Code, not AI, sets `last_seen`, `channels` and `recent_turns`.
10. **Save.** *Save State to Vault* upserts (inserts, or updates if the row exists) the row. Then connect the TitanStudy chat widget to the webhook, sending `{user_id, message, channel}`.

## 4. Testing
Run `build/test-requests.sh` against the test webhook URL:
- Call 1 (web): "Hi, I am Sam, Year 10, Edexcel. I keep getting simultaneous equations wrong…"
- Wait about 8 seconds, then call 2 (**whatsapp**, same user_id, no history sent): "hey its me again, can we carry on from last time?"

**Good output:** reply 2 greets **Sam** and brings up **simultaneous equations** or the **mock** without being told again. In Supabase the `test-student-42` row shows `"name": "Sam"`, `"weak_topics": ["simultaneous equations"]` and `"channels": ["web","whatsapp"]`.
**Cost check:** open the *Tutor Reply* node's execution data. The input token count on message 20 should be about the same as on message 4. If it keeps growing, history is leaking in somewhere.
**Idea check:** ask yourself, *"If I deleted every old chat log tonight, would my tutor still know this student tomorrow?"* If yes, you built a vault. If no, you're still renting memory from the context window.

## 5. How this exact example was applied
**Before (the illusion):** the TitanStudy chat sent `messages: [...every message since the tab opened]` to the model. Closing the tab wiped it. On Thursday:
> Student: "did you find an easier way to do that question?"
> Tutor: "I'm not sure which question you mean. Could you paste it?"

By message 30 each call was re-reading 29 old messages (cost spiral). WhatsApp users always started blank (persistence wall).

**After (vault + state injection):** n8n nodes `Webhook` → `Load Student State` (Postgres) → `Build Injected Prompt` (Code) → `Tutor Reply (main model)` (HTTP Request to `https://api.anthropic.com/v1/messages`, `claude-sonnet-5-5`) → `Prepare Reply` → `Respond to Student` → `Extract Facts (cheap model)` (`claude-haiku-5-5`) → `Merge & Cap State` → `Save State to Vault`.
The system prompt the model now receives on Thursday:
> You are TitanStudy's AI tutor... STUDENT MEMORY: Name: Aisha. Year 11 / AQA. Goal: Grade 7 GCSE Maths by June. Weak topics: completing the square, mole calculations. Open items: stuck on Q4 of the quadratics quiz on Monday, promised a simpler worked example. Prefers step-by-step with one worked example first. Mood last time: anxious about mocks.

> Student: "did you find an easier way to do that question?"
> Tutor: "Hi Aisha! Yes, Q4 from Monday's quadratics quiz. Here's completing the square with one fully worked example first, then you try Q4…"

The prompt stays roughly the same size on day 1 and day 100.

## 6. How YOU would apply it
- Which of my bots (tutor, n8n flows, Polymarket research agent, client demo bots) send a message list that **grows forever**?
- Is my memory tied to a **user ID** or to a **session or tab**? What happens if the same person uses a different device?
- What are the **5-10 facts** that, if the AI knew them, would make the next conversation feel personal? Is anything writing them down after each turn?
- Is the injected card **capped and overwritten**, or is it quietly turning into a second chat log?
- Could I sell this to a client: "your support bot will remember every customer across web and WhatsApp, at a flat cost per message"?

**When this is the wrong tool:** skip it for one-off tasks with no returning user, and for short single-session chats where plain history is cheap and fine. It's also wrong when the AI needs to search large documents or a knowledge base (use RAG for that). Never use it to store sensitive data you aren't allowed to keep, like passwords, payment details or under-18s' personal contact info. Write down only what helps the next conversation.

## 7. When you want to... make a chatbot remember people properly
Step 1. Know that the AI forgets everything the second it answers. It has no memory of its own.
Step 2. Make a small "fact card" for each person in your own database: their name, goal, problems and anything unfinished.
Step 3. File the card under the person's account ID, so it's the same card on the website, on WhatsApp, anywhere.
Step 4. Every time they message, read their card first and paste it at the top of the AI's instructions.
Step 5. Send only the last few messages, not the entire chat ever.
Step 6. After the AI answers, have a cheap, small AI update the card with anything new it learned.
Step 7. Keep the card short. Replace old facts and delete finished ones.
Step 8. Test it: talk to the bot on one app, come back later on another, and check it remembers you.
