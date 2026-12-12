# Agent Cost Audit Sheet
Use one copy per workflow / agent. From the lesson "Don't Ignore The Cost of AI Agents".

**Workflow name:** ______________________  **Where it runs:** flow.titanstudy.com / client: ________
**What counts as ONE finished outcome?** (e.g. "an enquiry that got a correct reply") ______________________
**What is one finished outcome worth?** (profit from it, or time saved × your hourly rate) $ ________

## 1. Step list (Pass 1 + Pass 3)
| # | Node / step | Uses AI? (model) | Copying or judgment? | Can code / IF / regex do it? | New choice |
|---|-------------|------------------|----------------------|------------------------------|------------|
| 1 |             |                  |                      |                              |            |
| 2 |             |                  |                      |                              |            |
| 3 |             |                  |                      |                              |            |
| 4 |             |                  |                      |                              |            |
| 5 |             |                  |                      |                              |            |

Rule: **copying** (extract, format, sort, obvious yes/no) → code first, cheap model second. **Judgment** (messy request, qualify/decide, personal reply) → strong model.

## 2. Count 10 real runs (Pass 2)
| Run | AI calls | Retries | Tool / HTTP calls | Input tokens | Output tokens | Finished OK? |
|-----|----------|---------|-------------------|--------------|---------------|--------------|
| 1   |          |         |                   |              |               |              |
| 2   |          |         |                   |              |               |              |
| 3   |          |         |                   |              |               |              |
| 4   |          |         |                   |              |               |              |
| 5   |          |         |                   |              |               |              |
| 6   |          |         |                   |              |               |              |
| 7   |          |         |                   |              |               |              |
| 8   |          |         |                   |              |               |              |
| 9   |          |         |                   |              |               |              |
| 10  |          |         |                   |              |               |              |

## 3. Red-flag checklist
- [ ] The most expensive model is used on a step that only copies/extracts text
- [ ] An AI call does something an IF node, regex or lookup could do
- [ ] AI Agent node has no (or a high) Max Iterations limit
- [ ] "Retry On Fail" is set above 2 on an AI node
- [ ] Tools/searches run on every run, even for spam or junk input
- [ ] Spam/incomplete input reaches the expensive model at all
- [ ] No per-run cost is logged anywhere
- [ ] I can't say the cost per finished outcome in one sentence

## 4. The sum (put numbers into cost-per-outcome-calculator.html)
- Cost per run (before): $ ______   (after): $ ______
- Success rate (before): ____%   (after): ____%
- **Cost per finished outcome (before): $ ______   (after): $ ______**
- Value per outcome: $ ______  → cost is ____% of value. Aim for well under 10%.

## 5. n8n Code node: per-run cost log (paste at the end of the workflow)
```javascript
// Edit node names and prices (USD per 1M tokens) to match YOUR workflow and your provider's current pricing page.
const steps = [
  { node: 'Classify lead (cheap model)', inPrice: 0, outPrice: 0 },
  { node: 'Write reply (strong model)',  inPrice: 0, outPrice: 0 },
];
let cost = 0, calls = 0, inTok = 0, outTok = 0;
for (const s of steps) {
  let items;
  try { items = $(s.node).all(); } catch (e) { continue; } // node did not run this time
  for (const it of items) {
    const u = it.json.usage || it.json.tokenUsage || {};
    const i = u.prompt_tokens ?? u.input_tokens ?? u.promptTokens ?? 0;
    const o = u.completion_tokens ?? u.output_tokens ?? u.completionTokens ?? 0;
    calls++; inTok += i; outTok += o;
    cost += (i * s.inPrice + o * s.outPrice) / 1_000_000;
  }
}
return [{ json: {
  date: new Date().toISOString(),
  ai_calls: calls, input_tokens: inTok, output_tokens: outTok,
  est_cost_usd: Number(cost.toFixed(6)),
}}];
```
Then add a **Google Sheets → Append Row** node to save each run. Note: where the token counts appear depends on the node type and n8n version - open one execution and check the AI node's output JSON for the `usage` field, then adjust the names above.
