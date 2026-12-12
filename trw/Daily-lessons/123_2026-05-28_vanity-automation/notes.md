# Vanity Automation - Guidance Professor (posted by IIIIIIIIIII) (notes)

## The one idea
**A big, beautiful workflow that saves almost no time is not an asset, it is a liability (something that costs you more than it gives).** **Before you build anything, do the math: only automate expensive, boring, high-volume tasks, because ROI (return on investment: what you get back compared to what you put in) is the only score that counts.**

## Pointers
- A **vanity automation** is a workflow built to look impressive (screenshot, Twitter post, "50 nodes all green") instead of to solve a problem that matters.
- The lesson's example: **80 hours of building to save a client 12 minutes a month.** At that rate it would take roughly **400 months (33 years)** just to pay back the build time.
- **Amateurs build for the screenshot**: newest framework, shiniest model, most complex architecture. **Operators build for the P&L** (profit and loss statement: the money in vs money out of a business).
- **Automation is not free.** Every **node** (one box/step in an n8n workflow), every **API call** (one request to another company's service), every **agent** (an AI step that decides things on its own) is a **new point of failure**.
- Things that break: an **API key expires**, a **webhook** (a URL another app sends data to) changes, the **model hallucinates** (the AI confidently makes something up). Then **you** have to fix it.
- If a fix takes **1 hour** and the automation saves **5 minutes a week**, you are running at **negative ROI** - the automation costs more than doing it by hand.
- Only build if it does one of three things: **directly makes money**, **saves massive time**, or **removes a major operational bottleneck** (the narrow point that slows the whole business down).
- **Do the math before opening any editor.** Ask the client two questions:
  1. **How many times a day does this task happen?**
  2. **What is the hourly rate of the person doing it?**
- **Leave it alone:** an operations manager spending **15 minutes a week** on a custom report. Let the human do it.
- **Bleeding neck** (a problem so painful the business will pay right now to stop it): **5 sales reps × 3 hours a day** copying leads from inbox to CRM (customer relationship management software, where leads are tracked), checking LinkedIn and writing emails = **15 hours of paid labour a day**.
- Automating a bleeding neck gives the client back **payroll** and gives their team **time to close deals** - that makes you **indispensable** (they can't easily replace you).
- **Hunt for problems that are expensive, boring and high-volume.** Not excuses to use cool tech.
- **Nobody cares how many nodes or agents you used.** The test: **did the business get faster, leaner or more profitable?** If not, **delete the canvas** and find a real problem.

## Explained like you're 15
Imagine you build a giant Rube Goldberg machine (one of those crazy contraptions with marbles, dominoes and ramps) just to turn on your bedroom light. It took you three weekends. It looks amazing on video. But flicking the switch by hand takes one second. And every time a domino falls over wrong or the cat knocks the ramp, you spend half an hour fixing it. That machine is a vanity automation: cool to film, useless to live with.

Now picture a different problem. Your family runs a bakery and every morning someone spends three hours hand-writing price labels for 200 loaves. A simple label printer hooked up to the price list would save three hours every single day. It's boring. Nobody will clap at a label printer. But it gives that person 15 hours a week back to actually bake and sell.

The lesson says: before you build any contraption, count. How often does the job happen, and how much is the time of the person doing it worth? The light switch happens once, takes a second, and costs nothing - leave it. The labels happen daily, take hours, and cost real wages - build for that.

And remember the cat. Every extra marble, ramp and domino (every extra node, API and agent) is one more thing that can go wrong, and you are the one who gets called to fix it. So the best machine is the simplest one that solves the most expensive problem.

## The things to hunt
1. **Workflows you built because the tech was cool**, not because someone was losing time or money - list them and ask "what does this actually save per month?"
2. **Missing math** - any automation you started without writing down: runs per day/week, minutes per run, and hourly cost of the person.
3. **Negative ROI** - automations where the time you spend fixing them (expired keys, changed webhooks, AI errors) is more than the time they save.
4. **Extra nodes and agents** - steps you can remove or replace with something simpler, since each one is a new way to break.
5. **Bleeding necks you are ignoring** - the boring, daily, many-hours jobs (in your own business or a client's) that you haven't touched because they're not exciting.
6. **Your sales pitch** - if you talk to clients about nodes, agents and models instead of hours and money saved, rewrite it around ROI.
