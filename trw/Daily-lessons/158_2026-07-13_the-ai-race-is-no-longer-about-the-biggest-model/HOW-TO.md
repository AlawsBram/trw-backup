# HOW-TO - Cut your AI cost per finished task by routing each step to the cheapest thing that works

Applying *The AI Race Is No Longer About the Biggest Model* to **the TitanStudy AI tutor** (titanstudy.com, with its backend workflow running on your self-hosted n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** The TitanStudy tutor answers well, but the AI bill climbs every month. Every student message, even "where are my quiz results?" or "is B the right answer?", goes to the most expensive model along with the whole chat history. Answers are sometimes slow, and when you work out cost ÷ messages, each reply costs more than that student is worth to you. The tutor works technically but loses money.

**This IS the fix when** many of your AI calls are easy or repetitive (grading, sorting, FAQs, pulling out details), and the bill or the speed is a problem.

**This is NOT the fix when** the answers are wrong because the model is too weak for the hard questions (then route those *up* to a stronger model, don't cut). It's also not worth it when you only have a handful of messages a month. Saving 90% of $3 isn't worth a weekend of rebuilding.

## 2. Before you start
- **Your logs.** In n8n open **Executions** to see what ran, and open your AI provider's usage dashboard to see tokens (the small chunks of text AI is billed by). Both are free.
- **Your provider's pricing page** for the real price of a small and a big model, e.g. Anthropic https://www.anthropic.com/pricing or OpenAI https://openai.com/api/pricing.
- **Python 3** (free, https://www.python.org/downloads/) to run the calculator in `build/main.py`. No packages to install, **no API key, no server, no money** for the planning part.
- **For the rebuild:** your existing n8n instance and the API key you already use. No new accounts needed.

## 3. Step-by-step
1. **Name the outcome.** Write: "One outcome = one student message answered correctly." Then guess what one is worth to TitanStudy (for example, 2 cents of subscription value). That gives you a ceiling: the tutor should cost well under that per message.
2. **Map every step the tutor does today.** Open 10 recent executions in n8n. For each AI node, write down which model it uses, how many tokens go in and out, and how often it retries or calls a tool.
3. **Sort real messages into buckets.** Export about 100 recent student messages and tag them by hand: *quiz answer* (picks A/B/C/D), *faq* (site/account questions), *hint* (simple one-answer questions), *deep* (needs step-by-step reasoning). Count each bucket. This tells you how much traffic actually needs the big model, and it's usually a small slice.
4. **Give each bucket the cheapest worker that can do it**:
   - Quiz answers → **plain code**: an IF node compares the answer to the answer key. Zero AI.
   - FAQ → **cache** (save answers to repeated questions) or a lookup table, with the small model only as fallback.
   - Hint → **small model** plus only the relevant lesson paragraph (**retrieval**, which means looking up the right snippet instead of pasting the whole syllabus).
   - Deep → **big model**, with the last 4 chat turns instead of the whole history (**limiting context**).
5. **Add the router.** After the quiz IF node, a small model labels each message `faq / hint / deep / human` using `build/router_prompt.md`. A **Switch** node sends it down the right branch.
6. **Price both designs before you build.** Copy `build/titanstudy_tutor.json` and put in your real prices, token counts and bucket shares. Then run `python3 build/main.py yourfile.json`.
7. **Build the AFTER version next to the old one** (as a copy of the workflow, not over it). Send 20–50 old messages through it and compare the answers.
8. **Switch over, then watch for a week.** Track the total spend ÷ messages answered. Any message type the small model keeps getting wrong goes back to the big model. Only that type, not everything.

## 4. Testing
- **Run the calculator:** `python3 build/main.py`. Good output shows two designs, a cost per outcome for each, and a line like *"'AFTER - routed by difficulty' costs 93% less per outcome"* (that number comes from the example prices; yours will differ).
- **Quality check:** out of 50 replayed real messages, at least 95% should be handled as well as before. Check the *deep* ones especially carefully.
- **Router check:** look at 30 router labels by hand. If it mislabels hard questions as `hint`, add examples to the prompt. The prompt already says "if unsure, choose deep".
- **The question to ask yourself:** *"If I doubled my number of students tomorrow, would the tutor still make money per message, and would the hard questions still get the best answer?"* If both answers are yes, you did it right.

## 5. How this exact example was applied
**BEFORE**: the TitanStudy tutor workflow in n8n:
`Webhook (student message from titanstudy.com)` → `AI Agent` node (big model, memory holding the full chat history, plus the whole syllabus in the system prompt, plus a `lookup_quiz` tool) → `Respond to Webhook`.
Every message, even "B", was about 6,000 tokens into the big model. The agent called `lookup_quiz` on about 60% of messages and retried about 15% of the time.
With the example prices in `build/titanstudy_tutor.json`, the calculator gives about **$0.21 per answered message, or about $2,087/month at 10,000 messages**. That's far above the assumed 2-cent value per message.

**AFTER**: the same webhook, split into routed steps:
1. `Webhook` → `IF` node: *is the message a single letter A–D while a quiz question is open?* → `Code` node compares it to the answer key in your quiz database (a `Postgres` / `Supabase` node fetch) → reply "Correct!" / "Not quite, try again". **Cost: $0.**
2. Otherwise → `Basic LLM Chain` node with the **small model**, temperature 0, system prompt = `build/router_prompt.md` → outputs `faq`, `hint`, `deep` or `human`.
3. `Switch` node on that label:
   - `faq` → check a cached answers table first (a `Postgres` lookup on the normalised question). On a miss → small model with the FAQ page as context → save the answer to the cache.
   - `hint` → `Postgres` / vector-store lookup for the 1–2 lesson paragraphs that match → small model answers with only those.
   - `deep` → big model with the last 4 chat turns plus the retrieved lesson paragraph. Not the whole syllabus.
   - `human` → `Send Email` / `Telegram` node to you, and a polite holding reply to the student.
4. All branches → `Respond to Webhook`.

Result from the calculator, using the same example prices: **about $0.014 per answered message, about $141/month. That's roughly 93% cheaper.** The hard "explain it differently" questions still get the big model. Rerun it with your real prices and logs to get your true number.

## 6. How YOU would apply it
- Which of my AI steps would a 15-year-old with a cheat sheet get right every time? Those go to the small model or plain code.
- What share of my messages or tasks actually need deep reasoning: 10%? 30%? Have I counted, or am I guessing?
- How many tokens am I sending per call that the model doesn't need (old chat turns, whole documents, giant prompts)?
- What do I pay again and again for the same answer, and could I cache it?
- What is one finished outcome worth, and is my cost per outcome clearly below that?

**When this is the wrong tool: when the output is poor because the model isn't smart enough for the hard part. Don't downgrade what's already failing. When volume is tiny and the bill is already pennies. When a wrong answer is very costly (medical, legal, money moving in your trading bots) and a cheap model's small error rate isn't acceptable. And when you'd be spending days re-engineering to save a few dollars. Fix cost only once you know the system works.**

## 7. When you want to... make your AI helper cheaper without making it worse
1. **Step 1:** Write down the one job your AI helper finishes (for example, "answers a student's question").
2. **Step 2:** Look at 100 real jobs and put them into piles: really easy, easy, and really hard.
3. **Step 3:** For "really easy" (the answer is always the same rule), use a simple rule instead of AI. It's free.
4. **Step 4:** For "easy", use a cheap, small AI and only show it the bit of information it needs.
5. **Step 5:** For "really hard", use the expensive, smart AI. This is the only place it earns its price.
6. **Step 6:** If people keep asking the same question, save the answer and reuse it instead of paying again.
7. **Step 7:** Add up the cost before and after and divide by the number of jobs done. Then test 50 old examples to make sure the answers are still good.
8. **Step 8:** If the cheap AI gets one kind of job wrong, send just that kind back to the smart AI.
