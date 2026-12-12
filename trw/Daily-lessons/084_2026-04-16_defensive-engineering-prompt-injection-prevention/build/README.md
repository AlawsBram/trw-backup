# TitanStudy Tutor Guard: a working 3-layer prompt-injection defence for n8n

This folder holds the lesson's three layers, built as one n8n workflow that sits in front of the TitanStudy AI tutor.

```
TitanStudy server ──POST──► Webhook ─► Normalise input ─► Layer 1: Bouncer (Haiku) ─► Parse verdict ─► Safe?
                                        (cap length,        (cheap model judges         (fails closed)   │yes        │no
                                         strip hidden chars,  SAFE / ATTACK)                             ▼           ▼
                                         kill < >, tripwire)                           Layer 2: Tutor     Respond: blocked
                                                                                       (<user_message> sandbox)
                                                                                              ▼
                                                                                       Layer 3: Hard-coded boundary
                                                                                       (allowlist, XP 1-10, no answers
                                                                                        during a live quiz, canary check)
                                                                                              ▼
                                                                                       Respond: tutor reply
```

## Files
| File | What it is |
|---|---|
| `n8n/workflow.json` | Import this into n8n (flow.titanstudy.com). 10 nodes, built-in nodes only. |
| `n8n/code/*.js` | The three Code nodes as normal files, so they're easy to read and edit. |
| `n8n/make_workflow.py` | Rebuilds `workflow.json` after you edit a prompt or a code file: `python3 n8n/make_workflow.py` |
| `prompts/bouncer-system-prompt.md` | The security-scanner prompt (layer 1). Works in any tool, not only n8n. |
| `prompts/tutor-system-prompt.md` | The tutor prompt with the XML sandbox rules (layer 2) and the action list. |
| `tests/test_code_nodes.js` | 20 offline checks of the code layers. No API key needed: `node tests/test_code_nodes.js` |
| `tests/attack_live.py` | Fires 10 real attacks and normal questions at your live webhook. |

## Set it up (about 15 minutes)
1. n8n → **Workflows → Import from File** → `n8n/workflow.json`.
2. **Credentials → New → Header Auth**. Name: `x-api-key`. Value: your Anthropic key from https://console.anthropic.com. Save it as `Anthropic API key (x-api-key)`.
3. Open both HTTP nodes (`Layer 1: Bouncer`, `Layer 2: Tutor`) and select that credential. The import has a placeholder ID, so you must re-select it.
4. Click **Execute workflow**, then run `python3 tests/attack_live.py https://flow.titanstudy.com/webhook-test/titan-tutor`. You want `10/10 as expected`.
5. Activate the workflow. Your **server** (not the browser JavaScript) calls `/webhook/titan-tutor` with `student_id`, `message` and `active_quiz_id`, which it reads from its own database.
6. When the response has an `approved_action`, the server runs the **same checks again** before it changes anything (XP limit, quiz still active?). Never trust the workflow alone either.

## What it costs
Each message makes one Haiku call (about 80 output tokens), and safe messages also make one Sonnet call. The bouncer adds well under a cent per message. Messages caught by the regex tripwire still go to the bouncer (it's simple that way), but they are always blocked.

## Known limits (be honest with clients about these)
- The bouncer is an AI too, so a clever attack can fool it. That's why the tripwire overrides it and why layer 3 exists.
- Layer 2 only lowers the risk. A model can still be talked into a bad *reply*. Layer 3 stops bad *actions*, and the canary check stops the easiest prompt leaks.
- Angle brackets in student messages become `‹ ›`. That's fine for a tutor, but maths like `x < 5` will show the look-alike symbol. If that bothers you, swap them for `&lt;` instead.
