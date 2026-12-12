# HOW-TO - Find your "why" and use it to steer your work
Applying *You're Not Just Building A Business* to **TitanStudy** (titanstudy.com, your tutoring and quiz website and its AI tutor).

## 1. What problem this solves
**Are you facing this?** You've got TitanStudy, n8n flows on flow.titanstudy.com, the Polymarket bots and agency outreach all competing for the same evenings. Some weeks TitanStudy earns nothing, and you start thinking "why am I even doing this?" You jump to whatever looks shiniest, like a new bot idea or a new feature, finish nothing, and feel guilty. Or you imagine hitting a revenue number and can't say what would come after it.

**This is the fix when** your problem is direction and staying power: too many options, motivation that rises and falls with income, or no clear way to say no to things.

**This is NOT the fix when** the problem is a skill or a technical gap. If your quiz page is broken, your n8n webhook errors, or you don't know how to get students, a purpose statement won't fix it. You need the matching build or sales lesson. Purpose decides *what* to work on and keeps you going. It doesn't do the work for you.

## 2. Before you start
- **Something to write on.** A paper notebook works, or a free notes app such as Google Docs (https://docs.google.com), Notion (https://www.notion.so) or Obsidian (https://obsidian.md).
- **The worksheet in this lesson's folder:** `build/purpose-compass.md`. Copy it and fill it in.
- **About 30 minutes of quiet time** for the first pass, then **5 minutes a week**.
- **No money, no API key** (a password-like code that lets your program use an online service), **no server.** It's pure thinking.

## 3. Step-by-step
1. **The money question.** Write down: "I want TitanStudy to make money because…" Finish the sentence.
2. **The 5 whys** (keep asking "why?" to whatever you just wrote, about five times, until you reach the real reason). Stop when the answer makes you feel something. That last answer is your **core why**.
3. **Write a one-sentence purpose.** Use this pattern: *"I'm building ___ so that ___, which matters to me because ___."* Keep it simple and personal. The lesson says it doesn't have to change the world.
4. **The zero-income test.** Ask: "If TitanStudy earned £0 for the next 3 months, would this sentence still make me open the laptop?" If not, go back to step 2 and dig deeper.
5. **The "what's next?" test.** Write your money target, for example "£1,000 a month from TitanStudy". Underneath, write what you'd do the day after you hit it. If you get a blank, your purpose has to reach past the number.
6. **Turn the purpose into a filter.** List everything on your plate this week. Score each item 0–2 on "how much does this move my why forward?" (0 = not at all, 1 = a bit, 2 = directly). Give 2s your best hours, give 1s whatever time is left over, and park or delete the 0s.
7. **Write an anchor line for bad days.** This is one short line you read when you feel like quitting, for example "Every quiz I ship is a kid who didn't fail a test alone." Stick it where you'll see it: your monitor, your phone lock screen, or the top of your README.
8. **Add a journey check.** Each week, write down one thing you *learned* or *became better at*, not only what you earned. This is the lesson's "enjoy becoming the person" part.
9. **Review every month.** Re-read the purpose sentence. The lesson says your purpose can change, so edit it if it no longer feels true.

## 4. Testing
This is an idea lesson, so the test is a set of honest questions to ask yourself:
- **"Can I say my why in one breath, without the word 'money'?"** If yes, step 3 worked.
- **"Did my purpose actually change what I did this week?"** Look at your 0-scored items. If you still spent hours on them, the filter isn't being used.
- **"On the last bad day, did I read my anchor line, and did it help me keep going?"** If you forgot it existed, put it somewhere more visible.
- **"Does my week have at least one 'learned' entry?"** If it's always empty, you're only chasing the destination.

Good output looks like this: one purpose sentence, one anchor line, and a short scored task list where the 2s clearly win.

## 5. How this exact example was applied
**Project: TitanStudy (titanstudy.com) and its AI tutor prompts.**

**Before.** The task list for the week, with no purpose behind it, done in whatever order felt exciting:
- Add a dark-mode toggle to titanstudy.com
- Build an n8n flow that posts TitanStudy memes to 5 social sites
- Rewrite the AI tutor system prompt so it explains mistakes step-by-step
- Add 20 new GCSE maths quiz questions
- Set up a fancy analytics dashboard
- Purpose, if anyone asked: *"Make TitanStudy profitable."*

**The 5 whys, worked through:**
- Why do I want TitanStudy to make money? → So I don't depend on a job I hate.
- Why does that matter? → So I have freedom over my time.
- Why TitanStudy and not anything else? → Because I know what it's like to be stuck on homework with nobody to ask.
- Why does that matter? → Because good help shouldn't only be for kids whose parents can pay for a private tutor.
- **Core why:** helping students who'd otherwise be stuck alone, while building my own freedom.

**After.**
- **Purpose sentence:** *"I'm building TitanStudy so that any student stuck on homework gets patient, clear help at any hour, which matters to me because I used to be that stuck kid, and it's how I earn my own freedom."*
- **Zero-income test:** yes, I'd still ship a better quiz even with £0 coming in. Pass.
- **What's-next test:** the target is £1,000 a month. After that: a free tier for students who can't pay, and more subjects. The purpose goes past the number. Pass.
- **Scored task list:**
  | Task | Score | Decision |
  |---|---|---|
  | Rewrite AI tutor prompt to explain mistakes step-by-step | **2** | Best hours, do first |
  | Add 20 new GCSE maths quiz questions | **2** | Do this week |
  | n8n flow (Webhook → OpenAI node → Gmail node) that emails each student a "what you got wrong + why" recap after a quiz | **2** | New task, added *because of* the purpose |
  | Analytics dashboard | 1 | Only the "which questions do students fail most" chart |
  | Dark-mode toggle | 0 | Parked |
  | Meme-posting n8n flow | 0 | Deleted |
- **The purpose also goes into the product.** The first line of the AI tutor system prompt (the hidden instructions the AI reads before every chat) changes:
  - *Before:* `You are TitanStudy's AI tutor. Answer the student's question.`
  - *After:* `You are TitanStudy's AI tutor. Your job is to make sure no student feels stuck alone. Never just give the answer: find where their thinking went wrong, explain that step kindly in simple words, then give them one similar question to try themselves.`
- **Anchor line** at the top of the TitanStudy README: *"Every quiz I ship is a kid who didn't fail a test alone."*

The result: two tasks were cut, one valuable task was added, the tutor prompt now carries the mission, and there's a reason to keep going in a month with no sales.

## 6. How YOU would apply it
1. If every one of my projects made £0 next month, which one would I *still* want to work on, and why that one?
2. What is the sentence after "so that…" for TitanStudy, and does it mention a real person (a student, my family, my future self)?
3. Which tasks on my current list score 0 against my why, and am I brave enough to delete them?
4. When I hit my money target, what's the very next thing I'd do? Can I write it down right now?
5. What did I *become better at* this week, apart from what I earned?

**When this is the wrong tool:** Don't reach for a purpose exercise when the problem is practical. If a workflow is broken, you need a skill you don't have yet, or you simply haven't done the outreach, fix that directly. And don't use "finding my purpose" as a reason to put off real work for weeks: give the first pass 30 minutes, then go and build. Purpose is a compass, not the engine. If you feel low for weeks on end and it isn't about work at all, talk to a real person you trust rather than a worksheet.

## 7. When you want to... know why you're doing all this, so you keep going and stop wasting time
1. **Step 1:** Write "I want this to make money because…" and finish the sentence.
2. **Step 2:** Ask "why?" about your answer, then again, about five times, until it feels real.
3. **Step 3:** Squeeze it into one sentence: "I'm building ___ so that ___."
4. **Step 4:** Ask yourself: "Would I still do this if it made nothing for 3 months?" If not, dig deeper.
5. **Step 5:** List this week's jobs. Keep the ones that help your sentence and drop the ones that don't.
6. **Step 6:** Write one short line to read on bad days and stick it where you'll see it.
7. **Step 7:** Every week, write one thing you got better at, not just what you earned.
8. **Step 8:** Once a month, re-read your sentence and change it if it's no longer true.
