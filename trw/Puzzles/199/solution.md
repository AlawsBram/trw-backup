# Puzzle #199 — Intelligent e-commerce search ("FindIt")

**Status: DONE** — every requirement and all 4 bonuses are in. 17 node tests pass, and a headless Chromium run shows 0 JS errors.

## Run it
- Open `solution/index.html` in a browser. It works from `file://`, has no build step and uses no libraries.
- `solution/analytics.html` is the analytics page. Click **Simulate demo traffic** to fill it with data.
- Tests: `node --test solution/tests/engine.test.js`

## Files
| File | What it is |
|---|---|
| `solution/engine.js` | The search engine: indexing, ranking, fuzzy matching, synonyms, click learning, suggestions, autocomplete and highlighting. It is a UMD module, so the browser and node tests run the same code. |
| `solution/catalog.js` | 64 products in 8 categories with name, brand, category, tags, description, price, rating and reviews |
| `solution/index.html` | The store: instant search, autocomplete, filters, sort, recent searches, developer mode, click tracking and the +20k stress test |
| `solution/analytics.html` | Popular searches, searches with no results (with suggested fixes), most-clicked products, typo rescues and a recent-searches table |
| `solution/tests/engine.test.js` | 17 tests covering every requirement |
| `solution/screenshot-*.png` | Developer mode, partial results, autocomplete, analytics and mobile |

## How the ranking works
Every product that matches anything gets a score, and the products then compete for position. Nothing is a `filter(includes)`.

1. **Clean up the query.** Lower-case it, strip accents and apostrophes, and treat "t-shirt" as one word. Apply a light stemmer (shoes→shoe, trainers→trainer, watches→watch) and drop stop-words.
2. **Expand each word into every way it can match**, each with a quality score:
   - exact match: **1.0**
   - synonym: **0.85**, or 0.6 for loosely related words (sofa↔couch, trainer↔sneaker, tv↔television…)
   - partial word (prefix): **0.45–0.9**, higher when more of the word is typed and for the word still being typed
   - typo: **0.72 / 0.52 / 0.38** for 1 / 2 / 3 edits (Damerau–Levenshtein, which also counts swapped letters)
   - typo inside a half-typed word ("addid"→adidas): 0.45
   - two words that belong together ("air pods"→airpods): 0.95. One word that should be two ("airfryer"→air fryer) is split before scoring.
3. **Typo tolerance depends on word length.** 0 edits for ≤3 letters, 1 for 4–7, 2 for 8–11, 3 for 12+. Typos are only tried when the word is unknown, so "shirt" never matches "skirt".
4. **Score each word against each product** = field weight × match quality × idf (rarer words count more). The field weights are name 10, brand 9, category 7, tags 6, description 3, plus 8% for each extra field that matches. A product keeps only its best match per query word, so stuffing a keyword in many times doesn't help. A synonym can never outscore the word the customer actually typed.
5. **Stop weak keywords from qualifying a product.** A word only counts as matched if field weight × quality ≥ 2.4, so a typo that only appears in a description does not count. Normal results must match **every** word. If nothing does, the engine falls back to "partial" results: at least half the words must match, at least one of them strongly. These are clearly labelled, and the alternative searches are shown with them.
6. **Bonuses:**
   - exact phrase in the name ×1.6; the phrase after typo/synonym fixes ×1.35; exact phrase in tags or description ×1.25
   - ×1.12 for each pair of query words that sit next to each other in the product name
   - the score is multiplied by coverage²
7. **Learning from clicks.** Each click is stored against a key made from the stemmed words of the query, sorted. The boost is `1 + min(0.6, 0.25·ln(1+clicks for this query) + 0.05·ln(1+all clicks))`. It only reorders products that already matched, so clicks cannot make an unrelated product appear. A test checks this by clicking a shoe 50 times under "sofa" and confirming it never shows up.
8. **Cutting off weak results.** Anything scoring below 6% of the top result is dropped.

## The required "nikey trainers" case
"nikey" is not a known word, so the engine tries typos and finds **nike** (1 edit, quality 0.72). "trainers" becomes trainer, which matches exactly and also as the synonyms sneaker and shoe. The result is exactly the 4 Nike shoes, with the banner "Showing results for **nike trainer**". The Nike T-shirt, hoodie and backpack do not appear, because none of them matches "trainer".

## Features checklist
- **Instant results:** the search runs on every keystroke (about 0.2 ms on the 64-product catalogue).
- **Highlighting:** words are highlighted only where they actually helped the product match, including synonyms and corrected typos. Text is HTML-escaped first.
- **Filters:** category, brand, price range and minimum rating, with live counts that ignore the active filters. **Sort:** relevance, price low→high, price high→low, rating.
- **Recent searches** appear as chips and in the empty-box dropdown. **Autocomplete** shows popular past searches, word completions (with result counts, checked to return results) and matching products, with full keyboard navigation.
- **Detecting failed searches:** each search is marked `ok`, `partial` or `none`. Searches are logged after a 1.5 s pause, on Enter, or on a click, not on every keystroke. Suggestions offered: a spelling fix, the query with one word dropped, synonym swaps, and popular searches. Only suggestions that themselves return results are shown.
- **Developer mode:** for each query word it shows the matched term, how it matched (and how many edits), the fields, weight × quality × idf = points, then the coverage, phrase, word-proximity and click multipliers.
- **Analytics page:** headline numbers (searches, unique queries, no-result rate, click-through rate, typos fixed), bar charts of popular searches and most-clicked products, a table of searches with no results (with suggested fixes), typo rescues, and recent searches.

## Speed as the catalogue grows
- An inverted index maps each term to the products and fields that contain it, plus word positions in the name. A sorted vocabulary handles prefix lookups by binary search. Typo checks only compare words of nearby length, use a quick first-two-letters check, and stop early once the edit limit is exceeded.
- Each query collects matches in reused typed arrays, so a keystroke doesn't allocate large buffers. Detailed match records are only built for products that pass the matching rules. Word expansions and full results are cached (the cache clears when products are added or clicked).
- **+20k products** button: indexing 20,000 generated products takes about 1.1 s in Chromium. After that, a search like "wireless headphnes" takes 9–17 ms. In node tests with cold caches across 6 queries, the median is 11–26 ms. The worst case occasionally reaches 100–300 ms because of garbage-collection pauses over the roughly 500k posting objects in a 20k-product index. Storing postings in flat typed arrays instead of objects would remove most of that, and is the next step if the catalogue grows further.
