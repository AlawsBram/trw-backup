# Build - What Happens When You Restart

This is an IDEA lesson, so the "build" is two reusable assets you can use today:

- `one-approach-commitment.md` - fill in once per block: your one niche/offer/channel/script, the number of reps you promise, the review date, a parking lot for new ideas, and the review table that finds your weakest step.
- `outreach-scoreboard.csv` - one row per day. Import it into Google Sheets (File → Import → Upload). Add formula columns for rates, e.g. reply rate `=H2/F2`, book rate `=I2/H2`, close rate `=K2/J2`.

How to use: fill the commitment sheet → log daily on the scoreboard → on review day, read the rates, change ONE section → start block 2 with `script_version` bumped (v1 → v2) so you can compare blocks.

Optional later upgrade: in your n8n at flow.titanstudy.com, a Gmail Trigger node (new reply in your outreach inbox) → Google Sheets node (increment "replied" for today's row) so replies count themselves.
