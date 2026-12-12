# HOW-TO - Find the client and their pain first, then build the offer
One line: Applying *I Cant find clients for my products* to the student's AI-Automation agency outreach (niche: local tutoring centres, the world they already know from TitanStudy).

## 1. What problem this solves
**Are you facing this?** You have built cool stuff - an n8n workflow on flow.titanstudy.com that writes quizzes with AI, a chatbot prompt, maybe you followed the voice-agent lessons - and you have **zero paying agency clients**. You keep thinking "once I build one more system, *then* I'll go sell". You have a folder of demos and an empty sales log.

This lesson is the fix when **the bottleneck is that you are not talking to business owners**, or you are pitching products nobody asked for.

It is **not** the fix when you are already having plenty of conversations, owners say "yes I need that", and the deal still falls apart at delivery or pricing. That is a delivery/pricing problem - fix your build or your proposal instead. It's also not about TitanStudy's own marketing (that's getting *students*, a different game).

## 2. Before you start
All free. **No money, no API key, no server needed.**
- **Google Maps** - to find local businesses in your niche: https://www.google.com/maps
- **Google Sheets** - your conversation log (or use `build/conversation-log.csv` from this folder): https://sheets.google.com
- **A free website builder for a quick prototype** (prototype = a rough sample version you can show) - e.g. Carrd (https://carrd.co) or Google Sites (https://sites.google.com). Use whatever website method the campus courses teach you if you already have one.
- **Your phone and email.** These are the real tools.
- The ready-made kit in this folder: `build/pain-first-kit.md` (scripts, questions, weekly audit) and `build/conversation-log.csv`.

## 3. Step-by-step
1. **Do the honesty check (10 minutes).** Answer on paper: *How many real conversations with business owners have I had in the last 3 months? How many hours this week went into learning new tools vs. talking to people? What is the action that leads to money fastest right now?* Write the numbers down. This is your "before".
2. **Park the menu.** Make a list of every system you've built or planned (voice agent, AI quiz generator, chatbot...). Put it in a file called `parked.md`. You are not allowed to pitch anything from it until a client describes a pain it solves.
3. **Pick ONE niche.** Choose a type of business you understand. For this student: **local tutoring centres / learning centres** - you run TitanStudy, so you speak their language (parents, exam season, bookings, tutors).
4. **Build a 50-lead list.** Google Maps → search "tutoring centre [your city]" (repeat for nearby towns). For each, log name, phone, website (or "none"), Google rating, and one thing you noticed (no website, broken site, no online booking, reviews complaining about slow replies). Use `build/conversation-log.csv`.
5. **Pick the entry pain: the website.** From your notes, mark the centres with no website, an outdated one, or no way to book/enquire online. That's the easiest pain to spot and solve - exactly what the lesson says to start with.
6. **Build ONE niche prototype (half a day max).** A simple tutoring-centre website: hero line for parents, subjects, prices, tutor bios, and an enquiry/booking form. This is a conversation opener, not a finished product. Don't spend a week on it.
7. **Contact 10 owners a day.** Use the call/DM/walk-in scripts in `build/pain-first-kit.md`. Your goal in the first contact is **a conversation**, not a sale.
8. **In the conversation, ask, don't pitch.** Use the discovery questions in the kit: How do parents find you? What happens when someone enquires at 9pm? How many enquiries a week do you lose? Write down their exact words.
9. **Tailor and price from the pain.** If they say "we lose maybe 5 enquiries a month and each student is worth £600 a term", a £600-£1,000 website with an enquiry form is an easy yes. Show them the prototype customised with their name.
10. **After every "no", reassess.** Log the reason: *approach* (my message/script), *offer* (wrong thing or price), or *timing* (not now). Change one thing before the next 10 contacts.
11. **After the first "yes", dig for the next pain.** Once you're delivering, ask what else eats their time (timetabling, chasing invoices, reminder texts). *Now* you can unpark a system - because a real client asked for it. Ask for referrals to other centre owners.
12. **Every Sunday, run the weekly audit** in the kit.

## 4. Testing
This is an IDEA lesson, so the test is a question plus a number:
- **Number test:** after 2 weeks, does your log show **at least 50 contacts and 10+ real conversations** (owner actually told you about their business)? If yes, you applied it. If you have 3 new systems built and 2 conversations, you didn't.
- **Pain test:** for every offer you made, can you finish the sentence *"I'm building this because [named owner] told me [exact problem]"*? If the sentence has no name in it, you went product-first again.
- **Reassessment test:** does every "no" in your log have a reason column filled in (approach / offer / timing)?

## 5. How this exact example was applied
**Before (product-first):**
- Real asset: an n8n workflow on flow.titanstudy.com - `Webhook` node receives a topic → `OpenAI` (or `Basic LLM Chain`) node writes 10 quiz questions → `Code` node formats them → `Respond to Webhook` returns JSON. Built originally for TitanStudy.
- Plan: "Sell AI quiz automation to schools and tutors." Outreach message: *"Hi, I build AI automations that generate quizzes in seconds. Interested?"*
- Result pattern this produces: silence. Owners don't know what an "AI automation" is (innovation curve), and nobody said they had a quiz problem.

**After (client-first):**
- Niche: tutoring centres in the student's area. 50 leads from Google Maps logged in `conversation-log.csv`. Noticed: ~1 in 3 had no website or only a Facebook page; several reviews said "hard to get hold of".
- Opening line (from the kit): *"Hi [Name], I run an online tutoring site myself (TitanStudy) and I'm talking to local centre owners about how parents find and book them. Got 5 minutes this week? Not selling anything on this call."*
- Discovery answer typical of the niche: *"Parents call during sessions, we can't pick up, they ring the next centre."* → **the pain: missed enquiries = lost students.**
- Offer built *after* that answer: a simple website with an enquiry form that emails the owner instantly, shown as a prototype with the centre's own name and subjects on it. Priced against the value of one lost student per term, not against build hours.
- The quiz workflow stays parked. If a centre later says "our tutors spend hours writing homework quizzes", *then* it gets unparked and tailored to them - as offer #2 to a client who already trusts you.

## 6. How YOU would apply it
- How many owners have I actually spoken to (not messaged - spoken to) in the last 3 months?
- Which thing I built last month was requested by a real, named business? If none - why did I build it?
- Can I describe my niche's #1 pain using a sentence an owner actually said to me?
- Is my current offer something this owner already trusts (website, enquiry form), or am I ahead of their innovation curve (AI voice agent, autonomous agents)?
- What is the one action today that leads to money fastest - and have I done it before I open n8n?

**When this is the wrong tool:** when you already have a steady flow of owner conversations and the problem is closing or delivering (fix your proposal, pricing or build quality instead); when a client has *already* told you their pain and you genuinely need to learn a specific system to solve it (then learning is the right move - that's the voice-agent example in the lesson); and for your Polymarket/crypto bots and TitanStudy's own product work, where there is no "business owner" to interview and the customer-research rules are different.

## 7. When you want to... get your first client instead of building more stuff
Step 1. Stop building new things for now. Write down everything you've built and put it aside.
Step 2. Choose one kind of business you understand (for you: tutoring centres).
Step 3. Find 50 of them on Google Maps and write them in a list.
Step 4. Look at each one: do they have a good website? Can parents book easily? Write what's missing.
Step 5. Make one simple sample website for that kind of business. Keep it quick.
Step 6. Call, message or walk in to 10 of them a day. Ask about their problems. Don't sell yet.
Step 7. Write down exactly what they say is annoying or costing them money.
Step 8. Offer to fix that exact thing, and charge based on how much money the problem costs them.
Step 9. If they say no, write down why and change one thing before trying again.
Step 10. When someone says yes, do great work, then ask what else bothers them and who else they know. That's how one client becomes many.
