# HOW-TO - Wait in position, then strike fast on every outreach reply
Applying Predator Instincts to your AI-Automation agency client outreach (lead-gen and selling AI systems to businesses).

## 1. What problem this solves
**Are you facing this?** You've sent dozens of cold DMs and emails to local businesses offering AI systems. Almost nobody answers, and you're starting to think it's pointless. Then, when someone *does* reply "sounds interesting", you see it the next evening, write a vague answer, and jump on the call knowing nothing about their business. They go quiet. Or the opposite: you're trying ten niches, three new tools and a new website all at once, and you're too drained to handle the one lead that comes in.

This lesson fixes **how you behave around openings**: keep the quiet work going without quitting (patience), and react within minutes, fully prepared, when a reply or booked call arrives (speed).

It is **not** the fix if nobody replies because your offer or message is bad. Waiting patiently on a broken message is just waiting. If you've sent 100+ messages with zero replies, fix the message first (a different lesson), then apply this.

## 2. Before you start
- **Gmail** (free) - where your outreach replies land: https://mail.google.com
- **Telegram** (free) - so replies ping your phone: https://telegram.org
- **Your self-hosted n8n** at flow.titanstudy.com (already running; docs: https://docs.n8n.io)
- **The strike kit** in `build/strike-kit.md` - just a file, print or copy it.

No money needed. **No API key** needed (the alert workflow uses no AI). No new server - it runs on the n8n you already host. You need a free Telegram bot token from @BotFather (2 minutes).

## 3. Step-by-step
1. **Set up your grass log.** Open `build/strike-kit.md` Part A. Every day, write how many outreach messages you sent, replies, calls booked, and one skill you sharpened. This turns "nothing is happening" into visible proof that you're getting into position.
2. **Do a sprint check.** Write down everything that ate your energy this week. Cross out anything that didn't bring you closer to a client. Stop those - they're the cheetah running too early.
3. **Prepare your strike before you need it.** Fill in Part B's three reply templates with your own wording (HOT, WARM, COLD). Save them as Gmail templates (Settings -> Advanced -> Templates -> Enable) so replying is two clicks.
4. **Install the reply alert.** Import `build/n8n/workflow.json` into n8n and connect Gmail + Telegram (full steps in `build/README.md`). Now every new reply hits your phone within about a minute with HOT/WARM/COLD and research links.
5. **When the alert fires, strike.** HOT = reply within 15 minutes with Template 1 and offer two exact time slots. WARM = within 1 hour. COLD = a polite one-liner and move on.
6. **Before every call, fill the 5-minute research card** (Part C): what they sell, how customers contact them, review complaints, social activity, the obvious leak, the ONE system you'll pitch, your price.
7. **Run the 15-minute call plan** (Part D). Open by telling them their business and their leak *before* they explain it.
8. **After the call, fill Part E** (reply time, prepared Y/N, named the leak Y/N) and feed what you learned back into the kit.

## 4. Testing
Ask yourself three questions at the end of each week:
- **"What was my slowest reply to a warm lead this week?"** Good: under 15 minutes for HOT, under 1 hour for WARM. Bad: "the next day".
- **"Did I walk into any call without a filled research card?"** The right answer is zero.
- **"Did I keep doing outreach on the days nobody replied?"** Look at your grass log - there should be no gaps.

For the workflow: send yourself an email with subject "Re: test" from another account saying "can we book a call?". Within ~1 minute your phone should get a Telegram message starting `🐆 GAZELLE IN RANGE - HOT` with website/Google/reviews/LinkedIn links.

## 5. How this exact example was applied
**Project:** your agency outreach to local service businesses (plumbers, dentists, gyms).

**Before:**
- Outreach replies sat in Gmail until you happened to check, often 6-24 hours later.
- Reply to "Sounds interesting, can we book a call Thursday?" was: "Hey thanks! Yeah sure, when works for you?" - one more back-and-forth, momentum lost.
- On the call you asked "So, tell me about your business?" and spent 10 minutes catching up.
- On no-reply days you skipped outreach to "work on the website" instead.

**After:**
- n8n workflow on flow.titanstudy.com: **Gmail Trigger** (every minute, search `in:inbox -from:me subject:(Re:) newer_than:2d`, unread only) -> **Code** node (pulls the domain out of the sender, guesses HOT/WARM/COLD from words like "call", "price", "interested", builds research links) -> **Telegram** node (sends it to your phone). Tested on a sample reply from `dave@smithplumbing.co.uk` - it produced:
  ```
  🐆 GAZELLE IN RANGE - HOT
  From: Dave Smith <dave@smithplumbing.co.uk>
  They said: "Sounds interesting, can we book a call Thursday?"
  Website: https://smithplumbing.co.uk
  Reviews: https://www.google.com/search?q=smithplumbing.co.uk+reviews
  Action: reply within 15 min...
  ```
- Reply sent 9 minutes later: *"Hi Dave, great to hear from you. I had a quick look at Smith Plumbing - your reviews are strong but two people mention not getting a call back after hours. I've got 15 minutes Thursday at 10:00 or 14:30 - which works?"*
- Research card filled before the call: leak = missed after-hours calls; ONE system = missed-call text-back + AI reply that books the job.
- Call opened with: "Before you say anything - you're a 4.7-star plumber, your work is clearly good, but you're losing evening calls. That's what I'd fix." Dave didn't have to explain his own business.
- Grass log kept every day, including the 4 days that week with zero replies.

## 6. How YOU would apply it
- How long, honestly, did my last 5 warm replies wait before I answered?
- Which call did I last "wing" - and what would 5 minutes of research have told me?
- What am I sprinting at right now (new tools, new niches, redesigns) that will leave me drained when a real lead appears?
- Have I stopped any outreach or skill practice just because nobody noticed it yet?
- If a perfect client replied in the next 10 minutes, could I strike right now - templates, research card, calendar slots ready?

**When this is the wrong tool:** when your outreach gets zero replies after a big volume (100+), patience won't help - your offer, target list or message is broken and needs fixing, not waiting. It's also wrong for genuinely risky, irreversible moves (like going all-in on one trade on your Polymarket bot or signing a client contract you don't understand) - "strike fast" means reply and show up prepared, not skip thinking. And don't use "I'm being patient" as an excuse to avoid the hard daily work; patience in this lesson means *working quietly*, not doing nothing.

## 7. When you want to... be ready to pounce the moment a customer says yes
Step 1: Every day, keep sending your messages to businesses, even if nobody answers. Write down that you did it.
Step 2: Stop wasting energy on stuff that doesn't bring you customers, so you're not tired when one shows up.
Step 3: Write your answers in advance - one for "yes, let's talk", one for "tell me more", one for "no thanks".
Step 4: Make your phone buzz the moment someone replies (the n8n workflow does this for you).
Step 5: When someone says "yes", answer within 15 minutes and offer them two exact times to talk.
Step 6: Before the talk, spend 5 minutes looking at their website and reviews and find the one thing that's going wrong for them.
Step 7: Start the talk by telling them what you found, before they explain anything. Then offer one fix.
Step 8: Afterwards, write down how fast you were and what you'd do better next time.
