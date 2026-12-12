# Build - Don't Ignore The Cost of AI Agents
This is an IDEA lesson, so the build is two reusable tools:

- `cost-per-outcome-calculator.html` - open in any browser (double-click). Enter each AI step of your workflow before and after optimising, plus your model's current prices per 1M tokens. It shows cost per run, cost per *finished* outcome, that cost as a % of the outcome's value, and the monthly saving. Saves your inputs in the browser.
- `agent-cost-audit.md` - the 4-pass audit sheet (list steps, count 10 runs, label copying vs judgment, downgrade), a red-flag checklist, and an n8n Code node you paste at the end of a workflow to log per-run token cost to Google Sheets.

Use them on the TitanStudy enquiry workflow on flow.titanstudy.com first (see ../HOW-TO.md section 5), then on any client agent before you quote a price.
