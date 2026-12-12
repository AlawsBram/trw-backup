# HOW-TO - Audit your outreach pipeline and find the one broken step

Applying "If You're Not Making Money" to your AI-Automation agency client outreach (lead-gen, outreach and selling AI systems to businesses).

## 1. What problem this solves
**Are you facing this?** You've been in the AI-Automation campus for a few months. You've built things in n8n, you've sent some DMs and emails to businesses, maybe had one or two calls - but no one has paid you yet. You've started thinking "maybe this niche is dead", "maybe I need a better course", "maybe I'm not cut out for sales", and you're tempted to rebuild your offer, your website and your niche all at once.

This lesson is the fix when **you don't actually know where your pipeline is breaking**. It turns a vague feeling ("nothing works") into one specific problem ("my reply rate is 1%", or "I never follow up").

It is **not** the fix when:
- you have almost no reps yet (e.g. under ~50 contacts). There's nothing to audit - the fix is simply to do more outreach first.
- you already know the exact weak step from real numbers. Then skip the audit and go straight to fixing that step.
- the problem is outside the pipeline (no time at all to work, a legal or account ban, etc.).

## 2. Before you start
- **Free:** no money, no API key, no server needed.
- **A place to count** - any one of:
  - Google Sheets (free with a Google account): https://sheets.google.com
  - or the CSV template in this folder: `build/pipeline-audit-log.csv` (opens in Sheets, Excel or LibreOffice: https://www.libreoffice.org)
- **The diagnosis tool in this folder:** `build/index.html` - open it in any web browser (double-click it). It works offline and runs entirely on your computer.
- **Your own records:** sent-messages folder in Gmail, Instagram/LinkedIn DM history, your CRM (customer list) or lead sheet, your calendar, your n8n workflows list at flow.titanstudy.com (to count prototypes).
- **The TRW AI-Automation chat**, to post your numbers and ask the captains/professors for feedback.
- **The checklist:** `build/pipeline-audit-checklist.md`.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes plus counting.

1. **Pick your audit window.** Use the period you've been "stuck" - for example the last 30 days, or since you joined.
2. **Count the calendar days vs execution days.** Write down how many days passed, then go through your calendar/messages and count the days you actually did outreach, follow-ups or client-facing building. Example: 120 days passed, 14 were real execution days.
3. **Count every stage honestly** (from records, not memory):
   - Leads found (businesses on your list)
   - People contacted (first message actually sent)
   - Follow-ups sent (2nd, 3rd... messages)
   - Replies (any answer, even "no")
   - Real conversations (a back-and-forth or call about their problem)
   - Prototypes / demos built for a specific prospect
   - Proposals or prices sent
   - Paid clients
4. **Put the numbers into `build/index.html`.** It calculates each conversion rate (what % of people moved from one step to the next) and highlights the weakest step.
5. **Find the cliff.** Look for the step where the number drops hardest. That is your one problem. Use this map:
   - Lots contacted, almost no replies → **targeting, offer or message**.
   - Replies, but few real conversations → **how you respond / how you turn interest into a call**.
   - Conversations, but no follow-ups → **follow-up habit**.
   - Conversations, no prototypes or proposals → **you don't move people to the next step**.
   - Proposals, no paid → **price, trust or closing**.
6. **Write down what you struggled with.** The lesson asks for this too: which system or automation gave you trouble, what you kept rebuilding, which tools you researched instead of using.
7. **Do the emotion check.** Write the feeling ("nobody wants this") next to the number ("I contacted 42 people"). Notice whether the number really supports the feeling.
8. **Ban big decisions for now.** Do not change niche, business model or course until you've worked on the weak step for at least one or two weeks.
9. **Get feedback on the specifics.** Post in the campus chat: your numbers, the step you think is weak, and one real example (e.g. your exact outreach message). Ask "where does my process stop?"
10. **Fix only that step, then re-count.** Pick one change (e.g. a new opening line, a follow-up schedule), do another batch of reps, then run the audit again.

## 4. Testing
Ask yourself:
- **"Can I say, in one sentence with a number in it, where my pipeline stops?"** Good: "I've contacted 180 dental clinics, got 3 replies (1.7%), so my problem is the message or the targeting." Bad: "I've been at this for months and nothing works."
- **"Is my next action about ONE step, not everything?"** If your plan includes changing niche, offer, website and tools at once, you haven't done the audit properly.
- **"Did someone else look at my numbers?"** If not, you haven't finished step 9.
- After your fix batch: **did the rate at the weak step go up?** If yes, move to the next weakest step. If no, try a different change to the same step.

## 5. How this exact example was applied
*The numbers below are an illustrative worked case for your agency outreach. Replace them with your real counts.*

**Setting:** you're selling an AI system to local tutoring centres (a niche you know because of TitanStudy): an n8n workflow that answers parent enquiries and books trial lessons automatically. You've been in the campus for ~4 months.

**Before (the feeling):**
"4 months, no money. Tutoring centres don't want AI. Maybe I should switch to real estate agents and rebuild everything."

**The audit (real counts from Gmail sent folder + Instagram DMs + lead sheet + flow.titanstudy.com):**

| Stage | Count | Rate from previous step |
|---|---|---|
| Calendar days passed | 120 | - |
| Days with real outreach | 16 | 13% of the time |
| Leads found | 260 | - |
| Contacted | 210 | 81% |
| Follow-ups sent | 190 | 0.9 per contact |
| Replies | 19 | 9.0% |
| Real conversations | 9 | 47% of replies |
| Prototypes/demos built for a prospect | 1 | 11% of conversations |
| Proposals sent | 0 | 0% |
| Paid | 0 | - |

**What the numbers say:**
- The reply rate (9%) is not bad. Targeting and offer are roughly OK - tutoring centres DO reply. So switching niche would throw away something that's working.
- Only 16 real execution days out of 120. "Four months" was really about two weeks of work.
- Follow-ups: 190 for 210 people - a bit under one each. Not perfect, but not the cliff.
- 9 real conversations but only 1 demo and 0 proposals. **This is the cliff.** Conversations happen, then nothing moves them forward.

**After (the fix, one step only).** Putting these numbers into `build/index.html` (press "Load example") flags "Demos or proposals / conversations" at 11.1% as the weakest step - the same answer:
1. After every real conversation, build a 20-minute demo in n8n using a copy of the same workflow: `Webhook` node (fake enquiry form) → `OpenAI` or `Basic LLM Chain` node with a prompt like *"You are the front desk of {Centre name}. Answer this parent's question using these facts: {prices, subjects, times}. Always offer a free trial lesson and ask for a preferred day."* → `Google Calendar` node (create a trial booking) → `Gmail` node (confirmation email). Record a 60-second Loom video of it handling a fake parent question with their centre's name.
2. Send the demo within 48 hours, with a clear next step: "Want me to set this up for you for a 2-week trial?"
3. Post the table above in the campus chat and ask: "My cliff seems to be conversation → demo/proposal. Does that match what you see?"
4. Re-count after 2 weeks. Goal: 5+ demos sent, 3+ proposals.

The niche, the course and the business model stayed exactly the same.

## 6. How YOU would apply it
1. If I had to write down my numbers for each stage right now, could I - or have I not been tracking at all?
2. How many of my days in the campus were actual execution days, and how many were learning, rebuilding or researching tools?
3. Where is the biggest drop between two stages in my pipeline - and am I working on that step, or on something easier?
4. Which big decision am I tempted to make right now (new niche, new offer, new tool), and do my numbers actually support it?
5. Who in the chat have I shown my real numbers to this week?

**When this is the wrong tool: if you've done fewer than about 50 real outreach attempts, an audit just tells you "you haven't done enough reps" - skip the spreadsheet and go do outreach. It's also wrong when the problem isn't your pipeline at all (no time to work, a banned account, a missing skill to build what you're selling), and it's wrong as a way to procrastinate: if you're spending a whole day perfecting the audit sheet instead of sending messages, stop and send messages.**

## 7. When you want to... figure out why nobody is paying you yet
Step 1. Stop guessing. Don't quit or change anything today.
Step 2. Count the days you really worked on finding clients, not the days that passed.
Step 3. Count how many businesses you found, how many you messaged, how many you messaged again, how many answered, how many you properly talked to, how many demos you made, how many prices you sent, and how many paid.
Step 4. Look for the spot where the numbers suddenly get tiny. That's where it's broken.
Step 5. If almost nobody answers, change who you message or what you say. If people answer but nothing happens, work on what you say next. If you never message people a second time, start doing that.
Step 6. Show your numbers to someone more experienced and ask "where does it stop?"
Step 7. Fix only that one spot, do another batch, and count again.
