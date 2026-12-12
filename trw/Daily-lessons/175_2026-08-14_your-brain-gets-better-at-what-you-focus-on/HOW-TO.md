# HOW-TO - Dissect a broken workflow node by node (and log the win)

Applying *Your Brain Gets Better at What You Focus On* to the student's self-hosted n8n automations at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** You open n8n at flow.titanstudy.com and see a red execution. The TitanStudy quiz generator returned garbage, or the AI tutor answered with "I don't have enough information", or the lead-gen flow sent zero emails overnight. Your first thought is "n8n is being weird", "the AI is dumb today" or "I'm not good enough at this". So you start changing random things: you rewrite the prompt, swap the model, restart the Docker container (the box your n8n server runs in), and an hour later it's still broken and you feel worse.

This lesson fixes **how you react**. Instead of "it's broken", you find *which one node* broke, *what it got* and *what it should have got*. Then you keep a log of every fix, so your brain builds real proof that you can solve these problems.

**This is the fix when:** something that used to work (or should work) is failing and you don't yet know where.
**This is NOT the fix when:** you already know exactly what's wrong (just fix it), the whole server is down (that's a hosting problem: check the server, Docker and your domain first), or the idea itself is bad. A perfectly debugged workflow nobody wants is still useless.

## 2. Before you start
- **Your n8n instance** (flow.titanstudy.com). You already have it. Docs on reading past runs: https://docs.n8n.io/workflows/executions/
- **n8n's "Pin data" and "Execute step" features** (built in, free) so you can re-run one node at a time: https://docs.n8n.io/data/data-pinning/
- **The two files in this lesson's `build/` folder:**
  - `build/bug-dissection-checklist.md`: the questions to run on every broken workflow.
  - `build/evidence-log.md`: your reps tracker (a running list of problems you solved).
- Optional: a free text editor or a Notion/Google Doc page if you'd rather keep the log there.

**Cost:** no money, no new API key, no new server. You only use what you already run.

## 3. Step-by-step
1. **Catch the first reaction.** When you see the red run, say (or type) the panic sentence out loud: "the AI is stupid". Then write "→ dissect" next to it. That's the switch from problem-focus to solution-focus.
2. **Open the failed execution, not the editor.** In n8n go to *Executions*, click the failed run. You see the real data that went through each node *on that run*, which is more honest than guessing.
3. **Walk left to right, one node at a time.** Click each node and look at its INPUT and OUTPUT panels. For each one ask: *does this look right?* Stop at the **first** node where the output is wrong, empty, or an error. That is your suspect. (The node that shows red is often *not* the real origin. It's just where the damage became visible.)
4. **Fill in the four boxes for that node** (from the checklist):
   - What exactly failed? (the error text or the wrong value)
   - Expected input vs actual input.
   - Expected output vs actual output.
   - What changed since the last successful run? (credential, field name, prompt, API version, the data source)
5. **Go one step back if the input is already wrong.** If the suspect node got bad input, the real problem is upstream (earlier in the flow). Move to the node before it and repeat step 4. Keep narrowing until a node gets *good input* and produces *bad output*. That's the origin.
6. **Prove it with one small test.** Pin the good input data on that node and click *Execute step*. Change ONE thing (a field path, a credential, a line in the prompt) and run again. One change at a time, or you won't know what fixed it.
7. **Fix, run the whole workflow once end to end, then log it.** Add a row to `build/evidence-log.md`: date, workflow, first panic thought, real cause, fix, minutes taken.
8. **Repeat for every bug, including small ones.** The log is the "reps" part of the lesson. Once a week, read it back. That's your brain getting the evidence it needs.

## 4. Testing
- **For the workflow:** the same input that failed now gives the correct output, and a full end-to-end run is green in *Executions*.
- **For the method, ask yourself:** *"Can I name the one node, the expected vs actual data, and the single change that fixed it, in one sentence?"* If your answer is "I changed a few things and now it works", you got lucky and didn't dissect. Your brain learned nothing, so go back and find which change mattered.
- **For the belief part, ask yourself after a few weeks:** *"Does my evidence log have 10+ rows? When something breaks now, is my first thought 'where?' instead of 'why me?'"* If yes, the belief is shifting.

## 5. How this exact example was applied
*(This is a worked example of a very common n8n failure, built on the shape of a TitanStudy workflow. It is not a log of a real incident. Swap in your real node names when you use it.)*

**The workflow:** TitanStudy "Generate quiz" on flow.titanstudy.com. The website sends a topic and difficulty, and n8n returns 5 multiple-choice questions.

Nodes: `Webhook` (POST `/quiz`) → `Set` ("Clean input") → `AI Agent` (with an `OpenAI Chat Model` or `Anthropic Chat Model` sub-node) → `Structured Output Parser` → `Respond to Webhook`.

**Before (problem-focused):**
The quiz page started showing generic questions like "What is a variable?" for every topic, even "Photosynthesis". The first reaction was "the model got worse, the prompt is bad". The prompt was rewritten three times and the model was switched, and nothing changed. That was 1 hour gone and a growing belief of "AI tutoring is too unreliable for me to sell".

The AI Agent prompt at the time:
```
You are TitanStudy's quiz writer. Write 5 multiple-choice questions about {{ $json.topic }}
at {{ $json.difficulty }} level for a 15-year-old. Return JSON only.
```

**After (solution-focused dissection):**
1. Opened the failed run in *Executions*.
2. `Webhook` output: `{ "headers": {...}, "body": { "topic": "Photosynthesis", "difficulty": "medium" } }`. ✅ The data arrived.
3. `Set` ("Clean input") output: `{ "topic": "", "difficulty": "" }`. ❌ **The first wrong node.** Good input, bad output, so this is the origin.
4. Expected vs actual: the Set node used `{{ $json.topic }}`, but the Webhook node puts the sent data *inside* `body`. So the right path is `{{ $json.body.topic }}`.
5. What changed? The website form had been switched from sending query parameters (`?topic=...`) to a JSON POST the week before. Before that, `$json.query.topic` had been edited to `$json.topic` while testing, and it only worked with the old pinned test data.
6. Pinned the real webhook data, changed the two fields to `{{ $json.body.topic }}` and `{{ $json.body.difficulty }}`, ran *Execute step*: `{ "topic": "Photosynthesis", "difficulty": "medium" }` ✅.
7. Full run: 5 real photosynthesis questions. The prompt was never the problem. The agent was "receiving the wrong context", exactly as the lesson says.

**Evidence log row added:**
| Date | Workflow | First panic thought | Real cause (node) | Fix | Minutes |
|---|---|---|---|---|---|
| 2026-12-12 | TitanStudy Generate quiz | "Model got worse / prompt bad" | `Set` read `$json.topic`, data was in `$json.body.topic` | Fixed both field paths | 12 (after dissecting) |

The prompt was also put back to the original short version. The rewrites hadn't helped, and the original was clearer.

## 6. How YOU would apply it
- When my last workflow broke, did I name the **exact node** before changing anything, or did I start changing things at random?
- Which "the AI is dumb" moments in my TitanStudy tutor were actually **wrong or missing context**: empty variables, the wrong student data, a truncated document?
- What did I change in the last week (credentials, Polymarket API endpoints, field names, prompt edits) that I should check **first** next time something breaks?
- What "I can't..." sentence do I say about myself ("I can't sell to businesses", "I can't build reliable bots"), and what **small rep** this week would create one real piece of evidence against it?
- Am I logging my wins, or will my brain call every fix "luck" because I forgot about it by Friday?

**When this is the wrong tool:** Don't dissect node by node when the whole server or n8n instance is down. Check hosting, Docker, disk space and DNS (the system that points flow.titanstudy.com at your server) first. Don't use it to keep polishing a workflow that nobody needs; that's a strategy problem, not a bug. And "create evidence by doing reps" is not an excuse to repeat something that is clearly failing for the same reason. If the same rep keeps failing, stop and dissect *why* before repeating it, or you're training the wrong habit, as the lesson warns.

## 7. When you want to... stop panicking when something breaks and actually find the cause
1. **Notice the panic thought** ("it's broken", "I'm bad at this") and decide to look instead of react.
2. **Look at what really happened**: open the record of the failed run, not your memory of it.
3. **Check each step in order** and stop at the first step where the result looks wrong.
4. **Write two lines**: "It should have been ___" and "It actually was ___".
5. **Ask what changed** since it last worked. That's usually the culprit.
6. **Change one thing**, test, and repeat until it works.
7. **Write the win down** in a list.
8. **Do this every time.** After enough wins written down, your brain stops believing "I can't" because it has a list proving you can.
