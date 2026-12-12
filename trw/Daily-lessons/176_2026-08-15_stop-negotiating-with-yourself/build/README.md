# Build - Stop Negotiating With Yourself

This is an IDEA lesson (mindset), so the build is a set of tools you can use **today** to make outreach non-negotiable and collect evidence.

## What's here
| File | What it is | How to use |
|---|---|---|
| `non-negotiables-contract.md` | One-page contract: max 3 countable, timed promises, a "life happens" minimum, alarm words, nightly + weekly routine | Fill it in once, print it or pin it. Review every 14 days. |
| `index.html` | Self-contained tracker (no install, no account, no internet). Plan tomorrow tonight → log today → see kept-promise %, streak and total messages sent. Export to CSV. | Double-click to open in a browser. Data is saved in that browser on your computer (localStorage), so always use the same browser. |

## Daily loop
1. ~21:00 open `index.html` → section 1 → type tomorrow's promise(s) with number + time → write the first step you've prepared → **Lock it in**.
2. Next day at the start time → do it, no debate.
3. When finished → section 2 → type the real number → **Log evidence**.
4. Sunday → look at the kept % (target 80%+). Too low → shrink the promise.

## Optional upgrade: n8n reminders on flow.titanstudy.com
Not built here as a file because it needs your own Telegram bot token and Google Sheet ID, but these are the exact steps:

1. **Create a Telegram bot** with @BotFather in Telegram → copy the token. Send your bot one message, then get your chat ID (open `https://api.telegram.org/bot<TOKEN>/getUpdates`).
2. **Create a Google Sheet** "Non-Negotiables Evidence" with columns: `date | promise | target | done | result`.
3. In n8n (https://flow.titanstudy.com), workflow A, "Decide tonight":
   - **Schedule Trigger** → every day 21:00.
   - **Telegram** node (Send Message): "Set tomorrow's non-negotiables. Reply like: `plan 20 outreach 09:00`".
4. Workflow B, "Evidence check":
   - **Schedule Trigger** → every day 12:00 → **Telegram** (Send Message): "Outreach: how many sent? Reply `done 20`".
5. Workflow C, "Log replies":
   - **Telegram Trigger** (on message) → **IF** node (text starts with `plan` or `done`) → **Code** node to split the text into fields (`done 20` → `done=20`) → **Google Sheets** node (Append or Update Row) on the evidence sheet, matching on `date`.
   - Optional: a second **Telegram** node that replies "Logged 20/20 ✅ - your word counts."
6. Use **Telegram** and **Google Sheets** credentials in n8n (Credentials → New). Test each workflow with "Execute workflow" before activating.

What it gives you: the nightly decision and the midday evidence check happen even on days you forget to open the tracker, and the Sheet becomes a permanent record of kept promises.
