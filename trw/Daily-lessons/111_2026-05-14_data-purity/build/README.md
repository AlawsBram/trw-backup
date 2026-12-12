# Build - Data Purity tool

Files:
- `main.py` - free command-line tool (no API key) that pulls primary sources:
  - `python main.py market <slug>` - Polymarket market rules + every named source tagged PRIMARY / SECONDARY / UNKNOWN.
  - `python main.py github <owner/repo>` - commits per week for the last 12 weeks + trend (raw engineering activity).
  - `python main.py sec <TICKER>` - latest 10-K, 10-Q, 8-K, Form 4 filings straight from SEC EDGAR.
- `requirements.txt` - just `requests`.
- `source-purity-checklist.md` - run for each market / bot input.
- `research-agent-prompt.md` - LLM prompt that only allows reasoning over cited raw data.

Setup: `pip install -r requirements.txt`. Optional env vars: `GITHUB_TOKEN` (higher GitHub rate limit), `SEC_USER_AGENT` (your own "AppName contact" string for SEC).

Tested 12 Dec 2026: all three commands returned live data.

Next step to wire into a bot: import `cmd_market` logic into your research job, store the resolution source + publish time per market, and schedule the fetch of that primary source at its release time.
