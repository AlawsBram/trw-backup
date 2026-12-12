# Latency Audit Checklist (run on any user-facing AI flow)

Flow name: ____________________   Date: __________

## A. Measure (before)
- [ ] TTFT (seconds until first word/visible movement): ______ s   (target <= 0.4 s for movement, <= 1.5 s for real words)
- [ ] Total time: ______ s
- [ ] Is anything shown before the end? yes / no  (no = not streaming)

## B. List every step
| # | Step | Model / service | Time (s) | Needs output of step # | Hard thinking or just sorting? |
|---|------|-----------------|----------|------------------------|--------------------------------|
| 1 |      |                 |          |                        |                                |
| 2 |      |                 |          |                        |                                |
| 3 |      |                 |          |                        |                                |
| 4 |      |                 |          |                        |                                |
| 5 |      |                 |          |                        |                                |

## C. The four passes
- [ ] **Brain-surgeon pass:** every "just sorting" step moved to a small fast model (e.g. Groq `llama-3.1-8b-instant`) returning JSON only.
- [ ] **Parallel pass:** steps whose "Needs output of" column is empty fire at the same time (n8n Code node + `Promise.all`, or sub-workflows).
- [ ] **Dead-weight pass:** each critique/polish/extra agent tested - if it changes the answer < ~1 in 10 times, merge its rules into the main prompt and delete it.
- [ ] **Streaming pass:** final writing step streams to the screen; an instant status line appears within ~100 ms of Send.

## D. Measure (after)
- [ ] TTFT: ______ s   Total: ______ s
- [ ] Same 10 test questions give answers as good as before.
- [ ] Never more than 4 s of a frozen screen.
