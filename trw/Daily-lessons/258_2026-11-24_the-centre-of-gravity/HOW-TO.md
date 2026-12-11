# HOW-TO - Find a prospect's keystone before you pitch

Applying **The Centre of Gravity** to **your AI-Automation agency client outreach** (cold DMs and emails to local businesses).

## 1. What problem this solves
**Are you facing this?** You send outreach to restaurants, salons, gyms or online shops. Your messages say things like "I build AI chatbots" or "I can automate your workflows." You get left on read, or you get a polite "we're fine, thanks." You're sending lots of messages and tweaking templates, and you're busy all week, but no one signs.

The reason is usually that your message is about **your skill**, not about **the one thing their business stands on**. The owner can't see how your thing touches their money, so it's an easy no.

**This is the fix when:** people read your messages but don't reply, or reply "not interested," or your offer feels "nice to have."
**This is NOT the fix when:** nobody is opening your messages at all (that's a subject line or deliverability problem, meaning your emails land in spam), or you're messaging the wrong kind of business entirely (a targeting problem). Fix those first.

## 2. Before you start
- **A list of 5 real prospects**, with each one's website, Google Maps listing and Instagram. Google Maps is free: https://www.google.com/maps
- **A free AI chat** to speed up the research (optional): Claude at https://claude.ai or ChatGPT at https://chatgpt.com
- **The worksheet and prompt in this lesson's `build/` folder:** `build/centre-of-gravity-finder.md`
- **Cost:** no money, no API key (a secret password that lets a program use a paid service), and no server. You only need a browser and 20 minutes per prospect at the start, which gets faster with practice.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you do for each prospect.

1. **Pass 1: How does the money come in?** Spend 5 minutes on their site, Google reviews and Instagram. Write down the path a stranger takes to become a paying customer. For a restaurant this might be "sees Instagram post → clicks link → books table → eats → leaves review."
2. **Pass 2: List the bricks.** Write every part of the business you can see, such as menu, website, Instagram, booking link, reviews, phone line, staff, repeat regulars, delivery apps.
3. **Pass 3: Run the Jenga test on each brick.** Ask: "If this broke tomorrow, would the rest of the business fall?" Mark each brick as **loose** (things carry on fine), **wobbly** (it hurts), or **load-bearing** (everything stops).
4. **Pass 4: Pick ONE keystone.** Choose the single load-bearing brick. Check for the "not where you'd expect" trap. Is it really the food, or is it actually the bookings? Is it really ads, or is it actually repeat buyers?
5. **Pass 5: Find the crack.** Find visible evidence the keystone is weak, such as a booking link buried three clicks deep, unanswered DMs, reviews saying "couldn't get through on the phone," or no follow-up email after a first order.
6. **Pass 6: Match your service to the keystone.** Only now pick which AI system you offer. It must directly strengthen that one brick. If none of your services touches it, skip this prospect or say so honestly.
7. **Pass 7: Write the pitch in keystone order.** Use three lines: (a) what their business rests on, (b) the crack you saw, (c) how you'd fix it. Your skill name appears last, or not at all.

## 4. Testing
Ask yourself these about every message before you send it:
- **"Does my first sentence name something about THEIR business, or something about ME?"** It must be them.
- **"If I showed this message to the owner and asked 'what does your business depend on?', would they point at the same thing I did?"** If you're not confident, go back to Pass 3.
- **"Could I send this exact message to a different business by changing only the name?"** If yes, it's a random-brick template. Rewrite it.

**Real-world check:** track replies. Send 10 old-style messages and 10 keystone messages to similar businesses. The keystone batch should get more replies that are actual conversations ("how would that work?") instead of "no thanks."

## 5. How this exact example was applied
**The prospect:** a local Italian restaurant with 4.6 stars on Google Maps and 3,000 Instagram followers.

**BEFORE (random-brick pitch):**
> Hi! I run an AI automation agency. I build custom AI chatbots and n8n automations that save businesses hours every week. Would you be open to a quick call to see how AI could help you?

**The thinking passes:**
- Money path: Instagram post → link in bio → website → **phone call to book** (there's no online booking) → dinner.
- Bricks: food, Instagram, website, phone line, Google reviews, regulars.
- Jenga test: if the **phone line** stops being answered, bookings stop and the tables sit empty. That makes it **load-bearing**. If Instagram paused for a week, regulars would still come, so it's only wobbly.
- Keystone: **getting a table booked.** The crack is that three recent Google reviews say "tried calling twice, nobody picked up," and the Instagram bio link goes to a menu PDF with no way to book.
- Matching service: an **AI booking assistant**. It's an **n8n** workflow (n8n is a tool that connects apps together, self-hosted like your flow.titanstudy.com). A **Webhook** node receives booking requests from a simple form or Instagram DM tool. An **AI Agent** node (using a chat model) answers questions about the menu and opening hours. A **Google Calendar** node checks free slots and creates the reservation, and a **Gmail** node sends the confirmation and a reminder the day before.

**AFTER (keystone pitch):**
> Hi Marco, your reviews are great, but three of the recent ones mention calling to book and nobody picking up. Your Instagram link goes to the menu but there's no way to reserve a table from it. Since nearly all your tables come from bookings, every missed call is probably an empty table. I set up booking assistants that take reservations 24/7 from Instagram and your website, answer menu questions, and send reminders so fewer people no-show. Want me to show you a 2-minute demo of how it would look for your restaurant?

The "after" message names their keystone (bookings), proves you looked (the reviews and the bio link), and only mentions the AI at the end, as the fix.

## 6. How YOU would apply it
- For the last 5 prospects I messaged, can I finish the sentence **"This business survives because of ____"** for each one?
- Does my default outreach template **open with my skill**? If so, which line would I swap for their keystone?
- Am I offering services because **I enjoy building them**, or because they hold up a business? Which of my services actually touches bookings, leads, or repeat customers?
- In my own agency right now, what is **everything else resting on**? Is it getting replies, getting calls, or closing? Am I spending this week on that, or on loose bricks like logo tweaks and new templates?
- Which niche (type of business) has a keystone I can strengthen **every time** with the same system? That's the niche to focus on.

**When this is the wrong tool:** Don't use this when the business clearly asked for one specific thing ("we need our invoices automated"). Deliver what they asked for and don't lecture them about their keystone. It also doesn't help when your problem is volume (you've sent 15 messages total), because you need more attempts before judging the pitch. It won't save a pitch to a business you know nothing about, since guessing the keystone wrong is worse than a plain honest message. And it's overkill for a quick test of a brand-new niche, where speed matters more than depth at first.

## 7. When you want to... make a business owner actually care about your offer
Step 1. Pick one business you want as a client.
Step 2. Look at how they get paying customers. Check their website, their Google reviews, and their Instagram.
Step 3. Write down every part of their business you can see.
Step 4. For each part, ask: "If this broke tomorrow, would their whole business be in trouble?"
Step 5. Circle the one part where the answer is a big yes. That's the thing everything rests on.
Step 6. Look for proof that this part is weak right now, like bad reviews, slow replies, or a confusing booking page.
Step 7. Only offer something that makes that one part stronger.
Step 8. Write your message in this order: what their business depends on, the weak spot you noticed, and how you'd fix it.
Step 9. Before sending, check that your message wouldn't make sense if sent to a different business. If it would, make it more specific.
