# Puzzle #173

- author: Andrei N
- date: 2026-07-27
- msg_id: 01KYHXQ6DNTDKZYBA54FCWDTCJ

Puzzle me this #173: Today you are challenged to build an AI support agent directly inside a landing page. Your goal is to create a website assistant that can answer questions using a private knowledge base stored in Supabase with pgvector.

You must:
- Build a professional landing page for a real product or service
- Add an AI chat agent directly to the page
- Create a Supabase database for the knowledge base
- Enable pgvector
- Store document chunks together with their embeddings
- Create a workflow for adding new knowledge to the database
- Split large documents into smaller useful chunks
- Generate embeddings for each chunk
- Save the original content, source, title, and metadata
- Convert each user question into an embedding
- Search Supabase for the most relevant matching chunks
- Send only the retrieved context to the AI model
- Make the agent answer using the knowledge base rather than guessing
- Return a clear fallback when the answer cannot be found
- Show the sources used to generate each answer
- Keep the chat history during the session
- Add suggested questions to help users begin
- Make the agent work properly on desktop and mobile
- Protect all private API keys and database credentials
- Prevent users from directly accessing or modifying the knowledge base

Here’s your clue: The chat interface is the easy part. The real challenge is building a reliable retrieval pipeline. Store useful chunks, retrieve only the most relevant information, and force the model to admit when the answer is not in the knowledge base instead of confidently inventing corporate folklore.
