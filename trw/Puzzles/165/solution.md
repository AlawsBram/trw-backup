# Puzzle #165 — AI Architecture Diagram Generator

**Status: DONE** — full app in `solution/` (zero npm dependencies, Node ≥ 22; Mermaid 12.4.1 vendored).

```bash
cd solution
OPENAI_API_KEY=sk-... node server.js      # http://localhost:8165  (key stays on the server)
node server.js                            # no key: offline architect, or paste your key in Settings (gear)
open public/index.html                    # file:// also works (offline architect in the browser)
npm test                                  # 21 node tests (fake OpenAI)
tools/ui_run.sh                           # headless Playwright check: 68/68, 0 JS errors
```

## How the clue is implemented
*"Treat the AI as a software architect. Generate the diagram definition first, then render it visually so the architecture and source stay synchronized."*

1. **Architect** – OpenAI (Chat Completions, `response_format: json_schema, strict: true`) gets a principal-architect system prompt, the chosen **style rules** (Monolith / Microservices / Event-Driven / Serverless / MVC), the **chosen stack only**, and the brief fenced as data (`<<< >>>`, prompt-injection note). It returns an **architecture model**: components (id, name, technology, kind, layer, responsibility), connections (from, to, label, sync/async/data), decisions, trade-offs, scaling notes.
2. **Architecture review** (`lib/arch.js normalizeModel/reviewArchitecture`) – ids slugged/deduped (Mermaid reserved words like `end` renamed), dangling/self/duplicate connections, orphans, and style rules: database-per-service + gateway for microservices, broker with producers *and* consumers for event-driven, functions/no long-running servers for serverless, views never hitting the DB for MVC, modules-not-services for monolith; plus stack conformance (every chosen technology used, no competing DB/queue product). Findings → **one repair round** with the findings listed; the better attempt is kept.
3. **Definition first** – a deterministic compiler turns the model into a **Mermaid flowchart** (layer subgraphs, shapes per kind: cylinders for data, hexagons for brokers, stadiums for functions…, `classDef` colours, labels escaped so they can never break the grammar, invisible `~~~` links stacking the lower layers so the diagram stays compact). Server parses it before returning.
4. **Render** – the browser renders that code with Mermaid (`securityLevel: strict`). From then on the **code is the single source of truth**:
   - typing re-renders live (debounced); syntax errors mark the gutter line, show the message, and keep the last valid render greyed out;
   - **click a component → its definition line is selected** in the editor; **caret on a line → that node (or both ends of an edge) highlights** in the diagram;
   - Notes, legend, component count and hover tooltips are derived by parsing the current code (`parseMermaid`), so manual edits show as "added in code";
   - **Refine** ("add a CDN and a search index") sends the *edited code* parsed back into a model to the architect, which revises it keeping ids → recompiled.

## Features (puzzle checklist)
- Clean developer dashboard like the mock-up: describe (counter, examples), 5 style cards, 7 stack selects with icons (Frontend, Backend, Database, Cache/Queue, Cloud, Realtime, File Storage), model + direction (TD/LR), Generate with streamed stage list (NDJSON).
- Mermaid Code tab (syntax highlight, line numbers, Ln/Col status, Tab indent, revert to generated) + Notes tab (summary, components table with jump-to-line, decisions, trade-offs, scaling, review findings).
- Live preview: pan (drag), zoom (wheel/buttons/keys), Fit, light/dark diagram theme, fullscreen, legend.
- Copy: Mermaid code, ```mermaid markdown block, SVG markup, PNG image. Download: PNG (2×), SVG, .mmd, Markdown with code + notes.
- History in localStorage: autosave (generate, refine, edits), thumbnails, time-ago, active card, rename/duplicate/delete with undo, View all with search + style filter, export/import JSON, clear all with undo, quota handling, sanitised on load. First visit seeds 5 example diagrams.
- OpenAI handling: key server-side (or user key in sessionStorage → `X-OpenAI-Key`, forwarded, never stored), retries 429/5xx/invalid JSON with backoff, fast-fail on 401/quota/refusal with clear messages, timeouts, per-IP rate limit, 96 KB body cap (413), CSP (`script-src 'self'`).
- Offline architect (rule-based, same model + review + compiler) for no-key/file:// use, with simple offline refine ("add cdn/cache/queue/search/monitoring/load balancer", "remove X").

## Verification
- `npm test` 21/21: core (validation, strict-schema compatibility, prompts, review rules, compiler escaping, parser incl. chains/`&`/text arrows/subgraphs/error lines, round trip, offline architect: 5 styles × 4 stacks × 4 briefs pass their own review and compile cleanly), OpenAI client against a fake API that enforces strict-schema rules (repair round, refine keeps manual edits, 429/500 retry, quota/401/refusal/bad JSON/timeout/network), server (static/CSP/traversal, NDJSON stream, 422/400/413/429, user key).
- `tools/ui_run.sh` 68/68 (run twice) with real Chromium: generation via fake OpenAI, live edit → preview, syntax error/recovery, node ↔ line sync, refine, repair note, outage, zoom/pan/theme/fullscreen, clipboard (text + PNG), 4 downloads validated, reload persistence, history management, no-key server + Settings key, mobile 390px (no overflow), file:// mode, 0 JS errors. Screenshots in `solution/screenshots/`.

## Limits
- No live OpenAI call was made (no API key on this machine); the OpenAI path is tested against `tools/fake-openai.js`.
- Notes/legend/node-sync understand flowcharts; other Mermaid diagram types the user types still render, copy and download.
- Very large diagrams fit at a small zoom in the preview; use zoom/fullscreen or Left-right direction.
