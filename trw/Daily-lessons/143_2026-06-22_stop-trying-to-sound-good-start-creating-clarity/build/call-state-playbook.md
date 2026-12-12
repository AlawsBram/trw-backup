# Call-State Playbook (keep this open while you dial)

> Calls are not scripts. Calls are **states**. Name the state, do that state's ONE job, and end with a clear outcome.

## Before the calling block: fill these in
- **Conviction line** (what they're losing now): "Businesses like ______ are losing ______ every week because ______."
- **Outcome line** (what they get, no tech words): "______ happens automatically, so you ______."
- **Banned words on cold calls:** n8n, API, webhook, workflow, GPT, LLM, agent, integration, server, funnel, "sorry to bother you", "just quickly".

---

## STATE 1: GATEKEEPER (receptionist, assistant, staff)
**Job: ROUTING. Don't pitch.**
- "Hi, who looks after new customer enquiries / bookings there?"
- "Great. When's [name] usually free to take a quick call?"
- "Is there a direct line or a better time?"
- If they ask "what's it about?": "It's about missed enquiries turning into lost jobs. [Name] will know straight away if it's relevant."

**Done when:** you have a name and a time. Log both. Hang up.

## STATE 2: OWNER / DECISION MAKER
**Job: CLARITY + A DECISION.**
1. **Who you are (one line, no apology):** "Hi [name], it's [you]. I work with [niche] on one thing: [problem]."
2. **Relevance question:** "When [problem situation] happens, what happens to that [call / lead / enquiry]?"
3. **Listen.** Let them say the problem in their own words.
4. **Outcome line:** "That's exactly what I fix. [Outcome line]."
5. **Ask for a decision:** "Worth 15 minutes to see if it fits? [Day] at [time] or [day] at [time]?"

**If they ask "how does it work?"**: "Short version: [input] becomes [result]. I'll show you a live one on [day]. Does [time] work?"

**If they say "send me info":** "Happy to. So I don't spam you, what would you need to see to make a yes or no call?" Then book a time to go through it.

**If they say "I'll think about it":** "Totally fair. What part are you unsure about?" Then deal with that, or book a set time to decide.

**If they say "we already have [a website / someone who does this]":** "Good. Is it bringing in [result] right now, or is [problem] still happening?"

**If it's clearly not a fit:** "Sounds like this isn't for you right now. No problem, thanks for being straight." This counts as an outcome.

## STATE 3: NO ANSWER
**Job: VOICEMAIL + DISCIPLINED FOLLOW-UP.**
- Voicemail (about 15 seconds): "Hi [name], it's [you]. I help [niche] stop losing jobs to [problem]. Call me back on [number], or I'll try you [day]."
- Log it and set follow-ups: **day 2 → day 5 → day 10 → stop** (mark as "no contact").
- It isn't rejection. It's a state. Move on to the next dial.

---

## Every call must end as ONE of these
| Outcome | Means | Log as |
|---|---|---|
| **Advanced** | Meeting booked with date and time | `ADVANCED` |
| **Disqualified** | Not a fit, clean no | `DQ` |
| **Closed loop** | Firm yes (sale) or firm no | `YES` / `NO` |
| **Routed** | Gatekeeper gave a name and a time | `ROUTED` |
| **Voicemail** | Left a message, follow-up dated | `VM` |

"Send info", "think about it" and "circle back" with **no date** = **NOISE**. Count these, and try to get them to zero.
