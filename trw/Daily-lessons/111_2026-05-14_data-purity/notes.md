# Data Purity - Guidance Professor, TRW AI-Automation (notes)

## The one idea
**An AI agent is only as smart as what it reads. If it reads the news, it repeats paid-for spin; wire it straight to primary sources (raw code, filings, ledgers, official data) and it produces real intelligence, often days before the media catches up.**

## Pointers
- The trap: you build an "intelligence" automation (e.g. a daily industry brief for clients), plug it into a **generic news API** or scrape blog front pages, and the output is **useless**.
- Why: you are asking a smart machine to analyse a **marketed consensus** (what everyone has been paid or pushed to say), not reality.
- PR is now **industrialised**. Companies, rich individuals and governments buy **narrative packages** (contracts where an agency pumps out **5,000+ unique AI-written pieces a month** to push an idea or hide a problem).
- Their goal is to **saturate search engines and AI training data**. So when your agent scrapes for "sentiment", it finds **exactly the narrative someone paid for**.
- Result: your agent **inherits the fluff**. It gives you no edge; it just **regurgitates the spin**.
- **Amateurs build systems that summarise the news. Operators build systems that read reality.**
- **Data purity** = point your **ingestion APIs** (the feeds your automation pulls data from) **only at primary sources** (the place where the fact is actually created, not someone talking about it).
- Your AI should **never** be reading an **op-ed** (opinion article) or a **curated summary**.
- Example, tech company: skip tech blogs. Watch their **public GitHub repos** (how often engineers **commit** code) and pull raw **SEC filings** (official reports US public companies must file by law).
- Example, global trade: ignore the "talking heads". Pull **maritime shipping manifests** (lists of what ships carry), **port authority API feeds** and **objective commodity price data**.
- Force the AI to look at **raw ledgers, the code, and real asset movements**. No spin.
- Payoff: your agent **spots the shift in the data ~3 days before** the media writes its think piece about it.
- Summary line: **stop feeding your AI junk food, cut out the middleman.** Then let the model do the pure analysis it is good at.
- Honest note: the transcript is short (about 2 minutes). It gives the principle and examples, not a step-by-step build. The "5,000 pieces a month" figure is the speaker's claim, not something they source.

## Explained like you're 15
Imagine you want to know if the new burger place in town is actually good. Option one: read the posters in its window, its Instagram ads, and 50 "reviews" that all sound weirdly similar. Option two: stand across the street and count how many people go in, how many come back next week, and look at the hygiene rating the council publishes. The posters are the **news**. The queue and the hygiene rating are the **primary data**.

Now picture a robot friend who is brilliant at maths and reading but believes everything it reads. If you hand it the posters and ads, it will write you a lovely report saying the burger place is amazing - because that is literally what the posters were paid to say. Some burger chains even hire people to write hundreds of fake-but-different reviews so every search shows the same story. Your robot is not dumb; you just fed it junk food.

Hand that same robot the queue counts, the repeat-customer numbers and the council's hygiene score, and suddenly it is useful. It might notice the queue shrinking three weeks in a row - long before any blogger writes "Is the burger hype over?" That early notice is the **edge**.

So the skill in this lesson is not "pick a smarter robot". It is "choose what the robot is allowed to eat". For every question, ask: where is this fact actually **born**? Feed the robot from there, and nowhere else.

## The things to hunt
1. **Any automation fed by a generic news API, RSS of blogs, or "search the web"** - flag it as junk-food input.
2. **For each question your system answers, the primary source** - the place where the fact is created (official data release, filing, code repo, blockchain, the rulebook itself).
3. **Prompts that say "summarise the latest news on X"** - rewrite them to "analyse this raw data on X".
4. **Sentiment / "what people are saying" signals** - treat them as possibly bought; never let them be the deciding input.
5. **Hidden middlemen** - a "data" source that is really someone's summary of the data (e.g. a crypto news site quoting an on-chain number instead of the chain itself).
6. **Speed check** - does your system ever know something *before* the headlines? If it always learns at the same time as the news, it is reading the news.
