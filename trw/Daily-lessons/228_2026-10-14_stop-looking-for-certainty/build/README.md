# Build - Stop Looking for Certainty

This is an IDEA lesson, so the build is two reusable tools for turning "will it work?" into a test.

| File | What it is | How to use it |
|------|------------|---------------|
| `outreach-test-card.md` | A one-page test plan. Forces you to write your offer, batch size and **decision rule before you see results**. | Copy it for each test (e.g. `test-tutoring-v1.md`), fill sections 1-5 before sending, 6-8 at each review. |
| `index.html` | An offline outreach tracker. Log each business and its result; it shows reply rate and interested count, and gives a KEEP / TWEAK / SWITCH verdict based on the rule you set. | Double-click to open in any browser. No account, no server, no API key. Data stays in your browser's local storage - click **Export CSV** to back it up or move it into Google Sheets. |

Verdict logic (you set the numbers):
- Under 20 sent → "too little data, keep sending".
- Reached your "judge at" number and interested ≥ your keep minimum → **KEEP** and scale.
- Reached "judge at" but below the minimum → **TWEAK** one thing, keep going.
- Reached your "switch at" number with 0 interested → **SWITCH** offer or niche.
- It also warns you if you haven't written your next test.

Later upgrade: once you send 100+ messages a week, move logging into n8n (flow.titanstudy.com): Gmail Trigger → IF (sender is in outreach list) → Google Sheets "Append or Update Row" with status = replied.
