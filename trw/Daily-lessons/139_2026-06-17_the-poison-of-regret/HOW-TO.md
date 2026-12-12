# HOW-TO - Run a nightly "regret audit" so you stop dodging the outreach that makes money

Applying **The Poison of Regret** to **your AI-Automation agency outreach** (calling, DMing and pitching business owners to sell AI systems).

## 1. What problem this solves
**Are you facing this?** You know the agency only gets clients if you talk to business owners. But today you spent three hours polishing a lead-gen workflow on flow.titanstudy.com, rewrote your outreach template twice, watched a lesson... and sent zero messages and made zero calls. Tomorrow looks the same. Weeks later you have a beautiful system and no clients, and you tell yourself "the market is tough right now".

That gap - between what you *know* moves the agency forward and what you actually *did* - is where regret is born. This lesson's fix is a short honest check-in every evening that catches the dodge on the same day and turns it into tomorrow's first task.

**This IS the fix when:** you know what to do and you're avoiding it (fear, comfort, excuses, doubt).
**This is NOT the fix when:** you genuinely don't know *how* to do something (go learn it - that's a skill gap, not a courage gap), or you're burnt out and need rest (rest is not "wasted time"), or the thing you're avoiding is actually a bad idea (e.g. a risky trade your bot's rules say no to - avoiding that is discipline, not fear).

## 2. Before you start
- **Nothing to buy. No API key. No server.**
- A place to write 5 lines a night. Any of these:
  - The ready-made tool in this lesson: open `build/index.html` in any browser (it saves to your browser only, works offline).
  - Or the printable/copyable checklist: `build/regret-audit-checklist.md`.
  - Or a free notes app: Google Keep (https://keep.google.com) or Notion (https://www.notion.so).
- A phone alarm set for the same time every night (e.g. 21:30) labelled "Regret audit".
- Your outreach list (Google Sheet, CRM (customer list tool) or n8n lead table) open, so "tomorrow's first action" has a real name and number in it.

## 3. Step-by-step
1. **Set the trigger.** Create a daily alarm at a fixed evening time. Name it "Did fear decide anything today?"
2. **Midday pass (30 seconds).** Around lunch, ask the professor's question once: *"Are my choices right now leading toward success or toward regret?"* If the answer is "regret", switch to the scary task now, while the day is still alive.
3. **Evening pass - list the dodges.** Write down every action you *knew* you should do today and didn't. Be specific: "Didn't call Mike at Bright Smile Dental" - not "didn't do outreach".
4. **Label the reason.** Next to each dodge, write which of the four poisons made the decision: **Fear** (scared of rejection), **Comfort** (did an easier task instead), **Excuse** (blamed time/market/tools), **Doubt** ("I'm not good enough yet").
5. **Kill the outside-blame.** If you wrote "the market", "the economy", "they won't reply" - cross it out and rewrite it as what *you* did or didn't do. The professor's point: the enemy was never them.
6. **Count the real hours.** Roughly how many hours today moved a goal forward? Write the number. No guilt, just the number - it's data.
7. **Pick ONE first action for tomorrow.** Take the biggest dodge and turn it into a concrete task with a name and a time: "08:30 - call Bright Smile Dental, ask for Mike, 2-minute pitch on missed-call text-back."
8. **Quick life check.** One line each: health, family/relationships. Anything dodged there too?
9. **Morning: do the first action before anything comfortable.** No email, no workflow tweaking, no charts until it's done.
10. **Weekly (Sunday, 10 minutes).** Read the week's audits. Which poison shows up most? That's the one to attack next week.

## 4. Testing
You did it right if you can answer **yes** to all of these:
- Did I write at least one dodge with a **real name** (a person, a business, a specific task) - not something vague?
- Did tomorrow's first action actually **happen first** the next morning?
- Over 7 days, is the number of dodges **going down** or the number of done scary actions **going up**?
- The final self-check from the lesson: **"If I looked back on today in 5 years, would I be proud of how I used it?"** If you hesitate, you haven't found the real dodge yet - dig one level deeper.

Red flag it's NOT working: you write the same dodge three nights in a row. That means you're journaling instead of acting. Make the next morning's task smaller (send 1 DM, not 20) but non-negotiable.

## 5. How this exact example was applied
**Project:** the AI-Automation agency - selling a "missed-call text-back + AI booking" system (built in n8n: `Webhook` node from the phone provider -> `OpenAI` / AI Agent node writes a reply -> `Twilio` node sends the SMS -> `Google Sheets` node logs the lead) to local dentists.

**Before (a real-feeling Tuesday):**
| Planned | What actually happened |
|---|---|
| Call 5 dentists from the lead sheet | 0 calls |
| Send 10 Instagram DMs | 2 DMs, then stopped |
| Build demo | Spent 3 h adding error handling and a nicer Sheets layout to the demo workflow nobody has seen yet |

Excuse in my head: "Dentists are busy, nobody answers at this time anyway."

**The evening audit (filled in):**
- Dodge 1: Didn't call Bright Smile Dental (Mike) -> **Fear** (he sounded annoyed when I DMed last week).
- Dodge 2: Stopped DMs after 2 -> **Comfort** (going back to n8n felt productive).
- Dodge 3: "Dentists don't answer" -> **Excuse** -> rewritten: *"I didn't call, so I don't know if they answer."*
- Real hours on goals: **1.5 of ~9 awake work hours.**
- Tomorrow's first action: **08:30 - call Bright Smile Dental + 4 others from rows 12-16 of the lead sheet. Script: "Hi, quick one - how many calls do you miss while the front desk is busy? I built something that texts those people back in 10 seconds and books them. Can I show you a 2-minute demo?"**
- Life check: skipped gym again -> walk at lunch.

**After (Wednesday):** 5 calls done by 09:15 - 2 no answer, 2 "not interested", 1 "send me the demo video". One real conversation in a day beats a week of polishing. The demo workflow was "good enough" all along; the missing piece was never the tech - it was the call.

## 6. How YOU would apply it
1. What is the one outreach action (call, DM, follow-up, price quote) I've been "about to do" for more than 3 days?
2. When I opened n8n / my bot code / TitanStudy today, was it because it was the most important task - or because it was the most comfortable one?
3. What excuse do I repeat most ("market's bad", "not ready yet", "they won't reply") - and have I ever actually tested it?
4. If a client said yes tomorrow, what would I wish I'd already done today?
5. Outside business: is there a person, a health habit or a goal where I'm stacking up "I never tried" stones?

**When this is the wrong tool:** don't use a regret audit to beat yourself up over rest, sleep or family time - those aren't wasted hours. Don't use it to push yourself into a *bad* risk (e.g. overriding your Polymarket bot's position-size limits because "I'll regret missing this one" - that's FOMO (fear of missing out), the opposite of this lesson). And if you keep dodging something because you truly don't know how to do it, the fix is learning or asking for help, not more willpower.

## 7. When you want to... stop looking back one day and wishing you'd tried
1. Every evening, set a timer for 5 minutes.
2. Write down the things you knew you should do today but didn't.
3. Next to each one, write *why*: scared, lazy-comfy, making excuses, or doubting yourself.
4. If you blamed someone or something else, rewrite it as what *you* didn't do.
5. Pick the single most important one and write exactly when you'll do it tomorrow - first thing.
6. Tomorrow morning, do that one thing before anything fun or easy.
7. Repeat every day. Once a week, read your notes and notice which excuse you use most.
8. Remember: losing after trying hurts for a bit. Never trying hurts much longer.
