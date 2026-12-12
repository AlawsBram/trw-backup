# HOW-TO - Make your AI tutor answer fast enough that students don't leave

Applying **Latency Trap (TTFT)** to **the TitanStudy AI tutor (titanstudy.com), powered by your self-hosted n8n at flow.titanstudy.com**.

## 1. What problem this solves
**Are you facing this?** A student on TitanStudy types "I don't get question 4 on the quadratics quiz" into the AI tutor... and stares at a spinner. Behind the scenes your n8n workflow is: figuring out what kind of question it is, looking up the quiz and the student's past answers, writing an explanation, checking it against your tutor rules, then cleaning it up - one step after another, all on a big model. 15-45 seconds later the answer appears. By then the student has tabbed back to YouTube or decided "this site is broken".

This **is** the fix when: a real person is sitting in front of a screen waiting for an AI answer (tutor chat, quiz feedback, a lead-capture chatbot you sell to a client).

This is **not** the fix when: nobody is waiting live - e.g. a nightly n8n job that grades quizzes, writes weekly progress emails, or your Polymarket research digest. There, slow-but-thorough is fine; optimise for quality and cost, not speed. (Exception: trading bots, where speed matters for a *different* reason - prices move - not because of human attention.)

## 2. Before you start
- **Your n8n instance** - flow.titanstudy.com (already have it). Streaming responses need a recent n8n version (1.10x or newer has "Streaming" on the Webhook / Chat Trigger + AI Agent). Check under *Settings -> About*. Update guide: https://docs.n8n.io/hosting/installation/updating/
- **A free Groq account** for the small fast model - https://console.groq.com (free tier, needs an **API key** but **no money**). Model to use: `llama-3.1-8b-instant`.
- **Your existing big-model key** (OpenAI / Anthropic / whatever the tutor already uses) - you only keep it for the final explanation-writing step.
- **Python 3** (free, https://www.python.org/downloads/) to run the TTFT meter in `build/main.py`. It also has a `--demo` mode that needs **no API key and no server**.
- **Browser DevTools** (F12 -> Network tab) - free, already in Chrome/Firefox - to watch real timings on titanstudy.com.

No server beyond the n8n you already run. Cost: £0 to test.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method you run on any AI flow.

1. **Draw the chain.** Open the tutor workflow in n8n. Write every node in order on paper, e.g. `Webhook -> Classify (GPT) -> Get quiz (Postgres) -> Get student history (HTTP) -> Draft (GPT) -> Critique (GPT) -> Final (GPT) -> Respond to Webhook`.
2. **Time it.** Run it 5 times from the website. In n8n's *Executions* list, open each run - every node shows how long it took. Write the number next to each node. Also note the total. (Or run `python build/main.py --url ...` to time your webhook.)
3. **Measure TTFT separately from total time.** TTFT = seconds until the *first word* appears for the student. Right now it probably equals the total, because nothing shows until the end. That's the core problem.
4. **Pass 1 - Shrink the brain surgeons.** For each AI node ask: "Is this a hard thinking job or a sorting job?" Sorting jobs (classify topic, detect language, yes/no "is this about a quiz?", pull out the question number) -> switch to Groq `llama-3.1-8b-instant` and make it output JSON only, e.g. `{"route":"quiz_help","question":4}`.
5. **Pass 2 - Untangle the chain.** For each step ask: "Does it need the previous step's output?" Fetching the quiz and fetching the student's history don't need each other -> run them together. In n8n, branches normally run **one after another**, so for true parallel use one **Code** node that fires both requests with `Promise.all` (see section 5), or call sub-workflows with *Execute Workflow* (with "Wait for completion" off where you don't need the result).
6. **Pass 3 - Cut dead weight.** Look at the Critique and Final-polish steps. Do they change the answer often? Fold your tutor rules into the main system prompt instead and delete those nodes. Fewer model calls = less waiting.
7. **Pass 4 - Stream it.** Replace "wait for everything then *Respond to Webhook*" with streaming: set the Webhook (or Chat Trigger) to **Streaming** response and turn on streaming in the AI Agent node, then make the TitanStudy chat widget read the stream and append words as they arrive. While the stream is starting, instantly show a status line like *"Looking at question 4..."* (that's the **optimistic UI** - showing progress before the real answer exists).
8. **Re-time.** Repeat step 2. Write the new TTFT and total next to the old ones.

## 4. Testing
- **Run:** `python build/main.py --url https://flow.titanstudy.com/webhook/<your-tutor-path> --message "Explain question 4" --runs 5` (or `--demo` to see the idea with no setup).
- **Good output looks like:** `TTFT median: 0.38s | total median: 6.1s`. TTFT under ~0.4-1 s, and **the student sees words moving well before 4 seconds**. Total can still be several seconds - that's fine if text is flowing.
- **Bad output:** TTFT almost equal to total (e.g. `TTFT 14.8s | total 15.0s`) - means you are still not streaming.
- **Self-check question:** *"If I sit my little cousin in front of the tutor, do they ever stare at a frozen screen long enough to say 'is it broken?'"* If yes, you're not done.
- **Quality check:** Ask the same 10 real student questions before and after. Answers should be as good. If quality dropped, you cut a step that mattered - put it back, but in parallel or off the waiting path.

## 5. How this exact example was applied
**Before** (typical "masterpiece" tutor workflow on flow.titanstudy.com - everything in a line, all on a flagship model):

```
Webhook (Respond: "Using 'Respond to Webhook' node")
 -> OpenAI: "Classify this student message"          ~2.0s
 -> Postgres: get quiz question                        ~0.3s
 -> HTTP Request: get student's past attempts          ~0.8s
 -> OpenAI: draft explanation                          ~9.0s
 -> OpenAI: critique against TitanStudy tutor rules    ~6.0s
 -> OpenAI: final rewrite                              ~8.0s
 -> Respond to Webhook                                 
TTFT = total = ~26s. Student sees a spinner the whole time.
```

**After:**

```
Webhook (Respond: Streaming)
 -> HTTP Request -> Groq llama-3.1-8b-instant  (router)     ~0.1-0.3s
      system prompt: "Return ONLY JSON:
       {\"route\":\"quiz_help|study_tip|account|off_topic\",\"question_no\":number|null}"
 -> Switch node on {{$json.route}}
     quiz_help ->
       Code node (parallel fetch)                              ~0.8s (not 1.1s)
       -> AI Agent (big model, streaming ON)
          system prompt now includes the TitanStudy tutor rules
          (so the separate critique + rewrite nodes are deleted)
     account / off_topic -> fixed instant reply, no big model at all
TTFT ≈ 1-1.5s, first sentence readable while the rest is written.
Front end shows "Looking at question 4..." within 100ms of clicking Send.
```

The parallel-fetch Code node (n8n "Code" node, JavaScript, Run Once for All Items):

```javascript
const q = $input.first().json;
const [quiz, history] = await Promise.all([
  this.helpers.httpRequest({ url: `https://titanstudy.com/api/quiz/${q.quiz_id}/question/${q.question_no}`, json: true }),
  this.helpers.httpRequest({ url: `https://titanstudy.com/api/students/${q.student_id}/attempts?limit=5`, json: true }),
]);
return [{ json: { ...q, quiz, history } }];
```
(The URLs are examples - point them at wherever TitanStudy really stores quiz questions and attempts.)

What changed and why, in lesson words: **micro-model routing** (Groq 8B instead of GPT for sorting), **parallel execution** (Promise.all), **cut dead weight** (critique + rewrite merged into the prompt), **streaming + optimistic UI** (words and a status line appear immediately). Two of the old six model calls are gone and the router is ~20x faster.

## 6. How YOU would apply it
1. Which of my flows has a **real human waiting** in real time - and what's its TTFT right now, measured, not guessed?
2. Which AI nodes are only **sorting, labelling or extracting**? Could an 8B model on Groq do them in JSON?
3. Which steps **don't need each other's output** and could fire at the same time?
4. Which agent/critique steps would a student **never notice** if I deleted them?
5. When a client asks me for a chatbot (agency work), can I **show them a TTFT number** in the demo as a selling point - "answers start in under a second"?

**When this is the wrong tool:** when nobody is watching the screen - background n8n jobs, nightly quiz grading, weekly reports, research summaries - chasing milliseconds there wastes your time; spend it on accuracy and cost instead. Also don't downgrade to a tiny model for steps that genuinely need deep reasoning (e.g. explaining a tricky maths proof): a fast wrong answer is worse than a slower right one. And don't make things parallel if step B truly needs step A's answer - you'll just get bugs.

## 7. When you want to... make your AI answer feel instant (the plain-English version)
1. Time how long someone waits before they see **any** words from your AI. If it's more than about 4 seconds, people will think it's broken.
2. Write down every step your AI system does, in order.
3. For every easy step (just sorting or labelling), use a small, quick, cheap AI instead of the big expensive one.
4. For steps that don't need each other, do them at the same time instead of one after another.
5. Delete steps that don't really make the answer better.
6. Show the answer word by word as it's being written, and show a little "working on it..." message straight away, instead of a blank spinner.
7. Time it again. The first words should now appear in about half a second to a second.
