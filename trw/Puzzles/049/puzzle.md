# Puzzle #49

- author: Andrei N
- date: 2026-03-05
- msg_id: 01KJZ2ZHVM37H71162TXMGP285

Puzzle me this #49: Today you are challenged to find out how and enhance the search engine you've built yesterday. You wondered how YouTube pulls the exact thing you are looking for when you type some nonsense in the search bar?

Your AI-powered semantic search must:
- Convert text into vector embeddings that capture meaning, not just keywords
- Find semantically similar content (e.g., "broken API" finds webhook, integration, GraphQL articles)
- Rank results by relevance using cosine similarity
- Return the best fit based on the intent of the search

Here's your clue: This is the first ever use of AI. Use it to create embeddings. Store these embeddings in Supabase using the pgvector extension, then search by finding the nearest vectors to your query embedding using cosine distance.
