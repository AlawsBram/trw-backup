# Silent Failures (Flying Blind Without Tracing) - Guidance Professor, TRW AI-Automation (notes)

## The one idea
**When an AI app goes wrong it doesn't crash. It just gives a confident wrong answer while every light stays green. If you aren't recording every step of every conversation, you can't find the real cause. You end up guessing, and guessing usually "fixes" the wrong thing.**

## Pointers
- A **silent failure** is when the system does something wrong but throws **no error**: no crash, no red text, and every API (the connection one program uses to talk to another) answers **200 OK** (the code that means "all fine").
- Normal software crashes loudly and gives you a **stack trace** (a printout pointing at the exact line that broke). **LLMs** (large language models, the AI behind ChatGPT or Claude) don't crash. They **confidently output garbage**.
- The lesson's example: a customer service bot told a shopper to **go buy from a competitor**. The backend showed nothing wrong.
- A bad answer has several possible causes, and from the outside they all look the same:
  - the **database/search tool** pulled the wrong document, or nothing at all
  - the **context window** (how much text the AI can "see" at once) overflowed and the **system prompt** (the hidden rules you give the AI) got **truncated** (cut off)
  - the user typed **weird slang** that confused the model
  - the model just **hallucinated** (made something up)
- **Amateurs guess.** They add a line like "never mention competitors" to the prompt and hope. That patches the symptom and leaves the real bug in place.
- **Professionals build for observability** (being able to see what's going on inside the system). If you deploy AI to real users without **tracing every turn**, you aren't really doing engineering.
- Use an **LLM observability platform**. The lesson names **LangSmith, Helicone and Braintrust**.
- A **trace** is an **x-ray of one interaction**. It is much more than the final chat message:
  - the **exact raw prompt** sent to the model, **hidden system instructions included**
  - the **exact JSON payload** (the data package) the model sent to your **tools**
  - the **exact data the tool or database sent back**
  - the **latency** (how long each step took) **to the millisecond**
  - the **token count** (how many word-pieces the call used, which is also what you pay for) for each call
- With a trace, the angry-client call becomes a **30-second diagnosis**: the product search tool **timed out** and returned **empty**, so the AI had nothing to recommend and **hallucinated a competitor** to seem helpful.
- **Real fix:** the **database query was too slow**. The prompt and the model were both fine. Fix the query and the bug is gone for good.
- The lesson's analogy: building AI without observability is like **driving at night with the headlights off**. You stay on the road for a bit, then you crash, and you never see what you hit.

## Explained like you're 15
Picture a pizza delivery shop at night. The order comes in, the cook makes the pizza, the driver delivers it. One evening a customer rings up angry because they got a pineapple pizza and they ordered pepperoni. Nobody in the shop saw anything go wrong. The oven didn't catch fire, the driver didn't crash, the till didn't beep. Every part "worked", and the customer still got the wrong pizza. That's a silent failure.

The lazy manager tapes a sign over the oven saying "DON'T MAKE PINEAPPLE PIZZA" and hopes that sorts it out. But they never found out why it happened. Maybe the phone line was crackly and the order got misheard. Maybe the order slip got torn in half. Maybe the pepperoni ran out and the cook grabbed whatever was there. Maybe the cook just wasn't paying attention. The sign only stops this one symptom. Next week the same hidden problem turns up as a wrong drink or a missing side.

The smart manager puts a receipt with timestamps on every order. It records the exact words the customer said, what got written on the slip, what the cook asked the storeroom for, what the storeroom handed over, and how long each step took. When the angry call comes, they pull that order's receipt and spot it in seconds: "storeroom check, 4 minutes, came back EMPTY". The pepperoni was missing, so the cook improvised. The cook was fine and the order-taker was fine. The real problem was the stock system. Fix that and the problem doesn't come back.

In an AI app, the receipt is called a **trace**. The order-taker is your prompt, the cook is the AI model, and the storeroom is your tools and database. Tracing means you keep a receipt for every single conversation. Then when something goes wrong you look it up instead of guessing.

## The things to hunt
1. **Any AI that real people use with no per-turn log.** If you can't pull up the exact conversation, the exact prompt and the exact tool data for a complaint, you're flying blind.
2. **Logs that only keep the final answer.** You also need the full raw prompt (system prompt included), each tool's input and output, the latency and the token count.
3. **Tools that can return empty or time out without anyone noticing.** An empty search result handed to an AI is an invitation to make something up. Detect it, flag it, and don't let the AI improvise past it.
4. **"Fixes" that are only a new line in the prompt.** Before you touch the prompt, check the trace and ask whether the real cause was the data, the tool, the context length or the user's wording.
5. **Prompts close to the context limit.** Long chat histories plus a long system prompt can push the rules out of what the model sees. Log token counts so you can tell.
6. **Missing alerting.** A 200 OK means nothing for AI. Add your own checks (empty tool result, slow step, banned words in the answer) that mark a turn as suspicious.
