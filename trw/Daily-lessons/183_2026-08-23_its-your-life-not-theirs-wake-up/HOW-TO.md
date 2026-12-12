# HOW-TO - Stop arguing with doubters and let a pile of proof do your selling

Applying "Its Your Life Not Theirs Wake up" to your AI-Automation agency (client outreach and selling AI systems to businesses).

## 1. What problem this solves
**Are you facing this?** You told friends or family you're starting an AI-automation agency and got "that's a scam" or "who'd pay a teenager for that?" A business owner replied to your outreach with "AI is just hype." You spent an evening writing long replies to defend yourself, rewrote your offer three times because one person sneered at it, or posted "launching my agency soon 🚀" and then felt pressure to prove it to everyone. Meanwhile you sent zero new outreach messages that day.

This lesson fixes that energy leak. You stop debating, work quietly, and collect **proof** (screenshots, demo videos, numbers, client messages) that answers the doubt for you. You'll still get the same comments. They'll just cost you about 30 seconds instead of an evening.

**When it is the fix:** the doubt comes from people who have never built or bought an automation, and it's pulling your time or mood away from building and outreach.
**When it is NOT the fix:** the "criticism" comes from a real prospect, a paying client, or someone who already runs a successful agency, and it's specific ("your demo doesn't show what it saves me", "your price is too high for a 3-person shop"). That's **market data** (information about what buyers actually want). Listen to it and change things. Ignoring it in the name of "ignore the haters" is how agencies die.

## 2. Before you start
- **Google Sheets** (free): https://sheets.google.com. This holds your **Receipts Log** (a running list of proof). A ready-made template is at `build/receipts-log-template.csv`. Import it with File → Import → Upload.
- **Loom** (free plan) for 1 to 3 minute demo videos: https://www.loom.com. Your phone's screen recorder works too.
- Your self-hosted **n8n** at flow.titanstudy.com. This is optional and only needed for the weekly summary in step 7.
- The filter and outreach files in `build/`: `critic-or-coach-filter.md` and `proof-first-outreach-template.md`.

You need **no money, no API key and no new server**. If you add the optional n8n Telegram summary, you'll need a free Telegram bot token from https://t.me/BotFather.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method you run, not code.

1. **Audit your leaks (10 minutes).** Write down every place you explained, defended or announced your agency in the last 7 days: DMs, group chats, posts, comment replies. Give each one a rough time cost. That total is the time you got back by finishing this guide.
2. **Run each piece of criticism through the Critic-or-Coach filter** (`build/critic-or-coach-filter.md`). It asks 3 questions: Have they done or bought this? Is it specific? Does it come with a reason or a number? Three "no"s means **critic**: smile, close the tab, and don't reply. Any "yes" means **coach**: copy the point into the "Feedback to act on" column of your log.
3. **Go quiet on plans.** Delete or archive any "coming soon" or "launching my agency" posts. New rule: you only post or mention something once it **exists** (a working workflow, a demo video, a result).
4. **Start the Receipts Log.** Every time you finish something real, add a row with the date, what you built or did, the proof link, and the number. Examples: "Built lead-scraper workflow, Loom link, pulls 200 leads in 4 minutes" or "Sent 20 cold DMs, 2 replies". Small receipts count. The point is that the pile grows.
5. **Convert doubt into a rep.** When a comment stings, don't reply. Do one extra unit of work instead: 10 more outreach messages, or one more demo recording. Log it in the "Fuel" column (what the comment was, and what you did with it).
6. **Let the work talk in outreach.** Swap "convince" messages for proof-first messages using `build/proof-first-outreach-template.md`: one line about their problem, one link to a demo, one number, one simple question. No paragraphs defending AI.
7. **(Optional) Automate the reminder.** In n8n, build Schedule Trigger (Sundays at 18:00) → Google Sheets node (Get Row(s) from the Receipts Log) → Code node (count this week's rows and sum the numbers) → Telegram node (send "This week: X receipts, Y outreach, Z replies"). Now your own results talk to you every week.

## 4. Testing
Ask yourself these questions after 7 days:
- **"Did I reply to any critic this week?"** If yes, that's a leak. Run the filter again.
- **"Did my Receipts Log grow by at least 5 rows?"** If not, you're quiet but not building. Silence only works when it's paired with output.
- **"If a doubter asked 'so what have you actually done?', could I send ONE link that answers it?"** If you can (your log, or a demo folder), you did it right.
- **"Did I act on at least one piece of coach feedback?"** If you ignored *everything*, you've overdone it and are ignoring useful data too.

## 5. How this exact example was applied
**The real project:** selling an n8n "missed-call text-back" automation to local businesses such as dentists and salons. When a call is missed, the system texts the caller back automatically.

**Before:**
- A WhatsApp family chat where an uncle says "AI agencies are a pyramid scheme." The student wrote a 6-message explanation. That took 45 minutes, and the uncle stayed unconvinced.
- An Instagram story saying "Launching my AI agency next month 🔥". Nothing was built yet.
- A cold DM to a salon of about 180 words explaining "what AI automation is and why it's the future". The owner replied "sounds like hype". The student answered with another long paragraph and got no reply.

**After (running the method):**
- The uncle's comment went through the Critic-or-Coach filter: he has never built or bought this, the comment isn't specific, and there's no reason or number. Result: **critic**. No reply. The student used the 45 minutes to build the workflow instead.
- The salon's "sounds like hype" also scored critic. A later reply from a dentist ("how is this different from my voicemail?") scored **coach**: it came from a real buyer and was specific. It went into the log as "demo must show the text arriving in under 60 seconds, which voicemail can't do."
- **The build:** n8n Webhook node (receives the missed-call event from Twilio, https://www.twilio.com) → IF node (call status = `no-answer`) → Twilio node (Send SMS: "Sorry we missed you! Book here: [link]") → Google Sheets node (Append Row to log the lead). It was recorded as a 90-second Loom.
- **Receipts Log rows added:** "Missed-call text-back workflow built, Loom link, text sent 8 seconds after missed call" / "Sent 25 proof-first DMs, 3 replies, 1 call booked."
- **The new DM**, sent instead of the 180-word essay:
  > "Hey [Name], noticed [Salon] doesn't pick up after 6pm. Every missed call is a booking going to the place down the road. I built a system that texts missed callers back in under 10 seconds with your booking link. 90-sec demo: [Loom link]. Want me to set it up free for 7 days so you can see the bookings come in?"
- The instagram "launching soon" story was deleted. Three weeks later the student posted one thing: a screenshot of the first client's "we got 4 bookings from this already 🙏" message. The uncle asked how it works.

## 6. How YOU would apply it
- **Who did I explain myself to this week, and did it get me a single client, lead or build done?**
- **Is this person a critic (never done it, vague) or a coach (a buyer, a client, or someone who has done it, and specific)?** Am I treating coaches like critics?
- **If I deleted every "I'm going to" message I sent this month, what would be left to show?** Is my Receipts Log longer than my list of announcements?
- **Is my outreach trying to *convince*, or is it *showing*?** Does every message contain a demo link or a number?
- **Who am I actually doing this for?** Write it at the top of the Receipts Log so it's the first thing you see.

**When this is the wrong tool: don't use "ignore the haters" on feedback from real prospects, paying clients, TitanStudy users, or people who have already built what you're building. If several buyers say the same thing (price too high, demo unclear, offer confusing), that's the market talking, not insecurity. Also don't use "move in silence" as an excuse to never show anything. Silence only works if there's a result at the end. Don't hide from outreach, sales calls or feedback and call it "working in the shadows". Finally, if what's bothering you is about your safety, money you could lose (for example, someone warning that a trading bot has a bug), or legal or ethical issues, stop and check it properly instead of brushing it off.**

## 7. When you want to... stop people's opinions from slowing you down (the plain-English version)
1. Step 1: Notice when someone is putting down your plans.
2. Step 2: Ask yourself: "Have they ever done this thing, and did they tell me something specific?" If not, don't argue. Just let it go.
3. Step 3: If they *have* done it, or they're a customer, and they said something specific, write it down and fix it.
4. Step 4: Stop telling people what you're *going* to do. Only show things once they're finished.
5. Step 5: Keep a simple list of everything you actually got done, with a link or a number for each.
6. Step 6: When someone's comment annoys you, do a bit of extra work instead of replying.
7. Step 7: When you talk to a possible customer, show them a short video or a number. Don't write a long speech.
8. Step 8: Once a week, look at your list. That growing list is your answer to anyone who doubted you.
