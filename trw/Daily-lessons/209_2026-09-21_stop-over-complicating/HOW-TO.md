# HOW-TO - Decide whether to push through a wall or genuinely change course

Applying **Stop over complicating** to **your AI-Automation agency outreach (lead-gen and selling AI systems to businesses, with lead-gen workflows on your self-hosted n8n at flow.titanstudy.com)**.

## 1. What problem this solves
**Are you facing this?** You picked a niche (say dentists), built a lead list, sent some outreach emails or DMs, and got silence. Now you're thinking: "Maybe dentists are the wrong niche. Maybe I should offer chatbots instead of booking automations. Maybe I should do real estate agents. Maybe I should learn AI agents properly first." You've maybe already restarted once or twice. Each restart means a new lead list, a new prototype, new messages, and you're back at zero, so you never reach the point where you'd actually get a client.

**This is the fix when** you keep changing niche, offer or plan after only a small amount of real effort, and you can't point to numbers that prove the old plan failed.

**This is NOT the fix when** something real has changed outside you: you lost the hours you had (exams, a new job), the platform you depended on banned you, or you've done serious, tracked volume (hundreds of messages, several improved versions) and the numbers really are flat. Then you *should* reassess. The lesson itself says "sometimes those thoughts are valid". This guide is about telling which kind you have.

## 2. Before you start
- **A notebook or a Google Sheet** (free: https://sheets.google.com). This becomes your "wall log" (a list of every wall you hit and what you decided).
- **The Push-or-Pivot checker** in this lesson's `build/` folder:
  - `build/push-or-pivot.html` - open it in any browser (double-click it). Works offline, saves your answers in the browser only.
  - `build/wall-log-checklist.md` - the same test on paper, plus a weekly review template.
- **Your own outreach numbers.** If you send outreach from n8n (https://docs.n8n.io), your Google Sheets node or execution log already has them. If you send by hand, count them from your Sent folder.

No money, no API key (a secret password a program uses to access a service), no server needed.

## 3. Step-by-step
1. **Name the wall in one sentence.** Not "it's not working". Something specific: "I sent 40 cold emails to dentists and got 0 replies."
2. **Write the thought your brain is offering.** E.g. "Switch to real estate agents." Write it down rather than acting on it.
3. **Count your real attempts.** How many messages, calls, prototypes or versions did you actually do on this plan? How many days did you work on it? Be exact. Use your sheet or the n8n Executions list.
4. **Check the "known-but-undone" step.** Is there a step you already know you should be doing but haven't (follow-ups, a better subject line, booking a call, recording a demo video)? If yes, that's your wall, not the niche.
5. **Run the "same wall?" test.** Ask: if I switch, will I hit this exact same wall again? Low replies in niche A almost always means low replies in niche B, because the weak part is the message, not the dentists.
6. **Evidence or feeling?** Is the reason from your own numbers, or from a mood, a bad day, or a video where someone else made money in another niche?
7. **Decide with the checker.** Fill in `push-or-pivot.html` (or the paper checklist). It gives one of these answers: **FIX THE STEP, THEN RE-TEST** (do the avoided step or change one variable), **PUSH** (right steps, just not enough volume or time yet; keep going), **REASSESS FOR REAL** (you have evidence; make a deliberate change and own it), or **REASSESS YOUR PLAN** (your life changed; adjust hours and targets first).
8. **If PUSH: pick the one next uncomfortable action** and put a number and a date on it: "Send 60 more emails with the new subject line by Friday, track replies."
9. **Log it.** Add the wall, your decision and your next action as a row in your wall log.
10. **Run the loop weekly:** look at where you are → do what you have to do → learn from what happens → reassess → adapt → repeat. Don't reopen the "should I change niche" question until your planned test is finished.

## 4. Testing
Ask yourself these after you decide:
- "**Could I show a friend the numbers** that justify this decision?" If you're pivoting and the answer is no, you're probably escaping.
- "**Did I do the uncomfortable thing this week, or did I plan, research or rebuild instead?**" Planning feels productive but isn't the step.
- "**Is my next action specific** (number + date), or vague like 'improve outreach'?"
- After 2 to 4 weeks: look at your wall log. **Good result:** the same plan, several walls logged and *solved*, and numbers moving (even slowly). **Bad result:** three different niches in the "plan" column.

## 5. How this exact example was applied
This is a worked example of how it plays out on your agency outreach. The numbers are illustrative, not a record of your real results; plug in your own.

**Before (over-complicating):**
- Niche: local dental clinics. Offer: an AI system that answers missed calls and books appointments.
- Lead-gen workflow on flow.titanstudy.com: **Schedule Trigger** → **HTTP Request** (calls an Apify Google Maps scraper, a ready-made tool that collects business names, websites and emails from Google Maps) → **Google Sheets** (Append Row) → **Gmail** (Send Message).
- Sent **40 emails in 6 days**, got **0 replies**.
- The thought: "Dentists don't reply. Real estate agents are more online. I'll rebuild everything for real estate and switch the offer to an AI listing-description writer."
- Planned work: new scraper search, new sheet, new prototype, new emails. About 2 weeks of rebuilding, and back to 0 sent.

**Running the method:**
1. Wall: "40 emails, 0 replies."
2. Attempts: 40 emails is a very small test. One message version, no follow-ups.
3. Known-but-undone step: no follow-up emails were ever sent; subject line was "AI automation for your business" (generic); the email was 9 sentences long with no single clear offer.
4. Same wall? Yes. A generic, long email gets ignored by real estate agents too.
5. Evidence or feeling? Feeling. Nothing in the numbers says "dentists" is the problem.
6. Checker verdict: **FIX THE STEP, THEN RE-TEST.**

**After (simple):**
- Same niche, same offer, same n8n workflow. Only one thing changed: the email, inside the **Gmail** node.
  - Subject: `Missed calls at {{ $json.businessName }}?` (n8n pulls in each clinic's name).
  - Body cut to 4 lines: one observation, the one offer ("an assistant that texts back anyone who calls when you're closed and books them in"), one tiny ask ("Can I send a 60-second video showing it on your clinic's number?").
- Added a **Wait** node (3 days) → **Gmail** follow-up for anyone not marked "replied" in the sheet.
- Added a `replied` column in Google Sheets so the numbers are real.
- Next action written down: "Send 60 more with the new version by Sunday, then compare reply rate."
- Total extra work: one evening, not two weeks. And you finally learn *something real* about the message, instead of restarting.

## 6. How YOU would apply it
1. How many times have I changed niche, offer or goal since I started, and **what numbers** did each change come from?
2. What is the **one step I already know I should be doing** and keep finding reasons not to do?
3. If I switched today, **would I hit the exact same wall** in the new plan?
4. Am I building an "advanced system" (an AI agent, a fancy dashboard) **before anyone has asked for it**?
5. Does my explanation for being stuck start with "the market / the course / the niche", or with "I"?

**When this is the wrong tool: if you have real, tracked evidence (for example 200+ messages over several improved versions with no replies, or 10 calls where every business said they don't have this problem), or your actual circumstances changed (you lost your free hours, a platform shut you out), then "push through" becomes stubbornness. Make a deliberate change, write down why, own the decision, and then commit to the new path with the same rule. Also don't use this to guilt yourself into burnout: the lesson explicitly says don't cram your life into two weeks. Push means steady, not frantic.**

## 7. When you want to... stop quitting every time things get hard
Step 1. Write down what's stuck in one sentence, like "nobody answered my 40 emails".
Step 2. Write down what your brain wants to do instead, like "try a different type of customer".
Step 3. Count how many real tries you made. If it's small, you haven't really tested it yet.
Step 4. Ask: "If I switch, will the same thing happen again?" Usually yes.
Step 5. Find the one thing you know you should do but have been avoiding, and change just that.
Step 6. Give yourself a small, clear target with a date ("60 more emails by Sunday").
Step 7. When the date comes, look at the results, learn from them, adjust one thing, and go again.
Step 8. Only change your whole plan when you have real numbers proving it doesn't work, or your life really changed. Then do it on purpose, and stick with the new plan.
