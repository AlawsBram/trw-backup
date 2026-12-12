# HOW-TO - Turn a copyable "connect the apps" offer into a deep, measurable business system
Applying **When the Platform Becomes Your Competitor** to **your AI-Automation agency offer (client outreach and selling AI systems to businesses)**.

## 1. What problem this solves
**Are you facing this?** Your outreach says something like "I'll build you an AI automation that connects your Google Drive to ChatGPT and emails you a weekly report." Prospects reply "we can already do that in ChatGPT", or they ghost you, or they haggle you down to $100. Meanwhile ChatGPT Work and Claude keep shipping connectors, scheduled tasks and monitoring agents, so your pitch sounds like something they already have.

**This is the fix when** your offer is described by *tools* ("n8n + OpenAI + Gmail") and not by a *business result*, or when you can't say what number your system changes.

**This is NOT the fix when** a client really does just want a quick connector and will pay for it now. Take the money, it's fine. It also won't help a weak lead list or zero outreach volume. This lesson is about *what* you sell, not *how many people* you reach.

## 2. Before you start
All free. **No money, no API key, no server needed** for the thinking part.
- A doc or note app: Google Docs (https://docs.google.com) or Notion (https://www.notion.so).
- The two files in this lesson's `build/` folder:
  - `build/offer-depth-audit.md`, a scoring rubric that tells you how copyable your offer is.
  - `build/discovery-call-script.md`, the deep questions to ask a client, plus a before/after pitch template.
- Optional, to try the free-feature test yourself: a free ChatGPT account (https://chatgpt.com) or Claude account (https://claude.ai), so you can check whether the platform already does your offer.
- Optional, to actually build the deep version: your self-hosted n8n at https://flow.titanstudy.com (already running, so no new cost). If you call an AI model inside it, that needs an OpenAI (https://platform.openai.com) or Anthropic (https://console.anthropic.com) API key, which is paid per use.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes you run on your offer.

1. **Write your current offer in one sentence**, exactly the way you'd DM it. Example: "I build AI automations that connect your tools and send weekly reports."
2. **Run the platform test.** Open ChatGPT or Claude and ask: "Can you connect to my Google Drive, make a weekly summary report and email it to me every Monday?" If it can (or nearly can) with connectors or scheduled tasks, your sentence describes a **commodity** (something anyone can get cheaply).
3. **Score it** with `build/offer-depth-audit.md`. There are 7 depth questions and each scores 0-2. Under 7 out of 14 means the offer is mostly plumbing.
4. **Pick a niche and one painful process** in it. Look for something **slow** (hours every week), **expensive** (staff time, lost money) or **risky** (a mistake costs money or reputation). Examples: a clinic's weekly no-show report, an estate agent's lead follow-up, a gym's failed-payment chasing.
5. **Run the discovery questions** from `build/discovery-call-script.md` on that process. Use a real prospect if you can. If not, a friend's or family member's business works. Write down: the info needed, the urgency rules, who approves, what happens when data is missing, which department receives it, what happens after approval, and how success is measured.
6. **Design the system around the answers, not the tools.** For each answer, write what the system does. For example, "if the sales column is blank, hold the report and ping the manager". The tools come last.
7. **Put a number on it.** Before: X hours, Y errors per month, Z dollars lost. After: your target. A rough estimate is fine, but it must be a number.
8. **Rewrite your pitch** with the template in the script file: *problem → what it costs now → what the system does (rules, approvals, guardrails) → measurable result*. Delete the tool names from the first two sentences.
9. **Keep a "quick wins" line** for simple connector jobs. Price them low and treat them as a way in to the deeper work, not your main product.

## 4. Testing
Ask yourself these, and only count a clear **yes**:
- **"Could the client get this by clicking a few buttons in ChatGPT or Claude?"** If yes, you haven't gone deep enough yet.
- **"Does my pitch contain a before/after number?"** (e.g. "8 hours → 30 minutes")
- **"Does my system handle at least one exception and one approval step?"** (missing data, an urgent case, a manager sign-off)
- **"Could I explain the client's own rules back to them?"** If you couldn't describe how their business decides what's urgent, you only built plumbing.
- Re-score with the audit. Good means **10+ out of 14**.

## 5. How this exact example was applied
**The prospect:** a small dental clinic (a typical agency niche). The owner spends Monday mornings pulling numbers from the booking system's export into a Google Sheet and writing a report for the two partners.

**BEFORE, the copyable offer:**
> "I'll build an AI automation that reads your Google Sheet and emails you a weekly report."

n8n build: `Schedule Trigger` → `Google Sheets` (Get Rows) → `OpenAI` (Message a Model: "summarise this") → `Gmail` (Send). That's 4 nodes, and ChatGPT Work's scheduled task with a Drive connector does almost the same thing. The audit scores it **3/14**.

**Discovery answers (from the script):**
- *Info needed:* bookings, no-shows, cancellations under 24 hours, revenue per chair, unpaid invoices over 30 days.
- *Urgent when:* the no-show rate goes over 12% in a week, or an unpaid invoice is over £500.
- *Who approves:* the practice manager checks the report before the partners see it.
- *Missing info:* the booking export sometimes arrives without the revenue column. Last quarter a report showed £0 revenue and caused a panic.
- *Department:* partners get the summary. Reception gets a call list of no-show patients to rebook.
- *After approval:* the report goes to the partners, and the rebook list goes to the reception Google Sheet as tasks.
- *Measure:* manager time on reporting (now ~6 h/week), rebooked no-shows per week, and reports sent with errors (target 0).

**AFTER, the deep system** (built on your n8n at flow.titanstudy.com):
1. `Schedule Trigger` (Monday 07:00) → `Google Sheets` (Get Rows from the booking export).
2. `Code` node: checks every required column is present and non-empty, and calculates the no-show rate and overdue invoices.
3. `IF` node "Data complete?". If **false**, `Gmail` tells the manager "export missing revenue column, report held" and the flow **stops**. Incomplete reports never reach the partners.
4. If **true**, `OpenAI` (Message a Model) writes the summary with this prompt: *"You write the weekly report for a dental clinic's partners. Use ONLY these numbers: {{json}}. Start with a line URGENT: yes/no. Urgent means no-show rate above 12% or any unpaid invoice above £500. List those items first. Max 150 words, plain English, no guessing."*
5. `Gmail` → **Send and Wait for Response** (approval): the manager gets the draft with Approve/Decline buttons.
6. `IF` "Approved?" → `Gmail` sends to the partners. Then `Google Sheets` (Append Row) puts each no-show patient on the reception rebook sheet.
7. `Google Sheets` (Append Row) to a "metrics" tab: date, run time, approved yes/no, no-shows rebooked. This gives you the proof number for next month.

**The new pitch:**
> "Your manager spends about 6 hours every Monday building the partners' report, and last quarter a broken export sent them a £0 revenue figure. I'll set up a system that builds the report in minutes, holds it automatically if data is missing, flags no-show spikes and big unpaid invoices as urgent, needs the manager's one-click approval, and drops every no-show into reception's rebook list. Target: 6 hours → 30 minutes, zero wrong reports."

Audit score: **12/14**. ChatGPT can't copy this with a few clicks, because the clinic's rules, approval and rebooking flow live in the system you designed.

## 6. How YOU would apply it
- If ChatGPT or Claude added one more connector tomorrow, which of my current offers would die?
- For my last (or imagined) client, can I name their urgency rule, their approver, and what happens when data is missing?
- What's the before/after number in my portfolio piece? If there isn't one, how do I measure it?
- Does my outreach message mention a tool name before it mentions the prospect's problem?
- Which niche do I already understand from the inside (tutoring through TitanStudy, trading) where I could find the slow, expensive or risky process faster than a stranger could?

**When this is the wrong tool:** when the client honestly wants a simple connector, has a tiny budget, and the job takes you an hour. Do it, charge fairly, and don't force a "deep discovery" on them. It's also wrong when you have no prospects yet: you can't research a business that doesn't exist in your pipeline, so fix outreach volume first. And skip it for your own personal tools (your trading bot alerts, for example). There's no client to sell to there, so just use whatever is quickest, including built-in platform features.

## 7. When you want to... sell something a robot update can't replace
Step 1. Write down what you sell in one sentence.
Step 2. Ask ChatGPT if it can already do that for free. If it can, that offer is getting weaker.
Step 3. Pick one job a business does that is slow, costs money, or goes wrong a lot.
Step 4. Ask the owner how that job really works: what matters, what counts as an emergency, who checks it, what happens when something's missing, who gets it next, and how they'd know it's better.
Step 5. Build the fix around their answers, including what to do when things go wrong.
Step 6. Measure it before and after, like "6 hours became 30 minutes".
Step 7. Sell the result and the number, not the apps you used.
