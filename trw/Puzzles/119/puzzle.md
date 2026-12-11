# Puzzle #119

- author: Andrei N
- date: 2026-05-20
- msg_id: 01KS389YB0P1N2WVF1H10YRKW8

Puzzle me this #119: Today you are challenged to build an AI meeting summarizer in n8n

You must:
- Accept a messy meeting transcript
- Send the transcript to OpenAI
- Extract the key discussion points
- Extract action items
- Identify owners for each task
- Identify deadlines where mentioned
- Return a clean structured summary
- Send the final summary to Telegram

Here’s your clue: Treat the AI like an extraction engine, not a chatbot. Force structured output. Think pipeline: transcript > prompt > extraction > JSON parsing > formatted summary. Your prompt should demand consistent structure for action items, owners, deadlines, and decisions.
