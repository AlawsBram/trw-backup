# Silent Sabotage - TRW AI-Automation Guidance Professor (notes)

## The one idea
**A technically perfect AI system still dies if the staff who have to use it feel threatened by it - they will quietly refuse to use it and blame the tool.** **Winning the people (getting "buy-in") is half the job, and you must do it before you write any code, by making the tool *their* helper, not their replacement.**

## Pointers
- The scene: you build a **flawless** system (fast **RAG pipeline** [a setup that lets the AI look up the client's own documents before answering], airtight prompts, edge cases handled), get paid, leave - and a month later the dashboard shows **zero usage**.
- The **amateur** assumes it is a **tech bug** and checks API logs, webhooks and servers. The **operator** knows it is a **people problem**: the system "didn't fail, it was murdered".
- **The buyer is not the user.** The **CEO** pays because they want **higher margins and lower overhead** (more profit, fewer costs). The people who actually use it are **sales reps, support agents, data-entry clerks**.
- Drop an **autonomous AI agent** [an AI that does tasks on its own] on their desk without warning and they see a **"grim reaper"**, not a productivity boost. Their real question: **"Is this going to take my job / be the excuse to fire me?"**
- So they **silently rebel**: pretend it doesn't work, **deliberately hunt edge cases to break it**, tell the manager "it's too slow, the old way is easier". The **busy manager agrees** - and the system **dies in a drawer**.
- **Myth:** "good technology speaks for itself". **Truth:** technology is useless if humans refuse to touch it.
- **Change management** [the skill of getting people to actually adopt a new way of working] is **not a corporate buzzword - it is a survival skill** for automation builders.
- **Engineer human buy-in before writing a single line of code**, or you've already lost.
- **Flip the story:** never sell it as "automation that replaces the workflow". Frame it as an **exoskeleton** [a robot suit that makes the wearer stronger - the human is still the one in charge].
- **At kickoff, get the actual end users on a call** and ask: **"What's the most miserable, soul-crushing part of your day? What manual data entry makes you want to quit?"**
- Then: **"Great - I'll build a bot to do exactly that, so you can focus on the high-level work that gets you promoted."**
- **Make them part of the build:** let them **test it**, let them **name it** - it becomes **their tool, not a top-down order from management**.
- Rule of thumb: if they feel AI **works for them, they'll defend it**; if they feel it **competes with them, they'll destroy it**.
- **Coding the agent = 50% of the job. Psychology = the other 50%.**

## Explained like you're 15
Imagine your school buys a brilliant new robot that marks homework instantly. The head teacher loves it - it saves money. But nobody asked the teachers. The teachers hear "a robot that marks homework" and think "so they don't need as many of us". So the robot sits in the staff room. Teachers say "it got one answer wrong last week, I don't trust it" and go back to marking by hand. The head teacher is busy and says "fine, whatever". The robot works perfectly - and nobody ever switches it on.

That is silent sabotage. Nobody smashes the robot. They just quietly decide not to use it, and they collect little "proof" that it's bad, so stopping looks reasonable. If you were the company that built the robot, you'd check the wiring and find nothing wrong, because the wiring was never the problem.

Now replay it the smart way. Before building anything, the robot company sits down with the teachers and asks: "What's the worst, most boring part of your week?" They say: "Marking 120 identical spelling tests every Friday." The company says: "Okay, the robot will do only the spelling tests, so you get Friday afternoon back for planning the lessons you actually enjoy." The teachers try early versions, point out mistakes, and even name it "Spellbot". Now it's *their* robot. When the head teacher asks "is Spellbot worth keeping?", the teachers are the ones who say "don't you dare take it away".

Same machine, totally different result - because the people using it feel it's a suit of armour they wear, not a replacement sitting in their chair. For an AI automation agency, the client's staff are those teachers.

## The things to hunt
1. **Did I only ever talk to the boss?** If I've never spoken to the people who will press the buttons every day, I'm at risk.
2. **How am I describing the tool?** Hunt for words like "replace", "cut headcount", "no longer need staff", "fully autonomous" - swap them for "takes X off your plate", "assistant", "you stay in control".
3. **Did I ask the end users for their worst task** and build *that* first, in their words?
4. **Are the end users testing it and giving feedback** before launch (and did they get to name it)?
5. **Am I tracking real usage after handover** (runs per week per person/team), so a flatline shows up in week 1, not month 2?
6. **When usage drops, is my first move to call a user** - not to dig through API logs?
7. **Are "it's too slow / it doesn't work" complaints specific and reproducible?** Vague complaints with no examples are a sabotage signal - ask for the exact case.
