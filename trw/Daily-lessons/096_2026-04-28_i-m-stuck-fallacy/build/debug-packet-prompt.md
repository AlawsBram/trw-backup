# Debug Packet Prompt (copy, fill, paste into your AI)

Use this the moment you see an error. Fill every `<...>` and **delete API keys, passwords and student personal data** before pasting.

---

```
You are a senior engineer debugging with me. Don't guess. Investigate.

WHERE IT RUNS: <n8n self-hosted at flow.titanstudy.com | Vercel | VPS python bot | browser>
WHAT IT SHOULD DO: <one sentence, e.g. "email a student their quiz percentage after they submit">
WHAT HAPPENED INSTEAD: <one sentence>
WHAT I CHANGED RECENTLY: <e.g. "updated n8n to 1.x", "renamed a field on the quiz form", or "nothing">

FULL ERROR (every line, unedited):
<paste the entire error / stack trace / execution error panel>

FAILING CODE OR NODE (+ the node/function just before it):
<paste code, or n8n node settings as JSON - select node, Ctrl+C copies it as JSON>

INPUT DATA IT RECEIVED (one example item):
<paste JSON>

Tasks:
1. Tell me the exact line / field / setting that caused this.
2. Explain WHY in 2-3 plain sentences.
3. Give me the corrected code or settings, complete and ready to paste.
4. Tell me how to test that it is fixed.
5. If you are not sure how this tool behaves, say so and tell me which docs page to paste you.
```

---

## Level 2 add-on (when the AI is unsure or the tool is new)

```
Here is the official documentation for <tool / node / API>:
<paste the relevant docs section - webhooks, auth, request format, etc.>

Read these docs, now look at my error again, and tell me exactly where I messed up.
```

## Useful docs pages to keep bookmarked
- n8n Webhook node: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/
- n8n Code node: https://docs.n8n.io/code/code-node/
- n8n HTTP Request node: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/
- n8n error handling: https://docs.n8n.io/flow-logic/error-handling/
- Polymarket docs (for the trading bots): https://docs.polymarket.com/

## 30-second self-check before you send
- [ ] Did I paste the **whole** error as text (not a screenshot, not just the first line)?
- [ ] Did I include the failing code or node **and** the one before it?
- [ ] Did I include a real **input example**?
- [ ] Did I say what it's **supposed** to do?
- [ ] Did I remove **secrets and personal data**?
