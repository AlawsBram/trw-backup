# Build - Follow The Clue Not The Script

This is an IDEA lesson, so the build is three reusable assets, used in this order:

1. `client-fingerprint.md` - describe your best client honestly, turn it into a clue map and stop rules. Do this first; everything else depends on it.
2. `lead-scoring-rubric.md` - score 5 prospects BY HAND to prove your clues work before you spend API money.
3. `clue-research-agent-prompt.md` - paste into an n8n **AI Agent** node once the manual test works.

## n8n wiring (flow.titanstudy.com)
`Manual Trigger → Google Sheets (read seed prospects) → Loop Over Items → AI Agent [Chat Model + SerpAPI tool + HTTP Request Tool, Max Iterations = 8, Require Specific Output Format on] → Structured Output Parser (JSON from the prompt) → IF ({{$json.output.total}} >= 70) → Google Sheets "Qualified" | Google Sheets "Parked"`

Needs: an LLM API key (Anthropic or OpenAI credential in n8n) and a SerpAPI key (free tier: 100 searches/month). Everything else is free on your self-hosted n8n.
