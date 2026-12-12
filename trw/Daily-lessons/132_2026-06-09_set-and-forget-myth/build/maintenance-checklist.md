# Monthly Tune-Up Checklist (flow.titanstudy.com, and later every client system)

Do this on the 1st of every month. It takes about 30 minutes. Copy it into a dated note each month, e.g. `tuneup-2026-12.md`.

## A. Warning lights (telemetry)
- [ ] Did the **Set-and-Forget Guard** send its Monday heartbeat every week this month? If one is missing, the monitor itself was down.
- [ ] Every active workflow has **Settings → Error workflow = Set-and-Forget Guard**. (Open each one and check.)
- [ ] The URL list in *Build page checks* includes every page and API that got added this month.

## B. Roads (APIs and n8n)
- [ ] Open **Executions** and filter by *Error* for the last 30 days. Is anything failing again and again?
- [ ] Do any nodes show a **"deprecated" / "new version available"** warning? List them and plan the upgrade.
- [ ] Model names in AI nodes: is any of them scheduled to be retired? Check the provider's deprecations page:
  - OpenAI: https://platform.openai.com/docs/deprecations
  - Anthropic: https://docs.anthropic.com/en/docs/about-claude/model-deprecations
- [ ] Credentials and API keys: anything that expires soon (OAuth tokens, Google, Telegram)?
- [ ] n8n version: read the release notes before updating, and update on a quiet day, not before an exam week. https://docs.n8n.io/release-notes/

## C. The engine (prompt drift)
- [ ] Run the **tutor golden questions** by hand once (or check the Guard has been passing them).
- [ ] Read 5 real tutor conversations from this month. Did it hallucinate anything, give out full homework answers, or get too long?
- [ ] If an answer drifted: fix the prompt, then **add that question to the golden list** so the same bug can't come back without you noticing.

## D. The driver (business facts)
- [ ] Prices, plans, exam dates and rules: are they stored in **one place** (a single Sheet or config node), not copied into lots of prompts?
- [ ] Did anything change in the business this month (new price, new subject, new policy)? Has the bot been updated to match?
- [ ] Update the golden question about price so it expects the **current** price.

## E. Write it down
- [ ] 3 bullets: what broke, what I fixed, what I'll watch next month.
  (For a client, this becomes the **monthly uptime report** that proves the retainer is worth paying.)

---

## Turning this into a client retainer (agency version)

**Build fee** = gets the engine running. **Monthly retainer** = this checklist, plus the Guard watching 24/7, plus fixes when something breaks.

Say it like this on the call:
> "AI systems aren't like normal software. The AI providers update their models quietly and change their APIs, and your own prices and rules change too. Without maintenance, a system like this usually starts going wrong within a few months. The build fee gets it running. The monthly plan means I monitor it every day, I get an alert the moment something breaks, and I usually fix it before you even notice. Every month you get a short report of what I checked and fixed."

The retainer always includes:
1. Daily automatic health checks and alerts (the Guard workflow)
2. Monthly tune-up (this checklist) and a one-page report
3. Fixes for breaks caused by API, model or tool changes
4. Small business-logic updates (new prices, new FAQ answers) up to an agreed number per month

Bigger new features are quoted separately, so the retainer never turns into unlimited free work.
