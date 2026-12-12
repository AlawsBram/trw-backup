# Build - Standards kit (IDEA lesson asset)

This is an IDEA lesson, so the "build" is a set of reusable tools you can use today.

| File | What it is | How to use it |
|---|---|---|
| `standards-contract.md` | A fill-in worksheet: said-vs-did audit, the 1-2 standards you're raising, the rules, and a weekly review log | Fill in Part 1 with REAL numbers from your last 7 days of DMs, emails and n8n executions. Then fill in Part 2. Review every Sunday. |
| `standards-tracker.html` | A self-contained browser tracker (no install, no account, no server; saves to your browser's localStorage, which is storage inside your browser) | Double-click to open. Click "Load agency example standards" or add your own. Each night, click today's square: green = hit, red = missed. The "Real standard" column shows what you *actually* accept per week over the last 14 days. Use "Export JSON backup" now and then, because clearing your browser data wipes it. |
| `n8n/standards-nightly-check.json` | A 2-node n8n workflow: a Schedule Trigger at 21:30 that sends a Telegram message reminding you to tick the tracker | On flow.titanstudy.com: Workflows, then Import from File. Open the Telegram node, attach your Telegram bot credential (token from @BotFather), and replace `REPLACE_WITH_YOUR_TELEGRAM_CHAT_ID` with your chat ID (message @userinfobot to get it). Click "Test workflow" once, then toggle it Active. Check the timezone in Settings matches yours. |

Optional add-on (not included, easy to make): an **Error Trigger** workflow, made of an Error Trigger node and then a Telegram node with the text `Workflow {{$json.workflow.name}} failed: {{$json.execution.error.message}}`. Set it as the error workflow in each workflow's Settings. Then broken automations can't sit unnoticed for 3 days.
