# I'm Stuck Fallacy - Guidance Professor, TRW AI-Automation (notes)

*Source: a 2 min 44 s audio lesson (28 Apr 2026). The transcript is machine-made and mishears some names: "Versaille" = **Vercel**, "in a din" = **n8n**, "anti-gravity" = **Google Antigravity**, "voter" = probably **operator**.*

## The one idea
**The AI that wrote your code is also your best debugger (someone who finds and fixes bugs). So when something breaks, don't type "I'm stuck". Give the AI the full error, the code or node that failed and the tool's docs, then ask it why it broke.**

## Pointers
- **The moment that matters:** you hit deploy and get a wall of red text (*deployment failed*, *webhook 500 error*, *API timeout*). What you do next shows whether you're a real **operator** (someone who runs systems for real) or just playing around.
- **Beginners do one of two things:** they **freeze** and stare at the screen, or they **screenshot the error, tag support and type "I'm stuck"**. That's the **"I'm stuck" fallacy** (a fallacy is a mistaken belief). The mistaken belief here is that being stuck means you need a human to rescue you.
- **The root mistake:** treating AI coding tools (Cursor, Claude Code and so on) as **typists** that write the first draft and then step aside. When the code breaks, people forget the AI is still there.
- **What AI agents really are:** **debuggers, investigators, a senior engineer sitting next to you.** Writing the code is only half of what they do.
- **Don't spend an hour on "error 504".** Select **every line** of the red error text, copy it, and paste it into the AI.
- **Add context in plain words:** *"I deployed this to Vercel, I got this 504 timeout error, here's the exact function that failed. Investigate and tell me exactly why it broke."*
- **What the AI then does:** it reads the **stack trace** (the list of functions the program was inside when it crashed), finds the **exact line**, explains **why**, and gives you **rewritten code**. Asking takes about five seconds.
- **Level 2, new or niche tools:** if the AI doesn't know a tool (n8n changes, Antigravity, a brand-new API), **don't give up**. Find that tool's **documentation** (the official instruction pages), copy the relevant page (webhooks, API routes) and **paste it into the AI**.
- **The level-2 prompt:** *"Read these docs, now look at my error, and tell me where I messed up."* You don't have to read the 50-page manual yourself. **Give the manual to the AI.**
- **Most wasted debugging time** comes from **not understanding the tool you're using**, and the docs fill that gap.
- **The new habit:** see an error, then **capture the error, capture the context, hand it to the agent**. No panicking and no giving up.
- **You have a debugger on your payroll.** Use it.

## Explained like you're 15
Imagine your car breaks down and a trained mechanic is sitting in the passenger seat. They helped you build the car. Most beginners never turn to them. Some just sit there hoping the engine starts again. Others phone a friend across town and say "my car's broken", with no details. The friend can't do anything with that.

The smart move is to turn to the mechanic and give them everything: "The dashboard light that looks like an oil can came on, there was a grinding noise when I braked, and here's the exact spot it happened." That's what you do when you paste the **whole** red error message into the AI along with the piece of code that failed. The mechanic reads the warning lights (the stack trace), points at the broken part (the exact line) and tells you how to fix it.

Sometimes the car is a brand-new model the mechanic has never seen. Beginners say "well, even the mechanic doesn't know, so I'm done". A real operator pulls the owner's manual out of the glovebox and hands over the right page: "Here's how this model's brakes are meant to work. Now what's wrong?" With the manual in hand, the mechanic can work it out. You never had to read the whole manual yourself.

So the habit you're training is this: car breaks, grab the warning lights (the error), grab the details (what you did and which part failed), grab the manual page if it's a new model (the docs), and hand all of it to the mechanic who's already in the car.

## The things to hunt
1. **"I'm stuck" messages:** any time you're about to post "it's broken" or "I'm stuck" in a help channel or to a person, stop and ask the AI first.
2. **Partial errors:** check that you pasted **every line** of the error, not just the first line or a screenshot. The useful clue is often near the bottom.
3. **Missing context:** your message must say **where** it ran (Vercel, n8n, a VPS (virtual private server, a rented computer online)), **what** you were doing, and include **the exact code or node** that failed.
4. **"The AI doesn't know this tool":** treat that as a sign you need to paste in the docs, not a reason to stop.
5. **Hours lost guessing:** if you've been trying random fixes for more than about 10 minutes without asking the AI, you've fallen into the fallacy.
6. **Using AI only to write code:** check whether you only ever ask your AI to *build* things. Start asking it to *investigate* too.
