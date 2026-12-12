# Build - "Hold The Glass" routine bot + checklist

Lesson type: **IDEA** (mindset). It still gives you two things you can use today:

| File | What it is |
|---|---|
| `routine-checklist.md` | The paper/notes version: fixed times, a night-before checklist and a 7-day score tracker. |
| `n8n/workflow.json` | An n8n workflow for your self-hosted n8n (flow.titanstudy.com). It holds the glass for you, the way Pope's company did. |

## What the workflow does
Three **Schedule Trigger** nodes (timers that fire at a set clock time), each feeding a **Code** node that writes the message, all going into one **Telegram** node that messages you:

| Time | Message |
|---|---|
| 21:00 | "Plan tomorrow": write your ONE must-finish task, 2 backups, your NO list |
| 07:00 | Today's focus area (by weekday) and the fixed time blocks |
| 22:30 | Shutdown and a quick Y/N score for the tracker |

## Setup (about 10 minutes, free)
1. In Telegram, message **@BotFather**, send `/newbot`, and copy the **bot token** it gives you.
2. Send any message to your new bot. Then open `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser and copy `"chat":{"id": ...}`. That number is your **chat ID**.
3. In n8n at flow.titanstudy.com, go to **Workflows → Import from File** and pick `n8n/workflow.json`.
4. Open the **Telegram - send to me** node. Create a Telegram credential with your bot token, and replace `REPLACE_WITH_YOUR_CHAT_ID` with your chat ID. If you'd rather keep it out of the workflow, set the env var `ROUTINE_TELEGRAM_CHAT_ID` on your n8n container. Note that newer n8n versions may block `$env` in expressions; in that case just paste the number.
5. Under **Workflow Settings**, set **Timezone** to your own (the file ships with `Europe/London`).
6. Edit the `WEEK` object in **Build morning routine message** so it matches your real focus for each weekday.
7. Test each of the three triggers one at a time (each should send one Telegram message), then switch the workflow to **Active**.

## Checked
- The JSON parses (7 nodes, all connected).
- All three Code nodes were run in Node.js and print the expected messages.
