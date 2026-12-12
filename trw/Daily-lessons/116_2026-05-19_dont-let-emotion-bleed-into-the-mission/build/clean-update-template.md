# Clean Update Kit (from "Dont Let Emotion Bleed Into the Mission")

Use this every time something breaks and you have to talk to a client or teammate.

## A. The 60-second cool-down checklist
- [ ] I've named the feeling ("I'm frustrated / embarrassed / rushed").
- [ ] If someone is waiting, I've sent the holding line (below) with a specific time.
- [ ] I've vented privately (notes file, walk), NOT in the message.
- [ ] I've checked the facts (n8n → Executions → failed node + error text).
- [ ] My draft has all 3 parts and passes the leak check (`index.html`).

## B. Holding line (send within 5 minutes)
> Hi {{name}}, seen this, I'm looking into it now. I'll send you a full update by {{time}}.

## C. The 3-part update (client version)
> Hi {{name}}, here's the update:
> **What happened:** {{one or two factual sentences: what stopped, since when, what impact. No blame.}}
> **What we're doing:** {{the fix + when it is/was done}}
> **Adjustment:** {{what changes so it doesn't happen again}}

## D. The 3-part update (teammate / freelancer version)
> Quick one on {{project}}:
> **Happened:** {{fact}}
> **Doing:** {{who does what by when; include yourself}}
> **Adjustment:** {{process change, not a personal criticism}}

## E. Repair message (if you already snapped)
> Sorry if my earlier message came across short. That was the pressure talking, not you. Here's the full picture:
> {{3-part update}}

## F. Leak words to delete
again · obviously · literally · as I said / as I already told you · just (as in "just do X") · ASAP · "??" · "!!" · ALL CAPS · "your fault" / "you didn't" · "seriously" · "I can't believe" · sarcasm ("great, thanks")

## G. AI cool-down rewrite prompt
Paste into any AI chat (Claude, ChatGPT) together with your angry draft:

```
You are my calm operations manager. Below is a message I drafted while frustrated.
Rewrite it as a short, clean update using exactly three labelled parts:
"What happened:", "What we're doing:", "Adjustment:".
Rules:
- Keep every true fact, including my own mistakes if any. Do not hide bad news.
- Remove blame, sarcasm, lecturing, ALL CAPS, repeated punctuation and words like
  "again", "obviously", "literally", "as I said".
- Treat the reader as part of the solution, not the problem.
- Max 6 lines. Plain, warm, confident tone. Include a concrete time if one is known.
- After the rewrite, list in one line each anything emotional you removed.

My draft:
"""
<paste draft here>
"""
```
