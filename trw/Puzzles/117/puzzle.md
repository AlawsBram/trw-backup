# Puzzle #117

- author: Andrei N
- date: 2026-05-18
- msg_id: 01KRXFCASP73K7HSHHRKNP3HER

Puzzle me this #117: Today you are challenged to build an AI router in n8n

You must:
- Receive incoming messages
- Detect the intent of the message
- Route messages into Sales, Support, or Emergency
- Tag correct team

Here’s your clue:
Think classification pipeline. Normalize the message first, identify keywords or patterns, assign an intent, then map the intent to the correct action before routing the workflow.

Input messages example
```
{
{ message: "How much does this cost?" } },
{ message: "I want a refund" } },
{ message: "Our website is completely down" } },
{ message: "Can I book a demo?" } },
{ message: "I can't log in" }
}
```
