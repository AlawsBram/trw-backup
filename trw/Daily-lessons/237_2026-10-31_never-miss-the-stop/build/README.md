# Build - Never Miss The Stop

Two things in here, both ready to use today:

1. **`daily-stop-template.md`** - copy-paste posts for the daily accountability channel, plus a 4-box check that today's goal is a real "stop".
2. **`n8n/workflow.json`** - a Telegram bot for your self-hosted n8n (flow.titanstudy.com) that behaves like the bus timetable:
   - **07:15** asks: "What is today's ONE stop?"
   - You reply `STOP: write 10 algebra quiz questions @ 16:00 desk`. It saves the stop and hands you the exact text to paste into #daily-accountability.
   - You reply `DONE` (or `MISSED`). It keeps a **streak** (how many days in a row you made your stop).
   - **21:00** checks in: "Did you make the 16:00 stop?" If nothing was booked, it calls it a "taxi day".
   - `/streak` shows your streak at any time.

## Import steps
1. In Telegram, message **@BotFather** and send `/newbot`. Copy the **bot token** it gives you.
2. Message **@userinfobot** to get your own **chat id** (a number).
3. In n8n: **Workflows → Import from File** → choose `n8n/workflow.json`.
4. Open the 3 Code nodes and replace `PUT_YOUR_TELEGRAM_CHAT_ID_HERE` with your chat id. Then only you can use the bot.
5. Open **Telegram: My Reply** and create a Telegram credential with the bot token. Select the same credential in **Send To Me**.
6. Check **Workflow Settings → Timezone** (it is set to Europe/London; change it if you live somewhere else).
7. Send your bot `/start` once in Telegram, then turn the workflow **Active**.

## Notes
- The memory (your stop and streak) is kept in n8n's **workflow static data** (a small notepad n8n saves with the workflow). It only saves on **production** runs, meaning when the workflow is Active. Manual test runs don't save, so test with the workflow active.
- The Telegram trigger needs your n8n to be reachable over **HTTPS** (a secure web address). flow.titanstudy.com already is.
- The logic was tested offline (booking a stop, confirming it, building a streak, resetting after a missed day, ignoring strangers). It has not been run on a live n8n instance yet.
