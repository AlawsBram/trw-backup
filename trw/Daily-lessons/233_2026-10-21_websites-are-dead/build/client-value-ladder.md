# Client Value Ladder - the website is the door, not the house
Fill one of these per client. The lesson's point: whoever built the first thing already understands the business, so they get the next jobs.

Client: ____________  Niche: ________  Started with: ________

| Step | What it is (plain English) | The problem it solves | Typical tools | Notes / when to offer |
|---|---|---|---|---|
| 1. Website / landing page | A fast page with one clear action (book, call, quote) | No presence, weak site, not converting, not visible | Any builder or hand-coded, Google Business Profile | Entry point. Offer at first contact. |
| 2. Lead capture + instant reply | Every form/enquiry gets an automatic reply in seconds | Leads go cold while the owner is busy | n8n: Webhook → Gmail / WhatsApp → Telegram alert | Offer at handover of step 1. |
| 3. Simple CRM (customer relationship manager) | One list of every lead and customer and their status | "I forget who I said I'd call back" | n8n → Google Sheets / Airtable / HubSpot free | 2-4 weeks after step 2. |
| 4. Lead qualification | Automatically sorts serious buyers from price-shoppers | Owner wastes time on people who never buy | n8n + AI node (OpenAI / Anthropic) tagging each enquiry | When enquiry volume is high. |
| 5. Follow-up and reminders | Automatic reminders, review requests, "we haven't seen you in a while" messages | No-shows, few reviews, lost repeat customers | n8n Schedule Trigger + Gmail/SMS | After 1-2 months of steady leads. |
| 6. Custom web app / internal tool | A tool built for how *their* business runs (booking logic, quotes, dashboards) | Spreadsheets and paper slowing the team down | Custom build | When you deeply know the operations. |

## Questions to fill for this client
- Which step are they on now? ______
- What's the next step's problem - have I seen evidence of it? ______
- When will I mention it (date)? ______
- What result/number will I promise? ______

## Example: driving school
1. Fast site with "Book a lesson" button → 2. instant email reply with prices and free slots + Telegram alert to instructor → 3. Google Sheet of all students → 4. AI tags enquiries "ready to book" vs "price only" → 5. lesson reminders the night before, review request after the test.
