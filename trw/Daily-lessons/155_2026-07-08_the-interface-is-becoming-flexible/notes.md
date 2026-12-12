# The interface is becoming flexible - TRW AI-Automation daily (author not named in the file) (notes)

## The one idea
**AI has left the chat box: stop building chatbots and start building workflows (chains of automatic steps) that take an input from wherever the business already is, do something useful with it, and push the result out to whatever app the person already uses.** The workflow stays the same; the interface (the screen or app you talk to it through) can be anything — phone, browser, WhatsApp, email, CRM.

## Pointers
- For years people thought of AI as **a chat window**: type, get an answer. That is now **too small** a way to think.
- Agents are moving into **phones, browsers, WhatsApp, Alexa, calendars, CRMs (customer relationship manager — the database of customers and leads), websites, emails and internal dashboards**.
- AI is no longer just something you **talk to**; it is something that **operates across systems**.
- **We don't sell AI. We sell systems that have access to AI.** An idea only sells if it is **implemented** and actually works.
- Before building anything, ask **where the data comes from**: website form, WhatsApp, Instagram DMs, email, CRM, spreadsheet, payment system?
- Then ask **how you get at that data**: is there an **API** (a doorway one program uses to talk to another)? A **webhook** (a link that gets pinged the moment something happens)? Can you **export** it? Can **n8n / Make / Zapier** connect to it? Do you need a **custom backend** (your own server code)? If there is no clean API, what is the next-best route?
- The bird's-eye model is always: **Input → System → Output.**
- **Outputs** can be: a notification, a booking confirmation, a CRM update, a WhatsApp message, a quote, a report, a task, or a **decision that waits for human approval**.
- A **chat agent** only answers questions inside a limited context. A **workflow operator** mindset lets you add tools, actions and logic to reach a real business goal.
- Big companies are moving the same way: Anthropic taking its agent work beyond the desktop to **mobile and web**, Amazon pushing **Alexa** to do multi-step commands, Meta putting agents into **WhatsApp Business** where customers ask prices, book, and qualify themselves.
- **The interface is flexible**: a job can start on the phone, continue in the browser, ping someone on WhatsApp, update the CRM and ask approval by email — **many interfaces, one workflow**.
- So **don't force everything into one interface**. Ask: *how can my system let users use the interfaces they already use?* **Adapt to the business**, not the other way round.
- Lead example, three levels:
  - **Basic:** form filled → owner gets an email.
  - **Better:** system **qualifies** the lead (checks if it is worth chasing), **WhatsApps** the owner, creates a **calendar task**, adds the lead to the **CRM**, and lets the owner reply from the app they already use.
  - **Best:** the owner can **ask the system** "is this lead worth calling?" and it summarises the lead, checks past interactions, researches the company and **suggests the next step**.
- Wrong first question: "**What AI tool should I use?**" Right questions: **What is the business problem? Where does the info come from? What needs to happen next? Who approves it? Where does the final result go?** Only then pick tools.
- Train your brain to be a **workflow operator / creative problem solver**: identify the problem → connect the right systems → build the workflow that **saves time, increases speed, improves decisions and makes them money**.

## Explained like you're 15
Think of a really good **post office**. Letters arrive in loads of ways — dropped in a postbox, handed over the counter, sent by courier. Inside, the sorting room does the same job every time: read the address, check the stamp, decide where it goes. Then it goes out in whatever way suits the person receiving it — through the letterbox, to a PO box, or as a "we tried to deliver" card. Nobody cares what the sorting room looks like. They care that the letter got from where they are to where it needs to be.

Most people building with AI are still building a **counter clerk**: one window, one person, you walk up and ask a question and they answer. That is a chatbot. Useful, but tiny. This lesson says: build the **whole post office**. The input is the letter (a form, a WhatsApp, an email). The system is the sorting room (check it, score it, decide what to do). The output is the delivery (a WhatsApp to the owner, a row in the CRM, a calendar task, an approval email).

The "interface is flexible" bit just means the postboxes and the delivery methods can change, and that's fine. Today a customer drops a letter in through a website form; tomorrow they send it over WhatsApp. The sorting room doesn't need rebuilding — you just add another postbox. Same on the way out: if the shop owner lives on WhatsApp, deliver there; if they live in their email, deliver there. Don't make them walk to a special counter.

So before you build, you go round the post office with a clipboard asking: where do the letters come in? Can I get my hands on them (API, webhook, export)? What has to happen to each one? Who has to sign off? Where should it end up? Only after that do you choose the machines (n8n, Claude, Google Sheets). Choosing the machine first is like buying a fancy sorting robot before you know if the town sends letters or parcels.

## The things to hunt
1. **Chatbot thinking** — any project you are pitching or building that is "just a chat window". Ask what input it should react to and what output it should *do*, not just say.
2. **Unmapped data sources** — for every system, can you name exactly where the input comes from (form, WhatsApp, DM, email, sheet, payments)? If not, you are not ready to build.
3. **Unchecked access** — for each source, have you confirmed there is an API, webhook or export, or a fallback if there isn't?
4. **Outputs going to the wrong place** — are you sending results to an app the person actually checks daily, or forcing them into a new dashboard?
5. **Missing human approval step** — any action with money, reputation or customers on the line (quotes, refunds, trades, replies) should wait for a yes/no from a human.
6. **Starting with the tool** — catch yourself saying "I'll use X" before you've answered: problem, source, next step, approver, destination.
7. **Stuck at "basic" level** — for each workflow, could it move from *notify* → *qualify and route* → *let the owner ask it questions*?
