# Filled-in example - Scope sheet + change log for a dental clinic lead-reply system

> **Project:** Website enquiry auto-reply
> **Client:** [Example] Riverside Dental  **Price:** fixed one-off fee  **Delivery date:** 10 working days after "Agreed"
>
> **IN scope**
> 1. Trigger: the contact form on the clinic website posts to an n8n **Webhook** node.
> 2. Steps: an **OpenAI** node (Message a Model) sorts each enquiry into *new patient / emergency / general question* and drafts a friendly reply using the clinic's opening hours and booking link.
> 3. Outputs: **Google Sheets** node (Append Row) logs name, email, category, message, time; **Gmail** node (Send) sends the drafted reply from the clinic's Gmail. Emergencies also get flagged to reception's email.
> 4. Locations / versions: 1 clinic, 1 workflow.
> 5. Revisions: 2 rounds of reply-tone / wording edits before handover.
> 6. Handover: workflow exported to the client's own n8n Cloud account + Loom walkthrough.
> 7. Bug fixes: free for 14 days after handover if it doesn't do what's listed above.
>
> **OUT of scope (extras)**
> - WhatsApp / SMS replies: quoted separately
> - A copy for a second clinic: quoted as a discounted new build
> - Hosting on my server (flow.titanstudy.com) + monitoring: monthly fee
> - Changes after 2 revision rounds: per change
> - OpenAI API usage: on the clinic's own API key
>
> **Agreed by client:** "Agreed" received by email.

## Change log (4 weeks later)

| Date | What they asked | In scope? | Done ~100x? | Reason it's free | Decision | Price told |
|------|-----------------|-----------|-------------|------------------|----------|-----------|
| Wk 1 | "Make the replies warmer" | Y (round 1 of 2) | - | - | Done | - |
| Wk 2 | "Can it reply on WhatsApp too?" | N | No, never built WhatsApp Business Cloud | **Skill pay**: I want to learn it | Did it at a reduced price, told them "one-off discount" | Yes (C3 + price) |
| Wk 3 | "Copy it for our second clinic?" | N | Yes, Webhook → Sheets → Gmail many times | none | Quoted as new build | Yes (C4) |
| Wk 3 | "Can you just host it for us?" | N | Yes | none, and it never ends | Offered monthly hosting or handover to their account | Yes (C2) |
| Wk 4 | "Change the tone again" | Y (round 2 of 2) | - | - | Done; told them next change is paid | Yes |

**Result:** instead of four jobs for one price, the job turned into one paid build, one discounted skill-building extra, one new build quote and one monthly hosting offer.
