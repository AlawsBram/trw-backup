# HOW-TO - Map a prospect's lead journey before you build their speed-to-lead system

Applying **Speed to Lead Is Not a Tool** to **your AI-Automation agency work (client outreach and selling speed-to-lead systems to local businesses)**.

## 1. What problem this solves
**Are you facing this?** You learned the workshop build (website form -> n8n -> Vapi AI call), it works, and now you pitch "I can build you an AI phone call system" to every business you find. Replies are flat. Or someone says yes, you build it, and a month later the owner says "it barely gets used" - because most of their customers message them on WhatsApp or Instagram, not through the website form you automated.

This lesson fixes that. It gives you a method to find **where** a business's leads really arrive and **how slow** the reply is today, so you (a) build on the right trigger and (b) pitch with real numbers about lost leads instead of tool names.

**It IS the fix when:** you're choosing which prospect to approach, writing an outreach message, running a discovery call, or designing a speed-to-lead build.
**It is NOT the fix when:** the business already replies within a minute or two on its main channel (nothing to sell there), the business gets so few leads that speed doesn't matter (e.g. 2 enquiries a month), or your problem is that you have no prospects at all - that is a lead-gen problem, not a speed-to-lead one.

## 2. Before you start
For the mapping method itself: **no money, no API key, no server.** You need:
- A browser and your phone (to send test messages as a "secret shopper" - a person pretending to be a normal customer to see how the business really treats customers).
- A notes app or a free Google Sheet: https://sheets.google.com
- The ready-made worksheet in this lesson: `build/lead-journey-audit.md` and the log `build/secret-shopper-log.csv`.
- A stopwatch or just the timestamps on your phone messages.

For actually building the system later (only after mapping), you'll need, depending on the trigger:
- **n8n** - you already self-host it at flow.titanstudy.com (docs: https://docs.n8n.io).
- **Vapi** for AI phone calls - https://vapi.ai (needs an account, an API key and paid call minutes).
- Forms / bookings: **Cal.com webhooks** https://cal.com/docs and **Typeform webhooks** https://www.typeform.com/developers/webhooks/ - free on most plans.
- **WhatsApp / Instagram / Facebook:** the **Meta for Developers** platform https://developers.facebook.com (WhatsApp Cloud API: https://developers.facebook.com/docs/whatsapp/cloud-api). Needs a Meta business account and app approval; WhatsApp business messages can cost money per conversation. Some people use third-party connectors instead - price these per client.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you run on one real prospect.

1. **Pick one business.** A real prospect from your list - ideally a local business that lives on enquiries (driving school, dentist, gym, roofer, tutoring centre, estate agent).
2. **List every door.** Visit their website, Google Business profile, Instagram, Facebook, any ads. Write down every way a customer can ask for something: form, phone number, WhatsApp button, "DM us", Cal.com/Calendly booking link, Typeform, email address.
3. **Guess the main door.** Look for clues: "WhatsApp us" plastered everywhere? Ads that say "send us a message"? A form buried on the contact page? Mark which channel probably brings **most** leads. You'll confirm this on the call.
4. **Secret-shop it.** Send a realistic, polite enquiry through the 1 or 2 main doors (fill the form, send a WhatsApp, send a DM). Note the exact time sent. Don't waste their time with fake bookings - a real question like "Do you have availability for X next week, and how much is it?" is fine.
5. **Log the reply.** Record in `secret-shopper-log.csv`: who replied (person or bot), on which channel, how many minutes/hours later, and whether they followed up at all. No reply after 24 hours counts as a result too.
6. **Map what happens after.** From the reply (or the silence), guess the back half: does anyone call? Does it look like it went into a CRM (they know your name later, automated email)? Or is it someone's personal phone?
7. **Classify the trigger.** Easy (form / Cal.com / Typeform -> webhook into n8n) or harder (WhatsApp / Instagram / Facebook -> Meta API or connector -> research cost and approval first).
8. **Write the pitch in money words.** Use the template in the worksheet: what you saw, how long it took, what that probably costs them. No tool names.
9. **On the call, ask the four questions** before suggesting anything: Where do most of your leads come from? What happens when someone sends a request? How long does it usually take to reply? How many do you think you lose because nobody replies fast enough?
10. **Only now design the system** on the confirmed trigger: trigger -> n8n -> fast response (AI call, instant WhatsApp reply, SMS) -> save to CRM/Sheet -> alert the team.

## 4. Testing
Ask yourself: **"Could I tell the owner, in one sentence with a number in it, where their leads come in and how long they wait - and is that sentence based on something I actually saw, not assumed?"**

You did it right if:
- Your worksheet names the main channel and you have at least one secret-shopper result with a real reply time.
- Your outreach message contains **zero** tool names (n8n, Vapi, webhook, AI agent).
- The system you'd propose starts from **their** main channel, even if that channel is the harder one.

You did it wrong if your proposal is identical to the workshop build and you never checked whether they use a website form at all.

## 5. How this exact example was applied
*Illustrative worked case - the business and numbers below are an example of how a filled-in audit looks, not a real result. Run the steps on your own prospect to get real numbers.*

**Prospect:** a local driving school found on Google Maps.

**Before (template-forcing version):**
- Outreach message: "Hi, I build AI phone call systems using n8n and Vapi. When someone fills in your website form, an AI calls them within seconds. Want a demo?"
- Planned build: Webflow form -> n8n **Webhook** node -> **HTTP Request** node `POST https://api.vapi.ai/call` -> done.
- Problem: the student never checked how people actually enquire.

**Mapping pass (Steps 2-7):**
- Doors found: a contact form on the website (hidden on page 3), a phone number, a big green "Message us on WhatsApp" button on every page, and Instagram posts ending "DM us for prices".
- Guessed main door: WhatsApp (it's the button everywhere) and Instagram DMs second.
- Secret shop: WhatsApp message sent 10:05 on a Tuesday. Reply came at 15:40 - **5 h 35 min** later, from what looked like the instructor's personal phone. Instagram DM: no reply after 24 h. Website form: auto-email only, no human reply after 24 h.
- Classification: main trigger = **WhatsApp** -> harder, Meta ecosystem.

**After (fitted version):**
- Outreach message (money words, no tools):
  > "Hi [name], I messaged you on WhatsApp on Tuesday asking about lessons - I got a reply about 5 and a half hours later, and my Instagram DM didn't get one. Most learners message 3 or 4 schools at once and book with whoever answers first. I set up systems that reply to every WhatsApp enquiry within a minute, with prices and available slots, and put every enquiry into one list so none get lost. Worth a 10-minute chat about how many enquiries you think slip through each week?"
- Planned build on the right trigger, in your self-hosted n8n at flow.titanstudy.com:
  1. **WhatsApp Trigger** node (n8n's built-in node, connected to a Meta **WhatsApp Cloud API** app) - fires on every new incoming message.
  2. **IF** node - is this a new contact (not seen before in the sheet)?
  3. **AI Agent / OpenAI** node - writes a friendly first reply with prices and asks for preferred days.
  4. **WhatsApp** node (Send Message) - sends that reply within seconds.
  5. **Google Sheets** node (Append Row) - name, number, message, time received, time replied.
  6. **Gmail** or **Telegram** node - alerts the instructor: "New learner enquiry, already replied - call them back today."
  7. Optional: **HTTP Request** to `https://api.vapi.ai/call` to phone the lead if they shared a number and asked for a call.
- Research note before quoting: Meta business verification, WhatsApp template-message rules and per-conversation pricing must be checked for this client - price it after that, not before.
- Instagram DMs (second door) are a phase 2 via the n8n **Facebook Trigger** node (Instagram object) - only if the owner confirms many leads come that way.

The difference: same skill set, but the pitch is now about **5.5 hours and lost learners**, and the build sits on the door customers actually use.

## 6. How YOU would apply it
- For the last prospect I messaged, do I actually **know** their main lead channel, or did I assume it was the website form?
- Have I **secret-shopped** them, and do I have a real reply time written down?
- Does my current outreach template mention **any** tool name? What would it say if I replaced the tool with the money problem?
- If their main door is WhatsApp/Instagram, have I checked what the Meta setup will cost and how long approval takes **before** I quoted?
- After the trigger fires, does my design save the lead and alert a human - or does it stop at one AI call?

**When this is the wrong tool: if the business already answers every enquiry within a couple of minutes, gets only a handful of enquiries a month, or sells something people buy without asking first (pure online checkout), speed to lead won't move their money and you should pitch a different problem. And don't use this mapping on yourself as an excuse to delay - if you have zero prospects, go find prospects first; and never secret-shop in a way that wastes a business's paid time (fake bookings, no-shows).**

## 7. When you want to... help a business answer new customers faster (the plain-English version)
1. **Step 1:** Choose one business you'd like to work with.
2. **Step 2:** Find every way a customer can contact them - website, phone, WhatsApp, Instagram, Facebook, booking link, email.
3. **Step 3:** Work out which one most customers probably use.
4. **Step 4:** Send them a normal, polite question through that way, like a real customer would, and note the time.
5. **Step 5:** Write down how long it took them to answer, or if they never did.
6. **Step 6:** Tell the owner what you found, in plain words: "I asked you a question and waited X hours - people who wait that long often go to someone else."
7. **Step 7:** Ask them where their customers come from, what happens when someone asks, how long replies take, and how many they think they lose.
8. **Step 8:** Only then build something that answers customers in seconds **on that same app they already use**, saves every request in one list, and tells the team.
