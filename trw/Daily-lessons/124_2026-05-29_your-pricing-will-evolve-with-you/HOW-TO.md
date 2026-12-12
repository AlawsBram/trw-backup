# HOW-TO - Set your first-client price and raise it step by step
Applying "Your Pricing Will Evolve With You" to your AI-Automation agency (selling n8n automations to local businesses).

## 1. What problem this solves
**Are you facing this?** You've done the outreach and the call went well. The owner of a local dental clinic or driving school likes your idea: an n8n automation that replies to new website enquiries within a minute and books them into a calendar. Then they ask, "So how much?" and your mind goes blank. Is $300 too cheap? Is $1,500 crazy? You say "uhh, let me get back to you", send nothing for three days, and the lead goes cold.

**This is the fix when** you have a warm prospect and the only thing stopping the deal is that you can't decide on or say a number. It gives you a simple way to pick a price you can close today and a ladder (a set of steps) for raising it on every deal after.

**This is NOT the fix when** nobody is interested yet (that's an outreach and lead-gen problem), when the client doesn't believe the automation will help (that's about showing value and giving a demo), or when you're already closing deals easily (then you're underpriced, so raise prices faster instead of slowly).

## 2. Before you start
- **Your price ladder file**: `build/pricing-ladder.md` in this folder. Copy it into Google Docs (https://docs.google.com, free) or Notion (https://www.notion.so, free plan), or just keep it as a text file.
- **The scope template**: `build/scope-agreement-template.md`, a one-page "what's included" sheet you send with every offer.
- **Somewhere to send invoices**: for your first deal, a PayPal invoice (https://www.paypal.com/invoice) or Stripe Payment Links (https://stripe.com/payments/payment-links) is enough. Both are free to set up and only take a fee when you get paid.
- **No API key, no server, no money needed.** The only thing you need is to say the price out loud.

## 3. Step-by-step
1. **Write your "close-able" first price.** Ask: "What's a number I'd honestly say without flinching, that the client can say yes to this week?" For a first n8n lead-reply automation for a small local business, that's often **$400 to $600**. Write it down as rung 1 of your ladder.
2. **Write the next three rungs now**, before you have any client. For example: client 1 = $500, client 2 = $750, client 3 = $1,000, client 4 = $1,250. Deciding in advance stops you from second-guessing on the call.
3. **Fill in the scope sheet** for this exact offer: what's included (e.g. "1 workflow: website form, then instant email/SMS reply, then Google Calendar booking link, then Google Sheet log"), how many rounds of changes (e.g. 2), how long support lasts (e.g. 14 days of fixes), and what costs extra.
4. **Practise saying the price.** Out loud, 10 times: "The setup is five hundred dollars, and that includes everything on this sheet." Then **stop talking**. Silence is fine.
5. **Make the offer.** On the call or in the follow-up message, give one price, attach the scope sheet and a payment link. Don't offer a discount before they've even replied.
6. **Close or learn.** If they say yes, collect payment (or 50% up front) and build. If they say no, ask "What would need to be different for this to be a yes?" and write the answer in your ladder log.
7. **Do the after-sale review** (in the ladder file): Did I feel I could have charged more? Did the work take longer than planned? Did they ask for extras? Then **move up one rung** for the next client. Don't move down because of fear.
8. **Ignore other people's numbers.** If you catch yourself checking what someone in the chats charges, close the tab. Your ladder is based only on your own deals.

## 4. Testing
Ask yourself these questions:
- **"Did I actually say a number to a real prospect this week?"** If not, you didn't apply the lesson, no matter how good your ladder looks.
- **"Is my next price written down, and is it higher than (or equal to) my last closed price?"**
- **"Is there a written scope attached to the offer?"** If a client could say "but I thought it included..." then the scope sheet isn't clear enough.
- Good result: after 3 deals your log shows rising prices, fewer "free extras" and a calmer feeling when you send the offer. Bad result: you keep the ladder in a drawer and still haven't sent an offer.

## 5. How this exact example was applied
**Prospect:** a local driving school. They get enquiries through their website contact form and Facebook, reply hours later, and lose students to faster schools.

**The offer:** an n8n workflow on your self-hosted instance (or the client's own n8n Cloud) using these nodes:
- **Webhook** node: receives the website form submission.
- **Gmail** node (or **Send Email**): replies instantly with "Thanks! Book your first lesson here", plus a Calendly link.
- **Twilio** node: sends an optional SMS with the same message.
- **Google Sheets** node (Append Row): logs every lead with name, phone, source and time.
- **Slack** or **Telegram** node: pings the owner "New lead: Sarah, wants lessons Saturdays".

**Before (frozen):** After the demo the owner asks the price. You say "it depends, probably somewhere between a few hundred and a couple thousand, I'll send you something". You send nothing for 4 days. Lost.

**After (applying the lesson):**
> "The setup is **$500**. That covers the full workflow you just saw: instant email and SMS reply, booking link, lead log in a Google Sheet, and a ping to your phone. It includes 2 rounds of tweaks and 14 days of fixes. Anything beyond that, like adding Facebook leads, is quoted separately. Here's the one-page scope and the payment link."

Then silence. They say yes. Ladder log entry: *"Client 1, driving school, $500. Took 9 hours. They asked for Facebook leads too, which I quoted at +$200 because of the scope sheet. Feeling: could've charged $750. Next rung: $750."*

## 6. How YOU would apply it
- What is the one offer I'm currently selling, and what's the price I'd honestly say on a call tomorrow?
- Have I been putting off sending a proposal because I'm unsure of the price, and to whom?
- After my last deal (or my last tutoring client on TitanStudy), did I raise the price for the next one, or did I just stay the same?
- Which "free extra" did I give last time that should be on my scope sheet as a paid add-on?
- Am I letting someone else's price (in the chats or on X) decide mine?

**When this is the wrong tool: if you already close most people you pitch, "start low and go up slowly" keeps you underpaid, so jump your price up a lot instead. It's also wrong when the price isn't the real blocker, for example when you have no leads, a weak demo or an offer that doesn't solve a real problem. And never go so low that you lose money or can't afford to do the work properly (e.g. paid API or SMS costs bigger than your fee). The low first price is about your confidence, not about working for free.**

## 7. When you want to... charge for your work without freezing up
1. Pick a price you could say without your voice shaking, and that a small business could say yes to this week.
2. Write down that price plus the next three, each one a bit higher.
3. Write a short list of exactly what the client gets, and what costs extra.
4. Practise saying the price out loud until it feels boring.
5. Tell the client the price, show them the list, then stop talking.
6. Whatever happens, write down what you learned.
7. Next client, charge the next price up your list.
8. Don't look at what other people charge. Just be a bit braver than you were yesterday.
