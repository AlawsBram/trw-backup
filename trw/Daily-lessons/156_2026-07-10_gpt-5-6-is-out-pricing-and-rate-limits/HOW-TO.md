# HOW-TO - Route each AI task to the cheapest model that's smart enough

Applying *GPT-5.6 is out: Pricing and Rate Limits* to your self-hosted n8n automations at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** Your n8n workflows on flow.titanstudy.com keep getting more AI nodes: one triages TitanStudy contact-form messages, one writes quiz explanations, one summarises Polymarket news. Most of them use whatever model you picked first, usually the newest and smartest. Then the OpenAI bill creeps up, or executions start failing with **429 "Too Many Requests"** (a rate-limit error: OpenAI is telling you to slow down because you've used your allowance for this minute or day). Your automations die in the middle of the night and students get no reply.

**This is the fix when** you have repeated AI calls (anything that runs many times a day) and you don't know which ones actually need a top model.

**This is NOT the fix when:**
- The output quality is bad. A cheaper model won't solve that. Fix the prompt first.
- The workflow runs twice a week. The money saved is pennies and not worth your time.
- The error is a broken credential or a bad request (401/400 errors). Those aren't rate limits.

## 2. Before you start
- **Your n8n instance** (already running at flow.titanstudy.com). n8n docs: https://docs.n8n.io/
- **An OpenAI API key with billing set up.** You already have one if your workflows call OpenAI. Get keys at https://platform.openai.com/api-keys
- **Your rate limits and usage:** https://platform.openai.com/settings/organization/limits and https://platform.openai.com/usage
- **Official price pages** (always check these, because lesson prices change):
  - OpenAI: https://openai.com/api/pricing
  - Anthropic: https://www.anthropic.com/pricing
  - Z.AI (GLM): https://docs.z.ai/guides/overview/pricing
- **The calculator in this folder:** `build/index.html`. Open it in any browser. No server, no API key, no money.
- **The rubric:** `build/model-routing-rubric.md`.

Doing the audit costs nothing. Running the changed workflows uses the API key you already pay for, and should cost less than before.

## 3. Step-by-step
1. **List every AI call.** In n8n, open each active workflow and note every node that calls a model: the "OpenAI" node, an "AI Agent" with an "OpenAI Chat Model" sub-node, "Basic LLM Chain", or an HTTP Request node pointed at an AI API. Put them in a table with these columns: workflow, node, current model, what the node does.
2. **Estimate the volume.** For each node, open **Executions** and count roughly how many runs it does per day. Check one execution's output for token usage (the OpenAI node returns a `usage` field with `prompt_tokens` and `completion_tokens`). That gives you tokens in and tokens out per run.
3. **Cost it.** Put tokens in, tokens out and runs per day into `build/index.html`. It shows the monthly cost on every model side by side.
4. **Label each task with the rubric.** Using `build/model-routing-rubric.md`, give each node a tier:
   - **Tier 1, cheap (Luna, GLM 5.2):** classify, extract, format, yes/no, short context, repetitive.
   - **Tier 2, mid (Terra, Sonnet 5, GPT-5.5):** normal writing, explanations, coding with a clear plan.
   - **Tier 3, top (Sol, Fable 5):** big multi-step plans, long research, whole-codebase review. Only allowed when you can name the measurable value it adds.
5. **Split mixed nodes.** If one big-model node does both "decide what this is" and "write a long answer", split it: a cheap model decides, then a **Switch** node sends only the messages that need it to the better model.
6. **Test the downgrade on real data.** Pin 10 real past inputs (n8n's "pin data"), run them through the cheaper model and compare against the old outputs. Keep the downgrade only if 9 out of 10 or more are just as good.
7. **Add rate-limit safety.** In each AI node's **Settings**, turn on **Retry On Fail** (e.g. 3 tries, 5000 ms wait). Add one shared **Error Trigger** workflow that messages you when something fails, so a 429 doesn't stay silent.
8. **Re-check monthly.** Look at the usage page, update the prices in the calculator, and ask whether a new cheaper model (like a new Luna) can now take over a Tier 2 job.

## 4. Testing
- **Money:** a week after the change, the daily spend on https://platform.openai.com/usage should be clearly lower, close to what the calculator predicted.
- **Reliability:** the n8n **Executions** list should show no (or far fewer) 429 errors.
- **Quality:** the 10-input side-by-side test in step 6 passed, and no student or client complains about worse answers.
- **Self-check question:** *"For every node still on the top model, can I name the measurable thing it does better, and would I pay the difference myself?"* If you can answer yes for each one, you did it right.

## 5. How this exact example was applied
**Workflow:** "TitanStudy - student question inbox" on flow.titanstudy.com.

**Before:**
```
Webhook (form POST from titanstudy.com/contact)
  → OpenAI node, model = GPT-5.6 Sol
     prompt: "Read this message. Decide if it is spam, a billing question,
              or a study question. If it's a study question, write a full
              tutor-style answer. Return JSON."
  → Gmail node (send reply)
```
- About **500 messages a day**, roughly **800 tokens in and 300 tokens out** each.
- Sol cost: 0.4M in × $5 = $2.00, plus 0.15M out × $30 = $4.50. That's **≈ $6.50/day, ≈ $195/month.**
- Around 70% of messages are spam or "how do I reset my password". Sol was writing for them anyway, and busy evenings triggered 429s.

**After:**
```
Webhook
  → OpenAI node "Classify" (model = GPT-5.6 Luna, max tokens = 5)
     prompt: "Classify this message as exactly one word: SPAM, BILLING,
              ACCOUNT, or STUDY. Message: {{ $json.body.message }}"
  → Switch node on {{ $json.message.content }}
       SPAM    → (stop, no reply)
       BILLING / ACCOUNT → Gmail node with a fixed template (no AI at all)
       STUDY   → OpenAI node "Tutor answer" (model = GPT-5.6 Terra)
                 using the existing TitanStudy tutor system prompt
                 → Gmail node (send reply)
Settings on both OpenAI nodes: Retry On Fail = on, 3 tries, 5000 ms.
Error Trigger workflow → Telegram message to me.
```
- Luna classify on all 500: 0.4M × $1 = $0.40, plus a tiny output of about $0.02.
- Terra on the ~150 study questions: 0.12M × $2.50 = $0.30, plus 0.045M × $15 = $0.68.
- Total **≈ $1.40/day, ≈ $42/month.** That's about **78% cheaper**, with far fewer calls on the expensive model, so the 429s disappear.

**Where Sol is still used:** a **weekly** workflow (Schedule Trigger, Monday 07:00) that reads the past week's study questions and writes a strategy report covering which topics students struggle with and which new quizzes to make. It runs once, needs lots of context and real reasoning, and its output changes what you build next. That's measurable value, so it gets the top model.

## 6. How YOU would apply it
- Which of my n8n nodes run **more than 50 times a day**, and what model is each one on?
- Is any top-model node really just **classifying, extracting or saying yes/no**?
- Can I **split** one big prompt into "cheap model decides" plus "better model writes, only when needed"?
- For my Polymarket research bot, does the news summariser need Sol, or could Luna/GLM 5.2 summarise and Sol run only on the final daily "what should I bet on" brief?
- Have I seen **429** errors in Executions this month? On which workflow?

**When this is the wrong tool:** Don't spend hours optimising a workflow that costs $2 a month or runs once a week; your time is worth more. Don't downgrade when a wrong answer is expensive. That includes a trading decision that moves real money, a client deliverable you're paid for, or a tutor answer to a hard exam question where a mistake teaches a student something wrong. There, keep the stronger model and save money somewhere else. And if outputs are bad, fix the prompt first. Switching models hides prompt problems; it doesn't solve them.

## 7. When you want to... spend less on AI without making your automations worse
1. **Step 1:** Write down every place your automations ask an AI something.
2. **Step 2:** For each one, note how often it runs each day and which AI it uses.
3. **Step 3:** Ask whether the job is easy (sorting, yes/no, copying info out) or hard (big plans, long thinking).
4. **Step 4:** Give easy jobs to the cheapest AI, normal jobs to the middle one, and hard jobs to the expensive one.
5. **Step 5:** If one AI step does an easy part and a hard part, split it in two so the expensive AI only sees what really needs it.
6. **Step 6:** Try the cheaper AI on 10 old examples. If the answers are just as good, keep it.
7. **Step 7:** Turn on "retry if it fails" and get a message when something breaks.
8. **Step 8:** Once a month, check your bill and the price lists, and adjust.
