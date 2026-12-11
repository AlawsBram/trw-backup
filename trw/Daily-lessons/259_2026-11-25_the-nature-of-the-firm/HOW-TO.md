# HOW-TO - Price and pitch your AI services as "a department you don't have to hire"
Applying **The Nature of the Firm** to **your AI-Automation agency** (finding small businesses and selling them AI systems built in n8n).

## 1. What problem this solves
**Are you facing this?** You find a local business on Google Maps, for example a lettings agency or a dental clinic. Your offer is good: an n8n flow that answers enquiries, or an AI lead-finder. But then a few things go wrong:
- You think "they'd rather use a big agency with 20 staff, so who am I?" and you never send the message.
- Or you pitch "I'll build you a chatbot for £1,500" and they say "too expensive", because they compare your price with nothing, or with a £10/hour freelancer.
- Or a client asks "isn't AI just hype?" and you mumble.

This lesson fixes all three. It gives you the **economic reason** a solo operator can beat a big agency. It also gives you a way to **price against the full hidden cost** of the client's current setup, which is staff or freelancers **plus** the owner's time spent finding, vetting, briefing and checking them. That makes your price look small, because it is small compared with that total.

**This IS the fix when** the client's pain is repeated work that someone has to manage: lead research, replying to enquiries, follow-ups, social graphics, simple video edits, website updates or customer FAQs.

**This is NOT the fix when** the work is a one-off (one logo, once a year), so there is no repeated hassle to remove. It's also not the fix when the work needs deep human trust or presence, like a solicitor's advice or a plumber's hands. And it won't help if the business is so tiny it has no real volume. The lesson's own point is that transaction costs only hurt when you pay them "a thousand times a week".

## 2. Before you start
- **No money, no API key and no server needed** for the method itself.
- **The hidden-cost calculator built for this lesson:** `build/index.html`. Double-click it to open it in any browser. It works offline, saves nothing online and has no sign-up.
- **The pitch and discovery-call script:** `build/hidden-cost-pitch.md`.
- **Somewhere to find prospects:** Google Maps (https://maps.google.com) or LinkedIn (https://www.linkedin.com).
- **Optional, for your own delivery:** your self-hosted n8n at flow.titanstudy.com (n8n docs: https://docs.n8n.io). If you add AI steps to a client flow, you'll need an API key from an AI provider such as Anthropic (https://console.anthropic.com) or OpenAI (https://platform.openai.com). Those are pay-as-you-go and cost pennies per run, but the pitching method in this guide doesn't need them.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you run on each prospect.

1. **Pick one prospect and list their "departments".** Write down every repeated job in their business from the lesson's list: finding leads, outreach, graphics, video, website, answering customer questions. Use their website, Google reviews and socials. For example, "slow replies" in reviews means their enquiry handling is painful.
2. **For each job, estimate the visible cost.** Who does it now, and what does it cost per job or per week? Examples: "part-time assistant, about 6 hours a week at £14 an hour" or "freelancer, £25 per graphic".
3. **Then estimate the hidden cost (the five transaction costs).** How many minutes does the owner spend per job on **finding** someone, **vetting** them, **agreeing** a price, **briefing** them and **checking** the result? Multiply by what the owner's hour is worth. Use £40 an hour if you don't know.
4. **Put the numbers into `build/index.html`.** It adds visible cost plus hidden cost and turns them into a yearly total. Type in your offer (setup fee plus monthly fee) and it shows the client's saving and writes a pitch line for you.
5. **Choose the ONE job with the biggest total.** Don't sell "AI for everything". Sell "I take this whole department off your plate".
6. **Write the outreach in transaction-cost language.** Use the template in `build/hidden-cost-pitch.md`. The key move is to name their hassle, not your tech: "No hiring, no briefing, no checking. It just runs."
7. **Kill the "too small" thought on purpose.** Before you send, remind yourself: "Big agencies are big because of costs that AI is erasing. My lack of headcount is an advantage, because it means lower overheads and a lower price." Then send.
8. **On the call, walk them through their own numbers.** Ask the discovery questions from the pitch file so *they* say how much time they lose. Then show the total. People believe numbers they gave you themselves.

## 4. Testing
Ask yourself these after each prospect:
- **Can I state, in one sentence, the yearly cost of their current way of doing this one job, including the owner's own time?** If not, you skipped step 3.
- **Is my price below roughly a third of that total?** If yes, the deal is easy to say yes to. If no, either shrink the scope or pick a bigger job.
- **Does my message mention any tool names (n8n, GPT, Claude, webhook)?** If yes, rewrite it. The client buys "no more hassle", not tech.
- **Did I hesitate because the prospect "probably uses a big agency"?** If yes, send it anyway. That hesitation is exactly the outdated thinking this lesson kills.
- **Real-world test:** after 10 pitches in this style, compare the reply rate with your old "I build AI chatbots" pitches. A clear rise means it's working.

## 5. How this exact example was applied
**Prospect (an example business, not a real client yet):** a small lettings agency with 2 staff plus the owner. Their Google reviews say "took 3 days to reply".

**Their departments, as the calculator found them:**

| Job | Visible cost | Owner's hidden time (find, vet, brief, check) |
|---|---|---|
| Lead research (landlords to approach) | Assistant 6 h/week × £14 = **£84/week** | 90 min/week briefing and checking the list = **£60/week** |
| Replying to rental enquiries | 40/week × about £1.17 each (assistant time) = **£47/week** | 1.5 min each checking replies = **£40/week** |
| Social media graphics | Freelancer 3/week × £25 = **£75/week** | 20 min each finding, briefing and revising = **£40/week** |
| **Total** | **£206/week** | **£140/week** |

So the real cost is **£346 a week, about £18,000 a year**. Without this lesson, you'd have said "about £10,700 a year" (visible cost only) and undersold your value by 40%.

**BEFORE (the old pitch):**
> "Hi, I build AI chatbots and automations with n8n. Would you be interested in a chatbot for your website? It's £1,500."

The prospect compares £1,500 with nothing, so it feels expensive. They don't reply.

**AFTER (the transaction-cost pitch, for the enquiry-reply job):**
> "Hi Sarah, I noticed a couple of reviews mention waiting days for a reply. Right now someone on your team writes every enquiry reply, and you probably check them. That's roughly 2 hours of your week plus their time, for about 40 enquiries. I set up a system that answers each enquiry within 60 seconds, 24/7, in your agency's tone, and books viewings straight into your calendar. No hiring, no briefing, no checking. Want me to show you how it would answer your last 3 enquiries?"

**What you'd build to deliver it, on flow.titanstudy.com:**
- **Webhook** node (or **Gmail Trigger** if enquiries arrive by email): catches each new enquiry from their website form or Rightmove email.
- **AI Agent** node, with the Anthropic Chat Model sub-node: drafts the reply using a system prompt with their listings, viewing rules and tone. Example: *"You are the lettings assistant for [Agency]. Answer only from the listing data provided. Offer two viewing slots from the calendar. Never promise availability you can't see. Keep it under 120 words, warm and professional."*
- **Google Calendar** node: reads free slots and creates the booking.
- **Gmail** node: sends the reply.
- **Google Sheets** node: logs every enquiry so the owner can see everything at a glance. This also replaces the "checking" cost with a 2-minute weekly skim.

**Which job to lead with:** the calculator shows lead research is the biggest job (about £7,500 a year). But enquiry replies (about £4,500 a year, £87/week × 52) have *public* pain: the reviews. That makes them the easiest first sale. So enquiries go first, and lead research becomes the upsell.

**Offer:** £600 setup plus £75 a month = **£1,500 in year one**. That's **33%** of the £4,500 this job costs them, so the calculator rates it "easy yes". They save about **£3,000** in year one and fix the slow-reply reviews too. Your own running cost is a few pounds a month in AI API calls on the n8n server you already host, so most of the £75 is margin. Then upsell the lead-research flow (**Schedule Trigger** → **HTTP Request** to the Google Places API → **AI Agent** to score and write a first line → **Google Sheets**). That's the same job the lesson says "used to need a researcher".

**The result:** one person (you) now delivers what used to be the assistant's job plus the owner's management of it. This is exactly the shift the lesson describes.

## 6. How YOU would apply it
- **Which ONE repeated job in my next prospect's business costs them the most once I add the owner's own find, brief and check time?**
- **Am I pricing against the full hidden cost, or only against a freelancer's hourly rate?**
- **Where in my own week do I still find, brief or check something by hand, again and again, that an n8n flow could do?** Lead lists, follow-up reminders and TitanStudy quiz uploads are all candidates.
- **Have I skipped a prospect this week because "a bigger agency probably has them"?** Go back and send it.
- **Can I answer "isn't AI just hype?" in one calm sentence using this lesson?**

**When this is the wrong tool: don't use the transaction-cost pitch for one-off jobs, for work that depends on human trust, a licence or physical presence, or for tiny businesses with almost no volume. There, the hidden costs are too small to matter, and the client is right to just hire someone once. Also don't use it to justify cutting a client's staff when the real value is freeing those staff for better work. Pitch "your team stops doing the boring part", not "fire people", or you'll lose the room.**

## 7. When you want to... show a business that hiring you is cheaper than hiring a team
Step 1. Pick one business you'd like as a client.
Step 2. Write down the jobs they do over and over, like answering messages, finding customers or making posts.
Step 3. For each job, guess what they pay someone to do it.
Step 4. Then guess how much of the boss's own time goes on finding that person, explaining the job and checking it was done right. That time costs money too.
Step 5. Add both together for the year. That's the real price of how they work now.
Step 6. Offer to do the biggest of those jobs with an automatic AI system, for a lot less than that real price.
Step 7. In your message, talk about the hassle you remove, not the tech you use.
Step 8. Don't be scared of big companies. They're big because this hassle used to be unavoidable. Now it isn't, so one person with the right tools can do the job.
