# HOW-TO - Slow down your discovery calls so prospects feel the problem before you pitch
Applying "The Biggest Mistake Competent Sales People Make" to your AI-Automation agency sales calls (selling AI / n8n automations to local businesses).

## 1. What problem this solves
**Are you facing this?** You get a business owner on a call - say a dental clinic or a roofing company. Within a minute they say "yeah, we miss a lot of calls and enquiries." You *instantly* know the fix: an n8n workflow that catches every enquiry, replies in 60 seconds with AI, and books them in. You've built it before (you run n8n at flow.titanstudy.com). So you start explaining it. They nod. They say "sounds interesting, send me some info." Then they ghost you.

You weren't wrong about the problem. You were **too fast**. The owner never felt how much those missed enquiries actually cost them, so your system feels like a "nice to have" instead of a "we need this".

**This IS the fix when:** prospects agree with you but don't buy, calls end with "let me think about it", you notice you pitch in the first 5-10 minutes, or you talk more than the prospect.

**This is NOT the fix when:** you're getting no calls at all (that's an outreach/lead-gen problem), the prospect clearly can't afford it or isn't the decision maker (that's a qualification problem), or you genuinely don't know how to build what they need (that's a skill problem - go learn the build first).

## 2. Before you start
All free. **No money, no API key, no server.**
- A call tool that records: **Google Meet** (https://meet.google.com) or **Zoom** free (https://zoom.us) - or just a phone call with permission to record.
- A free transcriber (turns the recording into text): **Otter.ai** free plan (https://otter.ai) or **tactiq** Chrome extension for Meet (https://tactiq.io). Always tell the prospect you're recording for notes.
- A free AI chat to audit your call: **Claude** (https://claude.ai) or **ChatGPT** (https://chatgpt.com).
- The two files in this lesson's `build/` folder:
  - `build/discovery-pace-checklist.md` - keep it open during the call.
  - `build/call-rush-audit-prompt.md` - paste it into Claude/ChatGPT with your transcript after the call.

## 3. Step-by-step
1. **Before the call, write your guess - then park it.** Write one line: "My guess: they lose leads because of slow replies." Then write under it: "I am NOT allowed to mention this until they say it themselves." This turns your pattern recognition from a trap into a private hypothesis (a guess you're testing).
2. **Open with the situation, not the problem.** Ask how enquiries come in today, who answers them, what happens after hours. Just listen.
3. **When the first pain shows up, go DOWN, not forward.** Use the "5 more questions" rule from the checklist: *How often? What happens then? What does that cost you? How long has it been like this? What have you tried?* Don't name a solution.
4. **Make them put a number on it.** "Roughly how many enquiries a week don't get a reply the same day?" -> "And how many of those would normally turn into a job?" -> "What's a job worth to you?" Let *them* do the multiplication.
5. **Use silence on purpose.** After the cost question, count to 5 in your head. Don't fill it. This is where they realise it.
6. **Get them to say the problem out loud.** Ask: "So if you had to put it in one sentence, what's the real problem here?" Wait for their words. Write them down exactly.
7. **Ask the cost of staying the same.** "If nothing changes for the next 12 months, what does that look like?"
8. **Check acceptance before you transition.** "Is that something you actually want fixed, or is it something you can live with?" Only if they say they want it fixed do you move on.
9. **Now present - in their words.** "You said you're losing about 8 jobs a month because nobody replies after 6pm. Here's how we stop that." Short. Tied to what they said.
10. **Treat each objection as a 'not accepted yet' flag.** If they say "it's too expensive", go back: "Compared to the 8 jobs a month, or in general?" - you're reopening the cost, not arguing.
11. **After the call, run the audit.** Paste your transcript into Claude/ChatGPT with `build/call-rush-audit-prompt.md`. Read where you rushed. Pick ONE thing to fix on the next call.

## 4. Testing
Ask yourself after every call:
- **"Who said the problem first - me or them?"** If you did, you rushed.
- **"Did they say a cost number or a feeling about the problem out loud?"** If not, they haven't felt the weight.
- **"At what minute did I first mention my solution?"** On a 30-min call, earlier than ~minute 15 is a warning sign.
- **Talk ratio:** in the transcript, the prospect should be talking roughly 60-70% of the time during discovery.
- Real-world sign it's working: fewer "send me info" endings, more "OK, what would that cost / how fast can you set it up?" - the prospect asks to move forward, you don't have to push.

## 5. How this exact example was applied
**The real project:** selling an "AI enquiry responder" built in self-hosted n8n (flow.titanstudy.com) - **Webhook** node (catches the website form) -> **OpenAI / AI Agent** node (writes a personal reply) -> **Gmail** node (sends it in under a minute) -> **Google Sheets** node (logs the lead) -> **Google Calendar** node (offers a booking slot). Prospect: a small roofing company.

**BEFORE (rushed version of the call):**
> Owner: "Honestly we miss a lot of website enquiries, we're on roofs all day."
> You: "Yeah, that's super common! So what I build is an n8n workflow - a webhook catches your form, AI writes a reply in under a minute, it books them into your calendar..." *(3 minutes of explaining)*
> Owner: "Sounds cool. Send me something over email and I'll have a look."
> -> Ghosted. You understood the problem. He never accepted it.

**AFTER (paced version, using the checklist):**
> Owner: "Honestly we miss a lot of website enquiries, we're on roofs all day."
> You: "When you say a lot - how many in a normal week?"
> Owner: "Maybe 15 come in, I probably get back to half the same day."
> You: "And the other half - what usually happens to them?"
> Owner: "By the time I call next day they've often gone with someone else."
> You: "How many of those turn into jobs normally?"
> Owner: "If I get them quick? Probably 1 in 3."
> You: "And an average job is worth...?"
> Owner: "About £4,000."
> You: *(silence - 5 seconds)*
> Owner: "...so that's like two or three jobs a week I'm just... handing away. That's a lot of money."
> You: "If nothing changes this year, what does that look like?"
> Owner: "Honestly, that's probably the difference between hiring another guy or not."
> You: "Is that something you want fixed, or something you can live with?"
> Owner: "No, I want that fixed."
> You: "OK. You said you're losing two or three £4k jobs a week because nobody replies while you're on a roof. What we'd set up is: every form gets a personal reply within a minute and a link to book a call - even while you're up a ladder."
> Owner: "How quickly can you get that running?"

Same solution. Same n8n workflow. The only change is **who discovered the problem** - and the close became obvious instead of forced.

## 6. How YOU would apply it
- On my last 3 calls, **at what minute did I first mention n8n, AI, or "what I'd build"?**
- Did the prospect ever **say a money number** for their problem, or did I just assume it was "big"?
- When there was a silence after a hard question, **did I fill it** - and why (comfort, or nerves)?
- Am I treating this business as **"same as the last dentist/roofer"** instead of checking its corners?
- When they objected, did I **argue or discount**, or did I go back and find what they hadn't accepted yet?

**When this is the wrong tool: if the prospect has already diagnosed the problem themselves, knows the cost, and says "I just need this built, what's the price and when can you start?" - stop discovering and execute. The lesson says it plainly: speed is useful when the path is clear. Dragging a ready buyer through 20 questions is its own mistake. Also not the tool for written cold outreach (there's no live silence to use - keep those short), or for internal build work like your Polymarket bots or TitanStudy features, where speed once the plan is clear is a good thing.**

## 7. When you want to... sell something without scaring people off by being too quick
Step 1: Before you talk to someone, write down what you *think* their problem is - then promise yourself you won't say it.
Step 2: Ask them how things work right now. Just listen.
Step 3: When they mention something annoying, ask more about it: how often, what happens, what it costs them.
Step 4: Ask them to put a number on it (money, hours, lost customers).
Step 5: After you ask a big question, stay quiet for 5 seconds. Let them think.
Step 6: Ask them to say the problem in their own words. Write their words down.
Step 7: Ask what happens if nothing changes.
Step 8: Ask if they actually want it fixed. Only if yes, go on.
Step 9: Tell them your fix using *their* words and *their* numbers. Keep it short.
Step 10: If they push back, don't argue - ask more questions about the problem again.
Step 11: Afterwards, check: who said the problem first? If it was you, slow down more next time.
