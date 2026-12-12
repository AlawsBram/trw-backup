# Build - Speed to Lead audit kit

This is an IDEA lesson, so the build is a reusable kit, not an automation. Use it on every prospect before you pitch or build anything.

| File | What it is | When to use it |
|---|---|---|
| `lead-journey-audit.md` | One-page worksheet: doors, main channel, secret-shop result, trigger classification, money-words pitch, four discovery questions, build blueprint per trigger | Copy it once per prospect (e.g. `audits/driving-school-x.md`) and fill it in |
| `secret-shopper-log.csv` | Log of every test enquiry and its reply time | Open in Google Sheets; one row per test message |
| `trigger-cheatsheet.md` | Lead source -> how n8n catches it -> difficulty | When designing the build after the audit |

Workflow: audit -> secret-shop -> log -> pitch in money words -> discovery call -> build on the confirmed trigger.

Possible next build (not done here because you need a real client's trigger first): a "speed-to-lead core" n8n workflow where only the trigger node changes (Webhook / WhatsApp Trigger / Facebook Trigger) and the back half stays the same - normalise lead fields (Set node) -> instant response (Vapi `POST https://api.vapi.ai/call` or WhatsApp Send Message) -> Google Sheets Append Row -> Gmail/Telegram alert to the team. Build it when the first client's channel is confirmed.
