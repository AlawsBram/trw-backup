# HOW-TO - Pick the right pace for your agency outreach each week

Applying **Think and Sprint** to **your AI-Automation agency client outreach** (finding businesses, messaging them, and selling them AI systems).

## 1. What problem this solves
**Are you facing this?** One week you send 80 outreach messages in two days, stay up late building demo automations, and feel unstoppable. The next week you send nothing because you're tired, behind on TitanStudy, or just "not feeling it". Your total over a month ends up small and lumpy, and when replies don't come you react by... sending even more of the same message, faster.

This lesson fixes that pattern. It gives you **three gears** - **Sprint**, **Marathon**, **Recalibrate** - and a simple way to pick which gear you should be in right now, so your outreach becomes steady (and compounds) instead of bursts and crashes.

**This IS the fix when:** your effort is uneven, you burn out after big pushes, or you're working hard but your numbers (replies, calls booked) aren't moving.
**This is NOT the fix when:** you simply don't know *how* to write an outreach message or build the system you're selling. Pace won't help if the skill is missing - go learn the skill first (the campus outreach and build lessons), then use this to keep doing it.

## 2. Before you start
- **A tracker** - either:
  - the free tool in this folder: `build/index.html` (open it in any browser, it saves to your browser, no account needed), or
  - a free Google Sheet: https://sheets.google.com with columns `Date | Messages sent | Follow-ups | Replies | Calls booked | Gear`.
- **Your outreach channel** you already use (email, Instagram DMs, LinkedIn, etc.).
- **A calendar** for a 20-minute weekly review slot - Google Calendar is fine: https://calendar.google.com
- **Cost:** no money, no API key, no server. (If you later want it automated, your self-hosted n8n at flow.titanstudy.com can log counts for you - optional.)

## 3. Step-by-step
1. **Set your Marathon minimum (your daily floor).** Pick a small daily number you can hit even on a bad day. The lesson's example: **10 good outreach messages a day** plus replying to all follow-ups. "Good" means personalised to that business, not copy-paste spam. Write it at the top of your tracker.
2. **Log every day, in under 1 minute.** Messages sent, follow-ups sent, replies, calls booked. Logging is what lets you see compounding (and see when it isn't working).
3. **Each morning, ask the Gear Question:** "What does today require?" Use these rules:
   - **Sprint** if there's a *real* trigger: a launch, a client just signed and needs delivery, an opportunity with a deadline, or a problem that's sat on your desk too long. Give the sprint an **end date** (e.g. "until Friday").
   - **Recalibrate** if you're foggy/overloaded, **or** your numbers say it isn't working (see step 5).
   - **Marathon** for everything else - which should be most days.
4. **In Sprint:** remove distractions, add hours, but keep quality checks. Still send your 10 messages (sprints add on top of the floor, they don't replace it unless delivery truly eats the whole day). When the end date comes, drop back to Marathon on purpose.
5. **Once a week (20 min), run the Direction Check.** Add up the week: messages, replies, calls. Rough rule of thumb: if you've sent **100+ messages with zero positive replies**, the problem is not effort - it's the message, the offer, or who you're targeting. Switch to **Recalibrate**.
6. **In Recalibrate (1-3 days, not forever):** keep the floor small (e.g. 5 messages) and spend your brain on **one** change: rewrite the opening line, sharpen the offer ("I build X that saves you Y hours"), or change the niche/list. Write down what you changed.
7. **Go again at Marathon pace with the new version**, and compare the next 100 messages to the last 100. That's the lesson's loop: *build, test, see what works, adjust, go again*.

## 4. Testing
Ask yourself these after 2-4 weeks:
- **"Could I tell you which gear I was in on each day, and why?"** If yes, you're choosing your pace instead of drifting.
- **"Did I hit my floor on at least ~85% of days?"** (e.g. 24 of 28). If not, the floor is too big - shrink it until it's automatic.
- **"Did every sprint have a real trigger and an end date?"** A sprint without a reason is just burnout with extra steps.
- **"When my numbers were bad, did I change something - or just send more?"** If you just sent more, you sprinted the wrong way.
- **Good sign in the tracker:** a steady line of daily counts with a few planned spikes, and a reply rate that goes *up* after a recalibrate.

## 5. How this exact example was applied
**Project:** your agency outreach to local businesses (e.g. dental clinics) offering an AI receptionist / lead follow-up automation built in n8n.

**Before:**
- Week 1: 0, 0, 45, 50, 0, 0, 0 messages. Same template to everyone: *"Hi, I build AI automations for businesses, would you be interested?"*
- 95 messages, 0 positive replies. Reaction: "I need to go harder" -> planned to send 200 next week with the same template.
- Week 2: tired, TitanStudy work piling up, sent 12 messages total.

**Applying the lesson:**
1. **Direction Check** on 95 messages / 0 replies -> **Recalibrate**, not sprint. Sending 200 more of a dead message is sprinting the wrong way.
2. **Recalibrate (2 days):** rewrote the message to be specific and personal:
   > *"Hi Dr. Patel - I noticed Smile Dental's contact form says you reply within 48h. I build a small AI assistant that answers new enquiries in under a minute and books them into your calendar, even after hours. Happy to send a 2-minute video showing it on your website - want it?"*
   and narrowed the niche to dental clinics only.
3. **Marathon floor set:** 10 of these personalised messages a day + all follow-ups on day 3 and day 7, logged in `build/index.html`.
4. **Optional automation** on flow.titanstudy.com: a **Google Sheets** node reads the outreach log, a **Schedule Trigger** node fires every Sunday 18:00, a **Code** node sums the week and works out reply rate, and an **IF** node checks "messages >= 100 AND positive replies = 0" -> **Telegram** node sends you *"Recalibrate: change the message, not the volume."*
5. **Sprint (real trigger):** a clinic said yes. For 5 days, Gear = Sprint: build and deliver their n8n workflow (Webhook -> OpenAI -> Google Calendar -> Gmail), with the end date written down. Outreach dropped to 5/day during delivery, then back to 10.

**After (4 weeks):** ~260 messages sent steadily instead of ~110 in bursts; 9 positive replies; 3 calls; 1 client. No crash week. The gear for every day is written in the tracker, so you know *why* each week looked the way it did.

## 6. How YOU would apply it
- **What is my daily floor right now, and did I hit it yesterday?** If I don't have a number, I don't have a marathon.
- **Is the thing I'm "going all in" on right now a real sprint trigger - launch, delivery, deadline, overdue problem - or am I just restless?**
- **Are my numbers telling me I'm running the wrong way?** (Lots of messages, no replies; lots of building, no users; lots of trading-bot tweaks, no better results.)
- **Am I going so fast that my work is getting sloppy** - generic messages, untested automations?
- **Am I foggy?** If yes, when is my planned rest/reassess day this week?

**When this is the wrong tool:** Don't use "I'm recalibrating" as a nicer word for avoiding outreach you're scared of - if your numbers are fine and you just don't want to send messages, that's a Marathon day, not a Recalibrate day. Don't use pace-picking when you're missing the skill itself (you can't pace your way into a good offer you haven't learned to write). And don't sit in Recalibrate for weeks - it's a short stop to check the map, then you ride again.

## 7. When you want to... work steadily without burning out, and stop wasting effort
1. **Step 1:** Pick one small thing you can do every single day for your goal - like sending 10 good messages to businesses.
2. **Step 2:** Write down every day how many you did and what happened (did anyone reply?).
3. **Step 3:** Each morning, ask: "Is today a special day?" Only go super hard if something real is happening - a deadline, a new customer to serve, a chance that won't last. When you go hard, decide when it ends.
4. **Step 4:** Every other day, just do your small daily thing. That's most days. It adds up to a huge amount over months.
5. **Step 5:** Once a week, look at your notes. If you're doing lots but nothing is working, stop for a day or two and fix *what* you're doing (change the message, the offer, or who you send it to) instead of doing more of it.
6. **Step 6:** If you're exhausted or your head feels foggy, rest on purpose. It's not quitting.
7. **Step 7:** Then start again with your small daily thing - and keep going long enough to win.
