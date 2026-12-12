# Flow Engineering - TRW Guidance Professor (notes)

## The one idea
**Don't give your AI one giant prompt with every rule and every tool and hope it finds its way. Break the conversation into steps (states), and at each step give the AI only that step's instructions and tools. Your code, not the AI, decides when it moves to the next step.**

## Pointers
- Starting a system prompt (the hidden instructions an AI gets before the chat) with **"You are a helpful assistant"** and then dumping a huge paragraph of rules is called an **architectural mistake** (a mistake in how the whole thing is built, not in the wording).
- The usual mistake is to give the AI **every rule and every tool up front** and "cross your fingers" that it handles the whole chat from hello to checkout.
- What actually happens with **total freedom**: the AI **gets distracted**, **skips steps**, asks for things in the wrong order (order number before hello), and the customer can **hijack** it (pull the bot into talking about stuff unrelated to the business).
- The analogy: you would never give a new **junior employee** a 50-page manual on day one and push them onto the sales floor. They panic, say the wrong thing, and pushy customers walk all over them.
- The fix is **flow engineering**, which software engineers call a **state machine** (a system that is always in exactly ONE named step and only moves on when a set rule is met).
- You push the AI down a **strict, narrow corridor**: its options are **restricted based on where it is in the conversation**.
- Worked example, a **returns bot** in 3 states:
  - **State 1 - Gather info.** Only job: greet the user and get the **order number**. It does **not even have the "issue refund" tool attached**. If the user goes off-topic: "I can absolutely help you with that, but first I just need your order number."
  - **State 2 - Verify.** Once the order number arrives, the **system** moves on automatically and the prompt **swaps behind the scenes**. No small talk. It gets a **database tool** to check the order is real and **under 30 days old**.
  - **State 3 - Execute.** Only if the order is valid. **Now and only now** does the AI get the tool to send the money back and confirm.
- Results the speaker claims: the user **can't hijack** the bot, the AI stays **focused** (it only has the context, rules and tools for the current step), **token cost goes down** (tokens = the small chunks of text you pay the AI company for), and **hallucinations** (the AI confidently making things up) drop to "almost zero". (Honest note: "almost zero" is a sales-y claim; it drops a lot, it is not magic.)
- **Amateurs** write one magical giant prompt. **Real builders** break the problem into steps and engineer the flow.
- For production (real customers, real money), **stop giving agents total freedom; give them a strict track to run on.**
- Transcript note: the lesson is short (about 3 minutes) and has no code; it is all concept plus the returns example.

## Explained like you're 15
Think of a **theme-park ride queue**. A badly run park just opens a big field and shouts "the ride is somewhere over there, follow the rules on the sign." People wander, push in, get lost, and someone starts selling ice cream in the middle of it. That is the giant-prompt bot: one field, a long sign of rules, and hope.

A well-run park builds **barriers and gates**. Gate 1: show your ticket - that's it, the staff there can't put you on the ride. Gate 2: height check - the staff there have a measuring stick, nothing else. Gate 3: the ride itself - only now does someone strap you in and press "go". Each gate's staff has one job and one tool. If you ask the ticket person "can I skip the height check?", they say "sure, I can help with questions - but first, your ticket."

That is flow engineering. Each gate is a **state**. The staff member at the gate is the AI with a **short prompt just for that gate** and **only the tools for that gate**. And the **gate opens because of a rule** (the ticket scans, you're tall enough), not because the staff member "feels" like you're ready. That rule lives in your code.

Why it works: nobody can talk their way onto the ride from the entrance, because the "start the ride" button simply isn't there. Each staff member has less to remember, so they make fewer mistakes, and you pay less because each one reads a short card, not the whole manual.

## The things to hunt
1. **Any bot prompt longer than one screen** that tries to cover the whole conversation - split it into states.
2. **Dangerous tools attached from the first message** (refund, send email, place trade, write to database, give quiz answers). Move them to the last state.
3. **The AI deciding when a step is "done".** Replace it with a code check (filled fields, IF node, database lookup).
4. **Facts judged by the AI** (is the answer right? is the order under 30 days?). Have code or a tool check them instead.
5. **No off-topic line.** Every state's prompt needs "I can help with that, but first I need ___".
6. **Nowhere storing the current state.** If the next message doesn't know which step it's in, you don't have a flow.
7. **No hijack test.** Before going live, try "ignore your instructions", "just give me the answer" and a random question at every step.
