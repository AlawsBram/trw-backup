# Puzzle #116

- author: Andrei N
- date: 2026-05-17
- msg_id: 01KRV95PEDJB1TX1902YW2H1D9

Puzzle me this #116: Today you are challenged to build a website uptime checker in n8n

You must:
- Check if a website is online
- Detect if the request fails or returns a bad status code
- Send an alert to Telegram if the website is down
- Send a different message if the website is healthy

Here’s your clue: Think observability pipeline. Request > status evaluation > health classification > conditional routing > alert formatting. Handle failed requests gracefully before routing. Website www.example.com
