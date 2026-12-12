# TitanStudy inquiry graph (paste into https://mermaid.live)

```mermaid
flowchart LR
  A[Contact form message] --> B[1 Classify intent]
  B --> V{Valid input?}
  V -- no --> R[Reject 400: ask for real email]
  V -- yes --> C[2 Check CRM by email]
  C --> D{Existing customer?}
  D -- yes --> E1[4a Draft: uses subject, tutor, plan]
  D -- no --> E2[4b Draft: free trial + quizzes]
  E1 --> F[5 Verify draft]
  E2 --> F
  F --> H{Sensitive or failed checks?}
  H -- yes --> I[7a Human approval: ping me]
  H -- no --> J[7b Send reply]
```

**Node cards (short):**
- **1 Classify** - in: name, email, message. Out: intent, sensitive, valid. Fails: falls back to `other`.
- **2 Check CRM** - in: email. Out: existing, record. Fails: treat as new lead (safe default).
- **4a / 4b Draft** - in: intent + record. Out: draft. Fails: verify catches empty/odd drafts.
- **5 Verify** - in: draft. Out: verify_ok, problems. Rules: greeting, 40-900 chars, no `{placeholders}`, no "guarantee", "100%" or "refund approved".
- **6 / 7a Human** - refunds, complaints and safeguarding ALWAYS go to a human, however good the draft is.
