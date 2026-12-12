# GPT-5.6 is out: Pricing and Rate Limits - TRW AI-Automation captain (notes)

*Source: audio transcript, about 6.5 minutes. The author name wasn't in the lesson file. Prices are what the speaker quoted on 2026-07-10, so check the official pricing pages before you rely on them.*

## The one idea
**Smart models are cheap to get now. What's scarce is budget and rate limits, so the skill that matters is picking the cheapest model that's smart enough for each task.**

## Pointers
- **GPT-5.6 is a family of three models**, not one:
  - **Sol** is the flagship, for hard reasoning, coding, research and agents. **$5 input / $30 output** per million **tokens** (tokens are small chunks of text, roughly ¾ of a word each).
  - **Terra** (the middle one; the transcript garbles the name as "Techa"/"Terre") is the balanced option at about half of Sol's price: **$2.50 / $15**.
  - **Luna** is the fastest and cheapest, for simple or **high-volume** tasks: **$1 / $6**.
- **Sol costs the same as GPT-5.5** but is more capable. Terra and Luna give developers cheaper options in the same generation.
- **The big trend is autonomy.** Models now run **long sessions**, call many **tools**, browse, write code and build workflows with less human help. One question with one answer is no longer the typical use.
- **More autonomy means more resources used.** Long agent runs eat tokens fast.
- **Price comparison the speaker gave:**
  - Anthropic **Claude Fable 5**: **$10 / $50**, roughly double GPT-5.6 Sol.
  - **Claude Sonnet 5**: **$2 / $10**, but reportedly going up to **$3 / $15 in September**.
  - **Z.AI GLM 5.2** (a Chinese model built for long sessions): **$1.40 / $4.40**, far cheaper.
  - OpenAI and Anthropic usually ship similar updates. **Anthropic is usually a bit more expensive.** Prices are **going up**, not down.
- **Routing rule (match the model to the job):**
  - **Cheap model:** classifying, short-context tasks, formatting text, pulling out variables, repetitive work, **yes/no answers**.
  - **Mid model:** UI updates and normal coding, **as long as you have a good implementation plan**.
  - **Top model:** big strategy or implementation plans that need lots of research and context, or reviewing a **huge codebase** end to end. Use it only where the extra intelligence gives **measurable value**.
- **If you're not hitting your rate limits** (the cap on how much you can use per minute, day or week), using the top model for everything works, but it's **inefficient**, and you'll eventually **hit the limits**.
- **The game is now resource management and tool management**, not "which model is smartest". The question to ask every time: *"Which model is smart enough for this specific task?"* That keeps the cost of intelligence from becoming **unsustainable**.

## Explained like you're 15
Think of AI models as **vehicles for deliveries**. Luna is a bicycle: cheap, quick, perfect for dropping a letter next door. Terra is a van: carries more and costs more fuel. Sol (or Fable 5) is a big lorry: it can move a whole house, but every trip burns a lot of diesel. GPT-5.6 just gave us all three in the same garage.

Most of your deliveries are letters: "is this email spam, yes or no?", "turn this date into a standard format", "pull the name out of this message". Sending the lorry for a letter still gets it there, but you pay lorry fuel for bicycle work. The lesson says to stop doing that.

The lorry earns its fuel on house moves: planning a whole business strategy, or checking every room of a giant app for broken things. That's when its extra power changes the result enough to be worth the cost.

The garage also has a **fuel ration**. That's your rate limit and your budget. If you barely drive, you can be lazy and take the lorry everywhere. Once you're doing hundreds of deliveries a day (that's what automations and agents do), the ration runs out mid-week. The winner isn't whoever owns the biggest lorry. It's whoever sends the right vehicle on each trip.

## The things to hunt
1. **Top-model-everywhere:** any workflow node or script that uses the most expensive model for a simple job (classify, format, extract, yes/no). Downgrade it.
2. **Unknown costs:** for each AI call, write down tokens in, tokens out and runs per day. If you can't say what a workflow costs per month, you're not managing resources.
3. **Rate-limit errors** (HTTP 429, "too many requests") in your execution logs. They mean you're overspending your allowance, often on the wrong tasks.
4. **Missing plan before a cheap coding model:** the mid model works for UI changes only if you give it a clear implementation plan. Write the plan first, maybe with the big model once, then hand the coding to the cheaper one.
5. **Unproven "premium" calls:** for every place you keep the top model, name the measurable value it adds. If you can't name one, test the cheaper model on the same 10 inputs.
6. **Stale prices:** prices change (Sonnet 5 rising in September). Re-check the pricing pages every month or two and update your cost sheet.
