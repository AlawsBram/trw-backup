# HOW-TO - Protect your sleep, food and body so you can keep building for years

Applying *Guard Your Supply Lines* to your self-hosted n8n automations at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** It's 1:30am. You're hunched over the laptop re-running an n8n workflow on flow.titanstudy.com "one more time". You skipped dinner, and you haven't trained this week. The next day you're foggy, you break a node you fixed yesterday, and you lose half the day redoing it. Then you stay up late again to "catch up". Every few weeks you crash completely and get nothing done for days.

This lesson fixes that loop. It treats sleep, food, movement and posture as **part of the work** and uses n8n itself to protect them: it reminds you, stops you at night, and watches your workflows so you don't have to.

**It is the fix when:** you stall and blame it on motivation, you work late out of habit, or you stay awake babysitting (watching nervously) automations.
**It is not the fix when:** you're sleeping well, eating well and moving, and you're still not producing. Then the problem is focus or skill, not supplies. It also isn't medical advice. Real pain, like a back that keeps hurting, goes to a doctor or physio.

## 2. Before you start
- **Your n8n instance** at flow.titanstudy.com (already running, so no new server).
- **Telegram** (free): https://telegram.org. You make a bot through **@BotFather** (https://t.me/BotFather), which gives you a free bot token (a password that lets n8n send messages as your bot).
- **The files in this folder:** `build/n8n/workflow.json` and `build/supply-line-audit.md`.
- **Costs:** no money and no AI API key. Your only "key" is the free Telegram bot token.
- n8n docs for the nodes used: Schedule Trigger https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/ , Telegram https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.telegram/ , Error Trigger https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.errortrigger/

## 3. Step-by-step
1. **Measure the damage first (5 min).** Fill in `build/supply-line-audit.md` for last week. Write down your score out of 12 and your lowest line. This is your "before".
2. **Pick your hard stop.** Choose one time you will stop every night (for example 22:30). Screens go off 30 minutes after that. Write it down.
3. **Make the Telegram bot.** Message @BotFather, send `/newbot`, and copy the token. Send your bot "hi", then open `https://api.telegram.org/bot<TOKEN>/getUpdates` and copy the `chat.id` number.
4. **Import the guard workflow.** In n8n, click **Workflows → Import from File → `build/n8n/workflow.json`**.
5. **Connect it.** Open the **Send to Telegram** node, add a Telegram credential with your token, and paste your chat ID in place of `REPLACE_WITH_YOUR_TELEGRAM_CHAT_ID`. Then go to **Settings → Timezone** and set your timezone.
6. **Tune the times.** Set the three Schedule Trigger nodes (07:30 / every hour at :50 / 22:30) and the `START`/`END` hours in the **Work Hours Only + Pick Tip** code node to match your school and work day.
7. **Stop babysitting your other workflows.** Make a small new workflow with **Error Trigger → Telegram** ("❌ {{$json.workflow.name}} failed: {{$json.execution.error.message}}"). In each important workflow, open **Settings → Error workflow** and pick it. From now on a failure pings your phone, so you don't need to stay up watching executions.
8. **Fix your desk once (10 min).** Raise the laptop so the top of the screen is at eye level (stack of books plus a cheap external keyboard). Sit with your back against the chair.
9. **Activate and obey.** Switch the workflow to Active. When the 22:30 message arrives: save, write tomorrow's first task on a sticky note, and stop. No "just one more run".
10. **Re-audit every Sunday.** Fill in the audit again. If a line scores 0 two weeks in a row, fix it before you start any new automation.

## 4. Testing
- **Build check:** in n8n, click **Test workflow** on each trigger. Good output is a Telegram message arriving within a few seconds. If you test the hourly trigger outside work hours, nothing should arrive: the code node returns `[]` (an empty list, so nothing goes on to the Telegram node). That's correct.
- **Error alert check:** add a broken HTTP Request node (URL `https://httpstat.us/500`) to a test workflow, link it to your error workflow, and run it. You should get a "❌ failed" Telegram message.
- **The real test (after 2 weeks):** ask yourself, *"Has my audit score gone up, and did I get MORE finished work this fortnight than the last one, with fewer redo days?"* If you slept more and shipped the same or more, you've guarded the supply line. If you're ignoring the 22:30 message, the tool is fine and the habit isn't. Move your phone charger out of the bedroom.

## 5. How this exact example was applied
**Project:** the n8n instance at flow.titanstudy.com that runs TitanStudy's automations.

**Before:**
- Building and debugging flows went on until 1-2am, with the laptop flat on the desk and the head forward.
- No error alerts, so the only way to know whether a scheduled flow worked was to open the **Executions** tab, sometimes at midnight, "just to check".
- Example audit score: **3/12** (sleep 1, food 1, movement 0, posture 0, hard stop 0, babysitting 1).
- A week of all-nighters ended in a slow day where a working node was broken and had to be fixed again.

**After:**
- **Supply Line Guard** workflow imported and active. It uses:
  - `Morning Check (07:30)` → `Build Morning Message` (Code) → `Send to Telegram`
  - `Every Hour at :50` → `Work Hours Only + Pick Tip` (Code, sends only 09:50-21:50) → `Send to Telegram`
  - `Hard Stop (22:30)` → `Build Shutdown Message` (Code) → `Send to Telegram`
- Each message is set up like this in the Telegram node: Chat ID = your ID, Text = `{{ $json.text }}`.
- A separate **Error Workflow** (`Error Trigger` → `Telegram`) is set as the error workflow on every live flow. A failure at 3am now arrives as a message you read at 07:30, instead of a reason to stay up.
- Example message at 22:30:
  > 🌙 HARD STOP - 22:30. Save your work. Write tomorrow's first task on a sticky note. Bots keep running and will alert you if something breaks.
- Laptop raised to eye level. Target audit score: **9+/12 within three weeks**.

## 6. How YOU would apply it
1. When did I last stay up late for work, and did I keep that work the next day or redo it?
2. Which of my workflows (or bots) do I check by hand at night, when an Error Trigger alert could do it for me?
3. Which supply line is my lowest (sleep, food, movement or posture), and what is the ONE fix for it this week?
4. If I look back at my last slump, how was I sleeping and eating in the week before it?
5. Am I sprinting for weeks, or marching for years? What would my schedule look like if I planned for the next 3 years instead of the next 3 days?

**When this is the wrong tool: if you're already sleeping, eating and moving well and still not getting things done, more rest won't help. Your problem is focus, planning or skill, so use a different lesson. It's also wrong to use "guarding my supply line" as an excuse to dodge hard work: Pope's point is to rest so you can keep fighting, not to rest instead of fighting. And for real pain or health problems, go to a doctor, not a Telegram bot.**

## 7. When you want to... keep going for years without burning out
Step 1. Accept this: sleeping, eating and moving are part of your job, not a break from it.
Step 2. Pick a time to stop working every night, and stick to it.
Step 3. Get your phone to remind you: in the morning to eat and plan, every hour to stand up and stretch, and at night to stop. The file `build/n8n/workflow.json` does exactly this.
Step 4. Let computers watch your computers. Set up an alert for when something breaks, so you don't have to stay up checking.
Step 5. Lift your screen to eye level and sit up straight.
Step 6. Every Sunday, score yourself out of 12 with `build/supply-line-audit.md`, then fix the lowest score.
Step 7. Check after two weeks: are you getting more done with less redoing? Then keep marching.
