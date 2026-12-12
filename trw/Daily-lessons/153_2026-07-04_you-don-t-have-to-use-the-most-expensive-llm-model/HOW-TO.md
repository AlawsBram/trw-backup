# HOW-TO - Split your AI work into "strategist" and "worker" models
Applying *You Don't Have To Use The Most Expensive LLM Model All Of The Time* to your self-hosted n8n automations at flow.titanstudy.com (the TitanStudy quiz-generation workflow).

## 1. What problem this solves
**Are you facing this?** Your n8n workflow at flow.titanstudy.com sends every single call - "plan a quiz on GCSE photosynthesis", "write question 7", "turn this into JSON", "fix the spelling in the explanation" - to the same top-tier model. Your API bill climbs every week, runs are slow, and when a quiz comes out wrong your first thought is "I need the newer model" instead of "my prompt was vague". Or worse: you've stopped building a new TitanStudy feature because you're waiting for a model launch or another subscription.

**This is the fix when:** you have a workflow with many AI steps, and some steps need real thinking (planning, deciding what's correct, debugging) while others are repetitive (writing 20 similar questions from a clear spec, reformatting, summarising).

**This is NOT the fix when:** your output is wrong because the input data is wrong (garbage in, garbage out), when the workflow only has one small AI call (the savings are tiny - just ship it), or when every step genuinely needs deep reasoning (e.g. checking hard maths answers - keep the strong model there).

## 2. Before you start
- **Your n8n instance** at flow.titanstudy.com (self-hosted, so no extra n8n cost). Docs: https://docs.n8n.io
- **One API account that can reach both a strong and a cheap model.** Easiest: **OpenRouter** (https://openrouter.ai) - one API key (a secret password that lets your code use the service), hundreds of models, including some marked `:free`. Browse models and prices at https://openrouter.ai/models.
  - Alternatives you may already have: DeepSeek API (https://platform.deepseek.com), Z.ai (https://z.ai), OpenAI (https://platform.openai.com), Anthropic (https://console.anthropic.com).
- **Money:** the method itself costs nothing. Running it needs an API key; with free models it can be close to £0, with paid models it's pay-per-use (you pay per token - a token is roughly ¾ of a word).
- **No new server** - it runs inside the n8n you already host.
- The ready-made files in `build/`: `model-routing-card.md` (the checklist + both prompts) and `n8n/workflow.json` (importable workflow).

## 3. Step-by-step
1. **List every AI step** in the workflow you're improving. In n8n, open the workflow and write down each node that calls an LLM (OpenAI node, AI Agent node, HTTP Request to an AI API).
2. **Label each step THINK or DO** using the card in `build/model-routing-card.md`:
   - THINK = planning, deciding structure, judging correctness, debugging, anything where a mistake ruins everything after it.
   - DO = following a clear spec, repeating a pattern, reformatting, extracting, translating, short rewrites.
3. **Put the strong model only on THINK steps.** Usually that's one call at the start (the plan) and maybe one at the end (a review).
4. **Make the THINK step output a strict plan.** The strategist prompt must return JSON (a structured text format computers can read, like `{"questions":[...]}`) with one small, self-contained task per item. The clearer the plan, the cheaper the worker can be.
5. **Put a cheap or free model on DO steps**, and give it only its one task from the plan plus the exact output format.
6. **Run it on 3 real inputs** (e.g. three real TitanStudy topics) and compare with your old all-expensive version.
7. **If a DO step's output is bad, fix the instruction first** (add an example, tighten the format). Only if it's still bad after two prompt fixes, move that one step up to a mid-tier model.
8. **Ship it** - activate the workflow. Then stop comparing models for this workflow for at least two weeks and build the next feature.

## 4. Testing
- **Build test:** run the imported workflow with a topic like "Photosynthesis, GCSE Biology, 5 questions". Good output: the Strategist node returns a JSON plan with 5 question specs; the Worker node runs 5 times; the final "Collect quiz" node outputs 5 questions, each with `question`, `options` (4), `answer`, `explanation`, plus a `usage` summary showing tokens used by the strategist and the worker.
- **Quality check:** would you put these questions on titanstudy.com without edits? If 4 out of 5 are fine, the split works - fix the prompt for the weak one.
- **Cost check:** in OpenRouter's Activity page (https://openrouter.ai/activity) compare the cost of one run against one run of your old workflow. The worker calls should be a small fraction of the total.
- **Mindset check - ask yourself:** *"In the last week, did I ship something, or did I mostly read about models?"* and *"Could I explain why each step uses the model it uses?"* If yes to both, you did it right.

## 5. How this exact example was applied
**Workflow:** "TitanStudy - Generate topic quiz" on flow.titanstudy.com.

**Before:**
`Webhook` (topic from the TitanStudy admin page) -> `OpenAI` node (top model) "Write 10 multiple-choice questions on {{topic}} for {{level}} with answers and explanations, return JSON" -> `Code` (parse JSON) -> `HTTP Request` (save to TitanStudy database).
One giant call to the most expensive model. Problems: sometimes returned broken JSON for 10 questions at once, questions overlapped each other, and every quiz cost the top-model price for all ~4,000 output tokens.

**After (the file `build/n8n/workflow.json`):**
1. `Manual Trigger` (swap for a `Webhook` node in production)
2. `Set` node **"Quiz settings"**: `topic`, `level`, `count`, `strategist_model`, `worker_model`.
3. `HTTP Request` **"Strategist - plan quiz"** -> `POST https://openrouter.ai/api/v1/chat/completions` with the **strong** model. Prompt (shortened):
   > "You are the lead examiner for TitanStudy. Plan a {{count}}-question multiple-choice quiz on {{topic}} for {{level}}. Each question must test a DIFFERENT learning point and the set must go from easy to hard. Return ONLY JSON: {"questions":[{"n":1,"learning_point":"...","difficulty":"easy|medium|hard","common_misconception":"...","question_style":"..."}]}"
4. `Code` **"Split plan into tasks"** - parses the JSON and outputs one n8n item per question spec.
5. `HTTP Request` **"Worker - write one question"** -> same endpoint with the **cheap** model, runs once per item. Prompt (shortened):
   > "Write ONE multiple-choice question for {{level}} students. Learning point: {{learning_point}}. Difficulty: {{difficulty}}. Use this misconception as one wrong option: {{common_misconception}}. Return ONLY JSON: {"question":"...","options":["A","B","C","D"],"answer":"A","explanation":"max 2 sentences"}"
6. `Code` **"Collect quiz"** - parses each answer, combines into one quiz, adds a token-usage summary.

**Result:** the expensive model does the one job where judgement matters (choosing what to test and in what order - the "architect drawing"). The cheap model does ten small, well-defined writing jobs. Smaller outputs mean fewer broken JSON replies, no overlapping questions (the plan prevents it), and most of the tokens are now billed at the cheap rate.

## 6. How YOU would apply it
- Which of my n8n workflows sends **every** step to my most expensive model, and which of those steps is just "follow the spec"?
- Is there a project I've **paused** because I'm waiting for a new model or subscription - and what would I ship this week with the model I already have?
- When output was bad last time, did I **rewrite the prompt** or did I **switch the model**? Which one actually fixed it?
- Can I write my next TitanStudy feature as **5-10 small numbered tasks**? If not, that's the job for the strong model today.
- For my Polymarket bots and research tooling: is the expensive model reading every headline, when a cheap model could filter and only hand the strong model the 5% that matter?

**When this is the wrong tool: if the workflow is a single small AI call, splitting it adds complexity for pennies of savings - just ship it. If every step is high-stakes reasoning (marking hard maths, deciding real-money trades, legal or medical wording), keep the strong model on all of it. And if the output is wrong because your data or requirements are wrong, no model choice - cheap or expensive - will fix it; fix the input and the plan first.**

## 7. When you want to... spend less on AI and actually finish your project
1. **Step 1:** Stop shopping for a new AI. The one you have is good enough to start.
2. **Step 2:** Write down every job you ask the AI to do in your project.
3. **Step 3:** Put a mark next to the jobs that need real thinking (making the plan, fixing a hard problem). Everything else is "just doing".
4. **Step 4:** Give the thinking jobs to your best (most expensive) AI. Ask it to give back a clear, numbered list of small tasks.
5. **Step 5:** Give each small task to a cheaper or free AI, one at a time, with a clear example of what the answer should look like.
6. **Step 6:** Check the results. If one is bad, make your instructions clearer before blaming the AI.
7. **Step 7:** Launch it. Then improve it next week - and don't get distracted by the next shiny AI release.
