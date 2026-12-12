# HOW-TO - Run a sales call with a friend like a real operator
Applying *Why You Can't Sell to Your Friends* to your AI-Automation agency outreach (selling AI systems, like an n8n missed-call or lead follow-up automation, to a business owned by someone you know).

## 1. What problem this solves
**Are you facing this?** Your agency outreach (contacting businesses to sell them AI systems) to strangers is fine: cold emails, DMs, booked calls where you ask good questions. But your warmest leads - your mate whose dad runs a plumbing firm, your cousin with a nail salon, the friend who started a gym - go nowhere. You get on a call, spend 25 minutes catching up, mention "I build AI stuff, like automatic follow-ups", and end with "yeah just let me know if you're interested." They never let you know. You tell yourself they weren't interested. Really, you never asked.

**This IS the fix when:** the friend or family member owns or runs a business that has a real problem you can solve (missed leads, slow replies, manual admin), and they agreed to a call about it.

**This is NOT the fix when:** the person has no business problem and you're trying to "convert" a social hangout into a pitch out of nowhere; when you have nothing ready to sell yet (build the offer first); or when you haven't qualified them at all - then you need discovery and qualification (finding out if they actually have a problem, budget and the power to decide), not a harder close.

## 2. Before you start
- **The call script and scorecard** in this lesson's `build/` folder: `build/friend-call-operator-script.md` and `build/post-call-scorecard.md`. Free, just markdown files - open in any text editor or paste into Google Docs.
- **A calendar link** so the call is booked like a real meeting: Google Calendar (https://calendar.google.com) or Cal.com free plan (https://cal.com).
- **A video call tool**: Google Meet (https://meet.google.com) or Zoom free (https://zoom.us). A normal phone call also works.
- **Your offer written down**: what you build, what it fixes, the price. One paragraph is enough.
- **Optional - a demo** from your own n8n (a free tool for building automations by connecting boxes called nodes) at flow.titanstudy.com (e.g. a workflow that texts back missed calls) so you can show, not just tell.

No money, no API key, no server needed for the method itself.

## 3. Step-by-step
1. **Book it like a business call.** Don't pitch in a group chat or at a party. Send: "Want to jump on a proper 30-minute call about the missed-calls thing? Here's my link." A booked call tells both of you this is real.
2. **Before the call, write 3 guesses** about their problem (e.g. "misses calls while on jobs", "quotes go out slowly", "no follow-up on old enquiries"). You will test these with questions - not assume them.
3. **Allow catch-up, but time-box it** (give it a fixed time limit) - about 3-5 minutes. Rapport is allowed. Losing the lead is not.
4. **Say the switch line out loud.** "Right, I want to actually be useful with your time - mind if I ask you some proper questions about the business, the same way I would with any client?" This is the whistle blowing. It gives you permission to lead.
5. **Diagnose properly.** Ask the same questions you would ask a stranger (they're in the script): what's happening now, how often, what it costs them in money or time, what they've tried, what happens if nothing changes. Don't skip any because "I already know them".
6. **Summarise back.** "So you're missing around 10 calls a week while on jobs, maybe 3 of those were paying customers, about £600 a week gone. Fair?" Let them correct you.
7. **Decide fit - honestly.** If your system genuinely fixes it, say so. If it doesn't, say "honestly, I don't think what I build is the answer here, here's what I'd do instead." Both are respect.
8. **Present the offer and the real price.** No "mate's rate, we'll figure it out". Say the number. If you want to give a friend discount, make it a specific, stated number.
9. **Close.** Ask a direct question: "Do you want to go ahead?" Then stop talking. If they say "let me think", ask what specifically they need to think about and book a follow-up with a date - never "let me know".
10. **Score the call** with the post-call scorecard straight afterwards, while you still remember.

## 4. Testing
Ask yourself one question after the call: **"Did this call end with a clear decision - yes, no, or a booked next step with a date?"**
- **Pass:** "Yes, send the invoice" / "No, not now because X" / "Call me Tuesday 4pm after I talk to my business partner" (in the calendar).
- **Fail:** "Let me know", "I'll have a think", "Send me some info". If you got one of these and accepted it, you went soft.

Second check: score 8+ out of 10 on `build/post-call-scorecard.md`. Third check: would you have run this call the same way with a stranger? If no, find the moment you switched roles.

## 5. How this exact example was applied
**Situation:** the student's friend Jordan's mum runs a small cleaning company. She misses enquiry calls while out cleaning, and website form leads sit unanswered for a day. The student has a working n8n flow on flow.titanstudy.com: **Webhook** node (a web address that catches incoming data; receives the website form / missed-call event from Twilio, a paid service for sending and receiving texts and calls) -> **OpenAI** (or **Basic LLM Chain**) node writes a friendly first reply -> **Twilio** node sends an SMS within 60 seconds -> **Google Sheets** node (adds a row to a spreadsheet) logs the lead -> **Wait** + **IF** nodes send one follow-up the next day if there's no reply.

**Before (soft "bar mode" call):**
> 20 minutes on school, holidays, Jordan's new car. Then: "So yeah I do these AI automations, they can like text people back automatically and stuff. Could be cool for you? No pressure at all, just let me know what you think."
> Result: "Sounds great love, I'll have a think!" Never heard back.

**After (operator call, same warmth):**
> 4 minutes catch-up. Then: "Right, I want to actually be useful with your time - mind if I ask you some proper business questions, the way I would with any client?"
> "When you're out on a clean and the phone rings, what happens?" -> "I can't answer, I ring back in the evening."
> "How many of those people have already booked someone else by then?" -> "Probably half."
> "Roughly how many calls a week is that, and what's a typical job worth?" -> "Maybe 8 calls, a job's about £90."
> Summary: "So around 4 lost jobs a week, about £360 a week, £1,500 a month. Fair?" -> "...yeah, that's actually a lot."
> Offer: "I'd set up a system: missed call or website form -> text goes out in under a minute with your booking link, logged in a sheet, one follow-up next day. Setup is £400, then £50 a month to run and maintain it. Because it's you, I'll knock the setup to £300 - that's the only discount. Want to go ahead?"
> Pause. -> "What if it texts something weird?" -> "Fair - you approve the exact message before it goes live, and I'll show you it working on my own number right now." -> "OK, go on then."

Same friendly person, same relationship - but this time she got a decision and her problem gets fixed.

## 6. How YOU would apply it
- Who are the 3 people I know who own or run a business, and have I ever actually asked them a diagnostic question about it?
- On my last call with someone I know, how did it end - with a decision, or with "let me know"?
- Am I staying soft for *their* sake, or because *I'm* scared of it feeling awkward?
- Do I know my price well enough to say it out loud to a friend without flinching or apologising?
- If what I sell honestly isn't right for them, am I brave enough to tell them that and point them elsewhere?

**When this is the wrong tool:** don't use this to push friends into buying something that won't help them - the lesson says if it's not a fit, say so. Don't turn every social hangout into a pitch; this is for calls that both of you agreed are about their business. Don't use "be the operator" as an excuse to be cold or pushy - rapport stays, only the softness goes. And if the friend has no budget or no real problem, the answer is an honest "not a fit", not a harder close.

## 7. When you want to... sell something to a friend without it getting weird or going nowhere
1. Step 1: Book a real time to talk about their business, not a random chat.
2. Step 2: Have a quick catch-up, then say "OK, let's talk properly about your business."
3. Step 3: Ask them what's going wrong, how often, and how much it's costing them. Listen.
4. Step 4: Repeat back what you heard so they know you understood.
5. Step 5: If your thing can fix it, tell them what it is and the real price. If it can't, tell them that honestly.
6. Step 6: Ask "Do you want to go ahead?" and wait for an answer.
7. Step 7: If they need time, agree a specific day to talk again. Never end with "just let me know."
