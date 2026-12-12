# Build - Latency Trap (TTFT)

This is an IDEA lesson, so the build is a set of tools to measure and fix latency today.

| File | What it is |
|------|-----------|
| `main.py` + `requirements.txt` | **TTFT meter.** Measures Time To First Token vs total time for your n8n webhook or any OpenAI-compatible API (Groq, OpenAI). Has a no-setup `--demo`. |
| `latency-audit-checklist.md` | Fill-in checklist: measure -> list steps -> 4 passes (small models, parallel, cut dead weight, stream) -> re-measure. |
| `router-prompt.md` | Ready-to-paste micro-model router prompt for the TitanStudy tutor on Groq's free 8B model, plus the n8n node setup. |

## Run it
```bash
cd build
python3 main.py --demo                          # no key, no install needed
pip install -r requirements.txt                 # for the real modes
python3 main.py --url https://flow.titanstudy.com/webhook/<tutor-path> --message "Explain question 4" --runs 5
API_KEY=gsk_xxx python3 main.py --openai-base https://api.groq.com/openai/v1 --model llama-3.1-8b-instant --message "Classify: I can't log in"
```
- `--field` changes the JSON key the message is sent under (default `message`) to match your webhook.
- TTFT in `--url` mode = first byte of the response body. If your webhook doesn't stream, TTFT will ~= total and the tool tells you so.

## Reading the result
- TTFT <= 0.4 s: great. <= 1.5 s: OK. Under 4 s: nervous users. 4 s+: **latency trap**.
