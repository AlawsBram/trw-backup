# HOW-TO - Audit your AI outreach system instead of trusting it blindly
Applying "Oh The System Is Not Fully Automated, It Fails" to the student's AI-Automation agency outreach system (the website-screenshot -> AI friction -> cold message pipeline, running on their self-hosted n8n at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You run the campus AI Outreach system: it grabs a list of local businesses, screenshots each website, asks the AI "what friction does this site have?", and drops that into a cold email or DM. Then you read a few outputs and go "...what?" The AI says a dentist has "no clear checkout flow", or complains about a pop-up that is actually just the cookie banner, or describes a page that obviously never loaded. You start wondering if the whole system is broken, or you send them anyway and get zero replies (or a reply saying "what are you talking about?").

**This IS the fix when:** the system mostly works but some outputs are wrong, and you need a simple routine to catch the bad ones before they reach a business owner, and to understand why they went wrong.

**This is NOT the fix when:** every single output is garbage (then something is genuinely broken - a wrong API key, a dead screenshot service, a broken prompt - debug the workflow itself), or when you have no list of prospects yet (go build the list first).

## 2. Before you start
- **Your existing outreach workflow** in n8n (your self-hosted instance at flow.titanstudy.com). Docs: https://docs.n8n.io
- **A Google Sheet** (or Airtable) where each lead's website, screenshot link and AI friction text land - free: https://sheets.google.com
- **A normal web browser** to open the sites yourself. That's the "manual" part.
- **The checklist and the n8n check workflow in this lesson's `build/` folder** (`build/outreach-audit-checklist.md` and `build/n8n/workflow.json`).
- **Money / keys:** the audit itself needs **no money, no new API key and no new server**. It reuses whatever screenshot service and AI key (e.g. OpenAI) your outreach system already uses.

## 3. Step-by-step
1. **Learn the job by hand first (the "understand it manually" pass).** Pick 3 real businesses from your list. Open each website yourself on your phone AND laptop. Try to book / buy / contact them like a customer. Write down the 1-2 real friction points you find (e.g. "no prices shown", "booking needs a phone call", "contact form has 9 fields"). Time it. Now you know what a good answer looks like.
2. **Run the system on those same 3 sites** and compare its friction to yours. Where it differs, ask: was it a bad screenshot (input) or a bad AI answer (output)?
3. **Add a "needs review" column** to your leads sheet. Every new lead starts as `needs review`, not `ready to send`.
4. **Add the automatic red-flag check** (import `build/n8n/workflow.json`, then copy its "Friction sanity check" Code node and IF node into your real workflow right after the AI step). It flags leads whose screenshot is tiny/blank, whose page text says "access denied" / "enable JavaScript" / "checking your browser", or whose friction text is vague or mentions things like "checkout" for a business that doesn't sell online.
5. **Audit the flagged ones by hand, every time.** Open the site, fix or rewrite the friction yourself in 1-2 minutes, or mark the lead `skip`.
6. **Spot-check the "clean" ones too, while the system is new.** For your first ~50 leads, check all of them. Then check 1 in 5. Then 1 in 10 once you trust it. Use the checklist in `build/outreach-audit-checklist.md`.
7. **Log the reason for each failure** in a `fail_reason` column (blocked, cookie banner, didn't load, AI made it up, wrong industry). This is your future upgrade list.
8. **Do NOT build fixes yet.** No paid scraping service, no retry loops, no second AI judge - until you have paying clients. Send the outreach, book calls, make money. Come back to the `fail_reason` log when the business is stable.

## 4. Testing
- **Question to ask yourself:** "If a business owner replied 'what are you talking about?', could I open their site and explain in one sentence exactly what I meant - and was it true?" If yes for every message you sent today, you did it right.
- **Second check:** "For every lead I skipped or rewrote, do I know whether it was a bad input or a bad AI answer?" If you can't say, you haven't understood it manually yet.
- **Number check:** after a week, your `fail_reason` column should show a pattern (e.g. "70% of failures are cookie banners"). A pattern means you're auditing properly. No failures logged at all usually means you're not looking.
- **For the n8n check:** import the workflow, click "Test workflow". The sample lead with the blocked page should come out of the **true** ("needs manual review") branch with a list of reasons; the clean sample should come out of the **false** branch.

## 5. How this exact example was applied
**Project:** the student's agency outreach pipeline on n8n (flow.titanstudy.com), targeting local businesses (e.g. dentists, gyms, driving instructors).

**Before (fully trusted):**
`Google Sheets (Get rows: new leads)` -> `HTTP Request (screenshot API, returns image URL + page text)` -> `OpenAI (Message a model: "Look at this website screenshot and list the 2 biggest friction points for a customer")` -> `Google Sheets (Update row: friction)` -> `Gmail (Send)`.

A real-looking bad case: a gym's site was behind Cloudflare, so the screenshot was the grey "Checking your browser..." page. The AI wrote: *"The website appears to have no content, navigation or call-to-action, making it impossible for visitors to sign up."* That email went out. To the gym owner, whose site is actually fine, it reads as spam from someone who never looked.

**After (audited):**
`Google Sheets (Get rows)` -> `HTTP Request (screenshot)` -> `OpenAI` with a stricter prompt ->
**`Code` node "Friction sanity check"** -> **`IF` node "needs_review is true?"**
- **true** -> `Google Sheets (Update row: status = "needs review", review_reasons = ...)` - no email sent. The student opens the site by hand, writes the real friction, sets status to `ready`.
- **false** -> `Google Sheets (Update row: status = "ready")` -> a separate daily send run picks up only `ready` rows.

The stricter prompt added to the OpenAI node:
```
You are checking a small business website screenshot for customer friction.
If the screenshot is blank, a cookie/consent banner, an error, a login wall,
or a "checking your browser" / "access denied" page, reply with exactly:
UNREADABLE: <one-line reason>
Otherwise list at most 2 friction points. Each must name a specific thing
visible in the screenshot (a button, a form, a missing price, a phone-only
booking). Never invent features. Business type: {{ $json.industry }}.
```
The Code node then flags anything starting with `UNREADABLE`, any screenshot under 30 KB, any page text containing block phrases, and vague phrases like "improve user experience". On the gym case, the status becomes `needs review` with reason `blocked page: "checking your browser"`; the student opens the gym site, finds the real friction ("class timetable is a PDF that doesn't open on mobile") and sends that instead.

## 6. How YOU would apply it
- Could I do every step of my outreach system **by hand** right now - find a lead, spot real friction, write the message? Which step couldn't I?
- In my last 20 outputs, how many would I be **embarrassed** to send if the business owner read them out loud to me?
- When an output was wrong, did I find out **why** (bad screenshot vs bad AI), or did I just delete it and move on?
- Am I spending this week **building a "perfect" system** when I should be sending messages and booking calls?
- What is my **current spot-check rate**, and have I earned the right to lower it?

**When this is the wrong tool: if the whole system is failing (every output broken, errors in n8n executions), manual auditing just hides a real bug - fix the workflow first. And once you have stable income and a clear `fail_reason` pattern, endless hand-checking is also wrong: that is the moment to invest in the fallback scraper or the automatic validation the lesson says to postpone. Finally, for low-stakes stuff where a mistake costs nothing (e.g. an internal summary only you read), don't waste time auditing every item.**

## 7. When you want to... use a robot helper without it embarrassing you
1. Step 1: Do the job yourself a few times first, so you know what a good result looks like.
2. Step 2: Let the robot do it, and compare its answers to yours.
3. Step 3: Before anything the robot made goes to a real person, have a quick look at it.
4. Step 4: If an answer looks weird, go look at the real thing yourself and fix it.
5. Step 5: Write down why it went wrong, in a few words.
6. Step 6: Check every result at the start, then fewer and fewer as you learn to trust it.
7. Step 7: Don't spend your time making the robot perfect yet. Use it to earn money first. Fix the robot later, using your notes of what went wrong.
