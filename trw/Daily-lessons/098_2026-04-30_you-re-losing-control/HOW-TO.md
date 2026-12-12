# HOW-TO - Take back control of your sales calls
Applying "You're Losing Control" to your AI-Automation agency sales calls (selling AI systems to businesses).

## 1. What problem this solves
**Are you facing this?** You land a discovery call (the first proper call where you learn about the business) with a local business, say a dental clinic that might want an AI receptionist or an n8n lead follow-up system. The owner is friendly and asks loads of questions: "Does it work with WhatsApp?", "What if the AI says something wrong?", "How much does OpenAI cost per month?", "Can it do bookings too?". You answer every one in detail. The call runs 45 minutes, it feels great, and then you hear: "This sounds really interesting, let me think about it and get back to you." They never get back to you.

**This is the fix when** calls feel good but end with no decision, you're doing most of the explaining, and you keep chasing people after calls.

**This is NOT the fix when** you aren't getting calls at all (that's an outreach or lead-gen problem), when the prospect clearly can't afford it or doesn't have the problem (that's a qualifying problem, meaning checking whether they're a real fit), or when your offer really is weak or unclear. Control won't save a bad offer to the wrong person.

## 2. Before you start
- **A way to record calls** (always tell the prospect and ask permission first):
  - Google Meet recording or Zoom's free local recording: https://zoom.us/download
  - Or a free AI note-taker that gives you a transcript, e.g. tl;dv https://tldv.io or Otter https://otter.ai (both have free tiers).
- **The call-control checklist and review tool in this lesson's `build/` folder:**
  - `build/call-control-checklist.md`: print it or keep it open during calls.
  - `build/index.html`: open it in any browser, paste a call transcript, and it counts who asked the questions and flags the Q&A loops.
- **Your call structure from the campus sales courses**, the stages you're meant to walk the prospect through.
- Costs: **no money, no API key, no server.** Everything runs in your browser.

## 3. Step-by-step
1. **Write your route before the call.** In one line per stage, write the steps you'll move the prospect through (from the courses, e.g. rapport, their current situation, the problem and what it costs them, the outcome they want, your solution, the decision). This is the "map" you steer back to.
2. **Prepare 2-3 questions per stage.** Questions are your steering wheel. For example, under "problem and cost": "How many enquiries come in after hours that nobody answers?" and "What's one new patient worth to you?"
3. **Use the "answer short, then lead" move.** When they ask something, answer in one or two sentences, then immediately ask your next question. Formula: *quick answer → bridge → your question.* ("Yes, it works on WhatsApp. Before we get into features, what happens to a WhatsApp message that comes in at 9pm right now?")
4. **Park off-route questions.** If a question jumps ahead (like price before you know their problem): "Great question, I'll give you exact numbers once I know what we'd actually build. First..." Then write it down and come back to it.
5. **Never end on an open loop.** Before you hang up, ask for a decision or book a specific next step with a date and time. Don't accept "I'll get back to you".
6. **Record the call.** With permission.
7. **Watch it back the same day (the lesson's main instruction).** Get the transcript and paste it into `build/index.html`, or count by hand: who asked more questions? Where was the longest stretch of you just answering? Where did control slip?
8. **Write one fix** for the next call (e.g. "When they asked about AI mistakes, I gave a 3-minute speech. Next time: one sentence, then ask a question.").

## 4. Testing
Ask yourself after each call:
- **"Did I ask more questions than they did?"** In the review tool, your question share should be well above 50%.
- **"Was there any stretch of 3+ prospect questions in a row where I only answered?"** Good result: zero or one, and short.
- **"Did the call end with a decision or a booked next step?"** Not "let me think about it".
- **"Could I say which stage of my route we were in at every minute?"** If yes, you were leading.

If the answers are mostly yes, you did it right. If you got "let me think about it", find the moment in the recording where control slipped. It's almost always earlier than the ending.

## 5. How this exact example was applied
**Project:** selling an AI after-hours lead responder (an n8n workflow on flow.titanstudy.com: **Webhook** node catches a website form or WhatsApp message → **OpenAI / AI Agent** node writes the reply → **Google Calendar** node offers booking slots → **Gmail** node alerts the owner) to a dental clinic.

**Before (reactive call, from memory of a typical call):**
> Owner: Does it work with WhatsApp?
> You: Yes! So it uses the WhatsApp Business API, and n8n has a node for it, and you'd need a Meta business account, and... *(2 minutes)*
> Owner: What if the AI says something wrong to a patient?
> You: Good point, so we use a system prompt and guardrails, and we can... *(3 minutes)*
> Owner: And how much does it cost?
> You: So the setup is £1,200 and then there's hosting and OpenAI costs, roughly... *(justifying)*
> Owner: OK, let me think about it.

Result: they asked 9 questions and you asked 2. You talked 75% of the time. No decision.

**After (led call):**
> Owner: Does it work with WhatsApp?
> You: Yes, WhatsApp and your website form. Quick question so I build the right thing: when someone messages at 9pm right now, what happens to that message?
> Owner: Honestly, we see it the next morning. Sometimes they've booked somewhere else.
> You: How often would you say that happens in a week?
> Owner: Maybe 5 or 6.
> You: And roughly what's a new patient worth to you over a year?
> Owner: Probably £400-500.
> You: So that's possibly £2,000+ a month walking to competitors. If those messages got a reply and a booking link within 60 seconds, would that be worth fixing?
> Owner: Yes, definitely. But what if the AI says something wrong?
> You: Fair. It only answers from your own FAQ and hands anything medical to your team. Does that cover what worried you?
> Owner: Yeah.
> You: Then the next step is a 2-week setup. I can start Monday. Shall we lock it in, or is there anything stopping you from deciding today?

Result: you asked most of the questions, every answer was short and followed by a question, the price came after the value was clear, and the call ended in a decision.

## 6. How YOU would apply it
- On my last three calls, **who asked more questions**, me or them?
- When did I last give an answer longer than 30 seconds without ending it with a question?
- Do I have a **written call route** I can steer back to, or do I just "see where it goes"?
- When I hear "let me think about it", do I blame the price, or do I go back and find where I lost control?
- Am I being "helpful" in a way that actually means **following** instead of **leading**?

**When this is the wrong tool: if the prospect isn't a fit (no budget, no real problem, not the decision-maker), more control just drags a bad deal further. Qualify them, or walk away. It's also the wrong tool for support calls with existing clients, where answering their questions properly IS the job. And it never means steamrolling people: if you ignore their real concerns to "stay in control", you'll lose trust and the deal anyway.**

## 7. When you want to... stop sales calls going round in circles
Step 1: Before the call, write down the steps you want the conversation to go through, ending with them saying yes or no.
Step 2: Write a few questions for each step.
Step 3: When they ask you something, give a short answer.
Step 4: Straight after that answer, ask one of your questions. Whoever asks the questions is steering.
Step 5: If they ask about something too early (like price), say you'll come to it and carry on with your steps.
Step 6: At the end, ask them to decide or book a specific next meeting. Don't accept "I'll think about it" as the ending.
Step 7: Record the call (with permission) and re-watch it. Count who asked more questions. If it was them, find where you started just answering, and fix that one thing next time.
