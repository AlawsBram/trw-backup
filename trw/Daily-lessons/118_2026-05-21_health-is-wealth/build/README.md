# Build - Health Is Wealth

This is an IDEA lesson (mindset and habits). It implies two reusable assets, and both are built here:

1. **`n8n/workflow.json`**: an importable n8n workflow, "Health Is Wealth - Bedtime & Priority Guard", for `flow.titanstudy.com`.
   - `Morning Priority 07:45` (Schedule Trigger, cron `45 7 * * *`) → `Build Morning Message` (Code) → `Send to Me` (Telegram)
   - `Bedtime Alarm 22:30` (cron `30 22 * * *`) → `Build Bedtime Message` (Code, 4 rotating reminders) → `Send to Me`
   - `Weekly Review Sun 18:00` (cron `0 18 * * 0`) → `Build Weekly Review` (Code, 6-question scorecard) → `Send to Me`
2. **`daily-health-priority-scorecard.md`**: the same habits as a printable checklist plus a weekly /12 score.

## Set up the workflow
1. Make a bot with @BotFather (https://t.me/BotFather) using `/newbot`, copy the token, and send the bot "hi".
2. Get your chat ID from @userinfobot (https://t.me/userinfobot).
3. In n8n: Credentials → Telegram API → paste the token, name it `Telegram Health Bot`.
4. Workflows → Import from File → `n8n/workflow.json`.
5. In `Send to Me`, select the credential and replace `YOUR_TELEGRAM_CHAT_ID`.
6. Adjust the cron times and Workflow Settings → Timezone (default `Europe/London`).
7. Test workflow → you should get a Telegram message → toggle Active.

Cost: free. You need a Telegram bot token, but no paid API and no new server.
The JSON was checked as valid, and all three Code nodes were run with Node.js and produced their messages.
