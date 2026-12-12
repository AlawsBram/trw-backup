# HOW-TO - Win over the staff before you build a client's AI system
Applying Silent Sabotage to your AI-Automation agency work (building and selling AI systems to businesses).

## 1. What problem this solves
**Are you facing this?** You built a client an n8n workflow or AI agent - say an auto-reply bot for their support inbox, or a lead-qualifying agent for their sales team. It works perfectly in your tests. You hand it over, get paid, and a few weeks later the owner says "the team isn't really using it", or worse, says nothing and doesn't renew. When you check, the workflow has barely run. The staff say "it's slow", "it got a customer wrong once", "the old way is easier".

This lesson is the fix when **the tech works but the people don't use it** - usually because they quietly think it's there to replace them. It is the fix *before* you build (to prevent it) and *after* handover (to spot and reverse it).

It is **not** the fix when the system really is broken: if executions show errors, the API key expired, or the bot genuinely gives wrong answers, fix the tech first. It's also not relevant for a one-person business where the buyer *is* the only user - there's nobody to win over.

## 2. Before you start
- **No money, no API key, no server needed** for the method itself - it's conversations and a checklist.
- A video call tool: Google Meet (https://meet.google.com) or Zoom free (https://zoom.us) for the end-user interview.
- The kit in this folder: `build/end-user-buyin-kit.md` (interview script, framing phrases, adoption checklist).
- **Optional** usage alarm: `build/n8n/workflow.json`, imported into your own n8n (flow.titanstudy.com or the client's n8n). This needs an **n8n API key** (free, made inside n8n under *Settings → n8n API*, docs: https://docs.n8n.io/api/authentication/) and an SMTP email login (e.g. a Gmail app password: https://support.google.com/accounts/answer/185833) to send the alert.

## 3. Step-by-step
1. **Separate buyer from users.** On the sales call with the owner/CEO, ask: "Who on your team will actually use this every day?" Write down names and roles. Ask the owner for 20 minutes with 2-3 of them before you build.
2. **Agree the framing with the owner.** Tell the owner: "I'll introduce this to your team as a tool that takes the boring work off them, not as a replacement. It gets used far more that way." Ask them not to announce it as a cost-cutting move.
3. **Run the end-user interview** (script in the kit). Ask: "What's the most miserable, soul-crushing part of your day? What manual data entry makes you want to quit?" Let them talk. Write down their exact words.
4. **Pick the first build from their answer**, not just the owner's wish list. If the owner wants "an AI that answers all support tickets" but the agents hate "copying order details from email into the spreadsheet", build the copy-paste part first. Quick win, zero threat.
5. **Repeat the exoskeleton line back:** "Great - I'll build a bot that does exactly that, so you can spend your time on the work that actually gets you noticed and promoted." Keep the human in control - the AI drafts, the human approves.
6. **Make them co-builders.** Send them early versions to test, ask them for the hardest real examples, and let them name the bot. Credit their feedback out loud in front of the owner.
7. **Hand over to the users, not just the boss.** Do a short training call with the users; name one of them the "champion" who comes to you with problems.
8. **Measure usage from day one.** Set up the usage alarm (or check n8n's *Executions* list) weekly for the first month. If runs drop, **call a user first** - "What's annoying about it?" - before you touch the code.
9. **Treat vague complaints as a signal.** "It's too slow" or "it doesn't work" with no example = ask for the exact case. Fix real ones fast; real fixes turn critics into defenders.

## 4. Testing
Ask yourself, after handover:
- **"If the owner tried to switch this off tomorrow, would a staff member complain?"** If yes, you did it right. If nobody would notice, silent sabotage is happening or about to.
- Numbers check: runs per week stay at or above what you expected (e.g. a support-reply drafter should run roughly as often as tickets come in). The n8n alarm sends nothing = good; an "UNDER-USED" email = go talk to a human.
- Language check: re-read your proposal and handover messages - no "replace", "cut staff", "no longer need".

## 5. How this exact example was applied
**The client:** a small dental clinic you sold an AI front-desk system to. Receptionists (3 people) handle WhatsApp/email booking requests. You built an n8n workflow: **Gmail Trigger → OpenAI node (classify + draft reply) → Google Sheets (log) → Gmail "Create Draft"**.

**Before (silent sabotage):**
- Only the clinic owner was on any call. Proposal headline: *"AI receptionist - handle 90% of bookings without staff."*
- You launched it straight to auto-send. Receptionists found one wrong reply (a patient asking to cancel got a booking confirmation), screenshot it to the owner: "It's sending wrong stuff to patients, it's dangerous." Owner turned off the Gmail Trigger. n8n *Executions* for week 4: **0**. Client didn't renew the $300/month retainer.

**After (exoskeleton):**
- Kickoff: 20-minute call with the receptionists. Question: "What's the worst part of your day?" Answer: *"Typing every new request into the bookings spreadsheet and writing the same 'here are our free slots' reply 40 times."*
- Proposal headline changed to: *"Front-desk assistant - drafts every reply and logs every request so your team just checks and clicks send."*
- Workflow changed: OpenAI drafts are saved with **Gmail → Create Draft** (never auto-sent), and the Sheets log is filled for them. A human always clicks send - they stay in charge.
- One receptionist, Sam, tested it for a week with real emails and found the cancel/book confusion *before* launch; you added a "cancellation" category to the prompt. The team named it **"Dottie"**.
- The usage alarm (`build/n8n/workflow.json`) watches the workflow ID and emails you if it runs fewer than 50 times in 7 days.
- Result: Dottie runs ~200 times a week; when the owner asked "is this worth $300/month?", the receptionists answered for you.

## 6. How YOU would apply it
- Who will actually click the buttons in my current or next client build - and have I ever spoken to them?
- What's the one most-hated manual task those users have, and is my first build aimed at it?
- Does any sentence in my offer, outreach or proposal say or imply "replace your staff"?
- Where does a human stay in control (approve, edit, send) so the AI feels like a helper?
- How will I know within one week if usage is dropping - what number am I watching?

**When this is the wrong tool: if the executions show errors, wrong outputs or broken credentials, it's a real bug - fix the tech, don't blame the people. If the client is a solo owner who is the only user, there's nobody to win over. And if the client genuinely wants to cut staff, don't lie to the employees that it's "just a helper" - be honest with the owner about the adoption risk, or walk away from the deal.**

## 7. When you want to... make sure people actually use the thing you built for them
1. Step 1: Find out who will use it every day - not just who pays.
2. Step 2: Talk to those people before you build. Ask what boring job they hate most.
3. Step 3: Build the thing that kills that boring job first.
4. Step 4: Tell them it's there to help them, not to take their job. Let them stay the boss of it.
5. Step 5: Let them try it early, tell you what's wrong, and give it a name.
6. Step 6: After you hand it over, check every week how much it's being used.
7. Step 7: If use drops, ask a real person "what's annoying about it?" before you start fixing code.
