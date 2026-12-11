# HOW-TO - Stop scope creep on your AI-automation client jobs

Applying *You Don't Work For Your Mother's Soul* to your **AI-Automation agency client work** (selling and building n8n automations for businesses).

## 1. What problem this solves
**Are you facing this?** You land a client, for example a local business that wants their website enquiries sorted automatically, and agree on a price. You build the n8n workflow (an n8n workflow is a chain of automatic steps that runs by itself). Then the messages start: "Can you add WhatsApp too?", "Can you make the same thing for our second shop?", "Can you just run it on your server so we don't have to deal with it?". Each one sounds small. A month later you're doing three jobs, paying for hosting yourself, fixing bugs at midnight, and you still got the one price. You feel annoyed with the client but you never actually said no.

**This is the fix when:** a client keeps adding work past what you agreed, you have no written scope (a short list of exactly what you'll deliver), or you can't tell whether a free favour is smart or just you being used.

**This is NOT the fix when:** the client isn't paying at all for work they already agreed to. That's a payment problem, so chase the invoice. It's also not the fix for a bug in what you promised. Fixing your own mistake is part of the original job, not extra.

## 2. Before you start
- **A place to write a one-page scope**: Google Docs (https://docs.google.com) or any notes app. Free.
- **The scope kit in this lesson's build folder**: `build/scope-guard.md` (scope sheet template, a "chosen or taken?" checker, and copy-paste replies) and `build/scope-sheet-example.md` (a filled-in example). Free.
- **Optional: a free time tracker** such as Toggl Track (https://toggl.com/track/), so you can see in hours how much unpaid extra work is costing you.
- **Optional: n8n** (https://docs.n8n.io), which you already self-host at flow.titanstudy.com. You only need it to look at what you actually built versus what you promised.

No money, no API key and no server needed. This is a thinking-and-writing method.

## 3. Step-by-step
1. **Write the scope before you build anything.** Fill in the scope sheet from `build/scope-guard.md`. List what's IN (exact triggers, outputs, apps it connects to, number of versions, number of revision rounds) and what's OUT (hosting, monitoring, new channels, extra locations, posting or running it for them). Send it to the client and get a written "yes, agreed".
2. **Name the "ongoing" jobs up front.** Hosting, maintenance and "keep an eye on it" never end. Put them in the OUT list with a monthly price beside them, e.g. "Hosting and monitoring: £X/month, optional".
3. **Log every new ask the moment it arrives.** Keep a simple list: date, what they asked, in scope yes/no. Don't reply straight away to anything that isn't clearly in scope.
4. **Run each out-of-scope ask through the 3 good reasons to work free:**
   - **Free value**: *I* chose it to open a deal or show my skill, and it's a one-off.
   - **Investment**: we agreed in writing that I get paid once it works (a trigger, an amount, a date).
   - **Skill pay**: it teaches me a new tool or method I actually want.
   If it passes none of them, it's **scope creep**, so it gets a price.
5. **Apply the hundred-times line.** If you've built this kind of thing many times before (another Google Sheets append, another Gmail reply), there's nothing to learn, so it can't count as "skill pay". Charge for it.
6. **Reply with a choice, not a no.** Use a script from `build/scope-guard.md`: "Happy to add that. It's outside what we agreed, so it would be £X / Y days. Want me to add it, or keep it for phase 2?" The client chooses; you don't argue.
7. **If you do give something free, say so out loud.** "I've added this one free as a thank-you. Future changes like this would be £X." Then the free thing is chosen, not taken, and it doesn't set a new normal.
8. **Review at the end of the job.** Compare hours tracked against the price. If more than about a quarter of your time went on unpriced extras, tighten the OUT list for the next client.

## 4. Testing
Ask yourself these, honestly:
- **"Can I point to the written message where the client agreed to every piece of work I'm doing right now?"** If not, something is creeping.
- **"For each free thing I'm doing, can I say in one sentence which reason it passes (free value, investment or skill), and did I choose it?"** If you can't name the reason, it's scope creep.
- **"Did the client ever hear me say a price for an extra?"** If they never have, they've learned that extras are free.
- Number check: tracked hours ÷ price = your real hourly rate. If it keeps falling over the job, the method isn't working yet.

## 5. How this exact example was applied
**The job:** a lead-reply automation for a small dental clinic, at a fixed price.

**Before (no scope, everything "sure, no problem"):**
- Agreed by voice: "set up something so website enquiries get answered".
- Built in n8n: **Webhook** node (catches the website form) → **OpenAI** node (sorts the enquiry into new patient / emergency / question and drafts a reply) → **Google Sheets** node ("Append row" to a leads sheet) → **Gmail** node (sends the reply).
- Then over four weeks: "Can it also reply on WhatsApp?" (new channel: a **WhatsApp Business Cloud** node plus Meta app setup). "Can you copy it for our second clinic?" (a second version). "Can you just host it for us?" (now it runs on flow.titanstudy.com, on your server, forever). "Can you change the reply tone?" (third round of prompt edits).
- Result: four jobs, one price, plus a client living on your server with no monthly fee. You've built Webhook → Sheets → Gmail many times, so none of it taught you anything new.

**After (scope sheet + chosen-or-taken check):**
- Scope sheet IN: 1 clinic, 1 web form trigger, OpenAI classification into 3 categories, 1 Google Sheet, Gmail auto-reply, 2 rounds of reply-tone edits, handover video. OUT: WhatsApp, extra locations, hosting, monitoring, changes after handover. Client signs it off by email. (Full sheet in `build/scope-sheet-example.md`.)
- "Change the reply tone": in scope, round 1 of 2. Do it.
- "Add WhatsApp": you've **never** built the WhatsApp Business Cloud setup and want to learn it. That counts as skill pay, so you *choose* to do it at a reduced price and tell the client it's a one-off discount. Chosen, not taken.
- "Copy it for clinic 2": you've done this a hundred times. Quote it as a new job: "Same system for clinic 2 is £X."
- "Host it for us": an ongoing job. "I can host and monitor it for £X/month, or hand it over to your own n8n Cloud account." It's now a recurring income line, not a free burden.

## 6. How YOU would apply it
- Which of my current clients (or TitanStudy partners) have asked for something since we agreed the job, and which of those did I never price?
- Do I have a written scope for my last job? Could the client and I both point to the same list?
- Of the free work I'm doing right now, which part is genuinely teaching me something new, and which part have I done a hundred times?
- Am I hosting, running or "keeping an eye on" anything for someone who doesn't pay me monthly?
- When I say yes to extras, is it because the work is worth it, or because I'm scared of losing the client?

**When this is the wrong tool:** Don't use this to nickel-and-dime (charge for every tiny thing) the first client you're trying to win, or a free pilot you *deliberately* offered to get your first case study. That's chosen free value and it's smart. Don't use it to charge for fixing your own bugs. Don't use it with a partner where you've *agreed in writing* to build first and get paid once it works. That's an investment, so judge it by whether the payment trigger is clear, not by hours. And if the real problem is that the client hasn't paid at all, you need an invoice follow-up, not a scope talk.

## 7. When you want to... stop doing free extra work for clients
**Step 1.** Before you start any job, write a short list of exactly what you'll do, and a short list of what you won't. Get the client to say "yes" to it in writing.
**Step 2.** When they ask for something new, check it against the list. If it's on the list, do it.
**Step 3.** If it's not on the list, ask yourself three things. Am I choosing to give this away to win more work? Have we agreed I'll get paid later once it works? Will I learn something new by doing it? If any answer is a real yes, you can do it free, but tell them it's a one-off.
**Step 4.** If all three answers are no, tell them nicely what it costs and let them decide: "Happy to. That's extra, it's £X. Want it now or later?"
**Step 5.** Never quietly take on jobs that never end (hosting, posting, looking after things) without a monthly price.
**Step 6.** At the end, add up your hours. If you worked far more than you were paid for, make your "won't do" list longer next time.
