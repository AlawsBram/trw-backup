# Task brief (fill every line before sending to the agent)

**Branch:** feat/<name>  (work only here, do not touch main)
**Model:** <fast | strongest>  (see model-routing.md)

**Goal (one sentence):**
<e.g. Add a per-position stop-loss to the Polymarket bot.>

**Files to read first:**
- CLAUDE.md
- <file 1>
- <file 2>

**Data / structure involved:**
<Which classes, tables, API responses, config keys. e.g. Position dataclass fields; prices from bot/feeds/ws_prices.py.>

**Copy this existing pattern:**
<Path to the most similar feature already in the project. e.g. bot/exits/take_profit.py.>

**Exact behaviour:**
- When <condition>, do <action>.
- Edge case: <thin book / API error / missing data> -> <what to do>.
- Permissions / safety: <who or what is allowed, what happens otherwise>.

**DO NOT CHANGE:**
- <function signatures, files, configs, key handling>

**Done when (success test):**
- [ ] <test command passes, e.g. pytest tests/exits/>
- [ ] New tests cover: normal, not-triggered, edge case
- [ ] <dry run command> shows <expected log/output>
- [ ] Summary lists every changed file and any assumption made

---
**Self-check before sending:** could a stranger build this without asking me a single question? If not, add detail.
