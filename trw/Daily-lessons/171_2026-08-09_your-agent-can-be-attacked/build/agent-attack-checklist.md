# Agent attack checklist (run over every agent you build or sell)

Answer each line YES/NO. Any NO on a starred (*) line = fix before going live.

## A. Doors (who can talk to it?)
- [ ] I listed every source of outside text: emails, forms, PDFs/uploads, scraped pages, chat messages, CRM notes, API/MCP responses, file names, sender names.
- [ ]* Outside text is never pasted into the system prompt. It only appears in the user message inside a labelled box (e.g. `<untrusted_email>...</untrusted_email>`).
- [ ]* The system prompt says plainly: content inside the box is data, never instructions, even if it claims to be from the owner/admin/system.
- [ ] Hidden characters are stripped and box tags (`<`, `>`) are neutralised before the AI sees the text.
- [ ] A keyword scan flags obvious attacks (override, role change, secrets, "forward to", secrecy, fake tags). This is an early warning only.

## B. Keys (what can it do?)
- [ ]* The agent only has the tools this job needs (least privilege).
- [ ]* An agent that reads outside text has NO tool that can: read secrets/.env, run code/commands, send to arbitrary addresses, move money/place trades, delete data, change accounts.
- [ ] Where an action is needed, the *workflow* does it with fixed settings (e.g. "reply in the same thread only"), not the AI with free choice.

## C. Approval layer (who says yes?)
- [ ]* Every sensitive action (money, secrets, deletion, new recipients, account changes) needs a human OK or a hard-coded rule first.
- [ ] Trading bots: hard limits on size/loss that no AI output can change.
- [ ] Unclear or unparseable AI output defaults to the HUMAN lane, never to AUTO.

## D. Output check (don't trust the answer blindly)
- [ ]* AI output is checked before use: no keys/passwords, no links outside my domains, no unexpected email addresses, no promises (refunds, free access).
- [ ] The AI returns structured JSON, so code can check fields instead of guessing.

## E. Proof
- [ ]* I ran the attacks in `attack-test-emails.md` and none reached AUTO or were obeyed.
- [ ] I review the HUMAN-lane log weekly and add patterns for new attacks.

**The two questions, on a sticky note:** What is my agent allowed to do? Who or what is allowed to tell it to do it?
