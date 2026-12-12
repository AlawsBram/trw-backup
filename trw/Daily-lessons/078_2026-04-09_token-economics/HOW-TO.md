# HOW-TO - Cut your AI bot's bill with windowing and model routing
Applying **Token Economics** to **the TitanStudy AI tutor** (the chat tutor on titanstudy.com, run through n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** Your TitanStudy tutor works great, students love it, and then you open the Anthropic or OpenAI usage page and the number is much bigger than you expected. A student who chats for 30 messages and finishes with "thanks!!" has made your bot re-read the whole tutor rulebook, every tool description and the entire chat 30 times, on your most expensive model. More students should be good news, but right now every new student makes the bill grow faster than the income.

**This is the fix when:** the cost comes from **many messages per conversation** and **one expensive model doing everything**: tutor chats, support bots, client chatbots you sell.

**This is NOT the fix when:** the bot is cheap already (a few dollars a month: don't over-engineer it), the cost comes from a few huge one-off jobs (like marking a 20-page essay, where the work really is hard), or the answers are wrong. Fix quality first, cost second.

## 2. Before you start
- **The calculator:** `build/index.html` in this folder. Open it in any browser. **No money, no API key, no server.**
- **The prompts:** `build/router-prompt.md` (router, cheap answerer, summariser).
- **Your usage numbers:** Anthropic Console usage page https://console.anthropic.com/ (or https://platform.openai.com/usage if the tutor uses OpenAI). Free to look at.
- **A token counter** (to measure your prompt size): Anthropic's token-counting endpoint (https://docs.claude.com/en/docs/build-with-claude/token-counting) or simply estimate words × 1.33.
- **To actually switch it on:** your existing n8n at flow.titanstudy.com (self-hosted, so no extra cost) and an API key with access to a **cheap model** (Claude Haiku 5.5, $0.10 / $0.50 per million tokens) plus your **big model** (e.g. Claude Opus 5.5, $4 / $20). Running the cheap model costs pennies; there is no new subscription.

## 3. Step-by-step
1. **Measure the leak.** Count the tokens in the tutor's system prompt and tool descriptions. From your logs or the usage page, find the average number of messages per session and sessions per day.
2. **Put them into the calculator.** Read the "Amateur" row. That's what you're paying now. Look at the "last message" table: that's your "15 cents for you're welcome" moment.
3. **Sort your traffic.** Copy 50 real student messages from the logs. Label each one SMALLTALK, FAQ, EASY or HARD by hand. The % that aren't HARD is your **easy %**. Put it into the calculator.
4. **Add context windowing.** Once a chat passes 10 messages, have the cheap model fold the oldest messages into a ≤120-word summary note (prompt 3 in `router-prompt.md`). From then on send: system prompt + summary + last 4 messages + new message.
5. **Add the router.** Before any answer, send ONLY the newest message to the cheap model with the router prompt (prompt 1). It replies with one word.
6. **Split the paths.** SMALLTALK / FAQ / EASY → cheap model with its short prompt (prompt 2), **no tools**. HARD → big model with the full tutor prompt and tools. If the cheap model replies `ESCALATE`, or the router says something unexpected, send it to HARD.
7. **(Optional, from the lesson) hand back.** Let the cheap model re-word the big model's answer in the friendly tutor voice. Usually you can skip this: one call fewer and a bit cheaper.
8. **Turn on prompt caching.** Keep each fixed prompt word-for-word identical on every call (no timestamps or student names in it) and enable caching. Tick the box in the calculator to see the effect.
9. **Watch week 1, not week 2.** Check cost per session daily for the first week after the change.

## 4. Testing
- **Router accuracy:** run your 50 hand-labelled messages through the router. **HARD messages wrongly labelled EASY should be 0-2 out of 50.** EASY labelled HARD is fine (it only costs money).
- **Answer quality:** take 10 HARD and 10 EASY real questions, run them through old and new setups side by side. New answers should be just as correct. If an easy answer is wrong, tighten the router prompt.
- **Memory check:** have a 20-message chat where you say your name and topic in message 1, then ask "what were we working on?" at message 20. The summary should still know.
- **The money check:** after a week, cost per session on the usage page should be near the calculator's routed number (~$0.27 per session with the TitanStudy preset, or ~$0.09 with caching), not ~$1.23.
- **Self-check question:** *"For every message my bot gets, is the most expensive model only being woken up when a cheap one genuinely couldn't do it, and am I only sending what this message actually needs?"*

## 5. How this exact example was applied
**Project:** TitanStudy AI tutor. Numbers from the calculator preset (assumed, swap in your real ones): 2,700-token tutor prompt, 3,000 tokens of tools (quiz-results lookup, marking rubric, topic list), 40-token student messages, 200-token replies, 30 messages a session, 200 sessions a day.

**Before (amateur).** n8n workflow: `Webhook` → `AI Agent` (Anthropic Chat Model = Claude Opus 5.5, full tutor system prompt, all tools attached, `Postgres Chat Memory` returning the whole session) → `Respond to Webhook`.
- Message 30 ("thanks!!") sends ~12,700 input tokens to Opus.
- **$1.23 per session → about $7,360 a month.**

**After (token economics).**
1. `Webhook` - receives `{sessionId, message}`.
2. `Postgres` (Execute Query) - loads the stored `summary` and the last 4 messages for this session.
3. `Text Classifier` (n8n's AI classifier node) with an `Anthropic Chat Model` sub-node set to **Claude Haiku 5.5**, categories SMALLTALK / FAQ / EASY / HARD, descriptions copied from the router prompt. Input = new message only.
4. Its outputs split into branches (or use a `Switch` node on the label):
   - **Easy branch:** `Basic LLM Chain` + `Anthropic Chat Model` (**Haiku 5.5**), prompt 2 from `router-prompt.md`, input = summary + last 4 messages + new message. No tools. An `IF` node checks for `ESCALATE` and sends those to the hard branch.
   - **Hard branch:** the original `AI Agent` + `Anthropic Chat Model` (**Claude Opus 5.5**) with the full tutor prompt and tools, but its memory is replaced by summary + last 4 messages.
5. `Code` node - if the session now has more than 10 messages, call Haiku with the summary prompt (prompt 3) and save the new summary to Postgres.
6. `Respond to Webhook` - sends the answer back to the website.

**Result (calculator):**

| | $ / session | $ / month |
|---|---|---|
| Before | $1.23 | ~$7,360 |
| + windowing | $0.89 | ~$5,320 |
| + routing | $0.27 | ~$1,640 |
| + routing + caching | $0.09 | ~$520 |

The last "thanks!!" goes from ~5.5¢ to under 1¢. Students still get Opus for the hard maths working; "hi", "how do I see my score?" and "what's a noun?" never touch it.

## 6. How YOU would apply it
1. If I look at my last 50 bot messages, what % actually needed my most expensive model?
2. What am I re-sending on every turn (system prompt, tool schemas, full history) that this particular message doesn't need?
3. How many tokens does my bot send on message 30 compared with message 1? Is that growth necessary?
4. If I sold this bot to a client tomorrow, could I show them a cost-per-conversation number and how it scales to 1,000 chats a day?
5. Where would a wrong "EASY" label actually hurt a user, and have I made those cases default to HARD?

**When this is the wrong tool:** when the bot is tiny and cheap already (an afternoon of routing work to save $3 a month is a bad trade); when almost every message really is hard (routing then just adds an extra call and extra delay); when the problem is bad answers rather than a big bill; or before you have tried the simpler option of using **one** strong model at a lower "effort"/thinking setting with prompt caching. That often gets most of the saving with no router to maintain, and switching between models means each one keeps its own cache. Also skip aggressive windowing in conversations where exact wording from early on matters (e.g. a student pasting an essay at the start that's marked at the end): keep that content stored separately instead of summarising it away.

## 7. When you want to... make your chatbot cheap to run without making it dumber
1. **Step 1:** Find out what one full conversation costs you now (calculator + usage page).
2. **Step 2:** Stop sending the whole chat every time. After about 10 messages, write a short note of what happened so far and send the note plus the last few messages instead.
3. **Step 3:** Put a cheap, fast AI in front. It reads each message and just says "easy" or "hard".
4. **Step 4:** Let the cheap AI answer the easy stuff (hello, thanks, simple questions, website help).
5. **Step 5:** Only send the hard stuff to the expensive, clever AI, along with the tools it needs.
6. **Step 6:** If the cheap AI is ever unsure, send it to the clever AI. Better to spend a little more than give a wrong answer.
7. **Step 7:** Test with real messages, then check the bill after a week. It should be a fraction of what it was.
