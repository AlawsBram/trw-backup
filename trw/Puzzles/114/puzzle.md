# Puzzle #114

- author: Andrei N
- date: 2026-05-14
- msg_id: 01KRM6KV30JRX26XRBS9NWFW5N

Puzzle me this #114: Today you are challenged to build a duplicate detector workflow in n8n

You must:
- Use the list of customer records
- Detect duplicate emails or phone numbers
- Return a Report of the duplicates.

Here’s your clue: Normalize the data first, then compare records before building the output.

Customer Data:
```
[{ name: "Alex Morgan", email: "alex@email.com", phone: "07123 456789" },
{ name: "Sarah Lee", email: "sarah@email.com", phone: "07999 111222" },
{ name: "Alex M", email: " Alex@Email.com ", phone: "07123456789" },
{ name: "David King", email: "david@email.com", phone: "07444 555666" },
{ name: "Sarah L", email: "sarah@email.com", phone: "07999111222" },
{ name: "Mia Stone", email: "mia@email.com", phone: "07333 222111" }]
```
