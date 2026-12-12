# System Breakdown - "I've never built that" → "I've built most of that"

Use when a client (or your own idea) asks for a system you haven't built before: CRM, booking system, client portal, dashboard, internal tool...

Requested system: ______________________   For (business): ______________________
What it must achieve in one sentence (the outcome, not the features): ______________________

## 1. Split into components (5-8)

| # | Component | Status (Known / Similar / New) | Where I've done it before | If New: exact research question |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 | | | | |

Most systems are made of the same few parts. Check you've considered each:
- [ ] Who logs in, and what can each person see? (users/roles)
- [ ] What information is stored? (data tables)
- [ ] How does information get in? (forms, imports, webhooks)
- [ ] What happens automatically? (triggers, schedules, AI steps)
- [ ] What other services must it talk to? (email, calendar, payments, APIs)
- [ ] What does the owner look at? (dashboard, reports)

## 2. Score
- Known: ___  Similar: ___  New: ___
- If New is less than half → you can take this on. Research the New items first, before quoting.
- If New is half or more → either quote a paid discovery/prototype phase, or pick a smaller first version.

## 3. Research list (only the New items)
1. 
2. 
3. 

## 4. Price check
- Simple brochure website: a few hundred.
- Website + forms/booking/AI/automation: four figures is normal.
- Custom system that runs part of their business: priced on the value it creates (hours saved, leads not lost), not on your hours.
My quote: ______  Why it's worth it to them: ______________________

## 5. Worked example: Lead & student CRM for a tutoring centre
| Component | Status | Done before in |
|---|---|---|
| Staff login + dashboard | Known | TitanStudy accounts |
| Leads/students table with stages | Similar | TitanStudy quiz results per user |
| Enquiry form → auto-reply | Known | n8n Webhook → Send Email |
| AI summary of each enquiry | Known | TitanStudy AI tutor prompt pattern |
| 3-day no-contact reminder | Similar | n8n Schedule Trigger → IF → email |
| Payment status from Stripe | New | Research: "Receive Stripe webhooks in n8n and update a record" |
Score: Known 3, Similar 2, New 1 → take it on.
