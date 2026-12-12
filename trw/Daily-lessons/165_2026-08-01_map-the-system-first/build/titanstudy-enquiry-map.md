# Worked map: TitanStudy tutoring enquiry → n8n (flow.titanstudy.com)

**One sentence:** When a parent submits the TitanStudy enquiry form, I want them sent a trial-lesson booking link (if a good fit), added to the study-tips nurture list (if not yet), or flagged for a human (if data is broken).

## Diagram (Mermaid - paste into https://mermaid.live to see it drawn)

```mermaid
flowchart TD
  A[Webhook: enquiry form] --> B[Code: Clean & validate]
  B --> C{Email present & valid?}
  C -- no --> L1[Code: attempt += 1]
  L1 --> L2[Try to fill gap: ask by SMS / check phone]
  L2 --> L3{Found OR attempt >= 3?}
  L3 -- found --> D
  L3 -- gave up --> H[END: Human review list]
  L3 -- keep trying --> L1
  C -- yes --> D{Already a student/lead? email OR phone}
  D -- yes --> U[END: Update record + tell tutor]
  D -- no --> S[Code: Score 0-100]
  S --> Q{Score >= 60?}
  Q -- yes --> SALES[END: Cal.com trial link + Telegram alert]
  Q -- no --> N[END: Add to nurture list]
```

## Box table

| # | Box | INPUT | OUTPUT |
|---|---|---|---|
| 1 | Webhook (enquiry form) | form POST | name, email, phone, subject, year_group, message |
| 2 | Code: Clean & validate | raw fields | trimmed fields, email lowercased, `email_valid` (true/false), `missing_fields[]`, `attempt = 0` |
| 3 | IF: email valid? | `email_valid` | yes → 5, no → loop |
| 4 | Loop: fill missing info | record + `attempt` | record with email filled OR `attempt` +1 |
| 5 | Lookup duplicate | email, phone | `is_duplicate` true/false |
| 6 | Code: Score | subject, year_group, message, phone | `score` (0-100), `score_reason` |
| 7 | IF: score ≥ 60 | `score` | sales end / nurture end |

## Scoring rules (where `score` is born - box 6)
- Exam year (Year 10, 11, 12, 13 / GCSE / A-level in message): **+30**
- Subject TitanStudy actually tutors (maths, physics, chemistry, biology, English): **+30**
- Phone number given: **+20**
- Urgent words ("exam soon", "urgent", "struggling", "mock"): **+20**

## Loop exits (box 4)
1. Email found → go to duplicate lookup.
2. (Confidence) not used here because the fix is yes/no - an email is either valid or not.
3. **Max 3 attempts** → Human review list.

## Holes the map exposed (that "just prompt the AI" missed)
- No rule for where the score came from → now written rules above.
- Blank/typo email crashed the Gmail node → now its own branch.
- Same parent enquiring twice got two emails → duplicate check on email AND phone.
- Nothing stopped repeated retries → hard cap of 3.
