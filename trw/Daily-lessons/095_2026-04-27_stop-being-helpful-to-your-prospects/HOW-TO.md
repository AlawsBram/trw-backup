# HOW-TO - Handle "what's the price?" without killing the deal

Applying *Stop Being Helpful To Your Prospects* to **your AI-Automation agency outreach**: the DMs, emails and replies you get when you pitch n8n-based AI systems (like an after-hours AI lead responder) to local businesses.

## 1. What problem this solves
**Are you facing this?** You send outreach, a business owner finally replies, and the first thing they say is "how much?" or "what do you charge?" You panic a bit, don't want to lose them, and send a number like "around £800". Then one of three things happens. They go silent. They say "too expensive". Or they say yes so fast you realise you undercharged. Or you're 12 messages deep, answering question after question ("does it work with WhatsApp?", "can it do bookings?", "what if…"), and there's still no call booked and no decision.

**This is the fix when:** the prospect asks for price, details or "just send me info" **before** you know their problem, and what you sell is **custom** (scope changes the price), which is true of almost every AI automation build.

**This is NOT the fix when:** you sell a **fixed, packaged product** with a public price (for example a TitanStudy subscription: just show the price). It's also not the fix when you've **already done discovery** and they're asking for the final quote. Then give it clearly and confidently. And it's never a reason to be cagey or rude. You still answer. You just answer with a path to a proper number, not a guess.

## 2. Before you start
- **Nothing to buy.** No money, no API key, no server.
- **A calendar booking link** so "let's jump on a call" takes one click. Free options: **Cal.com** (https://cal.com) or **Calendly free plan** (https://calendly.com).
- **Your pricing floor written down** (the minimum you'll take for each service). A note on your phone is fine.
- **The two files in `build/`:**
  - `build/price-question-playbook.md`: copy-paste replies for every version of "how much?"
  - `build/index.html`: a reply checker. Open it in any browser (double-click, works offline), paste the reply you're about to send, and it flags guesses, comfort-mode wording and a missing next step.

## 3. Step-by-step
This is a thinking method you run every time a prospect asks something before discovery.

1. **Pause. Don't reply in the first 30 seconds.** That urge to "just be helpful" is the exact feeling the lesson warns about. Notice it.
2. **Label the question.** Is it a **filter question** (price, "send info", "how does it work?" when they've put in zero effort) or a **real buying question** (it comes after discovery, about their specific setup)? If you haven't learned their problem yet, it's a filter question.
3. **Acknowledge, don't dodge.** Start by showing you heard them: "Fair question." Never ignore it. Ignoring it feels shady.
4. **Give the honest reason you can't quote yet.** One sentence: the price depends on scope (how many enquiries they get, which tools they use, what has to connect). A number now would be a guess, and you won't give them something inaccurate.
5. **Optional: give a floor, not a quote.** If they push, "projects like this start from £X" is fine, but only if X is your **real floor**. Never guess a total.
6. **Propose the structure.** Offer a **10 to 15 minute call** with a reason that benefits them ("so I can tell you exactly what it would cost and whether it's even worth it for you"). Give **two specific time options** or your booking link.
7. **End with one clear next step.** The last line is a question they can answer yes or no to.
8. **Run the reply through `build/index.html`** before sending. Fix anything it flags.
9. **Send, then let the filter work.** If they book, great, run discovery and price properly. If they vanish, log them as "not serious" and move on. **Don't chase with a number.**
10. **After discovery, quote clearly.** Now you know scope, so price confidently, tied to what it's worth to them (for example the leads they currently lose).

## 4. Testing
Ask yourself these about every reply before you hit send:
- **"Did I put a number in this message that I'd have to change after a 15-minute call?"** If yes, you guessed. Remove it.
- **"Does this message end with one clear next step that moves toward a decision?"** If no, add one.
- **"Am I leading, or just answering?"** If your message only answers their question and asks nothing back, you're reacting.

Track it over 2 to 4 weeks in a simple sheet: *price questions received*, *calls booked from them*, *deals closed*, *average deal size*. It's working if **calls booked per price question goes up**, the price on your quotes stops being a guess, and you spend less time in dead text threads. Some people disappearing is expected. That's the filter doing its job.

`build/index.html` should show **"Ready to send"** (green) for a good reply and a red **"Guess"** warning for anything like "it's about £500".

## 5. How this exact example was applied
**The setup:** you cold-DM'd a local dental clinic on Instagram, offering an **AI lead responder**: an n8n workflow self-hosted at `flow.titanstudy.com`. A **Webhook** node receives website form and WhatsApp enquiries, an **OpenAI** (or **AI Agent**) node writes a reply in the clinic's voice, a **Google Calendar** node offers free slots, and a **Google Sheets** node logs every lead. The owner replies:

> "Sounds interesting. How much is it?"

**BEFORE (the "helpful" reply, which the lesson says is a mistake):**
> "Hey! Usually around £600 to set up and £50/month. No pressure at all, happy to answer any questions you have 😊"

What goes wrong: £600 is a guess. You don't know if they need WhatsApp *and* email *and* booking, or how many enquiries they get. You've anchored the whole chat on price. "No pressure, happy to answer any questions" invites endless ping-pong, and there's no next step. Likely result: "I'll think about it" and silence. Or they ask 8 more questions over 3 days and still don't book.

**AFTER (holding the frame):**
> "Fair question. Honestly it depends on how your enquiries come in (website, WhatsApp, phone) and whether you want it booking appointments straight into your calendar or just replying and logging leads. I'd rather not throw a random number at you and get it wrong either way.
>
> Easiest is a quick 10-minute call. I'll ask a few questions, show you what it would look like for your clinic, and give you an exact price on the call. Does Tuesday 4pm or Wednesday 11am work?"

**If they push again** ("just give me a ballpark"):
> "Totally get it. Setups like this start from £400, and where it ends up depends on what needs connecting. 10 minutes and I can give you the real figure. Tuesday or Wednesday?"

(£400 here stands for **your real pricing floor**. Use your own.)

**What happens next:** a serious clinic owner books. On the call you find out they miss about 15 enquiries a week after 6pm and each new patient is worth about £300. Now you're pricing against **£4,500/month of missed revenue**, not against a random £600. If they won't spend 10 minutes, the lesson's rule applies: they weren't in a position to buy anyway.

## 6. How YOU would apply it
Ask yourself:
1. **In my last 10 prospect conversations, how many times did I give a number before I knew their problem?** What happened to those deals?
2. **Which of my open threads are just ping-pong?** Their question, my answer, repeated, with no call booked. What one message would I send to add structure today?
3. **Do I actually know my pricing floor for each service** (AI lead responder, booking bot, review-request automation)? If I don't, I'll guess under pressure.
4. **What am I scared will happen if I propose a call?** Is that fear about losing a buyer, or about losing someone who was only ever curious?
5. **Does my outreach template itself invite "how much?" too early**, for example by leading with features instead of a problem and a call?

**When this is the wrong tool: when you sell something fixed and public (a TitanStudy subscription, a set-price template, a course), just state the price, because hiding it only adds annoying friction. Also when you've already done discovery and they're asking for the final quote: give it straight away and confidently. And when a warm referral or existing client already trusts you and just needs a number for budgeting, a clear range tied to scope is fine. The rule is "don't guess and don't lose the lead". It isn't "never say a number".**

## 7. When you want to... answer "how much?" without losing the customer
Plain version, for someone who skipped everything above:

1. **Step 1:** Someone messages "how much?" before you know what they actually need.
2. **Step 2:** Don't send a number yet. You'd only be guessing, because the price depends on what they need.
3. **Step 3:** Reply nicely: say it's a fair question, and that the honest answer depends on a couple of things about their business.
4. **Step 4:** Offer a short 10-minute chat so you can give them a real, exact price. Give two times they can pick from.
5. **Step 5:** If they book, ask about their problem, then tell them the real price confidently.
6. **Step 6:** If they don't reply, that's fine. They were just curious. Spend your time on people who show up.
7. **Step 7:** Before sending any reply, check two things: "Did I guess a number?" and "Does my message end with a clear next step?"
