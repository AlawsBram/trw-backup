# HOW-TO - Stop scope drift by resetting the frame on every change

Applying **Your Standard Is Your Control** to **your AI-Automation agency client work** (selling and building n8n systems for businesses, run on your self-hosted n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You land a client, for example a local dental clinic, and agree to build one thing: *"An n8n automation that finds 50 new local business leads a week, writes a personal first email for each one with AI, and drops them in a Google Sheet for approval."* You build it. Then the messages start arriving:
- "Can it also send the emails automatically?"
- "Actually, can we target gyms instead of offices?"
- "Can you hook it into our WhatsApp too?"
- "Let's do 200 leads instead of 50."

Each one feels small, so you just do it. Three weeks later the project still isn't "done", you're working for free, the client isn't happy because the target keeps moving, and **you're no longer running the project. They are.** That's scope drift (the agreed job slowly changing without anyone deciding to change it).

**This IS the fix when:** a client, a partner, or even *you* (on TitanStudy or your trading bots) keeps nudging the direction of work that already had an agreed goal.

**This is NOT the fix when:** there was never a clear agreement to begin with. Write one first (Step 1 below). It's also not the fix when the client has a genuine emergency, like a broken workflow that is losing them money. Fix that first and talk scope afterwards. And it isn't the fix for a client who is simply bad. Resetting the frame keeps you in control, but it won't turn a bad-fit client into a good one.

## 2. Before you start
This needs **no money, no API key and no server.** All you need is:
- **A place to write the agreed scope:** Google Docs (https://docs.google.com), free. You could also just use the pinned message in your client chat.
- **A change log:** Google Sheets (https://sheets.google.com), free. You can import the ready-made `build/change-log-template.csv` from this folder.
- **The Scope-Lock Kit:** `build/scope-lock-kit.md` in this lesson folder. It has the scope template, the exact "quick check" messages, and the change-request template.
- **The channel where you talk to the client**, whether that's email, WhatsApp, Slack or Telegram.

## 3. Step-by-step
This is an IDEA lesson, so the steps are a method you run every time the direction moves.

1. **Lock the baseline before you build anything.** Fill in the one-page scope from `build/scope-lock-kit.md`: the goal, what's IN, what's OUT, the deliverables, the deadline, the price and how changes are handled. Send it to the client and get a written "yes". Without a baseline you can't even *see* drift.
2. **Put the "change rule" in the scope itself.** Add one line: *"Changes are welcome. Any change to the target, the features or the volume gets confirmed in writing (with its effect on price and timeline) before work on it starts."* That way, resetting the frame later is just following the rule you both agreed. It isn't you being difficult.
3. **Train your ear for drift words.** Treat these as alarm bells: *"also"*, *"actually"*, *"while you're at it"*, *"quick tweak"*, *"can it just…"*, *"let's instead…"*, plus any new number or new audience.
4. **When you hear one, PAUSE.** Don't touch the workflow yet, don't reply "sure!" and don't complain.
5. **Send the quick check.** It should be calm and short, with no emotion: *"Quick check: are we changing the approach here, or sticking with the original plan?"* (The kit has longer versions for each kind of change.)
6. **Make them decide and own it.** Give two clear options: **A)** keep the original plan, or **B)** make the change, which means a new deadline and/or price. Their answer is their decision on record.
7. **Log it.** Add a row to the change log: the date, what they asked, which scope it touches, their decision, and the effect on price and time.
8. **Only now do the work.** Execute exactly what was agreed. If they picked B, update the scope doc so the baseline stays true.
9. **Review once a week.** Read the change log. If one client keeps nudging, that's the frame test the lesson describes. Reset it now with a short "let's re-align" call before it becomes the standard.

## 4. Testing
For an idea lesson the test is a set of questions. Ask yourself these at the end of each client week:
- **"Could I show anyone the current agreed scope in under 30 seconds?"** If you can't, the baseline isn't locked.
- **"Is there anything in my n8n workflow right now that isn't in the scope doc or the change log?"** Every such node is a silent adjustment, which means you failed the test.
- **"For every change this week, can I point to the message where the client chose it?"** If yes, they own it and you passed.
- **"Did I reset the frame calmly, or did I go quiet or get annoyed?"** The right answer is calm, short and on record.

You'll also notice it working when: the client starts saying "I know this is a change, but…" without you prompting it, projects actually get marked **done**, and extra requests turn into paid add-ons instead of free work.

## 5. How this exact example was applied
**The project:** a lead-gen system sold to a dental clinic and built on your self-hosted n8n at flow.titanstudy.com.

**Agreed scope (the baseline):**
- **Schedule Trigger** node: runs every Monday at 08:00.
- **HTTP Request** node: calls the Apify Google Maps Scraper API (https://apify.com/compass/crawler-google-places) for "offices within 10 km of the clinic", capped at 50 results.
- **Code** node: removes duplicates and leads that have no email.
- **OpenAI** node (or **Basic LLM Chain** with a Claude model): writes a 4-line personal opener using this prompt: *"You write for {clinic}. Write a friendly 4-line email offering a corporate dental check-up day to {business_name}, referencing {one detail from their listing}. No hype."*
- **Google Sheets** node: appends rows with Status = "Needs approval".
- **Out of scope:** sending emails, WhatsApp and CRM syncing.
- **Price/time:** a fixed fee and 2 weeks.

**BEFORE (the average person).** In week 1 the client says "can it also send the emails automatically?" You quietly add a **Gmail** node after the Sheet. In week 2 they say "actually let's do gyms too, and 200 leads." You change the Apify query and the limit, and your Apify bill goes up. In week 3 it's "can you add WhatsApp follow-ups?" You start researching the WhatsApp Business Cloud API. Nothing was decided, nothing was logged, and you're 3 weeks in on a 2-week fixed price. The client now *expects* that requests just happen. Meanwhile the auto-sending Gmail node has fired AI-written emails that nobody approved. That's the real risk of drifting away from the "Needs approval" step.

**AFTER (the operator).** In week 1 the client says "can it also send the emails automatically?" You reply:
> "Quick check: are we changing the approach here, or sticking with the original plan? The agreed version has you approve every email in the Sheet first, which protects your reputation. Two options:
> **A)** Keep approval-first as agreed (done by Friday).
> **B)** Add auto-send for approved rows: a Gmail node triggered when Status = 'Approved', +2 days and +[add-on price].
> Which do you want?"

The client picks B. You log it in the change log (`2026-05-12 | auto-send | adds Gmail node | B approved | +2 days, +$X`), update the scope doc, and *then* add the **Gmail** node behind an **IF** node that checks `Status = Approved`. In week 2 they ask about gyms and 200 leads. You send the same quick check. They choose to keep offices for now and "revisit next month". That's logged and no work is wasted. **Result:** the project ships, one paid add-on is sold, the client has seen that you run the process, and every node in the workflow traces back to a written decision.

## 6. How YOU would apply it
- **What did my current client actually agree to, in writing, and does today's workflow still match it node for node?**
- **Which change did I absorb silently this month, and what new "standard" did that teach the client?**
- **When I hear "also" or "actually", do I pause and send the quick check, or do I reach straight for the n8n editor?**
- **Does my proposal or scope doc include the change rule ("agreed in writing before work starts")?** If not, add it to your template today.
- **Am I drifting my own projects?** Think about the TitanStudy tutor prompt you keep "tweaking" or the Polymarket bot whose strategy you nudge between runs without writing down why.

**When this is the wrong tool:** don't use a formal scope reset in the discovery or sales call, before anything is agreed. Exploring and changing ideas there is the whole point. Don't use it on real emergencies: if a client's live workflow breaks and they're losing leads, fix it first and talk scope after. Don't use it on tiny in-scope polish either. Changing a word in the AI prompt *inside* the agreed feature isn't drift, and treating every comment as a scope change makes you rigid and annoying. And don't use it as a weapon. If you reset the frame with attitude or every five minutes, you create the friction the lesson tells you to avoid.

## 7. When you want to... stay the boss of a job when the other person keeps changing what they want
1. **Step 1:** Before you start, write down in a few lines exactly what you'll do, by when, for how much, and what you *won't* do. Get them to say "yes" to it in writing.
2. **Step 2:** Add one sentence: "Changes are fine, but we agree on them before I start on them."
3. **Step 3:** When they ask for something new or different, don't just do it, and don't get grumpy.
4. **Step 4:** Ask calmly: "Quick check: are we changing the plan, or sticking with the original?"
5. **Step 5:** Tell them what the change costs in time or money, and let them pick.
6. **Step 6:** Write down what they chose and the date.
7. **Step 7:** Now do the work. Do exactly what was agreed, nothing sneaked in.
8. **Step 8:** Once a week, look at your list of changes. If someone keeps pushing, have a short, friendly "let's re-agree the plan" chat.
