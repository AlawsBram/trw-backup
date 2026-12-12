# Build - The Human Escape Hatch (TitanStudy)

What is here:

| File | What it is |
|---|---|
| `escalation-prompt.md` | Prompt block + `transfer_to_human` tool schema + handoff brief format + ship checklist. Paste into any TitanStudy bot today. |
| `n8n/workflow.json` | Importable n8n workflow: **Webhook -> Check escalation triggers (Code) -> Escalate? (IF) -> Build handoff brief (Code) -> Telegram ping -> Respond to Webhook**. The false branch answers `{"escalate": false}` so the AI may carry on. |
| `n8n/code/*.js` | The exact JavaScript inside the two Code nodes (kept separate so it can be tested). |
| `n8n/make_workflow.py` | Rebuilds `workflow.json` from the JS files after you edit them: `python3 make_workflow.py` |
| `n8n/test-payloads.json` | 4 fake chats: a calm question, an apology loop, a shouting user, a refund/chargeback. |
| `n8n/test_logic.js` | Runs the Code-node logic on those chats without n8n: `node test_logic.js` (all 4 PASS). |

## How the bot uses it

Before your TitanStudy bot sends each reply, it POSTs the chat to the webhook:

```json
{ "session_id": "s-002", "user_name": "Sarah Jones", "user_email": "sarah@example.com",
  "message": "latest user message",
  "history": [{"role": "user", "text": "..."}, {"role": "ai", "text": "..."}],
  "tool_calls": [{"tool": "transfer_credits", "ok": false, "error": "..."}] }
```

- Response `{"escalate": false}` -> the AI answers as normal.
- Response `{"escalate": true, "ai_must_stop": true, "reply_to_user": "..."}` -> show `reply_to_user`, lock the AI out of that chat, and wait for staff. The full brief has already been sent to your Telegram.

## Set-up

1. In n8n at flow.titanstudy.com: **Workflows -> Import from File -> `n8n/workflow.json`**.
2. Open **Telegram: ping support**, add a Telegram credential (bot token from @BotFather) and replace `REPLACE_WITH_YOUR_CHAT_ID` with your chat ID (message @userinfobot to get it).
3. Activate the workflow. Production URL: `https://flow.titanstudy.com/webhook/titan/support-escalation`.
4. Test (see HOW-TO section 4).

Note: the logic was tested with `node test_logic.js` (4/4 pass) and the JSON parses. It was not imported into a live n8n instance from here, so click through each node once after import. If the Telegram step fails, the node is set to carry on, so the user still gets the handover message.
