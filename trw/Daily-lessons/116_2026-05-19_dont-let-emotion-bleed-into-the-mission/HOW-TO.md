# HOW-TO - Send calm, clean updates when a client's automation breaks

Applying *Dont Let Emotion Bleed Into the Mission* to **your AI-Automation agency client work** (client automations you run on your self-hosted n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You built a lead-gen automation for a client. It runs on your n8n server. One morning it fails: the Google Sheet is empty, no outreach emails went out, and the client messages you "Why are no leads coming in??" Then they message again an hour later. You're stressed, maybe a bit embarrassed, maybe annoyed because *they* renamed a column in their sheet and that's what broke it. So you type something fast and sharp: "It broke because someone changed the sheet. I told you not to touch it." You might even be right. But the client now feels **instability** (that you aren't in control) and a bit of blame. Next month, when it's time to renew or upsell, that feeling is still there.

**This is the fix when:** something has gone wrong, you feel frustrated or rushed, and you're about to talk to a client, a teammate, or a freelancer you work with.

**This is NOT the fix when:** the technical problem itself is still unknown. This lesson won't debug your workflow for you. It's also not a reason to hide bad news. Clean doesn't mean vague: you still tell the client the truth, just without the emotional charge.

## 2. Before you start
- **Nothing to pay for, no API key, no server.** This is a habit plus a template.
- A notes app or text file to keep the template in. The ready-made one is in this folder: `build/clean-update-template.md`.
- **The offline Clean Message Checker:** open `build/index.html` in any browser (just double-click it). It flags emotional words and checks your message has all 3 parts. It runs on your computer and sends nothing anywhere.
- Optional: any free AI chat, such as https://claude.ai or https://chatgpt.com, to run the "cool-down rewrite" prompt from the template. Free tiers are enough.
- Optional: your n8n instance (https://flow.titanstudy.com) so you can find the real failure details in **Executions** before writing anything.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method you run every time something breaks.

1. **Notice the spike.** As soon as something breaks, name it in your head: "I'm frustrated right now." That small act stops you replying on autopilot.
2. **Don't send anything yet. Give it 10 minutes max.** If the client is waiting, send one holding line: "Seen this, looking into it now, I'll update you by 11:30." That line is calm, has a time, and buys you room.
3. **Process it internally (the cockpit).** Vent somewhere private: write the angry version in a notes file nobody will see, walk around the room, whatever works. Get it out of your system, *not* onto the person.
4. **Get the facts.** In n8n, open **Executions**, find the failed run, and read which node failed and the error message. Write down three things: what broke, why, and since when.
5. **Write the update with the 3-part formula:**
   - **What happened:** one or two sentences of facts. No blame, no adjectives.
   - **What we're doing:** the fix, and when it will be done.
   - **The adjustment:** what changes so it doesn't happen again.
6. **Run the leak check.** Paste the draft into `build/index.html` or read it out loud. Remove "again", "obviously", "as I said", CAPS, "!!", "??", sarcasm, and any "you" sentence that blames.
7. **Cut it down.** If it's more than about 6 lines, you're probably defending yourself. Delete the defending.
8. **Send it, then deliver on the time you promised.** Calm words plus a kept promise is what rebuilds trust.
9. **Repair if you already leaked.** If you sent a sharp message earlier, follow up with: "Sorry if my earlier message came across short. Here's the full picture:" and then the clean 3-part update.

## 4. Testing
Before you hit send, ask yourself:
- **"If this client screenshotted my message and showed it to another business owner, would I look like the calm person in charge?"**
- Does it have **all 3 parts** (happened / doing / adjustment)?
- Would the message read the same if I *wasn't* annoyed? If not, the emotion is leaking.
- Is there any sentence where a person is the problem instead of a system or process?
- The Checker in `build/index.html` should show **0 leak flags** and **3/3 parts found**.

You know it worked over the following days when the client replies with something like "Thanks for the quick update", stops chasing you, and the relationship feels the same as, or better than, before the failure.

## 5. How this exact example was applied
**The situation:** A dentist-clinic client's lead-gen workflow on flow.titanstudy.com runs every morning:
`Schedule Trigger (8:00) → Google Sheets (Get rows: "Leads") → HTTP Request (enrich lead) → OpenAI / Basic LLM Chain (write personalised email) → Gmail (Send) → Google Sheets (Update row: status = "sent")`.

On Tuesday it sent nothing. The **Executions** tab shows the **Google Sheets** node failed with *"Column 'Email' not found"*. The client's receptionist had renamed the column to "Email Address". The client messages twice: "No emails went out today??" and "Is this fixed yet?"

**BEFORE (emotion bleeding in):**
> It broke because someone on your team renamed the Email column. I literally said in the handover not to touch the sheet structure. I'm fixing it now but this kind of thing really needs to stop happening!!

It's true and it's even fair. But it carries blame, "literally", "!!", and a lecture. The client feels scolded and starts to wonder if the system is fragile *and* if you're hard to work with.

**AFTER (clean operator update):**
> Hi Sarah, here's the update:
> **What happened:** This morning's run stopped at the step that reads your leads sheet, because the "Email" column was renamed to "Email Address". So no emails went out today. Nothing was sent incorrectly.
> **What we're doing:** I've updated the workflow to read the new column name and re-run today's batch. All 23 leads went out at 10:40.
> **Adjustment:** I've added an alert, so if the sheet layout changes again I get notified straight away and it gets fixed the same morning. I've also put a note in row 1 of the sheet listing the columns the system needs.

**The technical adjustment behind that message (in n8n):**
- Add an **Error Trigger** node workflow that, whenever the client workflow fails, uses a **Gmail** (or Telegram) node to notify *you* first, before the client notices.
- Add an **IF** node after Google Sheets that checks `{{ $json.Email }}` is not empty. If it is empty, it routes to the alert instead of failing silently.

**The result:** the client sees that a problem was found, fixed, and prevented within a couple of hours. Instead of losing trust, you've just shown them why they pay you a monthly retainer (a fixed fee paid every month for ongoing work).

## 6. How YOU would apply it
1. Which client or teammate message from the last two weeks would I be embarrassed to see screenshotted? What would the clean 3-part version have been?
2. When something breaks in my n8n workflows or my trading bots, who do I tend to get short with afterwards, even if they had nothing to do with it?
3. Do my client automations alert **me** before the client notices? If not, am I setting myself up for panicked, emotional replies?
4. When I'm "right" about whose fault it was, do I still need to say it? Or can I just fix the system so it can't happen again?
5. What's my personal "cockpit": the private place where I process frustration before I talk to anyone?

**When this is the wrong tool:** Don't use "stay calm and clean" to swallow a real boundary problem. If a client is abusive, keeps refusing to pay, or keeps breaking the agreed scope, that needs a direct, firm business conversation about terms, and maybe ending the contract. Calm, yes, but not just a status update. It's also the wrong tool for faking calm to hide a serious mistake. If you broke something, the "what happened" part must honestly say so. And it doesn't replace actually fixing the bug. Clean words with no fix behind them damage trust even faster.

## 7. When you want to... stay calm and not ruin a working relationship when things go wrong
1. **Step 1:** Something goes wrong and you feel angry or stressed. That's fine. Notice it.
2. **Step 2:** Don't reply straight away. If someone is waiting, just say "I've seen it, I'm on it, I'll update you by [time]."
3. **Step 3:** Let the feeling out privately: write the angry version somewhere no one sees, or take a short walk.
4. **Step 4:** Find out the facts of what actually went wrong.
5. **Step 5:** Write a short message in three parts: what happened, what you're doing about it, and what you'll change so it doesn't happen again.
6. **Step 6:** Remove any blame, sarcasm, capital letters, or extra "!!" and "??".
7. **Step 7:** Send it, then do what you said, when you said you would.
8. **Step 8:** If you already snapped at someone, send a short sorry and the calm version. Fix it today before it grows.
