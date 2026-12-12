# HOW-TO - Pitch the leak, not the website
Applying "Youre Not Selling a Website" to your AI-Automation agency outreach (selling websites and AI systems to local businesses).

## 1. What problem this solves
**Are you facing this?** You DM or email a business saying "I build websites / AI systems, interested?" They either ignore you or reply "we already have a website, our in-house guy does it." You have no comeback. They see you as one more freelancer selling something they think they already own.

This lesson fixes that. Before you pitch, you **audit their site as a customer would**, find the exact spot where visitors get confused and leave, and open your message with *that*. You're showing them a problem they didn't know they had, which is money leaking out of their site.

**This IS the fix when:** the prospect has a website that's confusing, has no clear next step, or doesn't build trust. That's most small businesses.
**This is NOT the fix when:** their site is already clear and converts well (being "converting" means turning visitors into enquiries or buyers). Then the leak is somewhere else, for example slow replies to leads or no follow-up, and you should pitch that instead (an n8n auto-reply, say). It's also not the fix when they have almost no traffic. A perfect shop on an empty street still sells nothing, so they need visitors first.

## 2. Before you start
- **A web browser** (Chrome/Firefox) - free.
- **Google PageSpeed Insights**: https://pagespeed.web.dev - free and checks whether the site is slow on phones (slow = people leave).
- **Loom** (free screen-recording video): https://www.loom.com - optional, lets you record a 60-second walkthrough of the leak.
- **The audit tool in this folder**: `build/index.html` - open it in your browser. It works offline and is free.
- **The checklist and templates**: `build/website-leak-audit.md` and `build/outreach-templates.md`.

No money, no API key (a password-like code that lets software use a paid service), no server needed.

## 3. Step-by-step
1. **Pick one prospect.** Choose a local business (dentist, roofer, gym, driving school) and open their homepage **on your phone**, because most of their visitors use phones.
2. **Do the 5-second test.** Look at the screen for 5 seconds, then look away. Write down your honest answers: What do they do? Who is it for? Why should I care? What do I click next? Any blank answer is a leak.
3. **Walk the customer journey.** Pretend you're a real customer with a real need ("I need a filling this week"). Try to get from landing to booking. Count the clicks, note every moment you get confused, and screenshot each one.
4. **Check trust.** Can you see reviews, real photos, prices or guarantees, and a phone number? Note which are missing.
5. **Check speed.** Paste the URL into PageSpeed Insights and note the mobile score. Below 50 is a leak worth naming.
6. **Score it.** Open `build/index.html`, tick each check, and let it total the leak score and pick out the biggest leak.
7. **Write the message, problem first.** Use the auto-generated pitch or a template from `outreach-templates.md`. The rules:
   - The first line names the specific leak you saw. Do not open with "I build websites."
   - The second line says what that costs them (visitors leave, which means lost bookings).
   - The third line gives the outcome you'd deliver (a clear page and one button, so more calls).
   - End with a small, easy ask ("Want me to send the 60-second video of what I saw?").
8. **Optional: record a Loom.** In 60 seconds, scroll their site and say out loud where you got lost. Seeing it is far more convincing than reading it.
9. **Handle "we already have a website".** Don't argue. Reply: "Totally, and it exists. My point is what happens when someone lands on it. When I tried to book, I couldn't find how in under 30 seconds."

## 4. Testing
Read your message back and ask yourself:
- **"Could this message be sent to any business?"** If yes, it failed. It must name something only true of *their* site.
- **"Does the word 'website' or 'design' appear before the problem?"** If yes, rewrite it so the problem comes first.
- **"If I were the owner, would I feel a small sting of 'oh no, are we losing people?'"** If yes, it's right.
- Over 20+ sends, track your reply rate in a sheet. Generic "I build websites" pitches typically get low single-digit replies, so the problem-first version should clearly beat that. If it doesn't, your leaks aren't specific enough.

## 5. How this exact example was applied
**Prospect (worked example, typical of what you'll find):** a local driving school homepage.

**Audit findings:**
- The first screen shows a 3-paragraph "About our history since 1998" block and a stock photo of a road. There's no headline about what they offer.
- No button above the fold. "Book a lesson" is hidden in the menu under "Services > Pricing > Contact".
- There are no reviews on the homepage even though they have 4.8 stars on Google.
- PageSpeed mobile score: 38.
- Leak score in `build/index.html`: **7/10 leaks**, biggest leak = "no clear next step".

**BEFORE (the old pitch):**
> Hi, I'm a web designer and AI automation specialist. I build modern, professional websites and AI chatbots for businesses. Would you be interested in a free consultation?

**AFTER (problem first, outcome sold):**
> Hi Sarah - I was looking for driving lessons near Leeds and landed on your site from my phone. I honestly couldn't find how to book. The first screen is your history, and "Book a lesson" is three menus deep. Most people won't dig that far; they'll just tap the next school on Google. You've got 4.8 stars that nobody sees either. I fix exactly this: one clear headline, your reviews up top, and a "Book your first lesson" button that drops straight into your calendar. Want me to send a 60-second video of what I saw?

The upsell comes later, once they're listening. You add an **n8n** flow on your self-hosted instance (flow.titanstudy.com): a **Webhook** node catches the booking form, a **Google Calendar** node checks free slots, and a **Gmail** node sends an instant confirmation. Now you're selling "no missed bookings", not "an automation".

## 6. How YOU would apply it
- When I open my last 5 prospects' sites, can I name **the single moment** a visitor gets confused on each?
- Does my outreach template **start with the word "I"** (me, my service) or with **their problem**?
- If a prospect says "we already have a website", do I have a calm, one-line reply ready that's about **what happens when someone lands**?
- Am I describing my offer as **outputs** ("5 pages, modern design") or as **outcomes** ("more booked calls")?
- Would my **own** landing page or agency profile pass the 5-second test?

**When this is the wrong tool: if the prospect's site is already clear, fast and has an obvious next step, don't invent a fake leak. They'll see through it and you lose trust. Also don't use it on businesses with almost no visitors (they need traffic or ads first), or on businesses that sell mostly offline through referrals and barely use their site. In those cases find the real leak (slow replies, no follow-up, no reviews being collected) and pitch the outcome of fixing that.**

## 7. When you want to... get a business to actually care about your website offer
Step 1. Open their website on your phone like a normal customer.
Step 2. Count to 5. If you can't tell what they do and what to click, write down where you got lost.
Step 3. Try to book or buy. Write down every place you got stuck.
Step 4. Message the owner. Start with "I tried to book on your site and got stuck here."
Step 5. Tell them that people who get stuck leave and go to someone else, which is lost money.
Step 6. Tell them you'll make it simple: one clear message and one big button, so more people book.
Step 7. Ask a tiny question like "Want me to send a short video of what I saw?"
Step 8. Never say "I build websites" first. Show the problem, then sell the fix.
