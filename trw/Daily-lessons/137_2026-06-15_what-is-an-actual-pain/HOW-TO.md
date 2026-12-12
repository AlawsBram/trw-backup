# HOW-TO - Turn surface observations into real pain in your cold emails
Applying "What Is An Actual Pain" to your AI-Automation agency client outreach (cold emails to local businesses).

## 1. What problem this solves
**Are you facing this?** You send cold emails to businesses - dentists, gyms, roofers - saying things like "I noticed you don't have a chatbot on your site" or "your contact form doesn't auto-reply," followed straight away by "we build AI systems that fix this." You send 50, get 0-1 replies, and the ones who do reply say "not interested." You *thought* you were pointing out a problem. You were pointing out a fact.

**This IS the fix when:** your emails get opened but not answered, your openers are "you don't have X," or your reviewer (e.g. Alex in the campus outreach review) keeps saying "where's the pain?"

**This is NOT the fix when:** nobody is opening your emails at all (that's a subject line / deliverability (whether your email reaches the inbox instead of spam) problem), you're emailing the wrong kind of business entirely (that's targeting), or a lead has already replied and you're on a sales call (then you ask *them* the "so what?" questions instead of writing them).

## 2. Before you start
- **No money, no API key, no server needed.** This is a thinking method.
- A list of leads to look at - e.g. from Google Maps: https://maps.google.com
- A browser to actually visit their website and try it like a customer would.
- Somewhere to write: the worksheet in `build/so-what-ladder-worksheet.md`, or open `build/index.html` in any browser (works offline, saves nothing online).
- Optional: any AI chat (free tier of https://claude.ai or similar) with the prompt in `build/pain-ladder-prompt.md` to sanity-check your ladder. Free; no API key.

## 3. Step-by-step
1. **Pick ONE lead** and actually use their website like a customer for 2-3 minutes: try to book, try to get a price, try to contact them on your phone.
2. **Write down the raw observation** in one plain line - the thing you'd normally open with. Example: "No booking button on the homepage."
3. **Ask "So what?" - pass 1.** What happens to a visitor because of that? ("People who want to book don't know how.")
4. **Ask "So what?" - pass 2.** What happens to the business because of that? ("They leave and go to the next clinic on Google.")
5. **Ask "So what?" - pass 3.** What is that costing in money, time or effort? ("They paid for that click/visit and got nothing.")
6. **Keep going - pass 4+.** Look for the **misdiagnosis**: what is the owner probably blaming instead, and what are they wasting money on because of it? ("They think they need more ads, so they spend more at the top while the bottom leaks - and they've got no alert telling them it's happening.") This is the real pain.
7. **Circle the deepest line.** That is your email's core, not the observation.
8. **Write the email in this order:** (a) what you saw, in one short line → (b) the chain of consequence, ending on the invisible cost → (c) a low-pressure ask ("worth a conversation?"). **Do not explain your product.** At most, hint that it's fixable.
9. **Run the feature check:** if your solution appears right after the observation with no consequence in between, delete the solution sentence.
10. Repeat for each lead. The ladder changes per business - don't copy-paste one ladder to 50 leads.

## 4. Testing
Ask yourself these, honestly, before sending:
- **The "okay, and?" test:** read only your first two sentences as the busy owner. Would they think "okay, and?" If yes, you're still on the surface.
- **The money test:** does the email name (or clearly imply) lost money, lost customers, wasted spend or wasted effort? If not, go another "so what?" deeper.
- **The invisible test:** does it tell them something they **couldn't already see** themselves (e.g. leads leaving with no alert)? If they'd know it already, it's an observation.
- **The product test:** count the sentences describing what you build. In a first cold email the target is zero or one.
- **Real-world signal:** over the next 20-30 sends, reply rate should go up compared to your fact-only emails. Track both versions in a simple sheet.

## 5. How this exact example was applied
**Lead:** a local physio clinic found on Google Maps. On their site, the only way to book is a "Contact us" form at the bottom of a long page; submitting it shows "Thanks, we'll be in touch" and nothing arrives by email or text.

**Before (fact + feature, gets ignored):**
> Hi Sarah, I noticed your website doesn't have an online booking system or an auto-reply on your contact form. We build AI automations that fix this - an AI receptionist that books appointments 24/7. Want a demo?

**The ladder:**
1. No booking button and the form doesn't reply. *So what?*
2. Someone in pain at 9pm fills it in and hears nothing. *So what?*
3. They book with the next physio on Google who answers first. *So what?*
4. Sarah paid (ads/Google profile/time) to get that person to her site and lost them anyway. *So what?*
5. She sees "not enough new patients," assumes she needs more marketing, spends more on ads - while the leak is the silent form, and there's no alert telling her how many people gave up. **← the real pain**

**After (pain, gets replies):**
> Hi Sarah, I tried booking on your site tonight - the only route is the contact form, and after sending it there was no confirmation. Usually that means people who are in pain *right now* fill it in, hear nothing, and book whoever answers first. You'd never see it, because nothing tells you how many gave up. If new-patient numbers have felt flat even when you push marketing, this might be part of why. Worth a quick chat?

Notice: the product (an n8n flow - Webhook → instant SMS/email reply → booking link → Google Sheets lead log with a daily "missed leads" summary) is **not mentioned**. That's for the call.

## 6. How YOU would apply it
- In my last 10 sent emails, how many opened with "you don't have / I noticed no ___" and stopped there?
- For my current lead, what's the **3rd** "so what?" - and does it mention money?
- What is this owner **probably blaming instead**, and what are they wasting on that wrong fix?
- Is there something in my email they **couldn't see themselves** (like leads silently leaving)?
- Where does my solution first appear - and is there real consequence before it?

**When this is the wrong tool: don't use the "so what?" ladder to invent drama you can't back up - if you didn't actually see the problem on their site, or the chain needs a wild guess at step 2, it'll read as fearmongering and kill trust. It's also the wrong focus when your emails aren't being opened (fix subject lines/deliverability first), when you're targeting businesses that don't have the problem at all, or when the lead is already warm and asking for price - then answer them directly instead of digging for pain.**

## 7. When you want to... make a business owner actually care about your email
Step 1. Look at their business the way a customer would, and write down one thing that's wrong.
Step 2. Ask yourself "so what?" - what happens to the customer because of it?
Step 3. Ask "so what?" again - what happens to the business because of that?
Step 4. Ask "so what?" a third time - how much money, time or effort is that wasting?
Step 5. Ask once more - what is the owner wrongly blaming, and wasting money on, because they can't see this?
Step 6. Write your email around that last answer, not the first thing you noticed.
Step 7. Don't explain what you sell. Just show them the hidden cost and ask if it's worth a chat.
