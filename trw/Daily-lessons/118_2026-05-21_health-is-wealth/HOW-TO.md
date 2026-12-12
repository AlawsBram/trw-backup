# HOW-TO - Make your own automations protect your sleep and your priorities

Applying **Health Is Wealth** to **your self-hosted n8n at flow.titanstudy.com**: one small workflow that sends you a bedtime alarm at night and asks for your #1 priority every morning.

## 1. What problem this solves
**Are you facing this?** You build n8n flows, tweak TitanStudy, and watch your Polymarket bots until 2am. You wake up late and tired. You lose the morning, feel "behind", and stay up late again to catch up. Your brain is foggy, so a simple workflow bug takes three hours instead of thirty minutes. You keep trying to fix it with a louder morning alarm or more coffee.

This lesson says the problem isn't a lack of time. Everyone has 24 hours. The problem is **priorities** and **health**. You already own an automation server, so the practical fix is to make it work *for your body*: a **bedtime alarm** (not a wake-up alarm) and a **morning priority check-in**, both sent to your phone automatically so you don't need willpower to remember.

**This IS the fix when** you lose sleep and focus to screen time and "one more tweak" and you mostly need a reliable nudge plus a habit.
**This is NOT the fix when** you have a medical problem (insomnia, depression, chronic illness). The lesson itself says it isn't about chronic health issues, so see a doctor. It also won't help if you just mute the bot. The automation only reminds you. You still have to act.

## 2. Before you start
- **Your n8n instance** at `https://flow.titanstudy.com` (you already self-host it, so no extra server and no extra money). n8n docs: https://docs.n8n.io
- **A free Telegram account** and the Telegram app on your phone: https://telegram.org
- **A Telegram bot token** (a free secret password for your bot) from **@BotFather**: https://t.me/BotFather. This is the only "key" you need, and it costs nothing.
- **Your Telegram chat ID** (the number that tells the bot where to send messages). Get it by messaging **@userinfobot**: https://t.me/userinfobot
- The ready-made workflow file in this folder: `build/n8n/workflow.json`
- The paper/notes version: `build/daily-health-priority-scorecard.md`

No paid API, no OpenAI key, no new server.

## 3. Step-by-step
This is an IDEA lesson, so the first passes are thinking. Then you wire it into n8n.

**Thinking passes (10 minutes, on paper):**
1. **Pick your wake time.** Work backwards to find your bedtime. Most teens and young adults need 8 to 9 hours of sleep. Wake 07:30 → lights out 23:00 → screens off 22:30. Write those three times down.
2. **Name the time thieves.** List the screen things that push your bedtime later (checking bot P&L, "one more node", YouTube). Each one gets a rule. Example: "Bots run on their own after 22:30. I check them at 08:00."
3. **Write your 3 daily basics:** water (e.g. 2 litres), one real meal instead of junk, 20+ minutes of movement.
4. **Decide what "priority" means for you.** Each morning you will name ONE must-do task that moves your life forward (a client outreach, a TitanStudy feature, revision). That task goes first, before email and before bot-checking.

**Build passes (15 minutes, in n8n):**
5. In Telegram, open **@BotFather**, send `/newbot`, give it a name like `TitanHealthBot`, and copy the **token**.
6. Send your new bot any message (e.g. "hi"), so it's allowed to message you back. Get your **chat ID** from @userinfobot.
7. In n8n go to **Credentials → Add credential → Telegram API** and paste the token. Name it `Telegram Health Bot`.
8. Go to **Workflows → Add workflow → ⋯ menu → Import from File** and pick `build/n8n/workflow.json`.
9. Open both **Telegram** nodes, choose your `Telegram Health Bot` credential, and replace `YOUR_TELEGRAM_CHAT_ID` with your chat ID.
10. Open the three **Schedule Trigger** nodes and set the times to the ones from pass 1. Defaults: 07:45 morning, 22:30 bedtime, Sunday 18:00 weekly review. Check the workflow timezone under **Workflow Settings → Timezone** (e.g. `Europe/London`). Otherwise it fires at server time.
11. Click **Test workflow** once to check a message arrives. Then flip the **Active** toggle on.

## 4. Testing
**Build check:** click on a Schedule Trigger node, run **Test workflow**, and within a few seconds your phone should show a Telegram message like:
> 🌙 22:30 - Screens off in 30 min. Lights out 23:00. Your bots run without you. Tomorrow's #1 priority: write it down now.

If nothing arrives: the chat ID is wrong, the token is wrong, or you never sent the bot a first message.

**Idea check (do this after 7 days):** ask yourself, *"Did I go to bed within 30 minutes of the bedtime alarm on at least 5 of 7 nights, and did I finish my #1 priority before checking bots or socials on most days?"* If yes, it's working. If no, the alarm is just noise. Move the bedtime earlier or add a stronger rule (phone charges outside the bedroom).

## 5. How this exact example was applied
**Project:** the self-hosted n8n at `flow.titanstudy.com`.

**Before:**
- n8n ran TitanStudy and bot workflows 24/7, but nothing looked after the person running them.
- Wake-up alarm at 07:00, snoozed until 08:30. Bot checks at midnight and 1am. No set bedtime.
- Mornings started in Telegram and Polymarket dashboards, so the important work (client outreach, the TitanStudy quiz features) slipped to "tonight", which pushed bedtime later again.

**After (`build/n8n/workflow.json`, "Health Is Wealth - Bedtime & Priority Guard"):**
- **Schedule Trigger "Bedtime Alarm 22:30"** (cron `30 22 * * *`) → **Code node "Build Bedtime Message"** (picks one of several rotating reminders so you don't go blind to it) → **Telegram node "Send to Me"** (operation: *Send Message*).
  Message: *"🌙 22:30 - Screens off in 30 min. Lights out 23:00. Your bots run without you. Tomorrow's #1 priority: write it down now."*
- **Schedule Trigger "Morning Priority 07:45"** (cron `45 7 * * *`) → **Code node "Build Morning Message"** → same Telegram node.
  Message: *"☀️ Morning. Before any screen: 1 glass of water. Reply to yourself: what is the ONE task that moves your life forward today? Do it first, then check the bots."*
- **Schedule Trigger "Weekly Review Sun 18:00"** (cron `0 18 * * 0`) → **Code node "Build Weekly Review"** → Telegram. Sends the 6 scorecard questions from `build/daily-health-priority-scorecard.md`, including "Which client or person did I reach out to this week?" (the lesson's "nurture relationships, clients too").

The same tool that runs the business now also guards the battery that runs the business. No new app, no money, seven nodes in total.

## 6. How YOU would apply it
- What time did I actually fall asleep each night this week, and what was on my screen in the 30 minutes before?
- Am I solving tired mornings with a wake-up alarm when the real fix is a bedtime alarm?
- What is the ONE task today that a future me would thank me for, and did I do it before checking bots or Discord?
- How many glasses of water and how many real meals did I have today, or did I live on energy drinks while debugging?
- Which client, lead or friend haven't I spoken to in two weeks, and can I message them today?

**When this is the wrong tool: if you have a real sleep disorder, ongoing low mood, anxiety that doesn't go away, or any medical issue, an n8n reminder is not treatment, so talk to a doctor or a trusted adult. It's also the wrong tool if you already sleep well and just procrastinate on purpose, because then the problem is choosing priorities, not reminders. And don't build an even fancier tracking dashboard as a way of avoiding the actual habit. The automation should take you 15 minutes. The sleep is the work.**

## 7. When you want to... look after your body so you can get more done
1. **Step 1:** Everyone gets the same 24 hours. You can't get more, so stop trying to "find time".
2. **Step 2:** Pick a bedtime. Count back 8 to 9 hours from when you need to wake up.
3. **Step 3:** Set a phone alarm for 30 minutes *before* that bedtime. When it rings, screens go off.
4. **Step 4:** In the morning, drink a glass of water before you touch your phone.
5. **Step 5:** Write down the one most important thing for today. Do that first.
6. **Step 6:** Eat real food, drink water, and move your body a bit every day.
7. **Step 7:** Message one person who matters (family, friend or customer) each day.
8. **Step 8:** Once a week, ask: did I sleep, did I do my #1 thing, did I feel good? Change one thing if not.
