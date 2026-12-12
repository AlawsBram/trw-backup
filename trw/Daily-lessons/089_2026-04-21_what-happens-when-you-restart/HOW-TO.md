# HOW-TO - Stop restarting and run one outreach approach to the end

Applying *What Happens When You Restart* to your AI-Automation agency client outreach (selling AI systems to local businesses).

## 1. What problem this solves
**Are you facing this?** You've been doing outreach for your agency for weeks. You've written a cold email for dentists, then switched to real-estate agents, then rewrote the email "with a better hook", then tried Instagram DMs instead, then started building a new demo in n8n because "maybe they need to see it". You've had a couple of calls, nobody signed, and you can't actually say *which* version did better - because none of them ran long enough to have a number. Every week feels busy, and every week you're back at zero.

**This IS the fix when:** you keep changing niche/script/offer/channel, and your reason for changing is "it doesn't feel like it's working" rather than a written-down number.

**This is NOT the fix when:** you have already run one approach properly (for example 200+ messages to one niche) and the numbers clearly show a dead end at one step - then you adjust that step (that's still this lesson). It is also not the fix if something is actually broken - emails bouncing, landing in spam, a wrong link, a calendar link that doesn't work. That's a bug, fix it right away; it's not "restarting".

## 2. Before you start
- **A spreadsheet** to be your scoreboard: Google Sheets (free) - https://sheets.google.com - or just open `build/outreach-scoreboard.csv` from this folder in Sheets/Excel.
- **The one-page commitment sheet** in this folder: `build/one-approach-commitment.md`. Copy it and fill it in.
- **A calendar reminder** for your review day (Google Calendar is free - https://calendar.google.com).
- Optional: your self-hosted n8n at flow.titanstudy.com if you want replies auto-counted later (not needed today).

**Costs:** no money, no API key, no server. This is a thinking method plus a spreadsheet.

## 3. Step-by-step
1. **Freeze-frame what you're doing now.** Write down, honestly, every niche, script, offer and channel you've tried in the last 2-3 months, and roughly how many messages/calls each got. You'll usually see lots of versions with tiny numbers. That list is your "restart count".
2. **Pick ONE approach.** One niche, one offer, one channel, one script. Choose the one you have the *most* data on or the most belief in - not the newest shiny one. Write it in the commitment sheet.
3. **Break it into sections** (the "parts of the move"). For outreach that's: (a) list/leads → (b) message gets opened → (c) gets a reply → (d) reply becomes a booked call → (e) call becomes a close. Each section is something you can fix separately later.
4. **Decide the full run before you start.** Pick a number of reps and an end date, e.g. "300 emails to dental clinics over 3 weeks, and every sales call that comes from it". Write it down. This is your rule against quitting on day three.
5. **Run it - same version every time.** Don't edit the script mid-run. If you get a great idea, write it in a "parking lot" list in the commitment sheet for later.
6. **Log every rep on the scoreboard.** One row per day: sent, opened, replied, booked, showed, closed. Thirty seconds a day.
7. **Review only on the review date.** Work out each conversion rate (replies ÷ sent, calls ÷ replies, closes ÷ calls). Find the step with the biggest drop-off - that's your "front foot landing off".
8. **Make one small adjustment to that one section.** Example: replies are fine but nobody books → only change the call-to-action. Keep everything else the same.
9. **Run the next block** (same size) with that one adjustment. Compare the numbers. Keep it if it's better, undo it if it's worse.
10. **Repeat steps 6-9.** Only consider a completely new niche/offer after several blocks show the *same* step still failing despite real adjustments - and you have numbers to prove it.

## 4. Testing
Ask yourself these, at every review day:
- **"Can I show the number that made me change this?"** If you can't point at a row in the scoreboard, you're about to restart on a feeling.
- **"Did I change exactly one section?"** If you changed two or more things, next block's result will tell you nothing.
- **"Did this approach get its full run?"** Compare reps done vs. reps promised in the commitment sheet.

You did it right when: after a month you can say something like *"My reply rate is 6%, my reply→call rate is 40%, but call→close is 0 out of 5 - so next block I'm only fixing how I present price on calls."* A specific sentence like that = the lesson is working. "I think dentists just don't get it" = you're still restarting.

## 5. How this exact example was applied
**Before (the restart loop):**
- Week 1: 40 cold emails to dental clinics offering "AI automation". 1 reply. Felt dead.
- Week 2: switched to real-estate agents, new script about "AI lead follow-up". 35 emails, 0 replies.
- Week 3: switched to Instagram DMs to gyms. 25 DMs, 2 replies, 1 call, no close.
- Week 4: started building a brand-new n8n demo instead of doing outreach.
- Total: ~100 messages over 3 niches and 2 channels. No single version had more than 40 tries. Conclusion was "outreach doesn't work" - based on a feeling, not data.

**After (one approach, run fully):**
- **Commitment:** Niche = dental clinics. Offer = "an AI receptionist that answers missed calls and web enquiries 24/7 and books them into your calendar". Channel = cold email. Run = 300 emails over 3 weeks, script frozen.
- **The demo** they're selling is the n8n workflow on flow.titanstudy.com: **Webhook** node (website form / missed-call event) → **OpenAI** (or AI Agent) node writing a friendly reply → **Gmail** node sending it → **Google Calendar** node creating the booking → **Google Sheets** node logging the lead. It was already built - the lesson says stop rebuilding and use it.
- **Scoreboard after block 1 (300 sent):** 18 replies (6%), 7 booked calls (39% of replies), 5 showed, 0 closed.
- **Reading it:** reaching people and getting calls is working. The "front foot" is the call itself - specifically, on all 5 calls the clinic went quiet at the price.
- **One adjustment:** keep the same niche, email and offer. Only change the price part of the call: open with what one missed new patient is worth (e.g. a dental implant patient can be worth thousands) and offer a 14-day trial setup before the monthly fee.
- **Block 2 (another 300, same email):** 16 replies, 6 calls, 5 showed, 1 closed. First client - from the same "dead" niche from week 1, with one small fix.

## 6. How YOU would apply it
- **How many different niches/scripts/offers have I started this quarter - and did any of them get more than 100 real reps?**
- **When I last switched, what was the exact number that told me to? Or was it a bad day and a feeling?**
- **Which ONE step in my funnel (leads → opens → replies → calls → close) loses the most people right now?**
- **What is the smallest change I could make to just that step, while leaving everything else frozen?**
- **What date and rep count have I written down, so I can't quietly quit on "day three"?**

**When this is the wrong tool:** when something is clearly broken rather than slow - emails bouncing or landing in spam, a dead booking link, a niche that legally or practically can't buy (e.g. businesses with no budget or no phone/email enquiries at all). Also when you *have* run the approach fully over several blocks, adjusted each weak step properly, and the numbers still say no - at that point changing direction is a data-based decision, not a restart. And it's not a reason to stay in something unsafe or that loses real money: for your Polymarket/crypto bots, "give it more reps" must never mean ignoring a stop-loss or risk limit.

## 7. When you want to... stop starting over and actually get good at getting clients
1. **Step 1:** Write down every version of your outreach you've tried lately. Notice how few times you actually used each one.
2. **Step 2:** Choose just one: one type of business, one thing you offer, one way of contacting them, one message.
3. **Step 3:** Promise yourself a number and a date, like "300 messages in 3 weeks". Write it down.
4. **Step 4:** Send the same message every time. No editing halfway because you got bored or nervous.
5. **Step 5:** Every day, write down how many you sent, how many replied, how many booked a call, and how many bought.
6. **Step 6:** On the date, look at the numbers and find the one place where most people stop.
7. **Step 7:** Change only that one small thing. Keep the rest the same.
8. **Step 8:** Do another round of the same size and see if the number got better.
9. **Step 9:** Keep doing rounds. Only switch to something totally new if the numbers - not your mood - say so after several real rounds.
