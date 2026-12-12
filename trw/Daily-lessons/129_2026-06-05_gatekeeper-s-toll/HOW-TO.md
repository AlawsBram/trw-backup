# HOW-TO - Get client data access without a fight

Applying **Gatekeeper's Toll** to **your AI-Automation agency work (selling and building AI systems for businesses), running client workflows from your self-hosted n8n at flow.titanstudy.com**.

## 1. What problem this solves
**Are you facing this?** You pitched a business owner an AI automation - say, a weekly report that reads their customer database and writes a summary, or an AI that sorts their incoming leads. They said yes. Then you ask for database access and their IT person (or "the guy who set up our systems") goes quiet, or replies with "security concerns", or keeps asking for "more detail". Two weeks later you still have no data and the client is asking why nothing is built.

**This is the fix when:** the deal is agreed (or nearly), and the only thing blocking you is someone who controls the data and is nervous about letting an outsider in.

**This is NOT the fix when:** the client hasn't agreed to buy yet (that's a sales problem), the data simply doesn't exist, or the IT person is saying no because of a **real legal rule** (for example, medical or children's data that legally can't leave their building). In that case you change the design (run it on their machine, use anonymised data), not the pitch.

## 2. Before you start
All free, no API key, no money needed for this part:
- A notes app or Google Docs (https://docs.google.com) to write the **Data Access Request**.
- The ready-made kit in this lesson's `build/` folder: `data-access-request-template.md`, `gatekeeper-email-templates.md`, `gatekeeper-checklist.md`.
- Your n8n server's **public IP address** (the fixed internet address of the computer running flow.titanstudy.com). Find it by running `curl ifconfig.me` on that server, or in your VPS provider's dashboard. This is what IT will add to their **allow-list** (list of addresses allowed to connect).
- Optional reading so you can talk the talk: what SOC 2 is - https://en.wikipedia.org/wiki/System_and_Organization_Controls ; n8n's own security notes - https://docs.n8n.io/hosting/securing/overview/

## 3. Step-by-step
1. **Find the gatekeeper during the sale, not after.** On the sales call ask: "Who looks after your data and systems? Can they join our kickoff?" Write their name down.
2. **List exactly the data you need - and nothing more.** Which table/sheet, which columns, how often. Example: "orders table: date, product, amount, customer ID - no names, emails or payment details." Smaller ask = easier yes.
3. **Make it read-only.** Your design must only **read** their data. Anything your AI produces goes to a *new* place you own (a new Google Sheet, a new table), never back into their system.
4. **Ask for a sandbox, not the real thing.** Request a **read-only replica** or a small **mirror** (a copy of just the tables you need, refreshed nightly). Even a daily CSV dropped in a shared folder counts.
5. **Lock the door from your side too.** Offer: your one fixed server IP only (**static IP whitelisting**), a dedicated user account just for you that they can switch off any time, encrypted connection, and a log of every query you run.
6. **Write it up as one page.** Fill in `build/data-access-request-template.md`. It answers every "what if" before they ask.
7. **Promise zero work for them.** One task only: "create the read-only user (or the nightly export)". You monitor, fix and maintain everything else.
8. **Send it to the gatekeeper directly, politely, with the CEO in CC only if they were already in the thread.** Use the email in `build/gatekeeper-email-templates.md`. Offer a 15-minute call.
9. **If they stall, make the ask smaller, never louder.** Offer the next-safest option (CSV export instead of a live connection). Only bring the CEO in as "we need a decision on option A or B", never as a complaint.
10. **Once in, keep your promises visibly.** Send a short monthly note: "X queries run, all read-only, no issues." This is what makes you the trusted operator who keeps the retainer.

## 4. Testing
Ask yourself these, honestly:
- "If I were the IT person, could I find **one** technical reason to say no to this request?" If yes, fix that line.
- "Does my request ask them to do more than **one** task?" If yes, cut it down.
- "Could my automation **change or delete** anything in their system, even by accident?" The answer must be no.
- Real-world sign it worked: you get credentials or the first export **within a week**, and the IT person replies with practical questions ("what IP?") instead of objections ("compliance concerns").

## 5. How this exact example was applied
**Scenario:** you've sold a small recruitment agency a "Monday morning pipeline report": an AI reads last week's candidates and placements and emails the owner a 1-page summary with who to chase. Their data lives in a Microsoft SQL Server their part-time IT contractor, Dave, has run for years.

**Before (how it went wrong):**
> "Hi Dave, can you send me admin login details for the SQL server so I can connect my AI agent? It'll use agentic reasoning to analyse your data. Thanks!"

Dave replied: "We'll need to review this for security and compliance." Then silence for 10 days. The owner asked you what's happening.

**After (gatekeeper-proof):**
> "Hi Dave - I'm building the weekly pipeline report [owner] asked for. I'd like to make this zero risk and zero work for you. What I need: read-only access to 2 tables (`Candidates`: id, stage, updated_at; `Placements`: id, date, fee). No names, emails or phone numbers. Ideally a read-only replica or a nightly copy, so the live server is never touched. Connections will only come from one fixed IP (203.0.113.10), over an encrypted connection, using a dedicated login you can disable any time. My system never writes to your database - results go to a separate Google Sheet. I handle all monitoring and maintenance. The only thing I'd need from you is that read-only login. Happy to do a 15-min call - would Thursday work?"

Dave replied in a day asking which tables exactly, then created the login.

**The n8n workflow on flow.titanstudy.com that makes the promise true:**
- **Schedule Trigger** node - every Monday 07:00.
- **Microsoft SQL** node - credentials = Dave's read-only user; operation "Execute Query" with a plain `SELECT id, stage, updated_at FROM Candidates WHERE updated_at > DATEADD(day,-7,GETDATE())` (only SELECT - the user physically can't do anything else).
- **OpenAI** (or **AI Agent**) node - prompt: "You are a recruitment ops assistant. From these rows, list candidates stuck in the same stage for 5+ days and placements this week. Output: 3 bullet summary, then a 'chase today' list."
- **Google Sheets** node - append the summary to *your* sheet (never back to SQL).
- **Gmail** node - email the owner.
Every promise in the email maps to a real setting: read-only user, one SELECT query, fixed IP of your server, output to a separate sheet.

## 6. How YOU would apply it
- Who controls the data at my current or next client, and have I spoken to them **before** promising a delivery date?
- Is every database, CRM or Google Sheet connection in my n8n workflows using **read-only** credentials where possible? Which one isn't, and why?
- Can I write the one-page Data Access Request for my next offer right now, before the sales call, so it goes out the day they sign?
- What is the smallest possible version of my data ask - could a weekly CSV do the job instead of a live connection?
- Does my monthly retainer offer clearly say "I run, monitor and maintain this so your team doesn't have to"?

**When this is the wrong tool:** if the "gatekeeper" is blocking you for a real legal or contractual reason (health records, children's data, banking rules), don't try to talk around it - change the design or walk away. If there's no IT person at all (a one-person business that just shares a Google Sheet with you), skip the ceremony and just ask for view-only access. And never use the "he's scared of being replaced" idea as an excuse to be dismissive or go behind someone's back - if your approach makes the client's own staff feel attacked, you've lost even if you get the data.

## 7. When you want to... get someone to let your robot read their files
Steps:
1. Before you start building anything for a business, ask: "Who is in charge of your files and computers?" Meet that person early.
2. Write down the tiny list of things you need to read. Not everything - only what you need.
3. Promise you will only **look**, never change anything. Ask for a copy of the files instead of the originals if you can.
4. Tell them you'll only connect from one address, with a login they can switch off whenever they like.
5. Tell them they won't have to do any work except give you that login or copy. You'll look after everything.
6. Put all of that on one page and send it to them nicely. If they're unsure, ask for even less.
7. Don't complain to their boss. Make it so easy and safe that saying yes is the simplest thing for them to do.
