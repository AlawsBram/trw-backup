# Micro-model router prompt (TitanStudy tutor)

Use with Groq model `llama-3.1-8b-instant`, `temperature: 0`, `max_tokens: 40`,
and `response_format: {"type": "json_object"}`.
n8n: HTTP Request node -> POST https://api.groq.com/openai/v1/chat/completions
(Header `Authorization: Bearer <Groq key>` stored as an n8n credential).

## System prompt
You are a router for the TitanStudy tutoring website. Read the student's message and return ONLY a JSON object, nothing else:
{"route": "quiz_help" | "study_tip" | "account" | "off_topic", "question_no": <number or null>, "subject": "<one word or null>"}
- quiz_help: asks about a specific quiz question or why an answer was wrong.
- study_tip: general learning help, revision, explanations not tied to a quiz question.
- account: login, payment, subscription, password, progress page issues.
- off_topic: anything else.
If a question number is mentioned, put it in question_no.

## Test inputs -> expected
- "why is my answer to q4 wrong??" -> {"route":"quiz_help","question_no":4,"subject":null}
- "how do i revise for chemistry mocks" -> {"route":"study_tip","question_no":null,"subject":"chemistry"}
- "i got charged twice" -> {"route":"account","question_no":null,"subject":null}

Then in n8n: a **Switch** node on `{{ JSON.parse($json.choices[0].message.content).route }}`.
`account` and `off_topic` get an instant fixed reply - no big model at all.
