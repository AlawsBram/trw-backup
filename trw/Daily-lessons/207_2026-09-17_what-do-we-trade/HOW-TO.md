# HOW-TO - Turn your AI-automation pitch into a clear time/money/expertise trade

Applying **What Do We Trade** to **your AI-Automation agency outreach and offers** (selling AI systems to local businesses).

## 1. What problem this solves
**Are you facing this?** You send DMs or emails like "Hey, I build AI automations and chatbots, want one?" and get ignored or hear "how much?" then "too expensive." When someone does say yes, you quote by the hour ("about 10 hours, so $200"), then you're stuck working late because you underquoted, and your income is capped by how many evenings you have.

This lesson fixes **how you frame and price** the offer. You stop selling hours and start selling a trade: *they pay money, they get back hours and a solved problem.* It gives you a sentence for outreach and a defendable price.

**It is the fix when** your offer is real but the pitch or price feels weak. **It is not the fix when** you don't yet have a working skill to sell (go build the automation first), when you don't have leads at all (that's a lead-gen problem), or when the business genuinely doesn't lose much time to the task (no trade exists, so move on).

## 2. Before you start
- **Pen and paper, or any notes app.** Free.
- **The trade calculator in this lesson:** open `build/index.html` in any browser (double-click it). Works offline. No account, no API key (a secret password that lets a program use a paid service), no server, no money.
- **The worksheet:** `build/trade-framing-sheet.md`, fill it in per lead.
- **Optional:** your n8n at https://flow.titanstudy.com, so you can show a real example of time you already bought back for yourself. Your own proof beats any theory.
- **Optional:** Google Sheets (https://sheets.google.com, free) if you want to keep a log of every lead's trade numbers.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you run on every offer.

1. **Pick one lead or one niche.** Example: a dental clinic, a driving school, a local gym.
2. **Name the task that eats their time.** Be specific: "the receptionist answers the same 30 WhatsApp questions about prices and opening hours every day." Not "customer service."
3. **Find their missing currency.** Circle one: they lack **people** (nobody free), **hours** (staff are busy), or **expertise** (nobody knows how to automate it). Most small businesses lack expertise *and* hours.
4. **Put numbers on the time.** Estimate hours per week lost × what an hour of that person costs. Example: 6 h/week × $15/h = $90/week, so about **$390/month** or **$4,680/year**.
5. **Add what the lost time costs them in missed money.** Example: missed after-hours bookings, slow replies that lose a lead. Even one extra customer a month counts.
6. **Price against the result, not your hours.** A good rule: charge a fraction of the yearly value, such as 20-40% of year-one savings for setup plus a small monthly fee. If it saves $4,680 a year, a $900 setup + $60/month is an easy yes, even if it only took you 5 hours to build.
7. **Write the trade sentence.** Template: *"You're spending about [X hours/week] on [task]. I set up [system] so that happens automatically, which gives you back [hours] and about [$ value] a year, for [price]."*
8. **Send it, and lead with their problem, not your tools.** Don't mention n8n, GPT or webhooks (automatic messages sent between apps) unless they ask.
9. **After every reply, update your numbers.** If they say "it's more like 2 hours," redo the maths live. The trade must be true, not inflated.

## 4. Testing
Ask yourself these about every pitch before you send it:
- **Can I point to the three currencies?** What they give (money), what they get (time + problem solved), what I bring (expertise). If any is missing, rewrite.
- **Does my price mention hours I'll spend?** If yes, you're still selling effort. Remove it.
- **Would the owner be able to repeat my offer in one sentence to their partner?** "He'll make the WhatsApp answer itself, saves Sarah 6 hours a week, costs £900." If they couldn't, it's too vague.
- **Is the value clearly bigger than the price?** The calculator should show a payback time (how long until the savings cover the price) of under about 3 months. If it's over 6, the trade is weak: cut the price, pick a bigger problem, or move on.

Good result: more replies that ask "how does it work?" instead of "how much?", and fewer "too expensive."

## 5. How this exact example was applied
**Lead:** a small driving school found through Google Maps lead-gen.

**Before (effort-selling DM):**
> "Hi! I'm an AI automation specialist. I build chatbots and n8n workflows for businesses. Would you be interested? My rate is $25/hour."

Problems: it talks about tools, it sells hours, it gives no reason to care, and it invites haggling over the hourly rate.

**Thinking passes:**
- Task: the owner answers lesson-price and availability questions on WhatsApp and Instagram all evening and hand-copies bookings into a Google Sheet.
- Missing currency: hours *and* expertise (they've never heard of n8n).
- Numbers: about 7 h/week × $20/h = $140/week, about $7,280/year. Plus maybe 2 lost bookings a month from slow replies × $45 = $1,080/year. **Total ≈ $8,360/year.**
- The system you'd build in your self-hosted n8n: **WhatsApp Business Cloud Trigger** → **AI Agent** node (with an **OpenAI Chat Model** answering from a price/FAQ list) → **IF** node ("is this a booking request?") → **Google Sheets** node (Append row) → **Gmail** node sending the owner a daily summary. About 5-6 hours of your time.
- Price: $1,200 setup + $80/month. Payback ≈ 2 months.

**After (trade DM):**
> "Hi Mark, I noticed you reply to lesson questions on WhatsApp late at night. Most driving schools I've looked at spend 6-8 hours a week on that, plus copying bookings into a sheet. I set up an assistant that answers the price and availability questions instantly, 24/7, and drops booking requests straight into your sheet. That's roughly 7 hours a week back and no missed late-night leads. Worth a 10-minute call to see if the numbers work for you?"

Price is saved for the call, and then it's anchored to the ~$8k/year, not to the 6 hours of build time. The same move works on yourself: your own n8n jobs at flow.titanstudy.com (for example, auto-posting TitanStudy quiz results) are you trading money/expertise for time, and you can mention them as proof: "I run the same kind of system on my own site."

## 6. How YOU would apply it
1. Which of my current offers or DMs still mentions **hours or an hourly rate**, and what result could I name instead?
2. For my last three leads, **which currency was each one short of**: people, hours, or expertise?
3. What's the **yearly time-and-money value** of the best automation I can already build, and am I charging a fair slice of that?
4. Which boring tasks in **my own week** (trading-bot monitoring, TitanStudy admin, lead scraping) am I still doing by hand, and what would automating them free me to learn or sell?
5. What do I know that **nobody local knows**, and have I packaged it as a named offer yet?

**When this is the wrong tool: when you're still learning the skill and can't reliably deliver the result, don't price on value you can't hand over yet. Do cheap or free practice projects for proof first. It's also wrong when the business doesn't actually lose meaningful time or money on the task (a 20-minutes-a-week problem won't carry a $1,000 price, however you frame it), and when the client explicitly wants to buy hours, like staff augmentation or "be on call for us." Then an hourly rate is honest and fine.**

## 7. When you want to... charge for what you know instead of how long you work
1. Remember there are only three things people swap: **time, money, and know-how**.
2. You only have 24 hours, so if you just sell your hours, you'll always be capped.
3. Businesses are short on hours, people or know-how. That's why they pay others.
4. Find one boring job that eats a business's time every week.
5. Work out roughly how many hours it eats and what that costs them in a year.
6. Offer to make that job happen by itself, and say it as a swap: "you pay this, you get these hours and this problem gone."
7. Set your price as a small slice of what they save, not by how long it takes you.
8. Check: is what they get back clearly bigger than what they pay? If yes, send it. If no, pick a bigger problem.
