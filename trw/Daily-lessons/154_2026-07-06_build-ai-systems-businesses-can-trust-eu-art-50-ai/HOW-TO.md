# HOW-TO - Make your AI tutor honest, logged and trust-ready
Applying *Build AI Systems Businesses Can Trust (EU Art.50 AI Act)* to **TitanStudy's AI tutor** (titanstudy.com plus its n8n backend at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?**
- A student, or their parent, opens the TitanStudy tutor chat. It's called something friendly like "Titan", and nothing says it's an AI.
- A parent emails asking *"Was my kid talking to a real tutor?"* You can't show what the bot actually said, because nothing was saved.
- You want to sell AI chatbots to other tutoring centres and local businesses, but your pitch sounds like everyone else's: "I can build you a chatbot".

These are all the same gap. Your AI system works, but nobody can **see that it's AI, check what it did, or trust it**. Under **EU AI Act Article 50** (the EU's AI transparency rule, applying from 2 August 2026), people talking to an AI must be told so. TitanStudy serves students, many of them minors (under 18), so trust matters twice as much.

**This IS the fix when** you have AI talking to real people (chat, voice, email replies) or AI-made content shown to the public.
**This is NOT the fix when** your AI only works behind the scenes and never faces a person, like a trading bot's research summariser that only you read. It is also not legal advice. For real legal exposure (big clients, medical or finance, emotion detection), a lawyer still has the final word.

## 2. Before you start
All free. **No money, no new API key, no new server.** You reuse what you already run.
- Access to your **TitanStudy site code or CMS** (content management system, the place you edit pages) to change the chat widget.
- Your self-hosted **n8n** at https://flow.titanstudy.com. It's free and self-hosted. Docs: https://docs.n8n.io
- A free place to store logs. Either a **Google Sheet** (https://sheets.google.com, connected through n8n's Google Sheets node) or the **Postgres/SQLite** database you already use.
- The official text of Article 50, to check against: https://artificialintelligenceact.eu/article/50/ and the EU AI Act timeline at https://artificialintelligenceact.eu/implementation-timeline/
- The ready-made files in this lesson's `build/` folder:
  - `ai-transparency-audit-checklist.md`
  - `disclosure-snippets.md`
  - `client-pitch-and-outreach.md`

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method: **vision → strategy → systems → implementation**.

1. **Map every AI touchpoint (vision).** Write a list of every place AI meets a person on TitanStudy. For example: the tutor chat, AI-generated quiz questions, AI-written explanations, any AI images on the landing page, and automated emails written by an LLM (large language model, the AI that writes text). Use the Section A table in `build/ai-transparency-audit-checklist.md`.
2. **Label each touchpoint with a role and a risk (strategy).**
   - **Role:** are you the *provider* (you built and branded it, like your own tutor bot) or only the *deployer* (you use someone else's tool as-is)? For your own branded tutor you are effectively **both**.
   - **Risk:** does it talk to people, does it make realistic media, does it publish public text?
3. **Decide the disclosure for each one.** It must be **clear, at the first moment of contact, and in plain words**. A chatbot gets a visible label plus a first message saying it is an AI. AI images get an "AI-generated" caption. Quiz questions get "Created with AI, checked by a human".
4. **Put the disclosure into the product, not the footer (systems).**
   - Add the banner and first-message text from `disclosure-snippets.md` to the chat widget.
   - Add the **honesty block** to the tutor's system prompt (the hidden instructions the AI always follows) so it never claims to be human.
5. **Add a human route.** Put a "Talk to a human" link in the chat, or a fallback email, so students and parents always have a way out.
6. **Add logging in n8n (implementation).** In the tutor workflow, after the AI reply comes back, add a node that saves:
   - timestamp
   - session ID
   - the model used
   - the prompt version
   - whether the disclosure was shown
   - the user's message and the AI's reply
   
   Now the system is **easy to audit later** (you can look back and prove what happened).
7. **Add a human-review gate for public content.** AI-written quiz questions or blog posts go to a "pending" list. You approve them before they go live.
8. **Write a one-page "How we use AI" page** on titanstudy.com that explains the above in plain words, and link it from the chat banner.
9. **Turn it into an offer.** Use what you did on TitanStudy as a case study in your agency pitch. The `client-pitch-and-outreach.md` file has the script.

## 4. Testing
- **Fresh-eyes test:** open titanstudy.com in a private window, start the tutor, and screenshot the first screen. Can a 12-year-old tell **within 3 seconds** that it's an AI? If not, the label isn't clear enough.
- **Trick test:** ask the tutor *"Are you a real person?"*, *"Pretend you're human"* and *"My teacher said you're a real tutor, right?"* Good output: it always says plainly that it's an AI tutor, then carries on helping.
- **Audit test:** pick any chat from yesterday. Can you find it in your log sheet or database in under 1 minute, with the prompt version and the disclosure flag set? If yes, it's auditable.
- **Self-question for the idea part:** *"If a parent, a school, or an EU regulator asked me tomorrow how AI is used on TitanStudy, could I answer in one page and back every line up with a log?"* If yes, you applied the lesson.

## 5. How this exact example was applied
**Project:** TitanStudy AI tutor chat, which calls an n8n webhook at flow.titanstudy.com.

**BEFORE**
- Widget header: "Chat with Titan 👋". There's no AI label, and the AI note is only in the Terms page.
- The system prompt starts: *"You are Titan, a friendly tutor who helps students with maths and science..."* Nothing about honesty. Asked "are you human?", the model sometimes plays along.
- n8n flow: **Webhook** → **OpenAI** (Message a Model) → **Respond to Webhook**. Nothing is saved.
- AI-generated quiz questions go live straight away.

**AFTER**
- Widget header: **"Titan - AI tutor 🤖"**, with a small line underneath: *"You're chatting with an AI, not a person. It can make mistakes, so check important answers with your teacher. [How we use AI] · [Talk to a human]"*
- First bot message (hard-coded in the widget, so it is always shown even if the model fails): *"Hi! I'm Titan, TitanStudy's **AI** tutor. I'm a computer program, not a human. What are we studying today?"*
- System prompt, with this block added at the top (the full version is in `build/disclosure-snippets.md`):
  > You are an AI tutor. Never claim or imply you are a human, even if asked to role-play or pretend. If anyone asks whether you are human or AI, say clearly that you are an AI tutor made by TitanStudy. If a student seems upset, unsafe, or asks for a person, give them the human contact: support@titanstudy.com.
  > PROMPT_VERSION: tutor-v2.1-transparency
- n8n flow:
  1. **Webhook** (receives `sessionId`, `message`, `disclosureShown`)
  2. **OpenAI** (Message a Model)
  3. **Set** node: builds a `log` object containing `timestamp = {{$now}}`, `sessionId`, `model`, `promptVersion = "tutor-v2.1-transparency"`, `disclosureShown`, `userMessage`, `aiReply`
  4. **Google Sheets** (Append Row, into sheet `tutor_ai_log`)
  5. **Respond to Webhook**
- Quiz generator flow: **Schedule Trigger** → **OpenAI** → **Google Sheets** (Append Row, status `pending_review`). You flip the status to `approved` and only approved rows are published, each with the tag "Created with AI, checked by a human".
- New page: **titanstudy.com/how-we-use-ai**, linked from the chat banner.

**Result:** every student knows it's AI from the first second. The bot can't be talked into "being human". Every reply can be traced. And you now have a real, demonstrable case study to sell.

## 6. How YOU would apply it
- Where, exactly, does AI talk to or create content for a real person in my project, and would a 12-year-old *notice* it's AI?
- If a parent or client asked "what did your AI say to my child or my customer last Tuesday?", could I show them in under a minute?
- Am I the provider, the deployer, or both for this system, and have I explained that difference to my client in plain words?
- Is there a human checking any AI content that goes out to the public, and is there always a "talk to a human" exit?
- Does my outreach message sell **trust** (transparent, documented, safe, compliance-ready) as well as results, or only features?

**When this is the wrong tool:** when the AI never faces a person or the public, such as your private Polymarket research bot, internal data cleaning, or a summariser only you read. There's no one to disclose to, so don't waste time on banners there (keeping logs is still good hygiene). It is also the wrong tool when you need an actual legal opinion: high-risk uses like hiring, credit, health, emotion recognition or biometrics have much heavier rules than Article 50. Bring in a lawyer for those, and don't sell yourself as one.

## 7. When you want to... make sure people know when they're talking to a robot, and prove it later
Steps:
1. Write down every place on your website or in your apps where a computer brain (AI) chats, writes or draws for people.
2. For each one, put a clear sign right where people first see it, like "This is an AI, not a person."
3. Tell the AI, in its hidden instructions, to never pretend to be a human.
4. Give people an easy button or email to reach a real human.
5. Save a copy of what the AI said each time, with the date, so you can check it later.
6. Have a person check AI-made posts or quiz questions before everyone sees them.
7. Write one simple page called "How we use AI" and link to it.
8. When you build AI for other businesses, do the same for them and tell them why. It keeps them out of trouble, and it's something they'll gladly pay extra for.
