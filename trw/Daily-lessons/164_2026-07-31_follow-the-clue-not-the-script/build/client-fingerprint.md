# Client Fingerprint + Clue Map (fill this in BEFORE building any research agent)

> Rule from the lesson: bad input = a more sophisticated list of bad leads. If you can't fill in Part B honestly, ask your client.

## Part A - What they looked like (surface facts)
| Field | Your client |
|---|---|
| Industry / niche | |
| Location(s) / number of sites | |
| Size (staff, rough revenue) | |
| Services they sell | |
| Software / tools they used BEFORE you | |
| Who made the buying decision (role) | |

## Part B - Why they actually bought (the part that matters)
| Question | Answer |
|---|---|
| The exact problem, in their words | |
| Who did the manual work, and how many hours/week | |
| Why it was painful enough to PAY (money lost, time lost, customers lost, stress) | |
| Buying trigger - what happened right before they acted (growth, new hire left, complaint, new rule) | |
| What you built (n8n nodes / tools) | |
| Result in numbers | |
| What made them a GOOD client (paid fast, decided fast, easy to work with) | |

## Part C - Clue map (turn Part A + B into "if → then")
| # | If the agent sees this at a prospect... | ...it should check this next | Which score it feeds |
|---|---|---|---|
| 1 | Uses the same old software as my client | Job ads for roles doing the manual work I automated | Similarity, Pain |
| 2 | Job ad mentions copy-paste / data entry / "between systems" | Who leads that department + their public posts/interviews | Pain, Decision-maker |
| 3 | New locations / big hiring / funding | Reviews and news for strain (delays, complaints) | Urgency |
| 4 | Customer complaints about the same thing my client struggled with | How recent and how many | Urgency, Confidence |
| 5 | New regulation / compliance deadline in their sector | Whether they mention it on site/LinkedIn | Urgency |
| 6 | | | |
| 7 | | | |

## Part D - Boundaries (stop rules)
- Max hops (clue → next clue) per company: **3**
- Max searches/page fetches per company: **8**
- Allowed sources: company website, Google results, job boards (Indeed, LinkedIn Jobs), Google reviews, public LinkedIn posts, local news
- Not allowed: anything behind a login, personal social accounts, made-up guesses
- Stop when: total score ≥ **70** (qualified) OR max hops reached with no new clue (park it)
