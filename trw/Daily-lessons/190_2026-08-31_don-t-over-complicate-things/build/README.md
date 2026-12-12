# Build folder - Don't Over Complicate Things

This is an IDEA lesson, so the main asset is a checklist. The n8n file is the "after" example from HOW-TO section 5: a deliberately tiny demo.

## Files
- `complexity-gate.md` - 5-minute checklist. Run it before you build a demo, write an offer, or send outreach. Its "who asked?" table is the core of the lesson.
- `n8n/workflow.json` - a 3-node prospect demo: **Form Trigger -> OpenAI (Message a Model) -> Gmail (Send)**. It answers a website-style enquiry by email within seconds.

## Using the n8n demo (about 15 minutes)
1. Open https://flow.titanstudy.com -> Workflows -> **Import from File** -> pick `n8n/workflow.json`.
2. Open **Write Reply**: add your OpenAI credential (key from https://platform.openai.com/api-keys) and replace `{School Name}`, `{Town}`, `{price}`, `{offer}` with the prospect's real details from their website.
3. Open **Send Reply**: add your Gmail credential (Google OAuth) and change `owner@example.com` to your own email for testing.
4. Click **Test workflow**, fill the form that opens, and check the inbox you typed. A good result: a short, friendly reply mentioning their price/offer, arriving within ~10 seconds.
5. Record it with Loom (form filled -> email lands) and send the 45-second video to the prospect.

If the OpenAI node shows a version warning on an older n8n, just delete it, add a fresh **OpenAI -> Message a Model** node, paste the same prompt, and reconnect - the idea is the same.

**Don't add more nodes until a prospect asks for something.** Write their request in section D of `complexity-gate.md` first.
