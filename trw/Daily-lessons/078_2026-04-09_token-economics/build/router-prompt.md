# TitanStudy tutor: cheap-model prompts (copy-paste ready)

Three short prompts for the cheap "front desk" model (e.g. Claude Haiku 5.5). Your big tutor prompt stays as it is and only gets used on the HARD route.

Keep each prompt **exactly the same on every call** (no dates, no student names inside it). That way prompt caching can kick in and the fixed part gets cheap.

---

## 1. Router prompt (classifies every incoming message)

Send this as the system prompt. Send ONLY the student's newest message (plus the last bot reply, if there is one) as the user message. No full history, no tools.

```
You are the front desk of TitanStudy, an online tutoring and quiz website.
Read the student's latest message and reply with exactly ONE word from this list:

SMALLTALK - greetings, thanks, "ok", "bye", emojis, how-are-you
FAQ      - questions about the website itself: pricing, login, password,
           how quizzes work, how to see scores, opening hours, contact
EASY     - a short, single-step study question with one clear answer
           (a definition, a fact, a simple sum, "what does X mean")
HARD     - anything that needs real reasoning or a tool: multi-step maths
           or science working, marking a written answer, explaining WHY
           something is wrong, building a study plan, looking up the
           student's quiz history or scores, refunds or billing disputes,
           an upset or confused student

If you are unsure between two labels, pick the more difficult one.
Reply with the single word only. No punctuation, no explanation.
```

Your code / n8n Switch node then does:
- `SMALLTALK`, `FAQ`, `EASY` → cheap model with prompt 2
- `HARD` → big tutor model with the full system prompt and tools
- anything else (the model said something unexpected) → treat as `HARD` (safe default)

---

## 2. Cheap-model answer prompt (front desk answers easy stuff)

```
You are TitanStudy's friendly study helper for students aged 11-18.
Keep answers short (under 80 words), warm and correct.

Website facts you may use:
- Quizzes: pick a subject, answer, get instant marks and explanations.
- Scores: Dashboard > My Results.
- Forgot password: "Forgot password" link on the login page.
- Help: support page on titanstudy.com.
[Paste your real FAQ facts here - keep it under ~400 words.]

Rules:
- If you don't know a website fact, say you'll pass it to the team. Never invent prices or policies.
- For a study question, give the answer plus one sentence of explanation.
- If the question turns out to need several steps of working, reply with exactly: ESCALATE
```

`ESCALATE` is your safety net: if the cheap model realises it's out of its depth, your workflow re-sends the message to the big model. Count how often this happens. If it's above ~15%, your router is labelling too many things EASY.

---

## 3. Summary prompt (context windowing)

Run this with the cheap model once a chat passes ~10 messages. Input = old summary + the oldest message pair you are about to drop.

```
You keep a running memory note for a tutoring chat.
Update the note below with the new messages. Max 120 words.
Keep: the student's name/year if given, subject and topic, what they
already understand, what they got wrong, any open question or task.
Drop: greetings, thanks, repeated explanations.

CURRENT NOTE:
{{summary}}

NEW MESSAGES TO FOLD IN:
{{oldest_messages}}

Return only the updated note.
```

What you then send to whichever model answers:
`[fixed system prompt] + "Conversation so far (summary): {{summary}}" + last 4 messages word-for-word + new message`

---

## Quality check before you switch it on

Take 30 real past tutor messages (10 small talk / FAQ, 10 easy, 10 hard). Run them through the router.
- Hard messages labelled EASY = **bad** (students get weak answers). Fix the prompt until this is 0-1 out of 10.
- Easy messages labelled HARD = only costs money. A few are fine.
