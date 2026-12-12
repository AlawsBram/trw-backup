# HOW-TO - Run every agency sales call by state and end it with a clear outcome

Applying "Stop Trying To Sound Good. Start Creating Clarity" to the student's AI-Automation agency outreach (cold calling local businesses to sell AI systems such as missed-call text-back and lead follow-up automations built in n8n).

## 1. What problem this solves
**Are you facing this?** You cold call a dental clinic or a roofer to offer an AI automation. The owner picks up, you panic, and suddenly you're explaining n8n, webhooks, GPT, CRMs and "it runs 24/7 on my server." They say "sounds interesting, send me some info." You hang up feeling the call went *well*, but nothing happened. Or you reach a receptionist, pitch them for two minutes, and get "we're not interested." Or nobody answers ten times in a row and you feel rejected.

**This is the fix when** you're getting conversations but not booked meetings or closes, your calls run long and wander, you get lots of "send me info" or "I'll think about it", or you freeze because you don't know what to say next.

**This is NOT the fix when** you aren't making calls at all (that's a volume problem, so dial more first), your lead list is wrong (calling businesses that can't afford or don't need the offer), or your offer is truly broken (no clear result a business would pay for). Clarity makes a decent offer sell. It can't save a bad one.

## 2. Before you start
- **A phone or calling app** you already use. No new tool is needed.
- **The two files in `build/`:** `call-state-playbook.md` (what to do in each state) and `post-call-clarity-scorecard.md` (grade each call after you hang up).
- **A free spreadsheet to log outcomes:** Google Sheets (https://sheets.google.com). Optional: log to a Notion page (https://www.notion.so) instead.
- **Optional, for recording yourself:** the free voice recorder on your phone, or Otter.ai's free tier (https://otter.ai) to transcribe practice calls. Only record real calls where the law allows it and the other person has agreed.
- **Cost:** no money, no API key, no server.

## 3. Step-by-step
1. **Write your one-line conviction sentence before dialling.** Fill in: "Businesses like ___ are losing ___ (money, leads or trust) every week because ___." Example: "Local roofers lose 3 to 5 jobs a month because nobody texts back missed calls within 5 minutes." If you can't fill it in, pick a different niche or angle.
2. **Write your one-line outcome sentence.** It's what they *get*, with no tech words: "Every missed call gets a text back in under a minute and gets booked into your calendar, without you lifting a finger." Ban these words from it: n8n, API, webhook, workflow, GPT, agent.
3. **Put the call-state playbook next to you** (`build/call-state-playbook.md`). The first thing to do on every call is name the state out loud in your head: *owner, gatekeeper, or no answer?*
4. **Run the right job for that state:**
   - **Gatekeeper:** routing only. Ask "Who handles the bookings or marketing side? When's the best time to catch them?" Get a name and a time, then hang up. No pitch.
   - **Owner:** clarity and a decision. Say who you are in one sentence (no apology), give your conviction line as a question ("Are you finding missed calls turn into lost jobs?"), listen, then give the outcome line and ask for a decision: "Worth a 15-minute look on Thursday at 2 or Friday at 10?"
   - **No answer:** leave a 15-second voicemail with one outcome line and a callback reason, then put a follow-up date in your sheet (for example day 2, day 5 and day 10, then stop).
5. **When they ask "how does it work?"**, answer with the outcome, not the process: "Simple: the call you miss turns into a text, the text turns into a booking. I'll show you on the call Thursday." Don't list steps.
6. **Force a clear ending.** Before you hang up you must have one of three things: **advanced** (a meeting booked with date and time), **disqualified** ("sounds like this isn't a fit, no worries"), or **closed loop** (a firm yes or no). If they say "send me info", reply: "Happy to. So I don't spam you, what would you need to see to say yes or no?", then book a short call to go through it.
7. **Score the call straight away** with `build/post-call-clarity-scorecard.md` (takes 60 seconds) and log the outcome in your sheet.
8. **Fix one thing and dial again.** Pick the lowest-scoring line on the scorecard and change only that for the next 10 calls. Confidence comes from contact, so don't stop to "research more".

## 4. Testing
Ask yourself after each call: **"Could I write the outcome of this call in three words or fewer: booked, not a fit, yes or no?"** If the honest answer is "it went well, they'll get back to me", you didn't do it.

Over a batch of 20 calls, good signs are:
- **Zero** calls logged as "send info", "think about it" or "circle back" without a booked date.
- Owner calls getting **shorter** (under 5 minutes to a booked meeting or a clean no).
- Fewer objections, and the ones you do get are simpler ("price?" or "timing?") instead of "I don't really get what this is."
- Scorecard average of **8/10 or higher**.

## 5. How this exact example was applied
**The offer:** an n8n missed-call text-back system self-hosted at flow.titanstudy.com. A **Twilio Trigger** node (fires when the business misses a call) goes to an **OpenAI** node that writes a friendly SMS, then a **Twilio** node sends it, and a **Google Calendar** node books the slot when the customer replies. The prospect needs to hear none of that.

**BEFORE: the owner of a roofing company picks up:**
> "Hi, sorry to bother you, I know you're busy. So basically I run an AI automation agency and I build workflows in n8n, which is like Zapier but self-hosted, and it connects to Twilio through a webhook and then GPT writes a message and it can also integrate with your CRM and Google Calendar and it's really secure because it runs on my own server... does that sound like something you'd be interested in?"
> Owner: "Uh... maybe, just send me some info."
> Result: **no outcome.** The email never gets read.

**AFTER: same owner:**
> "Hi Mike, it's [name]. I work with roofers on one thing: jobs lost to missed calls. Quick question: when you're up on a roof and the phone rings, what happens to that call?"
> Owner: "Goes to voicemail, I call back later. Half the time they've booked someone else."
> "That's exactly it. What I set up: every missed call gets a text back in under a minute and the customer can book themselves in. You stop losing those jobs. Worth 15 minutes to see if it fits? Thursday at 2 or Friday at 10?"
> Owner: "How does it actually work?"
> "Short version: a missed call becomes a text, and the text becomes a booking. I'll show you a live one on Thursday. Does 2 work?"
> Owner: "Yeah, Thursday at 2."
> Result: **advanced, meeting booked.** The scorecard shows 0 tech words, 0 apologies, 1 relevance question and a clear outcome.

**Gatekeeper version: BEFORE:** pitches the receptionist for 2 minutes and gets "we're fine, thanks." **AFTER:** "Hi, who looks after new customer enquiries there? ... Great, when's Sarah usually free to take a call? ... Thanks, I'll try Tuesday morning." Result: **routed**, with a name and a time logged.

## 6. How YOU would apply it
- On my last 5 calls, what **state** was I in each time, and did I do *that state's* job or something else?
- Can I say what my automation does in **one sentence with zero tech words**? Read it out loud. Would a plumber get it first time?
- How many of my calls this week ended in **"send me info" or "I'll think about it"**, and what one question would have turned each into a yes, no or booked time?
- Do I actually **believe** businesses in my niche are losing money right now? What's my proof (a missed call, a slow reply, a broken contact form I found)?
- Am I making more **calls** than I'm watching lessons and "researching"? If not, what's my call target for tomorrow?

**When this is the wrong tool:** don't use the call-state method to cover a missing offer or a bad list. If no business in your niche has the problem, clarity just gets you a faster "no". Fix the niche or the offer first. It's also not a licence to be pushy: if an owner clearly says no, "close the loop" means accept it and log it, not argue. On a proper discovery or demo call (the booked 15 to 30 minutes), going into more detail is fine *when they ask*. This lesson is about the cold-call and first-conversation stage.

## 7. When you want to... make your sales calls actually go somewhere
1. Before you call, write one sentence about what the business is losing right now, and one sentence about what they'll get. Use normal words only, no tech words.
2. When someone answers, work out who it is: the boss, someone who passes messages on, or nobody.
3. If it's someone who passes messages on, just find out the boss's name and when to call back. Don't sell to them.
4. If it's the boss, say who you are without saying sorry, ask one question about their problem, listen, then tell them what they'd get and ask for a yes, a no or a time to meet.
5. If they ask how it works, give the result in one sentence, not the steps.
6. If nobody answers, leave a short message and write down when you'll try again.
7. Don't hang up until you know which one it is: meeting booked, not a fit, yes, or no. "Maybe" doesn't count.
8. After each call, give yourself a quick score, fix one thing, and call the next person.
