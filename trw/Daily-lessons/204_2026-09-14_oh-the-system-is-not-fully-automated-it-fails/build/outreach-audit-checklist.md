# Outreach Audit Checklist (AI friction system)
Use this before any AI-written friction point reaches a business owner. Takes 1-2 minutes per lead.

## A. Is the INPUT any good? (the screenshot / page text)
- [ ] The screenshot actually shows the business's homepage (not blank, not grey, not half-loaded)
- [ ] It's not just a **cookie/consent banner** covering the page
- [ ] It's not an **error / "Access denied" / "Checking your browser" / Cloudflare / login** page
- [ ] It's the right business (domain didn't redirect to a parked page, a different company, or a domain-for-sale page)
- [ ] Mobile vs desktop: if the friction is about mobile, the screenshot was taken at mobile size

If any box fails -> mark `needs review`, fail_reason = `bad input: <which one>`, open the site yourself.

## B. Is the OUTPUT any good? (the AI friction text)
- [ ] It names something **specific and visible** (a button, a form, a missing price, phone-only booking)
- [ ] It fits the **type of business** (no "checkout flow" for a plumber who doesn't sell online)
- [ ] It's **not generic** ("improve user experience", "enhance engagement", "optimize the website")
- [ ] It's **true** - you opened the site and saw it yourself
- [ ] You could explain it in one sentence if the owner replied "what do you mean?"

If any box fails -> rewrite it yourself or mark `skip`, fail_reason = `bad output: <which one>`.

## C. Spot-check rate
| Stage | Check |
|---|---|
| First ~50 leads of a new system or new prompt | Every lead |
| Next 100 leads, few failures found | 1 in 5 + all flagged |
| After that, failure rate under ~5% | 1 in 10 + all flagged |
| Changed the prompt, screenshot service or niche | Back to every lead |

## D. Weekly 5-minute review
- [ ] Count the `fail_reason` values. Which one is most common?
- [ ] Write it on your "upgrade later" list (e.g. "cookie banners -> click-accept before screenshot")
- [ ] Ask: am I earning yet? If no -> **don't build the upgrade, keep sending.** If yes and stable -> pick the #1 failure and fix it.

## E. "Do I understand it manually?" test (do once per system)
- [ ] I can find a lead by hand
- [ ] I can find real friction on a site by hand in under 3 minutes
- [ ] I can write the outreach message by hand
- [ ] I can say, for each n8n node, what it does and what its output should look like
