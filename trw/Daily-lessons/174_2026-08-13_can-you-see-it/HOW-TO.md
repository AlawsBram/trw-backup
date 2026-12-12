# HOW-TO - Draw the full picture before you let limits in
Applying Can You See it to TitanStudy (titanstudy.com, the tutoring and quiz website, plus its AI tutor and n8n automations).

## 1. What problem this solves
**Are you facing this?** You open your laptop to "improve TitanStudy" and you end up tweaking one quiz page or rewording one line of the AI tutor prompt. Bigger ideas come up, like a tutor that remembers each student's weak topics, automatic weekly reports to parents, or quizzes that build themselves from a syllabus. Each one dies in about two seconds: "I don't know how to build that", "the API would cost too much", "that's a team's job, not mine". Months go by and the site grows in small steps, because you only ever plan what you already know how to build.

**This is the fix when:** you're planning something new (a feature, a system, a business direction, a client offer) and your plans keep coming out small, or you can't say what "finished" looks like.

**This is not the fix when:** the picture is already clear and you're stuck on execution (a broken n8n node, a bug, a deadline). Then you need to build, not draw. It also isn't a reason to spend money you don't have. The vision comes first, but you still go through the reality pass before you spend anything.

## 2. Before you start
- **A blank sheet of paper and a pen.** Honestly the best tool. Free.
- Or a free online whiteboard: **Excalidraw** (https://excalidraw.com, no account needed) or **tldraw** (https://www.tldraw.com).
- Optional: any AI chat (https://claude.ai or https://chatgpt.com, free tier is fine), used with the prompt in `build/vision-coach-prompt.md`.
- The worksheet in `build/blank-page-vision-sheet.md` (print it or copy it).
- **No money, no API key, no server needed.** About 45 minutes of quiet time.

## 3. Step-by-step
1. **Pick one target.** Write it at the top of the page in one line. Example: "TitanStudy, 12 months from now."
2. **Pass 1, the picture (20 min, no limits allowed).** Draw or write how it should look when it's done. Use boxes and arrows: who comes in, what they see, what happens automatically, what comes out. Write it in present tense ("A student logs in and…").
3. **Keep a "parking lot".** Put a small box in the corner. Every time your head says "too hard / no money / don't know how", write that thought in the parking lot in 3 words and go back to drawing. Nothing negative goes in the main picture.
4. **Stretch it once.** When you think you're done, ask: "If I knew it would work, what would I add?" Add at least two more things. This is the "size of the picture" step.
5. **Write the goals and steps.** Under the drawing, list 3-5 goals ("parents get a weekly progress email") and, for each one, the first visible step.
6. **Pass 2, reality (15 min).** Only now open the parking lot. For each item, write one workaround: a free tool, a cheaper version, something to learn, someone to ask, or "later".
7. **Pick the next move.** Circle the one step you can start this week with what you have today. Put it in your calendar.
8. **Keep the page.** Photograph it and save it (for example `titanstudy/vision-2026-12.png`). You'll come back to it when you get stuck.

## 4. Testing
Ask yourself these, and only count it as done if every answer is yes:
- "Could a stranger look at my picture and explain what TitanStudy does when it's finished?"
- "Is there a single 'can't / no money / don't know' sentence inside the main picture?" (The answer must be **no**. They belong in the parking lot.)
- "Did I add things in the stretch step that scared me a bit?"
- "Does every parking-lot problem now have a workaround or a 'later' label?"
- "Is one concrete step circled and on my calendar?"

If the picture looks like your current site plus one button, you drew the wallet version. Do pass 1 again.

## 5. How this exact example was applied
**Before (resource-first thinking):** "I'll add a 'retry wrong answers' button on the quiz page and maybe make the AI tutor prompt a bit friendlier. Anything bigger needs a developer and money I don't have."

**Pass 1, the picture (no limits):**
- A student signs up on titanstudy.com and picks their subject and exam date.
- Every quiz answer is saved. The AI tutor knows the student's **weak topics** and opens each session with: "Last time you struggled with quadratic equations. Want 3 quick ones?"
- Quizzes **build themselves** from a syllabus document. A new topic upload turns into 20 checked questions.
- Every Sunday, parents get a **progress email**: topics improved, topics slipping, minutes studied.
- If a student hasn't logged in for 4 days, they get a friendly nudge.
- Tutoring clients book a human session when the AI notices they're stuck.

**Parking lot (written during pass 1, not acted on):** "no database skills", "OpenAI/Claude bill", "don't know how to send emails at scale", "no time".

**Pass 2, reality (workarounds):**
- *Saving answers / weak topics:* the quiz form posts to an n8n **Webhook** node at flow.titanstudy.com → a **Postgres** node (or a **Google Sheets** node to start, free) stores `student_id, topic, correct`.
- *Tutor memory:* before each tutor chat, an n8n **Postgres/Google Sheets** read node gets the student's 3 weakest topics, and a **Code** node puts them into the tutor's system prompt: `"This student's weak topics: {{weak_topics}}. Open by offering a short warm-up on the weakest one."`
- *Weekly parent email:* a **Schedule Trigger** node (Sunday 18:00) → read the week's rows → **Anthropic / OpenAI** node writes a 5-line summary → **Send Email** (SMTP) or **Gmail** node. Cost: a few cents per week for small numbers.
- *Inactivity nudge:* the same Schedule Trigger checks `last_login` → **IF** node (more than 4 days) → email.
- *Auto quizzes from a syllabus:* "later". Kept in the picture, not built yet.

**After:** a one-page TitanStudy map with 6 parts instead of one button, and a circled first step: "Build the Webhook → Google Sheets answer logger this week". The weekly parent email (the part clients would pay extra for) became step two. The "can't" thoughts didn't go away, but each one is now a small problem with a named n8n node attached, not a reason to stay small.

## 6. How YOU would apply it
- "When I last planned something for TitanStudy, my bots or my agency, did I start from what I want, or from what I already know how to do?"
- "What's in my parking lot right now that I've been treating as a wall instead of a problem to work around?"
- "If someone handed me the time and skills, what would my AI-automation agency look like in a year: clients, offers, systems? Have I ever actually drawn that?"
- "Which of my n8n workflows did I build without a written end-state, and does that explain why it keeps growing in random directions?"
- "Is my picture big enough that it scares me a little?"

**When this is the wrong tool:** when you already have a clear plan and you're just avoiding the work. Drawing a fifth vision board then is procrastination (putting things off) in disguise. It's also wrong for live money decisions, like position size on a Polymarket bot or what you'll spend this month. There, limits come first, on purpose, because ignoring risk costs real money. Use the blank page to decide **what** to build. Use hard limits to decide **how much to risk**.

## 7. When you want to... dream big first and sort out the problems after
1. Step 1: Get a blank piece of paper.
2. Step 2: At the top, write the thing you want to make better (your website, your business, a project).
3. Step 3: Draw or write what it looks like when it's perfect. Pretend money, skills and time aren't a problem.
4. Step 4: Every time you think "I can't", write it small in a corner box and keep drawing.
5. Step 5: When you think you're finished, add two more things that feel a little too big.
6. Step 6: Now look at the corner box. For each "I can't", write one way around it, or "later".
7. Step 7: Circle one small thing you can start this week. Start it.
8. Step 8: Keep the paper. When you feel stuck, look at it to remember where you're going.
