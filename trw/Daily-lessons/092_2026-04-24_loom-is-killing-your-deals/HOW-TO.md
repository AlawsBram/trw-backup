# HOW-TO - Replace your Loom opener with a curiosity message and a live demo

Applying "Loom Is Killing Your Deals" to your AI-Automation agency outreach (selling AI systems to local businesses, with prototypes hosted on your n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You find a business (say a dental clinic or a driving school), you build or sketch an AI system for them, you record a nice 5-minute Loom walking through it, you send the link... and nothing. No reply. Maybe the view counter says 0:40 watched. You start thinking "my video wasn't clear enough" and record a better one. Still nothing.

This lesson is the fix when **your first message to a cold prospect is a video, a long explanation, or a pitch**. It moves the explaining out of the first message and into a live call or hands-on demo.

It is **not** the fix when: your offer itself is bad (wrong business, no real problem), you're sending too few messages to get any replies at all, or the prospect has **already replied and asked** you to send something async (then a short, tailored video can be fine - they asked for it). It also isn't about recordings for existing clients (training videos, handovers) - those are fine.

## 2. Before you start
- Your outreach channel: email (Gmail - https://mail.google.com), Instagram DMs, or LinkedIn (https://www.linkedin.com). Free.
- A free call link so a prospect can say yes fast: Google Meet (https://meet.google.com) or Cal.com free plan (https://cal.com) for booking.
- Your prototype: an n8n workflow on your self-hosted instance (https://flow.titanstudy.com) - already running, so **no extra money, no new server**. If your prototype uses an AI model, you need the API key you already use (e.g. OpenAI or Anthropic).
- The two files in `build/`: `outreach-kit.md` (templates + rewrite checklist) and `index.html` (a message checker you open in any browser - no internet, no key needed).

## 3. Step-by-step
1. **Collect your last 10 outreach messages** (copy-paste them into a doc). Mark each one: did it contain a Loom/video link? Did it get a reply?
2. **Run each message through `build/index.html`.** It flags video links, "I/my/our" overload, word count, and missing question/hook.
3. **Find the prospect's one problem.** Look at their site/reviews/socials for a single visible pain (e.g. "reviews mention nobody answers the phone", "booking form is a PDF"). One problem only.
4. **Write the new opener with 3 parts only:**
   - **Reason** - why *them*, specifically (one line, about their business).
   - **Hook** - a small, specific result you can show (one line, no how-it-works).
   - **Ask** - a question that is easy to answer with "yes / sure / how?".
   Keep it under ~70 words. No links. No explanation of your process.
5. **Delete every sentence about you** ("I'm an AI automation expert", "my system uses GPT and n8n"). If it doesn't talk about their problem, it goes.
6. **Prepare the real demo, not a recording.** Have the prototype running on flow.titanstudy.com so that on a call you can say "give me one of your real customer questions" and run it live while they watch, or let them send a test message themselves.
7. **When they reply, move to a conversation**: answer in one or two lines and offer a 15-minute call. Still no Loom.
8. **On the call, let them experience it** in their world: their data, their customer question, their booking. You talk less, they try more.
9. **Track it**: keep a tiny table of sent / replied / call booked, old style vs new style, for at least 20 messages each.

## 4. Testing
Ask yourself, for every message before you hit send:
- "**Could they act on this message without replying?**" If yes (because you already explained everything), you've removed the need to reply - rewrite.
- "**If I deleted all my sentences about me, is anything left?**" If the message survives fine, they weren't needed.
- "**Is there anything here that screams 'sales video'?**" (a Loom link, "quick walkthrough", "I made you a video").
- Numbers check after ~20 sends: reply rate of the new style should beat the old Loom style. The win you're looking for is **replies and booked calls**, not video views.

## 5. How this exact example was applied
Prospect: a local driving school with an Instagram page and a website contact form. Reviews say "took 3 days to get a reply about lesson times".

**Before (the Loom opener):**
> Hi John, I'm Alex, I run an AI automation agency. I built a custom AI system for your driving school using n8n and GPT that can answer customer enquiries, check your instructor calendar and book lessons automatically. I recorded a quick 6-minute walkthrough showing exactly how it works: loom.com/share/abc123. Let me know what you think!

Problems: video link (instant "this is a pitch"), all about "I built / my system", explains everything, nothing that needs a reply, "let me know what you think" is weak.

**After (curiosity opener):**
> Hi John - saw a couple of your Google reviews mention waiting days to hear back about lesson times. I set up a little assistant that answers "when can I book a lesson?" in under a minute, 24/7, using your actual prices. Want me to show you how it would answer one of your real enquiries?

**The prototype behind it (on flow.titanstudy.com, shown live, never recorded):**
- `Webhook` node (POST /driving-school-demo) - receives a test enquiry.
- `AI Agent` node (or `OpenAI` / `Anthropic Chat Model`) with a system prompt like: *"You are the front desk of [School]. Prices: [..]. Answer lesson-time questions in 2 sentences, and always offer the next 3 free slots."*
- `Google Calendar` node (Get Many events) - reads a demo calendar to find free slots.
- `Respond to Webhook` node - sends the reply back.

On the call: "Send me a question one of your students asked last week." You paste it in, the answer comes back in seconds with real slots. That's them **experiencing** it - the value gap opens ("why doesn't my website do this?") and they ask the next question themselves.

## 6. How YOU would apply it
- Of my last 20 outreach messages, how many contained a video, a link, or a full explanation - and what was their reply rate vs the rest?
- What is the **one** problem I can see from outside this business, in their words, not mine?
- Does my message end with a question a busy owner can answer in three words?
- Do I have a prototype I can run **live with their example** on a call, or am I hiding behind a recording because I'm nervous to talk?
- Am I skipping a course step (e.g. outreach before I've built a prototype)?

**When this is the wrong tool:** when the prospect has already replied and explicitly asked "can you send me something to look at?" (a short, personal video *after* interest is fine); when you're delivering or training an existing client; when you're posting public content (YouTube/LinkedIn videos are marketing, not cold DMs); and when your problem is volume or targeting - a perfect opener sent to 5 random people still gets nothing.

## 7. When you want to... get strangers to actually reply to you
1. Step 1: Stop sending videos to people who don't know you. They see a video and think "sales pitch" and leave.
2. Step 2: Find one thing that is clearly annoying or broken for that business.
3. Step 3: Send a short message: "I noticed X. I can fix it like Y. Want to see?" Nothing else.
4. Step 4: Don't talk about yourself or how your thing works. They only care if it fixes their problem.
5. Step 5: When they say "sure", get on a quick call.
6. Step 6: On the call, let them try the thing with their own example. Seeing it work for them is what makes them want it.
7. Step 7: Count how many people reply with the old way vs the new way, and keep the one that wins.
