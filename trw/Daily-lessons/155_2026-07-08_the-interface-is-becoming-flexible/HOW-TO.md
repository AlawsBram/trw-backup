# HOW-TO - Turn a dead-end form into a workflow that reaches you anywhere
Applying "The interface is becoming flexible" to TitanStudy's trial-lesson sign-up form, run through your self-hosted n8n at flow.titanstudy.com.

## 1. What problem this solves
**Are you facing this?** A parent fills in the "book a free trial lesson" form on titanstudy.com. It lands as an email (or sits in a database) and you see it the next evening. By then they've booked another tutor. Or your AI tutor is stuck inside one chat box on the site, and the only way anything happens is if someone opens that page and types.

This lesson is the fix when **something comes in (a lead, a message, a payment, a signal) and something useful should happen next, somewhere other than where it arrived.** It gets you to stop thinking "chatbot" and start thinking "Input → System → Output" across the apps you and your customers already use.

It is **not** the fix when the real problem is the offer itself (nobody fills in the form at all), or when the task is a one-off you'll do once by hand. Plumbing doesn't help if there's no water.

## 2. Before you start
- **Your n8n** — already self-hosted at https://flow.titanstudy.com (free, open-source: https://n8n.io). No new server needed.
- **A Google account** for Google Sheets (free) — this is your mini CRM (customer database): https://sheets.google.com
- **Telegram** (free) and a bot from @BotFather — the fastest way to get alerts on your phone: https://core.telegram.org/bots#how-do-i-create-a-bot
- **Gmail** (free) for the "not urgent" leads.
- **Optional later:** WhatsApp Business Cloud API through Meta (https://developers.facebook.com/docs/whatsapp/cloud-api) — free tier, but needs a business number and verification.
- **Money:** £0. **AI API key:** not needed for the basic/better version (scoring uses simple rules). Only the "best" version (owner asks the bot questions) needs a Claude or OpenAI key.
- The files in `build/`: `input-system-output-worksheet.md` and `n8n/workflow.json`.

## 3. Step-by-step
This is an IDEA lesson, so the first steps are thinking passes; the last ones are the build.

1. **Write the problem in one sentence.** Open `build/input-system-output-worksheet.md`, section 0. TitanStudy: "Trial-lesson requests land in email and I reply a day late, so hot parents go elsewhere."
2. **Map every INPUT.** List where leads actually come from: the website form, Instagram DMs, WhatsApp, word-of-mouth emails. Don't skip the messy ones.
3. **Check ACCESS for each input.** Website form → you control it, so it can POST to an n8n **Webhook** (a URL that gets pinged instantly). Gmail → n8n Gmail Trigger. Instagram DMs → Meta API, harder; mark as "later". Write the route number from the worksheet next to each.
4. **Decide what the SYSTEM does.** For TitanStudy: clean the fields, **score** the lead (exam soon? phone given? decent budget?), store it, decide urgent vs not.
5. **Decide APPROVAL.** Who says yes before anything goes to the parent? You. So the system notifies you; it does not auto-book anyone yet.
6. **Pick OUTPUTS in apps you already check.** You live on your phone → Telegram ping for hot leads. Email for the rest. Google Sheet as the record. The parent gets an instant "thanks, we'll be in touch" on the website.
7. **Only now pick tools.** n8n for the glue, Google Sheets, Telegram, Gmail. Notice you chose them last.
8. **Import the build.** In n8n: Workflows → Import from File → `build/n8n/workflow.json`.
9. **Connect credentials.** Set up Google Sheets, Telegram and Gmail credentials, paste your Sheet ID, Telegram chat ID and email address (full details in `build/README.md`).
10. **Make the sheet.** A tab called `Leads` with the header row listed in `build/README.md`.
11. **Test with fake leads** (section 4), then point the real form at the production webhook URL and switch the workflow to **Active**.
12. **Add another input without touching the middle.** E.g. a Gmail Trigger for "trial lesson" emails feeding the same `Score lead` node. That's the "flexible interface" proof.

## 4. Testing
**Build test.** Click *Test workflow* in n8n, then run the `curl` command in `build/README.md`. Good output:
- curl prints `{"ok":true,"message":"Thanks Sarah K! A TitanStudy tutor will be in touch within 24 hours."}`
- a new row in `Leads` with `score 100`, `tier hot` and a readable `reasons` column
- your phone buzzes with `🔥 HOT lead (100/100): Sarah K - GCSE Maths / Year 11 ...`

Then send a lead with only an email. Good output: a `cold` row and an email, **no** phone ping. You can also run `node build/score.js` to check the scoring alone.

**Idea test.** Ask yourself: *"If the parent had messaged on WhatsApp instead of the form, would I only need to add a new input, or would I have to rebuild everything?"* If it's "only a new input", you've got it. Second check: *"Could I explain where the data comes from, how I access it, who approves, and where it ends up, without naming a single tool?"*

## 5. How this exact example was applied
**Before (basic level from the lesson):** TitanStudy form → email to inbox. No scoring, no record, no urgency. A Year 11 parent with GCSE Maths in 30 days looks exactly the same as someone who typed "maths?".

**After (better level), `build/n8n/workflow.json`:**
1. **Webhook** node `TitanStudy trial form (Webhook)` — POST `/webhook/titanstudy-trial-lead`, response handled later.
2. **Code** node `Score lead` — rules: +20 phone, +20 exam-year (GCSE/A-level/Year 10-13/IB), +30 exam within 60 days (+10 within 6 months), +20 budget ≥ £30/h, +10 real message, −50 no valid email. Score ≥60 = hot, ≥30 = warm, else cold. Builds a one-line `summary`.
3. Three branches run at once from `Score lead`:
   - **Respond to Webhook** `Reply to website` — instant thank-you JSON to the form.
   - **Google Sheets** `Add to Leads sheet (mini CRM)` — append, auto-mapped columns.
   - **IF** `Hot lead?` (`$json.tier` equals `hot`) → **Telegram** `Ping owner on phone` with the summary and "Call them now: <phone>"; otherwise → **Gmail** `Email owner (not urgent)`.

Example run: Sarah K, Year 11, GCSE Maths, exam 2027-01-11, £35/h, phone given → `HOT (100/100)` → Telegram ping in seconds. Same form, now reaching three interfaces (website, phone, sheet) through one workflow.

**Next (best level):** a second workflow with **Telegram Trigger → AI Agent** (Claude model) + **Google Sheets tool** reading `Leads`, so you can text "is Sarah worth calling?" and get a summary and suggested next step. Same data, one more interface.

## 6. How YOU would apply it
1. Which of my projects is still "just a chat box" (the TitanStudy AI tutor, a trading-bot Discord command) that should actually *do* something when an input arrives?
2. For my Polymarket bot: where do signals come from, how do I access them (API, websocket), what needs my approval before money moves, and is the alert going to an app I actually look at?
3. For a client call this week: can I answer the five questions (problem, source, next step, approver, destination) before I mention n8n or AI at all?
4. If my customer switched from email to WhatsApp tomorrow, how many nodes would I have to change?
5. Which of my workflows is stuck at "notify" and could move up to "qualify and route" or "let me ask it questions"?

**When this is the wrong tool: if the business has no steady flow of inputs (a handful of leads a month), a person reading the email is cheaper than any workflow. Don't spread one process across WhatsApp, email and a CRM just to look impressive: every extra interface is another login, another thing that can break, and another place for private data (students' names, parents' numbers) to leak. And never let a multi-step agent take money or reputation actions (bookings, refunds, trades, public replies) without a human approval step.**

## 7. When you want to... make sure new customers reach you fast, wherever you are
Step 1. Write down the one thing that goes wrong now (e.g. "I answer new parents too late").
Step 2. List every place customers contact you from.
Step 3. For each place, find out if a program can be told automatically when something new arrives.
Step 4. Decide the rules for "this one is urgent" and "this one can wait".
Step 5. Decide who must say yes before anything is sent back to the customer.
Step 6. Send urgent ones to the app on your phone you always check, and the rest to email. Keep a list of all of them in one spreadsheet.
Step 7. Only now choose the software. For TitanStudy that's n8n, a Google Sheet, Telegram and Gmail, already set up in the `build` folder.
Step 8. Send yourself a fake customer and check your phone buzzes. If it does, switch it on.
