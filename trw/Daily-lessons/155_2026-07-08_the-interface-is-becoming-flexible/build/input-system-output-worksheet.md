# Input → System → Output discovery worksheet

Use this **before** you build anything — for TitanStudy, your own bots, or a client on a discovery call.
Fill one copy per workflow. If you cannot answer a box, that is your next question to ask, not something to guess.

---

## 0. The problem (one sentence)
> "Right now, ________ happens, and it costs them ________ (time / money / missed customers)."

## 1. INPUT — where does the data come from?
Tick every source and write who sends it.

| Source | Used? | Who sends it | How often |
|---|---|---|---|
| Website form | ☐ | | |
| WhatsApp | ☐ | | |
| Instagram / Facebook DMs | ☐ | | |
| Email inbox | ☐ | | |
| CRM (HubSpot, GoHighLevel, Pipedrive…) | ☐ | | |
| Spreadsheet (Google Sheets / Excel) | ☐ | | |
| Payment system (Stripe, PayPal, Shopify) | ☐ | | |
| Phone calls / voicemail | ☐ | | |
| Other: ______ | ☐ | | |

## 2. ACCESS — how do we get our hands on it?
For each ticked source, circle the best available route (best first):

1. **Native n8n / Make / Zapier node** exists → use it
2. **Webhook** (the app pings a URL the moment something happens) → n8n Webhook node
3. **API** (documented way for programs to read/write) → n8n HTTP Request node
4. **Export / scheduled CSV** → n8n Schedule + read file / Sheets
5. **Email forwarding** (the app emails a notification) → n8n Gmail / IMAP trigger
6. **Custom backend** needed → quote it as extra work
7. **No clean access** → manual step or browser automation (last resort; flag the risk)

| Source | Route # | Notes (auth needed? rate limits? cost?) |
|---|---|---|
| | | |

## 3. SYSTEM — what has to happen to each item?
- Clean / standardise it? ☐
- **Qualify / score** it (is it worth acting on)? ☐ — rules: ______
- Enrich it (look up history, research the company)? ☐
- AI step (summarise, classify, draft a reply)? ☐ — prompt lives in: ______
- Store it (CRM / sheet / database)? ☐

## 4. APPROVAL — who has to say yes?
- Does any action involve money, a public reply, a refund, a booking, or a trade? ☐
- If yes, **who approves**, and **in which app do they already live**? ______
- What happens if nobody answers in X hours? ______

## 5. OUTPUT — where does the result go?
Pick the app the person **already checks daily**. Don't make them open a new dashboard.

| Output | To whom | Channel (WhatsApp / Telegram / email / Slack / CRM / calendar) | Urgent? |
|---|---|---|---|
| Notification | | | |
| CRM / sheet update | | | |
| Calendar task / booking | | | |
| Reply to customer | | | |
| Report / digest | | | |

## 6. Flexible interface check
- Can a new input channel be added **without rebuilding the middle**? ☐
- Could the owner **ask the system a question** ("is this lead worth calling?") from their phone? ☐
- Level reached: ☐ Basic (notify) ☐ Better (qualify + route + store) ☐ Best (owner can talk to it, it suggests next step)

## 7. Only now — tools
| Job | Tool chosen | Why |
|---|---|---|
| Glue / orchestration | n8n (flow.titanstudy.com) | |
| AI step | | |
| Storage | | |
| Notification | | |

## 8. Success measure
> "This worked if ________ goes from ____ to ____ within ____ weeks."
