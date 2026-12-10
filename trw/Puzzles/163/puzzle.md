# Puzzle #163

- author: Andrei N
- date: 2026-07-12
- msg_id: 01KXC2M4YJXQ3C5APA5FP96QDY

Puzzle me this #163: Today you are challenged to build an AI commit message generator

You must:
- Build a clean developer dashboard
- Let the user paste a Git diff
- Let the user choose a commit type such as feat, fix, refactor, docs, test, or chore
- Send the diff to OpenAI
- Generate a concise Conventional Commit message
- Generate a detailed commit description
- Explain the reasoning behind the commit
- Display the generated commit inside a code editor
- Let the user edit the result
- Let the user copy the commit message
- Save previous generations in localStorage

Here's your clue: Treat the Git diff as the source of truth. The AI should understand what changed, classify the type of change, and generate a commit message that another developer could understand months later.
