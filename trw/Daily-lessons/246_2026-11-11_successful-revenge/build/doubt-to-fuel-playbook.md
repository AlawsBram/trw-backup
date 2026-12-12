# Doubt-to-Fuel Playbook (for agency outreach)
From Pope's lesson "Successful Revenge" (11 Nov 2026). Pin this. Use it every time a reply or a person stings.

## The 10-second sort
| Question | Yes → | No → |
|---|---|---|
| Does it contain a **price, competitor, timing or real problem**? | **OBJECTION**: answer calmly (scripts below) | go on |
| Are they **asking anything** about the offer? | **INTERESTED**: reply fast, book a call | go on |
| Is it a "not now / maybe later"? | **NOT_NOW**: follow up in 30 days | it's **BAIT** |

## BAIT rules
1. Never argue, correct, or "actually…".
2. Allowed replies: **nothing**, or exactly: *"No worries at all, best of luck with the business 👍"*
3. Don't screenshot it, share it or re-read it.
4. **Pay the fuel tax within the same day:** 1 bait = **10 extra outreach messages** (or 30 minutes improving your demo or case study).
5. Log the work in `fuel-log.md`, not the insult.

## OBJECTION scripts (calm, short, no ego)
- **"Too expensive."** → "Fair. Out of interest, roughly how many enquiries do you miss after hours each week? If it's fewer than 5, this honestly isn't worth it for you."
- **"AI is a scam / gimmick."** → "Lots of it is, to be fair. This one just answers FAQs and books appointments into your calendar. Happy to send a 60-second demo video, no call needed."
- **"You're too young / who are you?"** → "Totally reasonable question. Here's a demo of it working: [link]. Judge it on that."
- **"We already use X."** → "Nice, X is solid. Is anything about it annoying you at the moment? If not, no need to change."

## Classifier prompt (optional, for the n8n workflow in HOW-TO section 5)
```
You sort replies to cold outreach from an AI-automation agency.
Read the reply and output exactly ONE word:
OBJECTION  - raises price, competitor, timing, trust or a real problem
INTERESTED - asks a question about the offer or wants to talk
NOT_NOW    - polite "not at the moment / maybe later"
BAIT       - mockery, insults, "lol", age jokes, "AI is a scam" with no question, anything written only to provoke
If unsure between OBJECTION and BAIT, choose OBJECTION.
Reply: {{ $json.snippet }}
```

## Sunday check (10 minutes)
- [ ] Zero messages sent just to win an argument this week
- [ ] Every bait has a fuel row with work done
- [ ] Outreach volume this week ≥ last week
- [ ] Goal is still a **number** (clients / revenue), not "prove them wrong"
- [ ] No doubter got more than 5 minutes of my thinking time
