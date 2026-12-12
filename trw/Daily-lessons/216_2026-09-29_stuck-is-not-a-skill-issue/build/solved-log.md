# Solved Log - one line per problem I beat

Format: `date | project | symptom | real cause | fix`

2026-09-29 | n8n quiz-email | Gmail "Invalid email address" | Set node read $json.email but Webhook data is under body | use {{ $json.body.email }}
