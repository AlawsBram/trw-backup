# Puzzle #75

- author: Andrei N
- date: 2026-04-01
- msg_id: 01KN4AQHYEKHQHKKQEB9330PM6

Puzzle me this #75: Today you are challenged to build the internal agent workflow using n8n and Pinecone. This puzzle is the next step in the complete end-to-end internal agent build.

The system must:
- Use 2 agents inside the workflow
- Use one agent to decide whether the message requires the knowledge base
- Send KB questions down route 1 and generate a Pinecone query
- Send non-KB questions down route 2 straight to the main agent to write the reply

Here’s your clue: Use a routing agent first, then split the workflow based on whether KB is needed, and connect it either to Pinecone retrieval or directly to the main response agent using your frontend agent or n8n chat mode.
