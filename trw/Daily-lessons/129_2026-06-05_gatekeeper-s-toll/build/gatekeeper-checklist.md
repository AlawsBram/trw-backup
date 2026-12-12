# Gatekeeper checklist - run before every client build

## During the sale
- [ ] I asked "Who looks after your data and systems?" and have their name.
- [ ] My proposal mentions how data access will work and that I run and maintain the system.
- [ ] The gatekeeper is invited to the kickoff call.

## Designing the ask
- [ ] I listed only the fields I actually need (no names / emails / payment data unless essential).
- [ ] My workflow is read-only on their side; outputs go somewhere I own.
- [ ] I offer the safest option first: CSV export > replica/mirror > read-only live login.
- [ ] I know my server's fixed IP for the allow-list.
- [ ] I can say which AI provider sees the data and what exactly is sent.

## Sending it
- [ ] One-page Data Access Request filled in (data-access-request-template.md).
- [ ] I'm asking IT to do exactly ONE task.
- [ ] Plain security words used (read-only, allow-list, revocable login, encrypted), not AI hype.
- [ ] Sent to the gatekeeper directly, polite, with a call offered.

## If it stalls
- [ ] I made the ask smaller (follow-up email 2) before escalating.
- [ ] I asked which specific policy they need me to fit (email 3).
- [ ] Any message to the owner asks for a choice and credits IT (email 4) - never a complaint.

## After access
- [ ] n8n credentials use the read-only user; queries are SELECT only.
- [ ] Monthly note sent: queries run, all read-only, no issues.
- [ ] Data deletion promise is in my offboarding steps.
