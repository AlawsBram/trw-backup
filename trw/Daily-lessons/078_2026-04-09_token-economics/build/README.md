# build/ - Token Economics toolkit

This was an IDEA lesson (architecture and money, no step-by-step build in the video), but it points straight at two reusable assets, so both are here and ready to use:

| File | What it is | How to use it |
|---|---|---|
| `index.html` | **Token cost calculator.** Works out cost per conversation / day / month for (1) the amateur setup, (2) + context windowing, (3) + model routing, with an optional prompt-caching switch. Includes the summary-upkeep and router calls in the cost so the saving isn't overstated. | Double-click it to open in any browser. No internet, no API key, no install. Hit a preset or type your own numbers. |
| `router-prompt.md` | **Copy-paste prompts** for the TitanStudy tutor: the front-desk router (SMALLTALK / FAQ / EASY / HARD), the cheap-model answer prompt with an `ESCALATE` safety net, and the running-summary prompt for context windowing. | Paste into your n8n nodes or code (see `../HOW-TO.md` section 5). |

## Results with the TitanStudy preset (checked by running the calculator's maths)

Assumptions: 2,700-token tutor prompt + 3,000 tokens of tools, 30 student messages per session, 200 sessions a day, Claude Opus 5.5 ($4 / $20 per million tokens) as the big model, Claude Haiku 5.5 ($0.10 / $0.50) as the cheap one, 70% of messages easy.

| Setup | $ per session | $ per month |
|---|---|---|
| Amateur (Opus for everything, full history) | $1.23 | ~$7,360 |
| + context windowing | $0.89 | ~$5,320 |
| + model routing | $0.27 | ~$1,640 |
| + routing + prompt caching | $0.09 | ~$520 |

Windowing alone only saves ~28% here, because the big fixed prompt + tools is most of every request. **Routing is the big lever**, just as the lesson says, and caching is the next one.

These are estimates. Your real numbers are on your provider's usage dashboard. Put them into the calculator to check.

## Possible next build (not done yet)
An importable n8n workflow for flow.titanstudy.com: Webhook → Code (window) → Text Classifier (Haiku) → Switch → Basic LLM Chain (Haiku) / AI Agent (Opus) → Respond to Webhook. The node-by-node recipe is in `../HOW-TO.md` section 5. It was left as a recipe because the exact credentials, memory store and webhook path depend on the existing tutor workflow.
