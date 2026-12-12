# Graphs Are The New Prompts - IIIIIIIIIII (notes)

*(Short daily lesson, about 3 minutes. The transcript is clear but brief, so these notes stick closely to what was said and fill in the "how" with examples.)*

## The one idea
**A prompt tells the AI how to do ONE step. A graph (a drawn map of boxes and arrows) shows how ALL the steps fit together. So for real agents and business automations, draw the system first and write prompts second.**

## Pointers
- **Prompt engineering** (writing good instructions for an AI) still matters, but for serious **AI agents** (AI that takes actions, not just chats) the bigger skill is **graph engineering**: designing the *process*, not only the wording.
- **The one-giant-prompt trap:** stuffing "read the message, understand the intent, check the CRM, decide if the lead is qualified, write a reply, ask for approval, update the records" into one prompt. It **fails often**, is **hard to explain**, **hard to test** and **easy to break**.
- **The graph version of the same job:** message comes in -> one **node** (a box that does one job) **classifies** it -> another node **checks the CRM** (customer database) -> a **condition** (a yes/no fork) asks "does this customer already exist?" -> a node **drafts the reply** -> a **verification step** checks the reply -> **sensitive cases go to human approval**.
- Once it is drawn, **the logic is visible**. You can see every step and every fork.
- **Graphs help you think.** Most people can't write a perfect technical spec (a precise description of what to build) out of their head. Drawing it pulls the hidden steps out.
- For **every node** ask four questions: **What goes in? What comes out? What exactly happens here? What happens when it fails?**
- For failures, decide on purpose: **retry, stop, use another tool, or ask a human**.
- Drawing first means you find **missing decision points before you write any code or any prompt**, which is the cheapest time to find them.
- **A graph is a communication tool.** Show the same picture to a **client**, a **developer** or an **AI coding agent** and everyone agrees on the same workflow.
- **What to put on the map:** **inputs, actions, conditions, loops, verification steps, approval points.**
- **The split:** prompt engineering = *how to do a step well*. Graph engineering = *whether all the steps together make a reliable business system*.
- **Rule:** don't start a project with one massive prompt. **Start by mapping the system visually.**

## Explained like you're 15
Think of a restaurant kitchen. A prompt is like the recipe for one dish: it tells the cook exactly how to make the pasta. That's useful. But a restaurant isn't one recipe. Someone takes the order, someone checks if the table has a reservation, the cook makes the food, the head chef checks the plate before it leaves, and if a customer says they have a nut allergy, the manager has to come over personally. That whole flow is the "graph".

Now imagine trying to run the restaurant by handing ONE person ONE giant page of instructions: "take the order, check the bookings, cook, check it, handle allergies, take payment, update the books." They'll forget steps, mix up the order, and when something goes wrong you won't know where. That's what happens when you cram a whole business process into one big prompt.

So good restaurants draw the flow: order ticket -> kitchen -> pass (the checking station) -> table. Each station does one job, and you can stand at any station and ask, "What arrives here? What leaves? What if the fish is burnt, do we remake it, stop, or call the chef?" That's the four questions for every node. And the allergy rule is the "human approval" box: some cases are too risky to let run on autopilot.

The drawing also means the owner, a new cook and a delivery app company can all look at the same picture and understand how the kitchen works. Only once the flow is clear do you write each station's recipe (each node's prompt). Recipe second, kitchen layout first.

## The things to hunt
1. **Any "mega-prompt"** in your projects that asks one AI call to do 4+ different jobs. Split it into nodes.
2. **Nodes where you can't answer "what goes in, what comes out"** in one sentence each. That box is fuzzy and will break.
3. **Missing failure paths:** every API call, AI call or lookup needs an answer to "what if it fails?" (retry, stop, fallback tool, or human).
4. **Missing verification step:** is anything checking the AI's output before a real person sees it or before records change?
5. **Missing human-approval point** for sensitive cases (money, refunds, complaints, safety, anything you can't undo).
6. **Hidden decisions:** places where the AI is silently "deciding" something (is this a new customer? is this lead qualified?) that should be a visible yes/no fork.
7. **Before building anything new**, check: did I draw the map first, and could I show it to a client or to an AI coding agent and have them get it?
