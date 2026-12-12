# Set and Forget Myth - Guidance Professor (notes)

## The one idea
**An AI automation is not a bridge you build once and walk away from. It is an engine that wears down by itself, because the APIs, the AI models and the business around it keep changing. So you monitor it, maintain it, and charge a monthly retainer (a fixed fee paid every month to keep it running) for doing that.**

## Pointers
- **The amateur mindset:** build it, hand it over, take the fee, disappear. Expect it to keep working forever.
- **Nothing in tech stays still:** docs change weekly, **user interfaces** (the screens and buttons of a tool) get rebuilt overnight, and **APIs deprecate endpoints** (a service switches off an old web address your automation calls) without warning.
- **AI systems degrade (get worse) over time, even if you never touch them.** Normal software keeps doing the same thing. AI systems don't.
- **Prompt drift:** a prompt that worked perfectly in January can start **hallucinating** (confidently making things up) in June, because the provider quietly updated the **model weights** (the numbers inside the AI that decide how it answers).
- **The business changes too:** the client changes their prices or their rules, forgets to tell you, and now the AI sales agent is **quoting old prices and giving money away**.
- **What happens if you don't maintain it:** about three months later it breaks, the client panics, and **your reputation takes the hit**, not the API's.
- **No retainer = a time bomb.** When it breaks you end up doing **emergency debugging for free** just to save your name.
- **Operators sell uptime, not projects.** Uptime means the share of time the system is working.
- **The pitch:** the **build fee starts the engine**, the **monthly retainer keeps it running**. Explain prompt and API degradation to the client upfront, before they ever have to experience it.
- **Build telemetry in:** automatic health checks and alerts, so **you hear about a break before the client does** and fix it quietly.
- **The goal:** you become the **mechanic they can't do without**, and that gives you **recurring revenue**.
- *Note: the transcript is short (about 2 minutes). The ideas above cover all of it; it gives no exact retainer prices or monitoring tools.*

## Explained like you're 15
Think about a car versus a bridge. People build a bridge once and then mostly leave it alone. A car is different. It burns oil, the tyres wear down and the roads keep changing. Nobody buys a car and expects it to run for ten years without a single service. The lesson says AI automations are cars, not bridges.

What wears the car down? The **roads change**: OpenAI, Google or Telegram update their APIs, and a web address your workflow relied on just stops answering. The **engine changes by itself**: the AI model gets a silent update and your perfect prompt starts saying slightly wrong things. And **the driver changes the destination**: the business raises its prices but your bot still quotes the old ones. Nobody did anything "wrong". Things moved, and the car didn't follow.

A good mechanic doesn't wait for your car to break down on the motorway. They put in a **dashboard warning light** (telemetry) so they know the oil is low before the engine seizes. They also sell you a **service plan** (a retainer): a small monthly fee, and in return they keep the car running. The car owner is happy because the car never breaks down. The mechanic is happy because money comes in every month, not just once.

The amateur is the guy who sells you a car with no service plan and no warning lights, then stops answering his phone. When the car dies three months later you blame him, and you tell everyone you know. Don't be that guy.

## The things to hunt
1. **Workflows with no error alert.** Any n8n workflow that can fail without telling you is a silent time bomb.
2. **Prompts with no "golden test".** Do you have a few fixed questions with known correct answers that you re-run regularly to catch drift?
3. **Hard-coded business facts.** Prices, plans, dates and rules written straight into a prompt or node that will go out of date. Move them into one place that's easy to update, like a Google Sheet or a single config node.
4. **APIs you depend on but never re-check.** Old endpoints, old model names (like an old `gpt-` or `claude-` version) and node versions that have been marked deprecated.
5. **Proposals with only a one-off fee.** Every client offer should have a build fee *plus* a monthly maintenance and monitoring line.
6. **"How would I know?"** For each system, ask: if this broke at 3am, how would I find out, and would I find out before the user does?
