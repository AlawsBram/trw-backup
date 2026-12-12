# Token Economics - TRW AI-Automation Guidance Professor (notes)

## The one idea
**Your AI bot gets expensive because of how you built it, not because AI is expensive.** Stop sending the whole conversation to the smartest model on every message: shrink what you send (**context windowing**) and let a cheap model handle the easy stuff, so the expensive one only wakes up for hard questions (**model routing**).

## Pointers
- **The two-week phone call:** about two weeks after launch, the client opens their **API dashboard** (the page showing what the AI provider is billing them), sees something like **$1,000 for a basic customer-service bot**, blames "expensive AI" and wants it switched off. What's really costing them is your **architecture** (how the system is put together).
- **Tokens** = the small chunks of text an AI model reads and writes (about ¾ of a word each). You pay **per token**, both for what you send in (**input**) and what comes back (**output**).
- **Models have no memory.** On every message you have to send everything again: the **system prompt** (the hidden rulebook), the **tool descriptions** (instructions for things like database lookups) and the **whole chat history**.
- **The amateur setup:** the most expensive model + a **2,000-word system prompt** + **5 giant tool descriptions** (database schemas, API parameters) re-sent on every single turn.
- **The cost snowball:** by message 15 a user typing "thanks" makes you re-send a **50-message history + the 2,000-word prompt + all the tools**. The lesson's number is roughly **15 cents just for the bot to say "you're welcome"**. Multiply by hundreds of chats a day and the client goes broke.
- **"You don't need a genius to do the job of a receptionist."** Most messages are easy: hello, opening hours, simple FAQs.
- **Fix 1: Context windowing / truncation** (only sending a "window" of recent chat instead of all of it). Once a chat goes **past about 10 messages**, quietly **summarise the oldest messages into one short paragraph**, drop the raw old messages, and send **summary + last few messages** only. The lesson says this roughly **halves** what you send.
- **Fix 2: Model routing (the big one).** A **cheap, fast model** (the lesson names Claude Haiku and Gemini Flash) sits at the **front desk**:
  - it reads each message and **classifies the intent** (works out what kind of request it is: greeting? FAQ? complex?),
  - **easy → it answers itself** for a fraction of a penny,
  - **hard** (complex database query, a tricky refund calculation) → it **routes** the task to the **expensive model** (GPT / Claude Opus) for the heavy reasoning,
  - the expensive model's answer is **handed back** to the cheap model, which delivers it to the user.
- **Amateurs pick one model from a dropdown and let it run wild. Architects orchestrate** (coordinate) several models: **cheap ones for triage** (sorting), **expensive ones only for deep logic**.
- **Bottom line:** without token economics you're building **expensive toys**. With it you build systems that **make the client money** instead of burning **API credits**.
- **Honest check on the numbers:** the "$0.15 per 'you're welcome'" depends on the price of the model you use. At late-2026 prices (Claude Opus 5.5 = $4 per million input tokens) a ~10,000-token resend costs about $0.04, and it was ~$0.15 on older top models. Smaller per message, but the **shape of the problem is the same**: cost grows with every turn, so long chats are where the money goes.
- **Extra lever the lesson doesn't mention: prompt caching** (the provider remembers the part of your prompt that never changes and charges much less to re-read it). It goes perfectly with a big, fixed system prompt. See `build/` for the numbers.

## Explained like you're 15
Imagine a pizza shop where every phone call goes straight to the **head chef**, the most expensive person in the building. And the chef has no memory, so before every single answer someone has to read out the whole 20-page shop rulebook, the full recipe binder and everything the caller has said so far. A customer asks "what time do you close?" and you've just paid the head chef for ten minutes of listening to answer a two-second question. By the caller's 15th sentence ("ok thanks, bye"), the read-out is enormous. That's the amateur chatbot.

**Fix 1 (context windowing):** instead of reading the whole call back word for word, you keep a sticky note: "Caller is Sam, wants 2 large pizzas, asked about gluten-free." You read the sticky note plus the last couple of things Sam said. Same useful information, a fraction of the reading time.

**Fix 2 (model routing):** you put a cheap, fast **receptionist** on the phones. "What time do you close?" The receptionist answers. "Hi!" The receptionist answers. "I'm allergic to three things and need a custom order for a 40-person party with a discount" — *that* call gets passed to the head chef, who works it out and gives the answer back to the receptionist to tell the caller. The chef now only works on the calls that actually need a chef.

Same shop, same quality where it matters, but the wage bill drops massively. The owner stops thinking "phone orders are too expensive, shut them down" and starts thinking "this phone system makes me money." That's the difference between an expensive toy and a system that earns its keep.

## The things to hunt
1. **The "one model for everything" setup:** is every message, including "hi" and "thanks", going to your most expensive model? That's the first leak to plug.
2. **Full history on every turn:** check what you actually send on turn 20. If it's all 40 previous messages, add a summary-plus-last-few window.
3. **Bloated system prompts and tool descriptions:** count the tokens in your system prompt and tool schemas. Anything re-sent every turn gets multiplied by the number of turns.
4. **Tools sent when they aren't needed:** a greeting doesn't need the database schema. Only attach tools to the route that uses them.
5. **No intent-sorting step:** add a cheap classifier (easy / hard) before the expensive call.
6. **Nobody looking at the bill:** open the API usage dashboard during week 1, not week 2, and work out cost **per conversation**, not just per message.
7. **No quality check after cutting costs:** run the same set of real questions before and after. Cheaper is only a win if the answers are still right.
