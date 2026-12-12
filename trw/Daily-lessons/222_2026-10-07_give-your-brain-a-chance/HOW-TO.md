# HOW-TO - Make your TitanStudy AI tutor give students the rep before the answer

Applying **Give Your Brain A Chance** to **TitanStudy's AI tutor prompts (titanstudy.com)**.

## 1. What problem this solves
**Are you facing this?** A TitanStudy student opens a quiz question, gets it wrong or doesn't know where to start, types "what's the answer?" into the AI tutor - and the tutor happily gives it. The student clicks "next", feels productive, and then fails the same kind of question on the next quiz. Your tutor is doing the lifting for them. Worse, you're probably doing the same thing yourself when an n8n node breaks or a bot throws an error: paste, fix, forget.

This lesson is the fix when **the goal is learning** - students revising for tests, you learning to build. It is **not** the fix when someone just needs a quick fact to keep moving (a formula they already understand, a date, a definition they'll look up once), or when time really matters more than growth (a live bot losing money right now - fix first, study after).

## 2. Before you start
- **No money, no API key, no server needed** for the method itself. A pen and paper or a notes app is enough.
- To apply it to the TitanStudy tutor you need wherever your tutor's **system prompt** (the hidden instructions the AI reads before every chat) lives - for example your own code / admin panel, or an AI node inside n8n at https://flow.titanstudy.com.
- To test the prompt for free before touching the live site: a free chat account such as https://claude.ai or https://chatgpt.com (paste the prompt in as the first message).
- The ready-made assets are in this folder: `build/think-first-tutor-prompt.md` and `build/stuck-card.md`.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a thinking method - first for you, then built into your tutor.

**Part A - the method for yourself (the "stuck card")**
1. When you hit a problem, **don't open AI yet**. Set a timer: 10 minutes to start (go up to 20-50 as you improve).
2. Write the problem in **one sentence** in your own words.
3. Write **what you know** (facts, what works, what the error says).
4. Write **what you don't know** (the missing pieces).
5. Write **where exactly you are stuck** - one specific spot, not "it doesn't work".
6. Write **one or two things you could try**, and actually try them.
7. If still stuck when the timer ends: ask AI or the captains, and **paste your card in with the question**. That's the context.
8. After you get the answer, write **one line: why it works**. That's connecting the dots.

**Part B - the same method inside the TitanStudy tutor**
1. Open your current tutor system prompt and save a copy (so you can roll back).
2. Add the "think-first" rules from `build/think-first-tutor-prompt.md`: the tutor asks the student what they know and where they're stuck before giving anything.
3. Add **a ladder of help** (hint → bigger hint → worked example of a similar problem → full answer), so the student is never left stranded - the struggle should be productive, not hopeless.
4. Add an **escape hatch**: if the student has made two real attempts, or says "I've tried, show me", the tutor explains fully, then asks them to explain it back in one sentence.
5. Test it in a free chat (Section 4), then paste it into the live tutor.

## 4. Testing
- **For yourself:** after a problem, ask: *"Could I explain this fix to a friend without looking, and would I recognise this problem next time?"* If yes, you did the rep. If you just have working code you can't explain, you skipped it.
- **For the tutor:** paste the prompt into a free chat and play three students:
  - "What's the answer to 3x + 5 = 20?" → **Good output:** the tutor does *not* say x = 5. It asks something like "What do you think the first step is to get x on its own?"
  - "I subtracted 5 and got 3x = 15 but then I'm stuck" → **Good output:** a small hint ("what's the opposite of multiplying by 3?"), not the full answer.
  - "I've tried twice, I really don't get it, please show me" → **Good output:** a full clear walkthrough, then "Can you tell me in one sentence why we divided by 3?"
- If the tutor refuses to ever help, it's too strict - loosen the escape hatch. If it gives the answer on the first message, it's too loose.

## 5. How this exact example was applied
**Before** - a typical tutor system prompt on a quiz site:
> You are TitanStudy's friendly AI tutor. Answer the student's questions clearly and accurately. Explain the correct answer to quiz questions.

Student: "Q7 answer?" → Tutor: "The answer is B, because photosynthesis happens in the chloroplast." The student copies B. Zero reps.

**After** - core of the new prompt (full version in `build/think-first-tutor-prompt.md`):
> You are TitanStudy's tutor. Your job is to make the student better, not just to get them the answer. Before giving any answer, ask the student ONE short question to find out what they already know or where exactly they are stuck. Then help in steps: hint → bigger hint → worked example of a similar problem → full answer. Only move down a step after a real attempt. If the student has made two genuine attempts or clearly asks to see it after trying, explain fully, then ask them to explain it back in one sentence.

Student: "Q7 answer?" → Tutor: "Let's crack it together. Which part of a plant cell do you think deals with sunlight - have you heard of any organelles (tiny parts inside a cell)?" Student: "mitochondria?" → Tutor: "Close - that one makes energy from food. Which one is green and catches light?" Student: "chloroplast!" → Tutor: "Yes - so which option is it, and why?" The student now *owns* the answer.

**Where it lives:** if your tutor runs through n8n at flow.titanstudy.com, this text goes in the **System Message** of the **AI Agent** node (or the system message of the **OpenAI / Anthropic Chat Model** step), fed by the **Webhook** node that receives the student's chat. If the tutor is called straight from your site's code, it goes in the `system` field of the API call. Nothing else in the workflow changes.

## 6. How YOU would apply it
1. In the last week, which bug or problem did I paste into AI **within a minute**, and could I solve the same thing alone today?
2. When I ask the captains or AI a question, does it include **what I know, what I tried, and where exactly I'm stuck**?
3. Does my TitanStudy tutor make students **think before it answers**, or does it just hand over the letter?
4. For my trading bots: do I understand **why** each strategy rule exists, or did I copy rules an AI suggested?
5. If a business owner described a brand-new problem to me tomorrow, would I know how to **break it apart** without a laptop?

**When this is the wrong tool: when speed matters more than learning - a live trading bot bleeding money, a client's workflow down in production, or a boring fact you'll never need to understand (a syntax detail, an API URL). Fix it fast with every tool you have, then do the rep afterwards if it's worth learning. Also don't let "think first" turn into stubbornly wasting hours: if you've done the four questions and tried something real, asking for help is the right move, not a failure.**

## 7. When you want to... learn stuff for real instead of just getting answers
1. Step 1: When you get stuck, don't ask anyone yet.
2. Step 2: Set a 10-minute timer.
3. Step 3: Write down what you know, what you don't know, and the exact spot where you're stuck.
4. Step 4: Try one idea yourself.
5. Step 5: Still stuck? Now ask AI or a person - and show them what you wrote.
6. Step 6: When you get the answer, write one sentence about why it works.
7. Step 7: Make your website's AI tutor do the same to students: ask them a question first, give hints next, and the full answer only after they've really tried.
