# HOW-TO - Feed your trading bot primary sources instead of news

Applying **Data Purity** to **your Polymarket trading bots and research tooling**.

## 1. What problem this solves
**Are you facing this?** Your Polymarket research bot (or your own research routine) reads headlines, crypto news sites, X threads or a "search the web" step, then hands you a confident opinion like "YES looks likely". You trade it, and either (a) the price had *already* moved because everyone read the same headlines, or (b) the market resolved the "wrong" way because the official source said something different from the vibe in the news. Your AI sounds smart but gives you zero edge - it is reading the same spin as the whole crowd.

**This IS the fix when:** your bot's decisions depend on *what is true* - an inflation number, a sports stat, a company filing, an on-chain transfer, a code release - and that truth is published somewhere official.

**This is NOT the fix when:** the market is genuinely *about* public opinion or media (e.g. "Will X say word Y in a speech?", "Will a tweet get 1M views?"). There the media *is* the primary source. It is also not a fix for a bot that loses because of bad sizing, fees or slow order execution - that is a risk/execution problem, not a data problem.

## 2. Before you start
All free. **No money, no paid API key, no server needed.**
- **Python 3.9+** - https://www.python.org/downloads/ (you already run your bots in Python).
- The `requests` library - `pip install -r build/requirements.txt`.
- **Polymarket Gamma API** (market rules, prices; free, no key) - https://docs.polymarket.com/
- **SEC EDGAR APIs** (official US company filings; free, no key, but they ask you to send a `User-Agent` header and stay under 10 requests/second) - https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- **GitHub REST API** (commit history; free, 60 requests/hour without a key, 5,000 with an optional free token) - https://docs.github.com/en/rest/commits/commits
- Useful official data sites you will meet: **BEA** https://www.bea.gov/news/schedule , **BLS** https://www.bls.gov/schedule/ , **FRED** https://fred.stlouisfed.org/ , **Polygonscan** https://polygonscan.com/
- The tool in this folder: `build/main.py`, plus `build/source-purity-checklist.md` and `build/research-agent-prompt.md`.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method - but `build/main.py` automates the boring parts.

1. **Pick one market or one bot input to clean up.** Don't try to fix every bot at once. Start with the market you trade most.
2. **Read the rules, not the headline.** Run `python build/main.py market <slug>` (the slug is the last part of the market URL, e.g. `polymarket.com/event/.../will-core-pce-yoy-be-3pt2-in-november`). It prints the exact rules text and the resolution source.
3. **Label every source.** The tool tags each URL in the rules as **PRIMARY** (where the fact is born), **SECONDARY** (someone reporting on it) or **UNKNOWN**. For UNKNOWN ones, ask: "Does this site *create* the number, or *repeat* it?"
4. **If the rules say "consensus of credible reporting"**, go one level deeper: who would *announce* this first? (A government gazette, a court docket, an official party/agency statement in the original language, a company 8-K filing, an on-chain transaction.) That is your primary source.
5. **List what your bot currently reads.** Write down every input: news API, RSS, X search, LLM web search, Discord alpha, etc. Mark each one PRIMARY or SECONDARY using `build/source-purity-checklist.md`.
6. **Rewire.** Replace each SECONDARY input that *decides* trades with the PRIMARY feed: BEA/BLS release pages for macro markets, league sites/official stats for sports, `python build/main.py sec <TICKER>` for company markets, `python build/main.py github <owner/repo>` for "will X ship/launch" markets, Polygonscan/Etherscan for crypto-flow markets.
7. **Demote, don't delete, the news.** News and X stay as *leads* ("something might be happening - go check the primary source"), never as a buy/sell trigger.
8. **Rewrite your AI prompt.** Swap "summarise the latest news on X" for the prompt in `build/research-agent-prompt.md`, which forces the model to work only from raw data you paste in and to say which primary source each claim comes from.
9. **Time it.** Note the exact time the primary source publishes (e.g. BEA at 8:30 AM ET). Schedule your bot to read it at that moment - that is where your speed edge lives.

## 4. Testing
**For the tool:** run these and check the output looks like this.
```
python build/main.py market will-core-pce-yoy-be-3pt2-in-november
  -> RULES text ... "as reported by the Bureau of Economic Analysis"
  -> PRIMARY (raw source - wire your bot here)   https://www.bea.gov/data/personal-consumption-expenditures-price-index
python build/main.py github ethereum/go-ethereum
  -> week-by-week commit counts with # bars and "trend UP/DOWN/FLAT"
python build/main.py sec COIN
  -> dated list of 8-K / 10-Q / Form 4 filings with sec.gov links
```
If you get "No market found", you copied the event slug instead of the market slug - open the specific outcome and copy its slug.

**For the idea, ask yourself:**
- "For every input that can make my bot trade, can I point at the **exact organisation that creates that fact**?" If any answer is "a news site", you are not done.
- "Has my bot ever known something **before** it hit the headlines?" Look back over your last trades. If it always acts *after* the news, it is still eating junk food.

## 5. How this exact example was applied
**Market:** "Will Core PCE YoY be 3.2% in November?" (slug `will-core-pce-yoy-be-3pt2-in-november`, ends 23 Dec 2026, YES priced at 6.2c when checked on 12 Dec 2026).

**Before (junk-food version):** the research step was a Python job that called a news search for "core PCE November forecast", fed the top 10 articles to an LLM with the prompt *"Summarise what analysts expect for Core PCE and say if 3.2% is likely."* The LLM blended economist guesses, a couple of opinion pieces and some articles about **headline** PCE (the wrong number - the rules say core PCE, excluding food and energy). Confident, but mixing the wrong metric with commentary.

**After (data-purity version):**
1. `python build/main.py market will-core-pce-yoy-be-3pt2-in-november` printed the rules. Key facts the news never mentioned: it resolves on **core** PCE (not headline), **seasonally adjusted**, **rounded to one decimal place**, from the **BEA Personal Income and Outlays** release, **23 Dec 2026 at 8:30 AM ET**; and if BEA delays, the market can stay open until the next release.
2. Both URLs in the rules were tagged **PRIMARY**: `bea.gov/data/personal-consumption-expenditures-price-index` and `bea.gov/news/schedule`.
3. The bot's inputs were rewired: the news search was removed as a trigger. Inputs are now (a) the previous BEA core PCE figures (via the free FRED series `PCEPILFE`, which mirrors BEA's own numbers), (b) the BLS CPI release for November (raw official prices, published earlier in the month, which feed into PCE), and (c) the BEA release itself at 8:30 AM ET on release day.
4. The LLM prompt became the one in `build/research-agent-prompt.md`: "Using ONLY the raw data pasted below, estimate the probability Core PCE YoY rounds to exactly 3.2%. Cite the source of every number. If the data does not answer it, say so."
5. Result: the bot now prices the market from the actual inputs and reads the settling number the minute it is published, instead of trading on "analysts expect..." articles everyone already saw.

Same method on the other tool commands: for a "Will Coinbase ...?" market, `python build/main.py sec COIN` showed an 8-K on 30 Nov 2026 and a cluster of Form 4 insider filings on 24-25 Nov - raw facts to read before any headline. For a "will X launch by date Y" crypto market, `python build/main.py github <owner/repo>` shows whether engineering activity is speeding up or dying.

## 6. How YOU would apply it
- For each market I trade, **have I read the actual rules text and named the resolution source** - or did I just read the question title?
- Which of my bot's inputs is a **middleman** (a site quoting a number) when I could pull the number from where it is born?
- Where could my bot **beat the headlines by hours or days**: a release schedule, a filing feed, a wallet, a repo?
- Is any "sentiment" or "social buzz" signal actually **deciding** my trades? Could that buzz be bought?
- When the primary source is in another language or format (a government PDF, a court docket), have I **pulled the original** instead of the English news summary?

**When this is the wrong tool:** when the market is about the narrative itself (what a person will say, how a post will perform, what the media will report) - then media *is* the primary source. It is also the wrong tool when no primary source is published in time to matter (purely "who will win the election" months out, where polls and models are the only signals), when your losses come from sizing/fees/execution rather than bad information, and for TitanStudy-style content work where you *want* readable summaries for students, not raw ledgers.

## 7. When you want to... make your bot trust the facts, not the gossip
Step 1. Open the bet you care about and read the small print that says how the winner is decided.
Step 2. Find the one website or organisation named there that announces the real answer. That is the "source".
Step 3. Make a list of everything your bot reads right now.
Step 4. Cross out anything that is just people *talking about* the answer (news, blogs, tweets).
Step 5. Plug the bot into the real source instead - the official numbers, the official filings, the official scoreboard.
Step 6. Keep the news only as a "hey, go check" alarm, never as the reason to bet.
Step 7. Find out exactly what time the real source publishes, and have your bot look right then.
Step 8. Check yourself: if your bot only ever learns things after they hit the headlines, go back to Step 4.
