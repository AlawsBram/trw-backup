# Build - Supply Line Guard

This is an IDEA lesson, so the build is two reusable assets:

1. **`n8n/workflow.json`**: an importable n8n workflow for your self-hosted n8n (flow.titanstudy.com). It sends you three kinds of Telegram messages:
   - 07:30 morning supply check (sleep, breakfast, movement, one main task)
   - hourly break and posture nudges at :50, from 09:50 to 21:50 only
   - a 22:30 HARD STOP message
2. **`supply-line-audit.md`**: a 5-minute Sunday scorecard (0-12) for sleep, food, movement, posture, hard stop and babysitting.

## Set up the workflow (about 10 minutes)
1. In Telegram, message **@BotFather** and send `/newbot`. Copy the bot token it gives you.
2. Send your new bot any message ("hi"). Then open `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser and copy `message.chat.id`. That number is your chat ID.
3. In n8n go to **Workflows → Import from File** and choose `workflow.json`.
4. Open **Send to Telegram**. Create a Telegram credential using the token, then replace `REPLACE_WITH_YOUR_TELEGRAM_CHAT_ID` with your chat ID.
5. Go to **Workflow Settings → Timezone** and set your own timezone (it ships as Europe/London).
6. Change the times to suit you: they are in the three Schedule Trigger nodes, plus `START`/`END` in the "Work Hours Only" code node.
7. Click **Test workflow** on one trigger to check a message arrives, then switch the workflow to **Active**.

No money, no AI API key. It runs on the n8n server you already have.
