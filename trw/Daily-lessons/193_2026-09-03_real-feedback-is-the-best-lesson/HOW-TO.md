# HOW-TO - Turn prospect feedback into your next build and your study plan

Applying "Real Feedback Is The Best Lesson" to your AI-Automation agency work (demoing an n8n lead-reply prototype from flow.titanstudy.com to a local tutoring centre).

## 1. What problem this solves
**Are you facing this?** You've watched loads of AI-Automation lessons. You've half-built three workflows on your self-hosted n8n. But you still haven't shown anything to a real business owner because "it's not ready yet". The advanced lessons (WhatsApp integrations, AI agents, human-approval steps) feel abstract and slide out of your head a day later. You don't know which ones matter, so you study all of them a bit and none of them well.

**This is the fix when** you already have a rough prototype that does *one* useful thing, and you're putting off outreach or demos because you want it to be perfect or you think you need to "learn more first".

**This is not the fix when** you have nothing working at all (go back and build the simplest version first: you need *something* to show). It's also not the fix when you already have a paying client asking for a specific feature. Then you just build what they asked for. And it's not a reason to show something broken. "Not finished" is fine, "crashes in the demo" isn't.

## 2. Before you start
- **Your prototype**, running on your own n8n at `https://flow.titanstudy.com`. (n8n docs: https://docs.n8n.io)
- **A way to show it**: a screen share on Google Meet (https://meet.google.com, free), or a 2-minute screen recording with Loom (https://www.loom.com, free plan).
- **A place to log feedback**: the `build/index.html` feedback logger in this folder (open it in any browser; it saves in your browser with no account or server), or a free Google Sheet (https://sheets.google.com).
- **The call script and template** in `build/demo-feedback-template.md`.
- **Cost:** no money, no new API key, no new server for this method. The prototype itself already uses whatever AI key you set up in n8n (e.g. OpenAI: https://platform.openai.com).

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method you repeat.

1. **Check the prototype is "conversation-ready", not "perfect".** Can it do *one* thing end to end in under 60 seconds on screen (e.g. a form enquiry comes in → AI writes a reply → it lands in an inbox)? If yes, stop polishing.
2. **Book 3 real conversations.** Use your normal outreach to message business owners in one niche. Ask for 15 minutes to "show a rough idea and get your honest opinion". Asking for feedback gets far more yeses than asking for money.
3. **Demo for 2 minutes, then shut up.** Show the one thing. Then ask the questions in the template: "How do you handle this today?", "What would stop you using this?", "What tools do you already use?", "What would you want it to do next?"
4. **Log everything into the 5 buckets** during or straight after the call. Use their exact words:
   - **Questions** they asked
   - **Objections** (worries, reasons to say no)
   - **Current process** (how they do it now, step by step)
   - **Feature requests**
   - **Tools they already use**
5. **Mark each item as a problem or an opportunity**, and note how many prospects said it. Something said by 2 out of 3 people is a real requirement. Something said once is just a note.
6. **Map each top item to a lesson.** Next to each one write "the course lesson or doc that answers this". *This* is your study plan for the week. Skip the lessons nobody's pointing you towards yet.
7. **Study only those lessons, then improve the prototype** to answer the top 1 to 3 items. Nothing else.
8. **Go back to the same prospects** (and new ones) with version 2: "You said X, so I changed it. Here's how it looks now." Then log again. That's the loop: **build → show → listen → learn → improve.**

## 4. Testing
Ask yourself these after each loop:
- *"Can I name the real person and the real sentence that made me study each lesson I watched this week?"* If yes, you did it right. If you studied something "just in case", you slipped back into learning answers without the question.
- *"Did version 2 change because of something a prospect said, not something I guessed?"*
- *"Did the second demo get fewer of the same objections?"* If the same objection keeps coming back, you haven't solved it yet.
- A good feedback log after 3 calls has **at least 10 items**, at least one in every bucket, and a clear top 3 with a lesson mapped to each.

## 5. How this exact example was applied
**Project:** agency outreach. The niche is local tutoring centres, which you understand from running TitanStudy.

**Before (built alone, in your head):** an n8n workflow on flow.titanstudy.com:
`Webhook` (website enquiry form) → `OpenAI` / `AI Agent` node with the prompt *"You are the friendly front desk of {centre name}. Reply to this parent's enquiry warmly, answer from the info below, and invite them to book a free trial lesson."* → `Gmail` node (send reply) → `Google Sheets` node (log lead).
You'd planned to spend next week adding a fancy lead-scoring step, because it looked cool in an advanced lesson.

**The demo:** three centre owners, 15 minutes each on Google Meet. Logged feedback:
| Bucket | What they said | How many |
|---|---|---|
| Current process | "90% of parents message us on **WhatsApp**, not the website form." | 3/3 |
| Objection | "What if the AI makes up a price or promises a tutor we don't have?" | 2/3 |
| Tools they use | "Trial lessons go in **Google Calendar**." | 2/3 |
| Feature request | "Can it chase parents who go quiet after 2 days?" | 2/3 |
| Question | "Does this work in Polish/Urdu for some families?" | 1/3 |
| Opportunity | "We lose loads of enquiries on Sunday nights." | 1/3 |

Nobody mentioned lead scoring. Not once.

**Mapped to lessons (your study plan):**
- WhatsApp → study the WhatsApp Business Cloud API integration: n8n `WhatsApp Trigger` + `WhatsApp Business Cloud` nodes (needs a Meta developer app: https://developers.facebook.com/docs/whatsapp/cloud-api).
- "AI makes things up" → study human-in-the-loop (a person approves before it sends): Gmail/Telegram node's **Send and Wait for Response** operation, plus tightening the prompt.
- Calendar → `Google Calendar` node (Create Event).
- Chasing quiet parents → `Wait` node (2 days) + `IF` node checking the Sheet for "replied = no".

**After (version 2):**
`WhatsApp Trigger` → `AI Agent` with the new prompt *"…Only use prices and subjects listed below. If the parent asks something not listed, say 'Let me check with the team and get back to you today' and do NOT guess. Reply in the same language the parent used."* → `Telegram` (Send and Wait for Response) so the owner taps Approve → `WhatsApp Business Cloud` (send) → `Google Sheets` (log) → `Wait` 2 days → `IF` no reply → follow-up message. Booking a trial creates a `Google Calendar` event.

Lead scoring was dropped. The advanced WhatsApp and approval lessons, which felt boring before, now make sense straight away, because you know exactly whose problem they solve.

## 6. How YOU would apply it
- Which prototype of mine is "good enough to start a conversation" right now, and why haven't I shown it to anyone?
- Which 3 real people (business owners, or TitanStudy students/parents) could I show it to this week?
- For the last advanced lesson I watched, which real person's problem does it solve? Or was it "just in case"?
- What's in my build that no real person asked for?
- After my last call, did I write down their exact words in the 5 buckets, or just a vague "they liked it"?

**When this is the wrong tool:** Don't use this when you have nothing working to show yet. Build the smallest version first. Don't use it with a paying client who has given you a clear brief (just deliver). Don't treat one person's opinion as a requirement (wait for patterns). And it doesn't apply to fixed basics that every build needs whatever prospects say, like keeping API keys secret, error handling, and not letting an AI send messages unchecked. Learn those anyway.

## 7. When you want to... learn the right things faster by showing people your rough work
1. Make a simple version of your idea that does one thing.
2. Show it to 3 real people who might use or buy it. Don't wait for it to be perfect.
3. Ask how they do this today, what worries them, what tools they use, and what they'd want next.
4. Write down exactly what they say.
5. Look for things more than one person said. Those are what matters.
6. For each of those, find the lesson or guide that shows you how to do it, and learn only that.
7. Improve your version using what you learned.
8. Show it again and repeat. Each round, you learn what you actually need, not what you guessed you'd need.
