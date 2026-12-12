# Build - Right First Time toolkit

This is an IDEA lesson, so the build is a reusable asset rather than an app.

| File | What it is | How to use it |
|---|---|---|
| `rft-preflight-checklist.md` | A go-live checklist for every n8n workflow on flow.titanstudy.com | Run through it before switching a workflow to **Active**. Paste it into a sticky note on the canvas if you like. |
| `rft-log.csv` | Your RFT scoreboard | Import it into Google Sheets. Add one row per shipped workflow. Set `came_back` to `yes` if it ever needed a fix. The two example rows come from the worked case in HOW-TO.md, so delete them once you have your own. |

**Your RFT %** in Google Sheets (with the data in A1:J):
```
=ROUND(COUNTIF(G2:G,"no") / COUNTA(G2:G) * 100, 1)
```
Target: keep pushing it towards the lesson's **98%**. Review the `what_i_missed` column every Sunday. If the same mistake shows up twice, add a line for it to the checklist.
