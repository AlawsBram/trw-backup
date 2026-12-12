# HOW-TO - Cut the cost of an n8n AI workflow and measure cost per finished job
Applying "Don't Ignore The Cost of AI Agents" to the student's self-hosted n8n automations at flow.titanstudy.com (the TitanStudy tutoring-enquiry / lead-qualifier workflow).

## 1. What problem this solves
**Are you facing this?** You built an n8n workflow on flow.titanstudy.com that takes a new tutoring enquiry from the TitanStudy contact form and runs it through an AI node to pull out the details, decide if it's a real lead and write a reply. It works. But every step uses the same big model (say GPT-4-class or Claude Opus-class), your OpenAI/Anthropic bill keeps creeping up, and you can't actually say what one handled enquiry costs. Or you want to sell this kind of workflow to a client and can't tell them what it costs to run.

**This is the fix when:** an AI workflow or agent already works and you want it cheaper, or you're about to build one and want to design it cheap from day one, or you need a cost number to show a client.

**This is NOT the fix when:** the workflow doesn't work yet (make it work first, then make it cheap), or it runs so rarely (a few times a month) that the total bill is pennies - your time is worth more than the saving.

## 2. Before you start
- **Your n8n instance** - you already self-host it at flow.titanstudy.com. Free n8n docs: https://docs.n8n.io
- **Your AI provider's usage page** to see real costs:
  - OpenAI usage: https://platform.openai.com/usage and prices: https://openai.com/api/pricing
  - Anthropic console: https://console.anthropic.com and prices: https://www.anthropic.com/pricing
- **The calculator in this lesson's folder:** `build/cost-per-outcome-calculator.html` - open it in any browser, no internet, no account, no money needed.
- **The audit sheet:** `build/agent-cost-audit.md` - print it or copy it.
- **Money / keys:** the audit itself costs nothing. You already have an API key in n8n for the AI nodes; you don't need a new one. No new server.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method - four passes over one workflow.

1. **Pick ONE workflow.** Choose the AI workflow that runs most often (most executions in n8n's "Executions" tab). Write its name at the top of `build/agent-cost-audit.md`.
2. **Pass 1 - List every step.** Open the workflow in the n8n editor. Write each node in order in the audit table. Mark which ones call an AI model (OpenAI node, Anthropic/"Basic LLM Chain", "AI Agent" node, HTTP Request to an AI API).
3. **Pass 2 - Count, don't guess.** Open 10 recent executions. For each, note: number of AI calls, number of retries (nodes with "Retry On Fail" turned on, or an AI Agent looping through tools several times), number of tool / HTTP calls, and tokens if the node output shows `usage` (most OpenAI/Anthropic responses include `prompt_tokens`/`input_tokens` and `completion_tokens`/`output_tokens`).
4. **Pass 3 - Label each AI step "copying" or "judgment".**
   - *Copying* = extract a name/email/subject, format a date, split text, tag yes/no from obvious words.
   - *Judgment* = understand a messy or unclear request, decide if it's worth chasing, write a personal reply.
5. **Pass 4 - Downgrade copying steps.** For every "copying" step, try in this order: (a) no AI - an n8n **Code** node with a regex, an **IF** node, or the **Edit Fields (Set)** node; (b) a small, cheap model (e.g. a "mini"/"Haiku"-size model); (c) only if both fail, keep the big model. Keep the strong model ONLY on judgment steps.
6. **Cap the loops.** On AI Agent nodes set a low **Max Iterations**; on retries keep "Retry On Fail" to 1-2 tries; skip tool calls that aren't needed every run (e.g. only search the TitanStudy tutor list once the lead is qualified).
7. **Add a cost log.** At the end of the workflow, add a **Code** node that adds up the tokens from each AI node and multiplies by your model's price, then append one row per run (date, enquiry id, AI calls, retries, tokens, estimated cost, outcome) to a Google Sheet via the **Google Sheets** node.
8. **Do the sum.** Put your numbers in `build/cost-per-outcome-calculator.html`. Compare cost per *finished* outcome (an enquiry that got a correct reply) against what that outcome is worth to you (e.g. the profit from one booked lesson).

## 4. Testing
- Run 10 real or test enquiries through the new version. The replies should be just as good as before - if quality dropped, move that one step back to the stronger model.
- The cost log sheet should fill one row per run with a cost number that roughly matches what your provider's usage page shows for that day.
- The calculator's "cost per completed outcome" for the new version should be clearly lower than the old one.
- **The question to ask yourself:** *"Can I say, in one sentence, what one finished job costs, and is that far below what the job is worth?"* If you can't say the number, you're not done.

## 5. How this exact example was applied
**Workflow:** "TitanStudy - New tutoring enquiry" on flow.titanstudy.com.

**Before (the lazy version):**
1. **Webhook** node receives the TitanStudy contact form.
2. **AI Agent** node (big model) with the prompt: *"Here is a tutoring enquiry. Extract the parent's name, email, phone, the student's year group and subject, decide if this is a real lead, look up a matching tutor, and write a friendly reply."* It has tools: an HTTP Request tool to the tutor database and a Google Sheets tool. Retry On Fail: 3.
3. **Gmail** node sends the reply.

Per run: often 3-5 model calls (the agent loops through its tools), sometimes a retry, the tutor lookup runs even for spam - all on the most expensive model. Nobody knows the cost per enquiry.

**After (the efficient version):**
1. **Webhook** - same.
2. **Code** node (no AI) - regex pulls out email (`/[\w.+-]+@[\w-]+\.[\w.]+/`), phone (`/\+?\d[\d\s-]{7,}\d/`), and reads the form's own fields for name, year group and subject. Cost: $0.
3. **IF** node - if the email is missing or the message is under 15 characters, route to "spam / incomplete" and stop. Cost: $0.
4. **OpenAI** node with a **small/cheap model** - prompt: *"Answer only QUALIFIED, UNCLEAR or NOT_A_LEAD. Is this a genuine request for tutoring? Message: {{ $json.message }}"*. One short call.
5. **Switch** node - QUALIFIED goes on; UNCLEAR goes to you in a Telegram/Gmail alert; NOT_A_LEAD stops.
6. **HTTP Request** - look up a matching tutor ONLY for qualified leads.
7. **OpenAI/Anthropic** node with the **strong model** - the judgment step: *"Write a warm, short reply to this parent. Mention tutor {{ $json.tutorName }} for {{ $json.subject }}, year {{ $json.yearGroup }}, and offer a free trial lesson link: https://titanstudy.com/trial"*. One call.
8. **Code** node "cost log" - sums `usage` tokens from steps 4 and 7 × price per token.
9. **Google Sheets** - append row. **Gmail** - send reply.

Result: one cheap call for everyone, one strong call only for real leads, no agent loops, retries capped at 1, a cost number for every enquiry. Plug the before/after numbers into the calculator to see your own saving.

## 6. How YOU would apply it
- Which of my n8n workflows uses the biggest model on a step that is really just copying text out of something?
- Could a Code node, IF node or regex replace an AI call completely?
- How many times does my AI Agent node loop, and how many retries are hidden in "Retry On Fail"?
- Do I know the cost per **finished** job - per answered enquiry, per tutor-chat session, per trade signal - and is it far below what that job earns?
- If I sold this workflow to a client tomorrow, could I show them a cost-per-outcome number with confidence?

**When this is the wrong tool:** when the workflow doesn't reliably work yet (efficiency on a broken thing is wasted effort), when it runs so rarely that the whole monthly bill is tiny, or when the task is genuinely all judgment (e.g. a tricky one-off client proposal) - there, the strong model on every step is the right call and cutting corners just lowers quality.

## 7. When you want to... make your AI robot cheaper without making it worse
1. Pick the AI robot (workflow) you use the most.
2. Write down every job it does, one line each.
3. Look at the last 10 times it ran and count how many times it asked the AI, how many times it had to try again, and how many outside services it called.
4. Next to each job, write "easy" (copying a name or number) or "hard" (needs real thinking).
5. Give easy jobs to plain code or a cheap AI. Keep the expensive AI only for hard jobs.
6. Stop it from trying the same thing again and again.
7. Make it write down what each run cost.
8. Check: one finished job should cost much less than what that job is worth to you. If yes, you're done. If no, repeat from step 4.
