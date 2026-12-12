# HOW-TO - Stop rewriting your outreach and let the numbers decide

Applying **Stop Guessing** to **your AI-Automation agency client outreach** (cold DMs, cold emails and calls selling AI systems to local businesses).

## 1. What problem this solves
**Are you facing this?** You write a cold email or DM offering an AI receptionist / lead-follow-up automation to, say, dentists. You send it to 15 businesses. Two days pass, no replies. You decide the offer is wrong, rewrite it as a "free AI audit", send 12 more, one person says "not interested", so you switch niche to gyms… Three weeks later you've tried five scripts and three niches, you have 0 clients, and you can't say *what* failed. You post the script in the sales chat asking "is this good?" and get opinions, not answers.

**This is the fix when:** you have a script/offer that's roughly sensible, and you keep changing it because of how a few days *felt*.

**This is not the fix when:** you're sending to the wrong list (wrong emails, closed businesses), your emails go to spam, or the message is broken (typos, wrong name, dead link). Those are setup bugs - fix them immediately, you don't need 100 sends to see a broken link. It's also not an excuse to send 1,000 messages of something clearly offensive or confusing.

## 2. Before you start
All free, no API key, no server, no money:
- **The tracker in this folder:** `build/index.html` - open it in any browser (double-click). It saves to your browser only.
- Or a spreadsheet: **Google Sheets** - https://sheets.google.com (free Google account).
- Wherever you send from: Gmail (https://mail.google.com), Instagram/Facebook DMs, or your phone for calls.
- The rules card: `build/stop-guessing-rules.md` (print it or pin it next to your screen).

## 3. Step-by-step
1. **Freeze one version.** Name it (e.g. `V1 - dentists - missed-call text-back`). Write down the exact message, the niche, and the channel. You're not allowed to edit it during this test.
2. **Pick your "real test" definition before you start.** Calls: the decision-maker actually heard the pitch (voicemails, gatekeeper hang-ups and wrong numbers don't count). Email: delivered and not bounced (if you can track opens, opened). DMs: the account is active and the message was seen.
3. **Set your batch size before you start.** Minimum **30 real conversations** for calls, or **100 delivered messages** for cold email/DMs. Write the number down. Don't judge before you hit it.
4. **Log every attempt** in the tracker: attempt → real test? → positive result? (reply that isn't "stop", or booked call) → if it died, *where* and *why* (the objection or the line it died at).
5. **When the "this isn't working" feeling hits, ask the question:** "Do I have enough data to feel this way, or am I reacting to how it feels?" Check the tracker. If it says "not enough real tests yet", keep going.
6. **At the end of the batch, read the numbers.** Look at your rate *and* the range the tracker shows (the range is how much luck alone can move the number). Then look at your notes for the **repeating break point** - the same objection or the same moment it dies.
7. **Change exactly one thing** - the thing at the break point. Save it as `V2` (copy V1, edit the one part). Start a fresh batch. Don't mix V1 and V2 results.
8. **Compare V1 and V2** only when both have a full batch. The tracker tells you if the difference is real or could just be luck.

## 4. Testing
Ask yourself before *any* change: **"Can I show the numbers - real tests, results, and the repeating break point - that justify this?"** If you can't point at a count and a repeated pattern, you're guessing.

Good signs you're doing it right:
- Every version in your tracker has a full batch before the next one starts.
- Your change notes say things like "11 of 34 calls died at 'how much does it cost?'" - not "it felt off".
- When you ask the sales chat for feedback, you post your numbers with the script.

## 5. How this exact example was applied
**Before (guessing):**
| Day | What happened | What they did |
|---|---|---|
| Mon | 15 cold emails to dentists, "AI receptionist that answers missed calls" | - |
| Wed | 0 replies | Rewrote to "Free AI audit for your practice" |
| Thu | 12 sent, 1 "not interested" | Switched niche to gyms |
| Next week | 20 DMs to gyms, 9 never seen | "DMs don't work", back to email |
Result: 47 attempts, 4 versions, about 11 per version, ~9 of them not even real tests. Nothing learned.

**After (stop guessing), using `build/index.html`:**
- Version `V1 - dentists - missed-call text-back email`, channel Email, batch target 100 delivered.
- Logged: 112 sent, 7 bounced → **105 real tests**, **4 positive replies** (3.8%, tracker range roughly 1.5%-9.4%). Notes showed 3 of the "not interested" replies said "we already have an answering service".
- The repeating break point: the offer sounds like an answering service they already pay for.
- **One change** → `V2`: same niche, same email, only the first line changed to *"Your answering service takes a message - this texts the patient back in 10 seconds and books them straight into your calendar."*
- V2: 104 real tests, 9 positive replies (8.7%). Tracker: ranges still overlap → "promising, could still be luck - run another batch before you celebrate". They keep V2 and run batch 2 instead of rewriting again.

(The same tracker works if the delivery is automated - e.g. an n8n flow on flow.titanstudy.com with **Gmail** + **Google Sheets** nodes - just log sends/replies per version tag.)

## 6. How YOU would apply it
1. How many of my last attempts were **real tests** (a human actually saw/heard it), not just sends?
2. When did I last change my script, and **how many real conversations** did the old version get first?
3. Can I name the **one repeating place** my outreach dies - with a count, not a feeling?
4. Am I about to ask someone "is this good?" when I should be asking "here are my 100 results - what do you see?"
5. If I change something today, is it **one thing**, and have I started a fresh batch for it?

**When this is the wrong tool: if something is plainly broken (bounced emails, spam folder, wrong names, a dead booking link, a script that confuses everyone on the first call), fix it now - you don't need volume to see a bug. And "stay with it" doesn't mean forever: once you've run a full batch and the numbers are clearly bad with a clear break point, waiting longer is stubbornness, not discipline.**

## 7. When you want to... know if your sales message actually works
1. Write your message once and don't touch it for a while.
2. Only count the times a real person actually read or heard it.
3. Keep going until about 100 people have read it (or about 30 have heard it on the phone).
4. Write down every answer you got and the reason anyone said no.
5. Look for the "no" reason that keeps showing up.
6. Change only that one bit, and start counting again from zero for the new version.
7. If you feel like quitting halfway, ask: "Do I actually have enough answers to feel this way?" If not, keep going.
