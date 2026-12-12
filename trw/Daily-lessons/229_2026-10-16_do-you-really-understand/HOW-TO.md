# HOW-TO - Prove you actually understand an automation you built

Applying **Do You Really Understand** to **your self-hosted n8n automations at flow.titanstudy.com**.

## 1. What problem this solves
**Are you facing this?** You've got workflows running on flow.titanstudy.com that you built by following a YouTube or campus tutorial. They work... until one day a student's quiz result doesn't land in the Google Sheet, or the welcome email goes out saying "Hi undefined". You open the workflow, stare at the nodes, and realise you're not sure what half the expressions (the `{{ }}` bits that pull in data) actually do. So you go back to the tutorial, or paste the error into an AI and pray.

That's the gap this lesson is about: you *have* a working automation, but you don't *understand* it - so the moment anything changes, you're stuck.

**This is the fix when:** you've built something by copying, it works, and you'd struggle to explain it or repair it alone. It's also the fix before you sell the same kind of automation to a client.

**This is NOT the fix when:** you've genuinely never been taught the basics (you need the lesson first - you can't test understanding of something you never learned), or the bug is in someone else's service (for example Google's API is down). This method trains *you*; it doesn't replace reading the error message.

## 2. Before you start
- **Your n8n instance** at flow.titanstudy.com (already self-hosted - no extra cost). If you'd rather not touch live workflows, use a free n8n Cloud trial (https://n8n.io) or run n8n locally with `npx n8n` (needs Node.js from https://nodejs.org).
- **A paper notebook** or a plain notes file. The lesson literally says "use a notebook".
- **n8n docs** for checking yourself *after* you've tried: https://docs.n8n.io (especially "Expressions" - https://docs.n8n.io/code/expressions/ - and "Data structure" - https://docs.n8n.io/data/data-structure/).
- **Optional:** any AI chat (Claude at https://claude.ai or ChatGPT, free tiers are fine) to act as your examiner using the prompt in `build/ai-examiner-prompt.md`.
- **Money:** none. **API key:** none needed for the method itself. **Server:** you already have one; you don't need another.
- The ready-to-use files for this are in `build/`: the test sheet, the break-it drills, and the AI examiner prompt.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes. Do them on **one** workflow at a time.

1. **Pick one workflow you built from a tutorial.** Not your simplest one - pick one you'd feel nervous fixing.
2. **Duplicate it before you touch anything.** In n8n: open the workflow → the `...` menu (top right) → **Duplicate**. Name the copy `PRACTICE - <name>` and keep it **inactive**. You only ever break the copy.
3. **Close everything.** Close the tutorial, close the workflow tab. You're now going from memory.
4. **Pass 1 - Explain it in your own words.** In your notebook, write for each node, in order: *what comes in, what this node does to it, what goes out, and why it needs to exist.* Write the expressions you remember, e.g. "the Gmail node uses `{{ $json.email }}` from the step before". No peeking.
5. **Pass 2 - Mark your gaps.** Now open the workflow and compare with what you wrote. Circle every node or expression you got wrong, forgot, or wrote "not sure" next to. That list is your real to-learn list (the lesson's "you've just identified what you need to work on").
6. **Pass 3 - Predict, then break.** Pick one drill from `build/break-it-drills.md` (for example "rename the `score` field to `quizScore` in the incoming data"). **Before** running it, write down: which node will fail first, what the error or wrong output will look like, and why. Then run it on the practice copy.
7. **Pass 4 - Fix it alone.** Fix it without the tutorial and without AI for at least 15 minutes. Use only the n8n execution view (click each node to see its input and output) and the official docs. Write one sentence on **why** it broke.
8. **Pass 5 - Rebuild from blank.** On a fresh canvas, rebuild the core of the workflow (trigger + the 2-3 main nodes) from memory. It doesn't have to be pretty - it has to work.
9. **Pass 6 - Explain it to a "client".** Write 3-4 sentences as if to a tutoring business owner: what problem it solves, what happens step by step, and what you'd check first if it stopped working.
10. **Score yourself** using `build/understanding-test.md`, and put the date at the top. Repeat on the circled gaps next week.

## 4. Testing
Ask yourself this one question:

> **"If someone renamed one field or removed one node in this workflow right now, could I tell them what would break and fix it - without opening the tutorial or asking AI?"**

You did it right if:
- Your Pass 3 prediction matched what actually broke (right node, roughly right reason).
- Your Pass 4 fix worked and you can say *why* in one sentence.
- Your Pass 5 rebuild runs and produces the same output as the original for the same test input.
- Your notebook explanation would make sense to a friend who's never used n8n.

If any of those failed - that's not failure, that's the lesson working. The failed item is your next thing to study.

## 5. How this exact example was applied
*(A worked walkthrough on a typical TitanStudy workflow - swap in your own node names.)*

**The workflow:** "Quiz result → AI feedback → Sheet + email" on flow.titanstudy.com. Built by following a tutorial. Nodes:

1. **Webhook** node (POST, path `quiz-result`) - TitanStudy sends `{ "name", "email", "quiz", "score", "answers" }`.
2. **Edit Fields (Set)** node - keeps `name`, `email`, `quiz`, `score`.
3. **IF** node - `score` is less than `60`?
4. **Basic LLM Chain** node (with a chat model attached) - prompt: *"Write 3 friendly sentences of study advice for {{ $json.name }}, who scored {{ $json.score }}% on {{ $json.quiz }}."*
5. **Google Sheets** node - Append Row to the "Quiz Results" sheet.
6. **Gmail** node - sends the feedback to `{{ $('Edit Fields').item.json.email }}`.

**Before (information only):** Notebook Pass 1 said: "Webhook gets the quiz, some Set node, IF checks the score, AI writes feedback, saves to sheet, emails it." Asked *why* the email uses `$('Edit Fields').item.json.email` instead of `$json.email`, the answer was "the tutorial did that". Couldn't say why the webhook URL in TitanStudy had to be the one *without* `-test` in it.

**The break (Pass 3):** Drill = "the website now sends `quizScore` instead of `score`."
- *Prediction written first:* "The IF node will fail."
- *What actually happened:* nothing failed loudly. The Edit Fields node passed `score` as empty, the IF node compared empty with 60 and sent **every** student down the "false" branch, and the LLM wrote "you scored % on Algebra" - a silent bug, not a red error.
- *Why (one sentence, written after fixing):* "The expression `{{ $json.body.score }}` points at a field that no longer exists, so it returns nothing instead of crashing, and everything downstream quietly uses nothing."
- *Fix:* changed the Edit Fields mapping to `{{ $json.body.quizScore }}`, and set the field type to **Number** so a missing value shows up clearly.

**After (understanding):** The notebook now explains each node's input → output, and the student knows: (a) the Webhook puts the posted data under `body`, (b) `$json` means "the data coming into *this* node", which after the LLM node no longer contains the email - so `$('Edit Fields').item.json.email` reaches back to an earlier node, (c) the `/webhook-test/` URL only works while you're clicking "Listen for test event" in the editor, the `/webhook/` URL only works when the workflow is **active**. The rebuild from blank (Webhook → Edit Fields → IF → LLM → Sheets → Gmail) then works from memory. One more gap was found and logged: not sure how the IF node treats `"75"` (text) vs `75` (number) - next week's study item.

## 6. How YOU would apply it
- **Which workflow on flow.titanstudy.com would I be scared to fix if it broke tonight?** That's the one to test first.
- **For each node, can I say what goes in and what comes out without clicking it?** Where I can't, I don't understand it yet.
- **If TitanStudy changed one field name, which of my automations would silently produce wrong output instead of erroring** - and would I even notice?
- **Could I rebuild my most important workflow on a blank canvas in under an hour without the tutorial?**
- **Could I explain this automation to a tuition-centre owner in plain words, and tell them what I'd do if it broke?** If not, I'm not ready to sell it.

**When this is the wrong tool: when you're brand new to something and haven't learned the basics yet (learn first, test after), when a live workflow is broken right now and students are waiting (fix it fast with any help you can get, then do this test on a copy later), or when the thing is a one-off you'll never touch again - testing deep understanding of throwaway work is wasted time.**

## 7. When you want to... check whether you really learned something (the plain-English version)
1. **Step 1:** Pick one thing you made by copying someone else's instructions.
2. **Step 2:** Make a spare copy so you can't break the real one.
3. **Step 3:** Close the instructions. Don't look.
4. **Step 4:** Write down, in your own words, how it works, step by step, and why each step is there.
5. **Step 5:** Open it and compare. Every bit you got wrong or forgot goes on a "to learn" list.
6. **Step 6:** Change one small thing on the spare copy. Before you try it, guess what will go wrong.
7. **Step 7:** Try it. Then fix it yourself, without the instructions, and write one sentence on why it broke.
8. **Step 8:** Build it again from nothing, from memory.
9. **Step 9:** Explain it to someone (real or pretend) who's never seen it.
10. **Step 10:** Whatever you got stuck on is what you study next. Getting stuck isn't failing - it's finding out exactly what to learn.
