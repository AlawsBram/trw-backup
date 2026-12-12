# Source Purity Checklist (Polymarket / trading research)

Run this for every bot input and every market before trading.

## A. The market
- [ ] I read the full rules text (`python main.py market <slug>`), not just the title.
- [ ] I wrote down the exact metric (e.g. *core* vs headline, seasonally adjusted, rounding).
- [ ] I named the resolution source and the exact publish date/time.
- [ ] If rules say "consensus of credible reporting", I found who announces it FIRST (official body, filing, original-language statement, chain).

## B. Every input my bot reads
| Input | Creates the fact or repeats it? | PRIMARY / SECONDARY | Allowed to trigger a trade? |
|---|---|---|---|
| e.g. news search API | repeats | SECONDARY | No - lead only |
| e.g. bea.gov release | creates | PRIMARY | Yes |
| | | | |

Primary examples: official stats (BEA, BLS, FRED, Fed), SEC EDGAR filings and Form 4, court dockets, government gazettes, league official stats, GitHub commits/releases, on-chain data (Polygonscan, Etherscan), exchange order books, Polymarket CLOB/Gamma data.
Secondary examples: news sites, crypto media, blogs, Substack, X/Reddit, YouTube, "AI summary" tools, analyst forecasts.

## C. Red flags
- [ ] Prompt says "summarise the latest news" -> rewrite with `research-agent-prompt.md`.
- [ ] A "sentiment" score decides trades -> demote it to a lead.
- [ ] Many near-identical articles pushing the same line -> possible narrative package; ignore and go to raw data.
- [ ] My bot never knows anything before the headlines -> still reading the news.
