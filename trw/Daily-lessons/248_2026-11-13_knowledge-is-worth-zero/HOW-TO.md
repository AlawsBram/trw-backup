# HOW-TO - Turn TitanStudy from "answer giver" into "route picker + action forcer"
Applying **Knowledge Is Worth Zero** to **TitanStudy (titanstudy.com) and its AI tutor prompts**.

## 1. What problem this solves
**Are you facing this?** A student lands on TitanStudy, asks the AI tutor a question, gets a good answer... and leaves. They never come back, because they could have got the same answer from free ChatGPT. Your tutor is selling **the map**, and the map is now free. You can't charge for it, and you can't make people come back for it.

It also shows up in *you*: you have another tutorial to watch on n8n, another thread on "AI tutoring startups", another AI chat about pricing, but the tutor prompt on the site hasn't changed in weeks.

**This IS the fix when:** your product or your own day is mostly *information*, and the people using it (or you) aren't *doing* anything different afterwards.
**This is NOT the fix when:** the problem is technical (the site is broken, the quiz doesn't save scores), or you genuinely lack a basic skill you need for the very next step. In that case, learning that ONE thing *is* the action. Learn it and use it the same day.

## 2. Before you start
- **No money, no API key, no server needed** for the thinking part and for editing the prompt text.
- A text editor, or a free doc (Google Docs: https://docs.google.com).
- Wherever your TitanStudy tutor system prompt lives. If the tutor runs through n8n at **flow.titanstudy.com**, it's the **System Message** field of the **AI Agent** node (or the OpenAI / Anthropic chat model node's "system" message). If it's in your website code, it's the string you send as the `system` message to the AI API.
- *Testing the new prompt live* uses the AI API key you **already** pay for to run the tutor. No new key is needed. To try it for free first, paste the prompt into the free tier of ChatGPT (https://chatgpt.com) or Claude (https://claude.ai).
- The ready-made files in this lesson's `build/` folder:
  - `build/tutor-system-prompt.md`: the "map reader" tutor prompt to paste in.
  - `build/action-audit.md`: a weekly 10-minute checklist for catching yourself map-collecting.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes, followed by one small real change.

1. **Map pass: list what's free.** Write down everything TitanStudy gives a student: explanations, answers, worked examples, quiz questions, AI chat. Next to each, write "free elsewhere? Y/N". Be honest. Explanations and answers are a "Y" (ChatGPT does them).
2. **Route pass: list what needs judgment.** Write what a student *can't* easily get from free AI by themselves:
   - knowing **which topic to study next** given *their* past quiz mistakes,
   - knowing **what to skip** before the exam,
   - a **plan for tonight** that fits the time they have.
   That's judgment, the "which route" part.
3. **Action pass: list what forces doing.** Write what makes a student actually *practise*: a question they must answer before they get the explanation, a timed 5-question set, a "come back tomorrow" check that asks them a question they missed.
4. **Rewrite the tutor's job in one line.** Old job: "answer the student's questions." New job: "**pick the student's next move and make them do it now.**"
5. **Swap the prompt.** Open `build/tutor-system-prompt.md`, fill in the `{{...}}` bits (subject, exam, how weak topics get passed in), and paste it into the tutor's system message. Keep the old prompt saved as `tutor-prompt-OLD.txt` so you can roll back.
6. **Do the same to yourself.** Open `build/action-audit.md` and fill it in for this week. Pick ONE route (the next thing to ship on TitanStudy) and do it within 24 hours.
7. **Set a stop rule.** Before you open another tutorial or AI chat about TitanStudy, write down what you'll *ship* with the answer. If you can't name it, don't open it.

## 4. Testing
**For the prompt (run it in the tutor or in free ChatGPT/Claude):**
- Send: *"What's the quadratic formula?"*
  - **Bad (old, map-seller):** a long explanation, then nothing. The student leaves.
  - **Good (new, map-reader):** a short answer, then *one* practice question they must try right now, plus "tell me your answer and I'll show you the next step".
- Send: *"I have my maths exam Friday, help."*
  - **Good:** it asks one or two quick questions (or reads their weak topics), then gives **a route** ("tonight: 20 min on factorising, skip proofs, then 5 questions") and starts question 1 immediately.
- Count it: of 10 test chats, how many end with the student having **done** something (answered a question)? Aim for 8 or more out of 10.

**For yourself, ask:** *"This week, what did I DO that someone with the same free AI didn't?"* If the answer is "I learned about...", you collected the map. If the answer is "I shipped...", you moved.

## 5. How this exact example was applied
**Project:** the TitanStudy AI tutor, running in an n8n workflow at flow.titanstudy.com: **Webhook** node (the chat message from the site) → **AI Agent** node (with an OpenAI or Anthropic **Chat Model** sub-node, plus **Simple Memory** for chat history) → **Respond to Webhook** node.

**Before (a typical answer-bot system message):**
> You are TitanStudy's friendly AI tutor. Answer the student's questions clearly and accurately with step-by-step explanations. Be encouraging.

What happens: the student asks "how do I find the gradient of a line?", gets a perfect 200-word explanation, and leaves. It's exactly what ChatGPT would give them for free. **TitanStudy sold the map.**

**After (from `build/tutor-system-prompt.md`, shortened here):**
> You are TitanStudy's tutor. Answers are free everywhere, so your job is not to answer. Your job is to **pick the student's next move and make them do it now**.
> 1. If you know their weak topics `{{weak_topics}}`, start there.
> 2. Never explain more than ~80 words before asking them to try something.
> 3. Every reply ends with exactly ONE thing for them to do right now (usually a question).
> 4. If they ask for help with an exam or deadline, give a route: what to do tonight, what to skip, how long it takes...

Same question, new behaviour:
> **Student:** how do I find the gradient of a line?
> **Tutor:** Gradient = rise ÷ run = (y₂ − y₁) ÷ (x₂ − x₁). Your turn: the points (1, 2) and (3, 8). What's the gradient? Just type the number.

**The n8n change:** paste the new text into the **AI Agent** node's *System Message* option. Then add their weak topics by putting an expression like `{{ $json.body.weak_topics }}` into the prompt, and have the site send the student's three lowest-scoring quiz topics in the webhook body. Nothing else in the workflow needs to change.

**What TitanStudy now sells:** judgment (the route, built from *their* quiz data, which ChatGPT doesn't have) plus action (they practise inside the chat). Both are things free knowledge can't replace.

## 6. How YOU would apply it
- Which part of what I sell (TitanStudy, or an agency offer) could a stranger get free from ChatGPT in 30 seconds? Am I charging for *that*?
- What do I know about *this* user (their quiz scores, their exam date, their business's numbers) that free AI doesn't, and am I using it to pick their route?
- Does every interaction end with the user **doing** something, or just **knowing** something?
- In the last 7 days, how many hours did I spend consuming (lessons, threads, AI chats) compared with shipping? What's the ONE route I'm taking this week?
- What did I learn in the last 24 hours that I haven't used yet? Use it today, or admit I didn't need it.

**When this is the wrong tool:** don't use "knowledge is worth zero" as an excuse to skip learning something you truly need for the very next step. If the n8n workflow is broken and you don't understand webhooks, learning webhooks *is* the action. Don't strip all explanation out of the tutor for a student who is completely lost on the basics, either. A route only works once they can read the map at all. And for rare, deep expertise that free AI still gets wrong (exam-board-specific mark schemes, local laws for a client), knowledge still has real value. Learn it properly and charge for it.

## 7. When you want to... make your stuff worth paying for when the answers are free
Step 1. Accept that anyone can get any answer for free now, so "answers" alone aren't worth money.
Step 2. Write down what you give people. Cross out everything they could just ask a free chatbot.
Step 3. What's left is usually two things: helping them **choose** what to do next, and **making them actually do it**.
Step 4. Change your tutor (or your service) so every chat ends with one clear thing to do right now, like a practice question.
Step 5. Use what you know about the person (their past scores, their deadline) to choose that thing for them.
Step 6. Do the same to yourself: stop watching one more video. Pick the next thing to build and build it within a day.
Step 7. Once a week, check: did I *do* things, or did I just *learn* things? Fix the balance.
