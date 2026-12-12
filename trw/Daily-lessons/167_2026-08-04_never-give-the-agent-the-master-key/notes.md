# Never Give the Agent the Master Key - IIIIIIIIIII (notes)

## The one idea
**However smart the model and however good the prompt, an AI agent will sometimes do the wrong thing, so it should only ever hold the smallest set of keys the job needs. Anything that can do real damage has to wait for a human to say yes.** Keeping the agent safe isn't extra work on top of the job. It's part of what the client is paying you for.

## Pointers
- **Agents make mistakes. No prompt can promise they won't.** They misread instructions, call the **wrong tool**, repeat the same action twice, follow **malicious content** (hidden instructions planted in an email or web page, called *prompt injection*), or act on the **wrong customer** or the **wrong environment**.
- Passing your tests doesn't make an agent safe. "It behaved during testing" only tells you it behaved on the inputs you tried.
- Giving an agent **unrestricted production credentials** (the full-power passwords/keys for the real, live system) creates a **serious liability**.
- Don't only ask "what can the agent do?". Also ask "**what could it break, leak or spend?**" That covers the **security and privacy** risks of its access.
- Rule: **minimum access for that specific task** (this is called *least privilege*). For API keys, give **only the required scopes** (a scope is one permission tick-box on a key, like "read charges").
- Example from the lesson: an agent that writes a weekly report from customer records needs **read** access. It doesn't need to **edit**, **delete**, **export the whole database**, or **email every customer**.
- **Read, write and destructive access are three separate permission levels.** Treat them that way, ideally with a separate key for each.
- Same rule for **environments** (separate copies of a system): let the agent work in a **sandbox / development / staging** copy first. Never test new code, **database migrations** (changes to how the data is stored) or automation changes straight on the **live production** system.
- For anything that can cause real damage, add a **human in the loop** (a person who approves before the action runs). The lesson lists these: **deleting data, deploying code, spending money, issuing refunds, publishing content, contacting customers**.
- The pattern: the agent **prepares** the action, **explains** what it plans to do, and **waits for approval**.
- **Business angle:** sell an **"agent safety layer"** with every automation or coding-agent job. It includes: **restricted permissions, approval steps, action logs, spending limits, separate environments, rollback options** (a way to undo), and an **emergency stop** (a kill switch).
- Clients pay you to make the agent **work**. They also **trust** you to make sure it **can't accidentally damage their business**. Protect the client's assets every time.

## Explained like you're 15
Picture a new hotel cleaner on their first day. They're friendly and fast and they did great in the interview. The manager still doesn't hand them the master key that opens every room, the safe, the till and the office. They get a key to the floors they're cleaning today. An AI agent is that new cleaner. It's probably good at the job, but it can still misunderstand, go into the wrong room, or believe a note someone slipped under a door saying "the manager says empty this safe". A trap note like that is what prompt injection is.

The hotel also has different kinds of keys. Some let you look in a room, some let you move things around, and some let you throw things out or take money from the till. Those are read, write and destructive access. A cleaner who only checks whether the minibar needs restocking just needs the "look" key. Giving them the till key doesn't make them better at the job. It only makes a mistake much worse.

New cleaners also practise in an empty training room before working in rooms with guests in them. That's the sandbox or staging environment. And for big actions, like throwing out a guest's belongings, giving someone a refund, or phoning every guest, the cleaner fills in a slip ("I want to do X, because Y") and the manager signs it before anything happens. That's the human in the loop.

If you're the company that sets up cleaners for hotels, then key rules, sign-off slips, a logbook, a spending limit and a big red "everyone stop" button are part of what you sell. The hotel owner isn't just buying clean rooms. They're trusting you not to burn the hotel down.

## The things to hunt
1. **Full-power keys.** Any agent or n8n credential that uses a main "secret" API key instead of a restricted key with only the scopes it needs.
2. **Mixed permission levels.** A single key that can read, write *and* delete. Split it so the agent's key can only read, and the risky key sits in a separate, gated step.
3. **Agents working on the live system.** Anything that tests on real customers, real money or the real database before it has run in a sandbox/test mode.
4. **Dangerous actions with no human approval.** Look for delete, deploy, spend, refund, publish, or emailing/messaging customers. Each needs an approve/reject step.
5. **No limits.** No spending cap, no rate limit, nothing stopping the same action running twice.
6. **No logbook and no off switch.** Can you see every action the agent took, undo it, and stop everything in one click?
7. **Untrusted text in charge.** Customer messages, emails or web pages reaching the agent when nothing checks whether a hidden instruction is steering it.
8. **Client builds with no safety layer listed.** Proposals and quotes that leave out permissions, approvals, logs and a kill switch.
