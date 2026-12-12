# HOW-TO - Turn what you already built into proof you can build bigger systems
Applying *Read Between The Lines* to **TitanStudy** (titanstudy.com - your tutoring and quiz website, its AI tutor prompts, and the n8n automations behind it at flow.titanstudy.com).

## 1. What problem this solves
**Are you facing this?** You've built TitanStudy - quiz pages, the AI tutor, some n8n flows - but when you think about selling to businesses you still picture yourself as "a guy who can make a website", maybe worth $200-$500. When a prospect mentions a CRM, a booking system or a client portal, your gut says "I've never built that" and you either say no or quote low. Meanwhile TitanStudy itself is already a small web *system*: users, stored data, an AI connected through an API, automations reacting to events.

**This is the fix when:** you are underselling yourself, can't explain what you can build, or freeze at requests that look "new".
**This is NOT the fix when:** you genuinely haven't built anything yet (go build first - the lesson says the website is the exercise), or when your problem is getting replies to outreach at all (that is a sales/outreach problem - train it separately; the lesson says building ≠ selling).

## 2. Before you start
- **Nothing to pay for. No API key. No server.** This is a thinking method plus two worksheets.
- The worksheets in this lesson's `build/` folder:
  - `build/skill-ledger.md` - turn a finished project into a list of reusable skills.
  - `build/system-breakdown-template.md` - break any "new" system a client asks for into parts you already know.
  - `build/deconstruct-prompt.md` - an optional copy-paste prompt for any free chatbot (e.g. https://claude.ai or https://chatgpt.com) to speed up the breakdown.
- Access to your own TitanStudy code/repo and your n8n editor (https://flow.titanstudy.com) so you can check what you *actually* built rather than guessing.
- 45-60 minutes of quiet time.

## 3. Step-by-step
This is an IDEA lesson, so the steps are thinking passes.

1. **Pass 1 - Inventory the product.** Open `skill-ledger.md`. List every working piece of TitanStudy: pages, logins, the quiz engine, where scores are stored, the AI tutor, each n8n workflow. Only list things that really run today.
2. **Pass 2 - Read between the lines.** For each piece, write the underlying skill in the ledger's columns: *Planning*, *Data/database*, *Connections (API / webhook / MCP)*, *AI prompting*, *Debugging*, *Shipping*. Example: "quiz scores saved per user" → *designed a data table, linked it to user accounts*.
3. **Pass 3 - Map skills to business systems.** For each skill, write one business system that needs the same skill. Stored per-user scores → a CRM storing per-customer deal stages. Quiz → AI feedback → a lead form → AI qualification.
4. **Pass 4 - Pick one target system and break it down.** Choose one system a real business would pay for (e.g. a CRM for a tutoring centre). Fill in `system-breakdown-template.md`: split it into 5-8 components, mark each **Known** (you did it in TitanStudy), **Similar** (you did something close) or **New** (needs research).
5. **Pass 5 - Write the "to research" list.** For only the **New** parts, write the exact question you'd ask your developer agent or search for. This is first principles: known parts + a short, specific research list, not "I can't".
6. **Pass 6 - Re-price.** Using the breakdown, decide what you'd charge. A simple site is a few hundred; a site with booking/forms/AI is easily four figures; a custom system is more. Write your number next to the breakdown.
7. **Pass 7 - Turn it into one sentence you can say.** "I built TitanStudy - accounts, a quiz database, an AI tutor and automations - so I can build you a system that does X." Put it in your outreach notes.

## 4. Testing
Ask yourself:
- **Can I name at least 6 skills from TitanStudy that have nothing to do with tutoring?** If every skill still says "quiz" or "tutor", you didn't read between the lines - redo Pass 2.
- **In my target-system breakdown, is "New" less than half the components?** If yes, you've proven to yourself you aren't starting from zero. If no, pick a closer system or accept it as a stretch project.
- **Could I explain my one-sentence pitch to a non-tech business owner without the word "website"?** If you can't, Pass 7 isn't done.
- **Did my price go up?** If your quote is still "a couple hundred dollars", look again at what the breakdown contains.

## 5. How this exact example was applied
Worked case on TitanStudy. (Check the pieces against your real build - swap in whatever yours actually has.)

**Before (how it was described):**
> "I made a tutoring and quiz website. I could make you a website too, probably $300."

**Pass 1-2 - Skill ledger (excerpt):**

| TitanStudy piece | What it really trained |
|---|---|
| Built the site with a developer agent from a plan | Turning an idea into a vision → components → implementation plan; prompting a dev agent |
| User accounts + saved quiz results | Database design: tables, linking records to a user |
| AI tutor answering students | Calling an LLM through an **API**, writing a system prompt with rules, controlling output |
| n8n flow on flow.titanstudy.com: **Webhook** node (form/quiz submitted) → **Code** node (score it) → **HTTP Request** node (send to AI) → **Gmail** / **Send Email** node (results to student/parent) | Event-driven automation, connecting systems, passing data between steps |
| Fixing a broken quiz submit / bad AI output | Debugging: reading errors, isolating which step failed |
| Putting it live on a real domain | Shipping a working product |

**Pass 3-5 - Target system: "Lead and student CRM for a local tutoring centre"**

| Component | Status | Why |
|---|---|---|
| Staff login + dashboard | Known | Same as TitanStudy accounts |
| Database of leads/students with stages (enquiry → trial → paying) | Similar | Same as quiz results per user, new fields |
| Enquiry form → auto-reply email | Known | Webhook → Send Email flow already built |
| AI that summarises each enquiry and suggests a follow-up | Known | Same pattern as the AI tutor prompt |
| Reminder if a lead hasn't been contacted in 3 days | Similar | n8n **Schedule Trigger** → query database → **IF** node → email |
| Payment status from Stripe | New | Research: "How do I receive Stripe webhooks in n8n and update a record?" |

5 of 6 parts are Known/Similar. Research list: one item.

**After (how it is described now):**
> "I built TitanStudy, a live platform with user accounts, a results database, an AI tutor and automated emails. For your centre I'd build a system that captures every enquiry, writes an AI summary, reminds staff to follow up, and tracks who's paid - a fixed-price project starting in the four figures."

Same person, same code, completely different offer.

## 6. How YOU would apply it
- If TitanStudy vanished tomorrow, **which 5 skills would I still have** - and do any of them mention tutoring?
- **What's the last request I turned down or underpriced** because it "wasn't a website"? Break it down now - how much was actually Known?
- **Which one "New" skill**, if I learned it this month, would unlock the most business systems (payments? calendars/booking? a proper CRM database)?
- **Am I training selling as hard as building?** When did I last send outreach or do a sales call?
- Is my knowledge tied to **one tool**, or could I rebuild the same flow in another tool because I understand the logic?

**When this is the wrong tool: if you haven't shipped a single working project yet, don't spend hours making skill ledgers - go build the website, that's the exercise. And if a client asks for something regulated or high-risk (medical records, handling money directly, legal data) where mistakes hurt people, "I can figure it out from first principles" is not enough - partner with or refer to someone experienced. Finally, this lesson is a mindset, not a sales script: it won't fix weak outreach on its own.**

## 7. When you want to... see what you can really do (and charge for it)
Steps:
1. Write down everything that actually works in something you built.
2. Next to each thing, write the skill you used - not the topic. ("Saved information for each user", not "quiz".)
3. Think of a business that needs the same skill for a different job. ("Saving info for each customer" = a customer list system.)
4. Pick one thing a business would pay for. Split it into small parts.
5. Tick the parts you've done before. Write a question for each part you haven't.
6. Notice you've already done most of it. Charge like it.
7. Say it in one sentence to a business owner, and go practise selling - because building it and selling it are two different skills.
