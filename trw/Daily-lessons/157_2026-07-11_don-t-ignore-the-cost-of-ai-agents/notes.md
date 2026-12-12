# Don't Ignore The Cost of AI Agents - TRW AI-Automation daily (author name not given in the lesson file) (notes)

## The one idea
**An agent that works but costs more per finished job than that job is worth is not a solution - it is an expensive demo. Measure the cost per completed outcome, and only pay for a strong model on the steps that truly need judgment.**

## Pointers
- **"It works" is not enough.** You also have to make it work **efficiently** (cheaply enough to make sense).
- If each finished task costs **more than the value it creates**, you have built a very expensive **demonstration**, not a business tool.
- AI is **getting more expensive**, not cheaper, for agent-style work - more steps means more model calls.
- Real example: **Amazon's Alexa+** multi-step agent project was reported to be heading for **over $100 million in GPU costs** (GPU = the expensive chips AI runs on) in 2026, and internal talks about **delaying or shrinking** parts of it. Amazon owns AWS and still has to ask "can we afford this?" - so your client projects definitely do.
- Don't only track **"did it finish the task?"** Track:
  - **how many model calls** it made,
  - **how many retries** (times it tried again after failing),
  - **how many external tool calls** (APIs, database lookups, searches),
  - **total cost per completed outcome** (the full bill divided by jobs actually finished).
- Example - **qualifying a lead** (deciding if a possible customer is worth chasing):
  - Pulling out **name, phone number, requested service** = cheap model, plain automation logic, or simple code.
  - **Judgment** work (understanding a messy request, deciding if the lead is qualified, writing a personal reply) = the stronger model.
- The **lazy mistake**: one giant agent with the **most expensive model wired to every step**. Easy to build, but **harder to control, harder to debug, and more expensive to run**.
- The **opportunity**: clients need builders whose agents are **reliable, measurable and financially sustainable** (able to keep paying for themselves).
- **"Making it work gets the demo out the door. Making it efficient gets you the client - and keeps your margins"** (margin = the profit left after costs).

## Explained like you're 15
Imagine you run a little pizza delivery business, and you hire a top surgeon to do every job in the shop - answer the phone, write down addresses, fold the boxes and also handle the one customer who has a scary food allergy. Everything gets done, perfectly. But you pay surgeon wages for folding boxes, so every pizza costs you $40 to deliver and you sell it for $15. Your shop "works" - and it is going bankrupt.

That is the lazy AI agent: the most expensive model doing every step. Copying a phone number out of a message is box-folding. Any cheap worker - a small model, or even a few lines of code - can do it. The surgeon (the strong model) should only be called in for the hard bit: the allergy case, which in AI terms is the messy request, the "is this customer worth it?" decision, or the personal reply.

And a smart owner doesn't just ask "did the pizza arrive?" They count: how many phone calls did each order take, how many times did the driver have to go back because the address was wrong (retries), how much petrol (tool calls), and what did each **delivered** pizza cost in total. That last number - cost per finished job - is what tells you if the shop survives.

Even a giant chain (Amazon) has to do this sum. So when you build agents for clients, the one who shows "each finished job costs 3 cents and earns $20" wins the contract over the one who just shows a shiny demo.

## The things to hunt
1. **Every step that uses the strongest model** - ask: does this step need judgment, or is it just copying, formatting or extracting? If it's extracting, move it to a cheap model or code.
2. **Steps that don't need AI at all** - regex (a text-pattern search), an IF node, a lookup table or a Code node can often replace a model call completely.
3. **Hidden retries and loops** - agents that try again and again silently multiply your bill. Count them and cap them.
4. **Tool calls you don't need** - searching the web or the database on every run "just in case".
5. **Missing numbers** - if you can't say "this costs $X per finished job", you're not done. Log model calls, tokens (the pieces of text a model is billed by), retries and tool calls per run.
6. **Cost vs value check** - compare cost per completed outcome against what that outcome is worth (a booked lesson, a qualified lead, a trade). If cost is close to or above value, redesign before you ship.
