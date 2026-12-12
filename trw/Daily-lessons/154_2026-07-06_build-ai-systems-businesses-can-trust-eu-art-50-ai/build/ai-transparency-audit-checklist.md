# AI Transparency Audit Checklist (EU AI Act Art. 50 - practical version)

Use this on your own project (TitanStudy) or as the paid "AI-usage audit" for a client. It takes about 30 to 60 minutes for a small business.
*This is not legal advice. Article 50 applies from 2 August 2026, but check the current EU status, because "Digital Omnibus" delays were proposed.*

## A. Map every AI touchpoint
| # | Where (page/app/channel) | What the AI does | Faces a real person? | Tool used (provider) | Who is deployer? | Disclosure today? |
|---|---|---|---|---|---|---|
| 1 | e.g. Website chat widget | Answers questions | Yes | OpenAI via n8n | Client | None |
| 2 | e.g. Phone line | Voice agent books calls | Yes | Vapi / Retell + ElevenLabs | Client | None |
| 3 | e.g. Instagram ads | AI-generated photos | Yes (public) | Midjourney | Client | None |
| 4 | e.g. Blog | AI-written posts | Yes (public) | ChatGPT | Client | None |
| 5 | e.g. Email auto-replies | AI drafts replies | Yes | OpenAI | Client | None |

## B. Check each touchpoint (tick = OK)
**Chatbots and voice agents (people talking to AI)**
- [ ] It says it is an AI **at the first moment of contact** (the first screen, or the first sentence of a call).
- [ ] The wording is plain: "AI assistant", "automated", "not a person". It isn't hidden in the terms or the footer.
- [ ] The system prompt forbids claiming to be human, and the bot passes the "are you a real person?" trick test.
- [ ] A human name or voice is used only *with* a clear AI label.
- [ ] There is always a route to a real human (a button, email or phone number).
- [ ] The disclosure still works for screen readers and on mobile (accessibility).

**AI images, audio, video (deepfake risk)**
- [ ] Realistic AI people, voices or scenes carry an "AI-generated" or "AI-edited" label.
- [ ] Voice cloning of real people is only done with written consent, and it's disclosed.
- [ ] Tool watermarks and metadata (hidden info stored inside the file) are not stripped out.

**AI-written public text**
- [ ] Either a named human reviews and approves it before publishing, or it is labelled as AI-generated.
- [ ] There is a record of who approved what and when.

**Records and auditability**
- [ ] Every AI conversation or output is logged: timestamp, channel, model, prompt version, disclosure shown (yes/no), input and output.
- [ ] Logs are stored somewhere the business controls, with a retention period (how long they are kept) and access limits (GDPR, the EU's data protection law).
- [ ] The prompt and version history are saved, so you know what the bot was told on any given date.

**People and policy**
- [ ] There is a one-page "How we use AI" policy or page.
- [ ] Staff know which tools are AI, what to check, and how to escalate (pass a problem up to someone who can handle it).
- [ ] The owner understands **provider vs deployer**. The tool company does *not* cover the business's own duties.

## C. Red flags - bring in a lawyer, don't DIY
- Emotion recognition or biometric categorisation (guessing feelings, age or traits from face or voice). This has its own Art. 50(3) duty, and more rules may apply.
- Using AI for hiring, credit, insurance, health, education grading or exams. These can be **high-risk** under the AI Act.
- Anything aimed specifically at children beyond simple tutoring help.

## D. Output for the client (one page)
1. The touchpoint map (table A).
2. Score: X of Y checks passed.
3. Top 3 fixes, in priority order, each with effort (S/M/L) and price.
4. An offer: "I can implement all fixes + logging in N days for £/€___."
