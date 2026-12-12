# The Stuck Protocol
*A one-page tool from "Being Resourceful Is a Superpower". Keep it open in a tab. Use it every time you think "I don't know how".*

---

## Part 1 - The 10-step checklist (copy into a note each time)

```
HOW CAN I FIND OUT?   (started: __:__)

[ ] 1. One-sentence problem: ______________________________________
[ ] 2. The chain, broken into pieces (mark first failing piece with ❌):
       ____ → ____ → ____ → ____
[ ] 3. Real evidence at the failing piece (exact error text / real input data):
       ______________________________________
[ ] 4. Research (max 15 min) - tick what you checked:
       [ ] exact error in Google   [ ] official docs   [ ] forum / GitHub issues
       [ ] campus lessons          [ ] my own stuck log (solved this before?)
       Findings: ______________________________________
[ ] 5. Experiments (ONE change at a time):
       Test A: changed ____ → result ____
       Test B: changed ____ → result ____
[ ] 6. AI coach used? (Part 3 prompt)  Y / N
[ ] 7. Still stuck at ~45 min? → ask a person with Part 2 template
[ ] 8. "It broke because ____, the fix works because ____."
[ ] 9. Logged in Part 4.
```

**Time boxes:** 5 min to start moving · 15 min research · 45 min total before asking a human.
**Exception:** if a wrong experiment could cost real money or break something live (trading bot with real funds, a client's production system, the live TitanStudy site) → test on a copy, or ask an expert *first*.

---

## Part 2 - The "proper question" template (for captains, students, forums)

```
GOAL: I'm trying to ____ (one sentence, the bigger aim).
EXPECTED: I expected ____ to happen.
HAPPENED: Instead ____ happened. Exact error: "____" (screenshot attached).
TRIED: 1) ____  → result ____
       2) ____  → result ____
MY BEST GUESS: I think the cause is ____ because ____.
QUESTION: ____? (one specific question)
```

A good question can be answered in **one reply** with no "what did you try?" follow-up.

**Lazy:** "my n8n workflow is broken pls help"
**Resourceful:** "Goal: email quiz scores from n8n. Expected: Send Email gets the student's email. Happened: `Cannot read properties of undefined (reading 'email')`. Tried: Executions shows the webhook has `body.student.email` but my Code node's output doesn't. Guess: my Code node drops fields. Question: how do I keep incoming fields when returning from a Code node?"

---

## Part 3 - AI coach prompt (helps you think instead of thinking for you)

Paste this into any AI chat, then fill in the brackets:

```
You are my debugging coach. I want to LEARN, not just get a fix.
Rules for you:
- Do NOT give me the full solution straight away.
- First, ask me up to 3 short questions that help me find the cause myself.
- If I'm still stuck after I answer, give me a HINT pointing at where to look.
- Only if I write "SHOW ME" give the full fix, and then explain WHY it works
  in plain language a 15-year-old understands.
- At the end, ask me to explain the cause back to you in one sentence, and
  correct me if I'm wrong.

What I'm trying to do: [goal]
Tool / stack: [e.g. self-hosted n8n, Code node, Send Email node]
One-sentence problem: [...]
Exact error: [...]
Input data at the failing step: [paste, remove passwords/API keys/student personal data]
What I already tried: [...]
My best guess: [...]
```

⚠️ Never paste API keys, passwords, wallet private keys or real student personal data into any AI chat - replace them with `XXX`.

---

## Part 4 - Stuck log (the compounding part)

Add one line every time you solve something new. Re-read it monthly - you'll see your time-to-unstuck shrink.

| Date | Problem (1 line) | What actually fixed it / the key lesson | Time to unstuck | Asked anyone? |
|------|------------------|------------------------------------------|-----------------|---------------|
| 2026-12-12 | n8n Code node dropped the `email` field | Code node passes on ONLY what you return - add fields back to the return | 25 min | No |
| | | | | |
| | | | | |

---

## Part 5 - The 5-question self-check (after each stuck moment)
1. Did I start moving within 5 minutes?
2. Could I write the problem in one sentence?
3. Can I explain *why* the fix works without looking?
4. If I asked someone, could they answer in one message?
5. Is it logged?
