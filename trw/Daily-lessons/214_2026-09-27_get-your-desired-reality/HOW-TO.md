# HOW-TO - Set a revenue goal that stretches you without snapping you
Applying **Get Your Desired Reality** to **your AI-Automation agency** (selling AI systems and n8n automations to businesses).

## 1. What problem this solves
**Are you facing this?** You've told yourself "I'll be at $10k a month from my agency by summer". You're at $0. Every time you open your outreach list, that number feels so far off that you end up tweaking your n8n demo, watching another lesson or polishing your website. You send 3 messages, nobody replies, and a voice says "this doesn't work for people like me". A week goes by with no real outreach.

That's the rubber band snapping. The goal is so far from where you are that your brain stops believing it and starts sabotaging you (doing things that quietly block your own progress).

**This is the fix when:** you have a money or results goal you keep "working towards" but never act on consistently, or you swing between bursts of effort and burnout (exhausted, stopping completely).
**This is NOT the fix when:** you're already acting every day and hitting your numbers (then raise the goal, don't shrink it), or the problem is a broken offer (nobody wants what you sell). A smaller goal won't fix a bad offer. Fix the offer first.

## 2. Before you start
- **Nothing to pay for. No API key, no server.**
- A notebook, or a free Google Sheet: https://sheets.google.com
- The **Rubber Band Goal Ladder** tool in this lesson folder: `build/index.html`. Double-click it and it opens in any browser (Chrome, Firefox, Edge). It works offline and saves nothing online.
- Optional: your outreach tracker (a sheet, a CRM (customer relationship manager, the list where you track leads), or an n8n workflow that logs messages). You need it to see your real numbers each week.
- 30 quiet minutes.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes.

1. **Write your current reality as a number.** "I make $___ a month from my agency right now." Be honest. $0 is a valid answer.
2. **Write your desired reality (the dream).** "$___ a month." Keep it, because it's your direction. It is **not** your working goal.
3. **Run the belief test, going down a ladder.** Start at the dream and divide by 10 each time: $100k → $10k → $1k → $500. At each rung, close your eyes for 10 seconds and imagine the money arriving within 30 days. Score your belief from 1 to 10.
4. **Pick your threshold.** Choose the **highest** rung where your belief is **7 or more**. That's your working goal. If no rung scores 7, keep going down ($500, $250). There's no shame in a small first threshold.
5. **Make it SMART.** Write: "I will make **$[threshold]** from **[offer]** by **[date 30 days from today]**." (SMART = Specific, Measurable, Achievable, Relevant, Time-bound.)
6. **Split it into small problems (the funnel math).** Work backwards:
   - Money ÷ price per client = **clients needed**
   - Clients ÷ close rate (the share of sales calls that buy) = **calls needed**
   - Calls ÷ booking rate (the share of replies that turn into a call) = **replies needed**
   - Replies ÷ reply rate (the share of messages that get any answer) = **messages needed**
   - Messages ÷ 30 = **messages per day**
   If you don't know your rates yet, start with cautious guesses: 5% reply, 20% book, 25% close.
7. **Check the band tension.** Compare "messages per day needed" with "messages per day I can *really* do, even on a bad day":
   - needed ÷ capacity **below 0.6** → too slack. Raise the goal one step.
   - **0.6 to 1.0** → good tension. Lock it in.
   - **1.0 to 1.3** → a stretch. OK for a short sprint, but watch for burnout.
   - **above 1.3** → it will snap. Lower the goal, raise the price, or do more per day **only if** you honestly can.
   The `build/index.html` tool does steps 3 to 7 for you.
8. **Track actions every day, not only the money.** Each day, log messages sent. Each week, check replies and calls. Actions are the part you control.
9. **When you hit the threshold, raise it straight away.** Run the belief test again from your new reality. Your evidence (the real client and the real money) will probably push your belief for the next rung above 7.
10. **If you miss it, don't read that as "I can't".** Look at which step in the funnel broke (messages? replies? calls?) and adjust that. Keep the band at the same tension and go again.

## 4. Testing
Ask yourself these three questions. All three need a clear **yes**:
- "When I picture this number landing in 30 days, do I feel **'yes, that's hard but I can do it'**, and not panic or boredom?"
- "Do I know **exactly what I do tomorrow morning** to move towards it (for example, send 13 messages)?"
- "Is my daily action number at or **below what I can do on a bad day**?"

After a week, check your tracker. If you did **80% or more** of your planned daily actions, the tension is right. Below 50% means the band is too tight (or there's a hidden problem), so lower it one notch. If you did it all easily and felt bored, tighten it.

## 5. How this exact example was applied
**Project:** the student's AI-Automation agency. **Offer:** an "instant lead reply" automation for local service businesses (dentists, driving schools, tutors). It's built in self-hosted n8n at flow.titanstudy.com with a **Webhook** node (catches the website form), an **OpenAI / AI Agent** node (writes a personal reply), a **Gmail** node (sends it within 60 seconds) and a **Google Sheets** node (logs the lead).

**BEFORE (snapping band):**
- Goal: "$10k a month from the agency within 2 months."
- Current reality: $0. Belief when picturing it: **3/10**.
- Funnel math at $500 per client: 20 clients → 80 calls → 400 replies → **8,000 messages** → about **267 messages a day**.
- Real capacity: about 20 good, personalised messages a day. Tension = 267 ÷ 20 = **13.3**. That's a guaranteed snap.
- What actually happened: two weeks of rebuilding the demo workflow, 11 messages sent in total, and "maybe agencies are saturated".

**Belief ladder:** $10k → 3/10. $5k → 4/10. $1k → **7/10**. So $1,000 is the threshold.

**First try at $1k, priced at $500 per client:** 2 clients → 8 calls (25% close) → 40 replies (20% book) → 800 messages (5% reply) → **27 a day**. Tension = 27 ÷ 20 = **1.35**, still snapping.

**AFTER (good tension):** same $1,000, reshaped so it's **1 client at $1,000** (setup plus first month of upkeep, which is believable for an automation that answers leads in 60 seconds):
- 1 client → 4 calls → 20 replies → **400 messages in 30 days → about 13–14 a day**.
- Tension = 13.3 ÷ 20 = **0.67**. That's good tension.
- SMART goal written down: *"I will make $1,000 from one lead-reply automation client by 27 October 2026, by sending 14 personalised messages every weekday morning before 10:00."*
- Next rung, unlocked only after the first $1,000 lands: **$3k a month** (3 clients), then $10k.

Notice that the dream didn't change. Only the working goal changed, and it became something the student could act on tomorrow morning.

## 6. How YOU would apply it
1. If I picture my current revenue goal arriving in 30 days, what is my honest belief score out of 10? Is it below 7?
2. What's my "messages per day needed" ÷ "messages per day I can do on a bad day"? Is it above 1.3?
3. Am I doing busywork (polishing workflows, more courses) instead of the one action my funnel needs? That's the subconscious "playing tricks" the lesson warns about.
4. Can I hit the same number in a different shape (higher price, fewer clients, warmer leads) so the band has less tension?
5. Once I hit this threshold, what's the next rung? Have I already written it down?

**When this is the wrong tool:** don't use this to shrink a goal you're *already* hitting comfortably. That makes the band slack and you stop growing. Don't use it as an excuse to avoid action ("I'll just lower the goal again"). The threshold has to still feel heavy. And it won't save an offer nobody wants, a broken workflow or a market problem. If your funnel shows plenty of messages but zero replies, the fix is your message or offer, not your goal size.

## 7. When you want to... pick a goal you'll actually chase instead of quitting on
1. Write down how much you make now and how much you dream of making.
2. Keep the dream, but don't make it this month's target.
3. Try smaller and smaller numbers (divide by 10 each time) until one makes you think "yes, I can actually do that in 30 days".
4. That number is your goal for this month. Write it down with a date.
5. Work out how many small actions (messages, calls) it takes, and how many per day.
6. If the daily number is more than you can do on a bad day, shrink the goal or change how you'll hit it. If it's way too easy, make it bigger.
7. Do the daily actions and tick them off.
8. When you hit the goal, pick the next bigger number and repeat. Each win makes the next one easier to believe.
