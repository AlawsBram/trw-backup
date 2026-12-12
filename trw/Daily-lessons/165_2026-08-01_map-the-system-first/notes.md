# Map The System First - IIIIIIIIIII, TRW AI-Automation daily (notes)

## The one idea
**Before you open n8n or prompt an AI coding agent, draw the system by hand - boxes and arrows on paper - and write the input and the output of every box.** If you can't explain the logic to a person on paper, the AI will only be guessing what you mean.

## Pointers
- **Draw first, build second.** Literally a piece of paper: **boxes** (steps / nodes) and **arrows** (what flows from one step to the next).
- The reason: lots of students in the support chats **can't describe their own problem** - where it starts, what goes in, what should come out, what happens in between. The same fuzziness goes into their **AI prompts**.
- **If you can't explain it to a human, the AI has to guess.** Guessing = broken workflows.
- For **every node** ask two questions: **What is the input?** and **What exact output do I want?**
- Example input: **a new lead from a form**. Example output: **a clean lead record** with name, email, business name and **qualification score** (a number saying how good a fit the lead is).
- Writing the input/output down **exposes missing information** straight away:
  - Where does the **score** come from?
  - What if the **email is missing**?
  - What if the **company already exists** (a **duplicate**)?
- Those questions are where **conditional nodes** (if/else branches) appear:
  - Qualified -> **send to sales**.
  - Not qualified -> **nurture sequence** (a slow series of helpful emails until they're ready).
  - Information missing -> **research step**.
- Then you spot **loops**: research checks what's missing -> searches -> updates the record -> checks again.
- **Every loop needs an exit condition** (a rule that makes it stop): info found, **confidence score reached**, or **max number of attempts**. No exit = infinite loop, burned credits.
- This is how you go from a **vague idea** to **actual system logic**.
- **You make the first structure; AI refines it.** Show the drawing to the AI and ask it to **challenge the logic**: find **missing conditions**, **cut unnecessary steps**, suggest **better loop controls**.
- The bonus: drawing graphs trains you to **think clearly, explain problems properly and give AI better instructions**.
- Slogan to remember: **before you prompt the system, map the system.**

## Explained like you're 15
Think of planning a road trip with your mates. If you just jump in the car and say "let's go somewhere fun", you'll waste hours, argue at every junction, and maybe run out of petrol. If you first sketch the route on a map - start here, stop for food there, arrive at the beach - the trip actually works. A workflow is the same: the boxes are the stops, the arrows are the roads between them.

At every stop you ask two things: what are we arriving with, and what do we need to leave with? Arrive at the petrol station with a nearly empty tank, leave with a full one. Arrive at the food stop hungry, leave fed. When you write that down, problems jump out: "Wait, who's paying for petrol? What if the café is closed?" Those "what ifs" are your forks in the road - the if/else branches. Café closed? Go to the drive-through instead.

Some parts of a trip go round in circles - like driving around a car park looking for a space. That's a loop. And a loop needs a rule for when to give up: "we'll circle three times, then park on the street." Without that rule you circle forever. Workflows are exactly the same - a research step that keeps searching for a missing email needs "stop after 3 tries" or it runs forever and eats your API credits.

Once you've drawn your map, you hand it to the AI like you'd hand it to the friend who knows the roads best and ask: "What did I forget? Is there a shorter way? Where could we get stuck?" You did the thinking; the AI checks it. That's way better than saying "plan me a fun trip" and hoping it reads your mind.

## The things to hunt
1. **Any node where you can't write the input and the output in one sentence each** - that step isn't understood yet; don't build it.
2. **Missing data cases** - for every field you need (email, name, score), write what happens when it's empty.
3. **Duplicates** - what happens if this lead / user / record already exists?
4. **Fields that appear from nowhere** - e.g. a "score" that no earlier box actually calculates.
5. **Loops with no exit condition** - every loop needs "found it", "good enough (confidence)", or "max N tries".
6. **Branches with no destination** - every "if" needs both a yes-path and a no-path drawn.
7. **Asking AI to design the whole thing from zero** - instead, draw v1 yourself, then ask AI to challenge it.
8. **Support questions you can't explain** - if you can't say where the problem starts and what goes in/out, draw the map before asking for help.
