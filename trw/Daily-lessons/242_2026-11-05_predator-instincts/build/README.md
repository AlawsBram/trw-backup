# Build - Predator Instincts

This is an IDEA lesson (patience + speed), so the build is two small tools that make the idea automatic.

## 1. `strike-kit.md` - use it today, no setup
Your patience log, reply-speed rules, three reply templates, a 5-minute pre-call research card and
a 15-minute call plan. Print it or copy it into Notion/Google Docs.

## 2. `n8n/workflow.json` - "gazelle in range" alert
**What it does:** every minute it checks your Gmail for new unread replies (subject starts with "Re:",
not from you, last 2 days). For each one it builds a "strike brief" - who replied, what they said,
HOT/WARM/COLD guess, and ready-made research links (their website, Google, reviews, LinkedIn) -
and sends it to your phone on Telegram. So you reply in minutes instead of discovering it tomorrow.

Nodes: `Gmail Trigger` -> `Code` (builds the brief, no AI, no API key) -> `Telegram`.

### Set it up on flow.titanstudy.com
1. In n8n: **Workflows -> Add workflow -> ... menu -> Import from File** -> pick `n8n/workflow.json`.
2. **Telegram bot:** in Telegram talk to **@BotFather**, send `/newbot`, copy the token.
   Send your new bot any message, then open `https://api.telegram.org/bot<TOKEN>/getUpdates`
   and copy the number at `"chat":{"id": ...}` - that's your chat ID.
3. Open the **Telegram** node -> Credential -> Create new -> paste the token. Replace
   `REPLACE_WITH_YOUR_TELEGRAM_CHAT_ID` with your chat ID.
4. Open the **Gmail Trigger** node -> Credential -> create a Gmail OAuth2 credential
   (n8n guide: https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service/).
5. Optional: tighten the search. If you send outreach from a dedicated address or label replies,
   change the `Search` filter, e.g. `in:inbox label:outreach -from:me newer_than:2d`.
6. Click **Fetch Test Event** on the trigger (send yourself a reply first), run the workflow,
   check your phone. Then toggle **Active**.

### Tested
The Code node logic was run locally against a sample reply
(`Dave Smith <dave@smithplumbing.co.uk>`, "Sounds interesting, can we book a call Thursday?")
and produced a HOT brief with website/Google/reviews/LinkedIn links for `smithplumbing.co.uk`.
The JSON validates. It has not been run against a live Gmail inbox from here - do step 6 yourself.

### Upgrade later (needs an API key)
Add an **HTTP Request** node after the Code node to fetch the homepage, then an **OpenAI / Anthropic**
chat node with the prompt: "From this homepage text, fill the 7 lines of the research card in
strike-kit.md Part C. Be specific, max 15 words per line." and append it to the Telegram message.
That turns the 5-minute research into 0 minutes.
