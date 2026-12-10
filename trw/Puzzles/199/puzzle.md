# Puzzle #199

- author: Andrei N
- date: 2026-09-29
- msg_id: 01M3PN4DB2VHDP8HEBH0TQADWN

Puzzle me this #199: Today you are challenged to build a search engine for an e-commerce store. Your goal is to make search intelligent enough to return useful products even when the customer misspells something, uses incomplete words, or searches differently from how the product was named.

You must:
- Create a catalogue containing at least 50 products
- Build a search bar that returns results instantly while the user types
- Search across product names, descriptions, categories, brands, and tags
- Build the ranking algorithm yourself
- Give stronger matches a higher relevance score
- Support partial-word matching
- Support fuzzy matching for spelling mistakes
- Make "nikey trainers" capable of finding relevant Nike shoes
- Handle searches containing multiple words
- Give exact phrase matches additional weight
- Prevent irrelevant products from appearing simply because they matched one weak keyword
- Highlight matching words inside the results
- Add category, price, brand, and rating filters
- Allow results to be sorted by relevance, price, and rating
- Show recent searches
- Track which search results users click
- Use click behaviour to influence future ranking
- Detect searches that return zero useful results
- Show suggested alternative searches
- Display why a result matched when developer mode is enabled
- Keep searching fast even as the catalogue grows

BONUS:
- Add autocomplete suggestions while the user types
- Add synonyms so searches like "sofa" can also match "couch"
- Add typo tolerance that adapts based on word length
- Create a small analytics page showing popular searches and searches producing no results

Here's your clue: Search is not `products.filter(product => product.name.includes(query))`. Every possible match should receive a relevance score based on how well it matches the user's intent, and then the results should compete for their position. Congratulations, you've now discovered why a search box can quietly contain more engineering than half the website surrounding it.
