# Gatekeeper's Toll - The Guidance Professor (notes)

## The one idea
**Winning the CEO gets you the contract, but the IT person who controls the data decides if your AI ever runs.** Plan for that person from day one: make your access request so safe, so read-only and so low-effort for them that there is nothing left to say "no" to.

## Pointers
- **The trap:** you close the deal, get paid the **retainer** (a monthly fee to keep you on), then the project freezes because the company's **IT manager** won't hand over **API keys** (passwords that let software talk to other software) or **database access**.
- **The gatekeeper toll** = the weeks you lose waiting for one CSV export while emails go back and forth.
- **Amateur moves that kill the deal:** going over the IT manager's head to the CEO, and arguing tech specs. The CEO gets spooked and the contract dies.
- **The lesson's theory:** the stated reasons ("**compliance**", "**security risk**", "**data integrity**") often cover a deeper fear: being made **obsolete** by your AI.
- **Fix 1 - Remove the technical risk.** Promise in writing that your AI **never writes to or changes** their database. It only **pulls, analyses and outputs**.
- **Even better:** ask them to give you a **sandbox / mirror** (a smaller copy of the database kept separate from the real one). Now any mistake hits the copy, not the live system.
- **Fix 2 - Speak his language.** Not "agentic reasoning". Say **SOC 2 compliance** (a well-known security audit standard), **read-only replica** (a copy you can look at but not edit), **static IP whitelisting** (only one fixed internet address - yours - is allowed in).
- **Fix 3 - Take the work off his plate.** He will **not have to manage, monitor or maintain** the new system. You own it.
- **The payoff:** because you run the AI layer, **you become the indispensable operator** - that is what keeps the monthly retainer coming.
- **Rule:** negotiate the toll **before you open your code editor**. Data access is part of the sale, not an afterthought.
- **Honest note (my own, not the lesson's):** the transcript calls the IT manager a "stubborn dinosaur". Don't carry that attitude into the room. His security worries are often **real** (data leaks are his job on the line). Fixes 1-3 work *because* they take those worries seriously - treat him as a partner and he opens the gate faster.

## Explained like you're 15
Imagine you've been hired by a family to cook dinner for their party every week. The parents (the CEO) loved your menu and paid you up front. You turn up ready to cook - and the grandmother who has run this kitchen for 12 years stands in front of the fridge. "You're not touching my fridge. You'll mess up my system. Things will go off." Weeks pass. You're standing in the hallway with no ingredients.

The amateur cook runs to the parents and complains, or argues with grandma about fridge temperatures. Now the parents feel caught in a family fight and quietly cancel the cooking deal. Nobody wins.

The smart cook gets *why* grandma is guarding the fridge: it's her kitchen, and she's worried about mess - and maybe a little worried she won't be needed any more. So the cook says: "I'll never take anything out of your fridge. Could you just set aside a small box of ingredients for me in the garage fridge? I'll follow your food-safety rules, I'll clean up everything, and you won't have to do a thing." That's the sandbox copy, the read-only rule, the security language, and the "zero work for you" promise.

Grandma has no reason left to say no. You get your ingredients, the dinners happen, and because you're the one who runs the weekly dinners, the family keeps paying you every month.

## The things to hunt
1. **No data plan in your proposal.** Does your offer say *which* data you need, *how* you'll get it, and *who* on their side signs off? If not, you'll pay the toll later.
2. **Any write access you don't truly need.** Ask for read-only by default. If your workflow writes anything, send it to a separate place (a new sheet, a new table), never back into their core system.
3. **Jargon aimed at the wrong person.** Check your messages to IT: swap "AI agent magic" for read-only, sandbox, IP allow-list, encryption, audit log.
4. **Extra work you are pushing onto their staff.** List every task you're asking IT to do. Cut it to one: "create a read-only copy / user". You handle the rest.
5. **The urge to escalate.** If IT stalls, do NOT complain to the CEO. Send a clearer, safer request first.
6. **Not finding the gatekeeper early.** On the sales call, ask "Who looks after your data and systems?" and get them on the kickoff call before you sign.
