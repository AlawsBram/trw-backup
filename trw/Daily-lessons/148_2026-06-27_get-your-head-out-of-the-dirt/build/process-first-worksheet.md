# Process-First Worksheet (Problem -> Solution -> Tool)

From the lesson *Get Your Head Out of the Dirt*. Copy this file once per automation or client. Fill parts A-D with **zero tool names**. Tools are only allowed in part E.

---

## A. The problem (one sentence, no tools)
> What goes wrong for a real person today?

Example: "Parents ask about tutoring on titanstudy.com and some never hear back."

Your answer:

## B. The four discovery questions
| Question | Answer |
|---|---|
| What is actually happening here today? (walk me through it) | |
| Where is **time** lost? | |
| Where are **leads** lost? | |
| Where is **follow-up** missing? | |

Extra questions for client calls:
- Who touches this job, and in what order?
- What happens when that person is busy, asleep or on holiday?
- How do you know today if something was missed? (If "we don't" - that's a leak.)
- Roughly what is one lost lead / one wasted hour worth to you?

## C. The process map (plain verbs)
Fill each row. Default chain from the lesson, add/remove steps as needed.

| # | Step | Who / what does it now | Leak? (Y/N) | What the leak costs |
|---|---|---|---|---|
| 1 | Comes in | | | |
| 2 | Is seen | | | |
| 3 | Gets a fast reply | | | |
| 4 | Is tracked (status recorded) | | | |
| 5 | Is followed up if silent | | | |
| 6 | Outcome recorded (won / lost) | | | |

## D. Result targets (client language, measurable)
One per leak. Example: "Every enquiry gets a reply within 5 minutes." "No lead sits 48h without a follow-up." "Team sees every new lead within 1 minute."

1.
2.
3.

## E. Tool choice (only now)
| Step # | Tool A (chosen) | Tool B (backup) | Why A for THIS client (cost, already used, who maintains it) |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

## F. Final checks (all must be YES)
- [ ] I can explain the whole system without saying any tool name.
- [ ] Every step in part C maps to a part of the build (named after the step, e.g. "2 - Seen: alert").
- [ ] Every leak has a measurable target in part D.
- [ ] Every tool has a written backup in part E.
- [ ] If the AI step fails (rate limit, outage), the person still gets *something* (fallback).
- [ ] I chose tools for this client's situation, not because they're my favourite.

---

## Worked example (filled) - TitanStudy tutoring enquiry

**A.** Parents enquire about tutoring and some never get a reply or a follow-up.

**B.** Happening: form -> AI writes and sends a reply. Time lost: none on the reply, but the team only finds leads by digging in the inbox. Leads lost: when the AI step errors, nobody is answered; no record of who enquired. Follow-up missing: completely - one email and done.

**C.**
| # | Step | Now | Leak? | Cost |
|---|---|---|---|---|
| 1 | Comes in | Website form | N | - |
| 2 | Is seen | Nobody alerted | Y | Team never knows a lead exists |
| 3 | Fast reply | AI email, fails on API error | Y | Some parents get nothing |
| 4 | Tracked | Not logged | Y | Can't see pipeline or chase |
| 5 | Followed up | Never | Y | Silent parents just disappear |
| 6 | Outcome | Not recorded | Y | No idea what converts |

**D.** 1) Team alerted within 1 min. 2) Every parent replied to within 5 min, even if AI is down. 3) Every enquiry logged with a status. 4) Follow-up at 48h, marked Lost after a second silence.

**E.**
| Step | Chosen | Backup | Why |
|---|---|---|---|
| 1 | n8n Webhook | Tally form trigger | n8n already self-hosted, free |
| 2 | Telegram message | Email / Slack | Team already lives in Telegram |
| 3 | OpenAI draft + fixed template fallback | Claude / template only | Personal tone, but never blocks the reply |
| 4 | Google Sheets | Airtable / Supabase | Free, easy for anyone to read |
| 5 | n8n Schedule Trigger (hourly) | Make scheduler | Same server, no extra cost |

**F.** All checked.
