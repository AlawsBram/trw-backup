# Puzzle #162 — AI Agent Skill Generator

**Status: DONE.** The full app is in `solution/`. It is a zero-dependency Node 22 server plus a vanilla JS dashboard, laid out like the mock-up: sidebar, a 4-step brief form, an editor with Generated Skill / Preview / Raw tabs and Copy / Download / Save, a status bar, and a history strip.

```bash
cd solution
OPENAI_API_KEY=sk-... node server.js        # http://localhost:8162
node server.js                               # no server key: the offline engineer generates, or paste your own key in Settings
open public/index.html                       # file:// works too (offline engineer only)
npm test                                     # 23 tests (fake OpenAI)
tools/ui_run.sh                              # headless Playwright check, 81 checks
```

## The clue: a prompt engineering workspace
The flow is: structured inputs first, then the AI writes a structured skill, then a deterministic renderer builds the file, which you refine in an editor before export.

1. **Structured brief** (`validateInput` in `lib/skill.js`). It collects:
   - the agent: Codex, Claude Code, Antigravity or Gemini CLI
   - the project name, a description and an optional tech stack
   - the role (11 presets or a custom role), focus areas (9 checkboxes) and your own responsibilities (one per line)
   - tone (Professional / Concise / Friendly / Strict / Mentor), detail level (Low / Medium / High) and format: Markdown, SKILL.md with YAML frontmatter, plain text or JSON
   - optional extra instructions

   As you type, the technologies in the brief are detected (55 patterns) and shown as chips. Text that looks like a prompt injection gets a warning.
2. **Prompt** (`buildMessages`). The system message holds the rules:
   - ground the skill in the brief
   - every `stated` technology must appear in the brief; anything else is `suggested`
   - exactly one guideline block per selected focus area
   - item counts for the chosen detail level
   - keep the user's own responsibilities
   - safe commands only
   - secrets and destructive operations go in the "never" list
   - no placeholders

   The project, responsibilities and extra text are fenced as untrusted data, and fence markers in that text are neutralised.
3. **OpenAI, strict `json_schema`** (`lib/openai.js`). The answer is a **skill model**, not free Markdown. It contains: name, title, description, identity, mission, responsibilities, tech_stack with source, focus_guidelines, coding_standards, workflow, boundaries (always / ask first / never), commands, definition_of_done, communication, examples and assumptions.

   The client retries 429 and 5xx errors (it honours `retry-after`) and turns 401, quota, refusal and bad-JSON answers into clear messages. GPT-5 models are sent without temperature.
4. **Normaliser.** It makes the name kebab-case (64 characters max), caps the description at 300 characters, removes duplicates, trims every list to the counts for the detail level, drops unknown or duplicate focus areas and strips `$`/backticks from commands. Each fix is reported.
5. **Review** (`reviewSkill`). It flags:
   - stated technologies that the brief never mentions
   - stated stack that is missing from the skill
   - a selected focus area with no rules, or rules for areas you did not select
   - any of your listed responsibilities that is missing
   - placeholders (TODO, `<your ...>`)
   - destructive commands (`rm -rf`, force push, `DROP`, `prisma migrate reset`, and others), unless they appear in a guarded "never / ask first" line
   - instruction-override phrases echoed back from the input
   - mentions of a different agent
   - filler rules and missing secret rules

   If there are any errors, or at least 2 warnings, **one repair round** sends the findings back to the model. The repaired version is kept only if it is strictly better.
6. **Renderer** (`render`). It works per agent and format:
   - The Markdown follows the mock-up: `# Codex Skill: Senior Full Stack Developer`, then numbered sections `## 1. Identity` … plus a padded tech-stack table.
   - SKILL.md adds `name`/`description` frontmatter and an install path, e.g. `.claude/skills/<name>/SKILL.md`, `.codex/skills/…`, `.agent/skills/…` or `.gemini/skills/…`.
   - Plain text is wrapped at 78 columns. JSON includes the model plus metadata.
   - Each agent also gets a short "Working with <agent>" section.
7. **Editor.**
   - A highlighted backdrop sits under a transparent textarea, with a line-number gutter. Highlighting covers Markdown, frontmatter, JSON and plain-text headings.
   - Tab inserts 2 spaces; Esc then Tab leaves the editor.
   - Live lint checks the edited text: frontmatter validity, kebab-case name, description present, unclosed code fences, table column counts, invalid JSON with its line number, pasted secrets (`sk-…`, AKIA…, ghp_…), unguarded destructive lines, placeholders, and focus areas that are no longer mentioned.
   - Problem lines are marked in the gutter and with wavy underlines. The checks panel lists review and lint findings, with "line N" links that select the line.
   - The Preview tab uses its own escaping Markdown renderer (frontmatter card, tables, task lists, code). For JSON, the preview is built from the edited JSON.
   - The Raw tab shows the exact text.
   - The status bar shows the visible line range ("Lines 1-32 of 165"), the format, "Spaces: 2", the file size in tokens, the generation cost (from usage × model price) and a saved / unsaved dot.
8. **Export and refine.**
   - **Copy** copies the edited text, with a fallback when the clipboard is blocked.
   - **Download** uses the right extension and MIME type (`<name>.md`, `<name>-SKILL.md`, `.txt`, `.skill.json`).
   - **Save** (also Ctrl+S) shows an unsaved indicator and warns before you leave with unsaved edits. **Revert to generated** has Undo.
   - **Convert to <format> (no AI call)** re-renders the same skill model as a new history entry.
9. **History in localStorage.**
   - Every generation is stored with its brief, model, original and edited text, review, usage and cost.
   - The strip shows the 4 most recent cards, each with a star. View all opens a page with search, an agent filter, Reuse brief, Download and Delete with Undo. Clear all keeps favorites and has Undo.
   - Favorites has its own page. Opening a card restores both the skill and its brief.
   - If storage runs out, the pristine copies of old entries are dropped first, then the oldest non-favorites.
   - You can export and import the history as JSON (imports are validated and de-duplicated).
10. **Sidebar and pages.**
    - The provider card (OpenAI / model menu with prices, or Offline) has a green or amber key dot.
    - "Tokens Used X / budget" sums real usage; the budget is set in Settings, which can also reset the counter.
    - The Dark Mode toggle switches to a full light theme and is remembered.
    - Templates holds 7 ready briefs (AI SaaS Starter, E-commerce API, DevOps Helper, Marketing Agent, Fitness App, Data Pipeline, PR Reviewer).
    - In Settings, your own key is kept only in sessionStorage and sent as `X-OpenAI-Key`; the server forwards it and never stores it. A server-side key always wins and is never exposed.
11. **Offline engineer** (`offlineSkill`). A rule-based generator built from role, focus-area, stack, tone and command libraries. It produces the same model shape and goes through the same normaliser, review and renderer. It runs when you pick "Offline", when there is no key, or in file:// mode. All 1680 combinations of template × agent × detail × format × tone pass review and lint with zero issues (unit test).

## Server
`server.js` uses `node:http` and has no dependencies. It provides:
- `/api/config` (never returns the key) and `/api/generate`, which streams NDJSON stages: brief → generate → review → [repair → review] → render → result or error.
- Validation errors return 422 with field details. Bodies are capped at 64 KB, and an oversized body gets a proper 413 rather than a reset socket.
- A per-IP rate limit on OpenAI calls; offline generation is not limited.
- CSP, X-Frame-Options and nosniff headers.
- A static allow-list: only `lib/skill.js` is reachable through the `public/lib` symlink, and path traversal is guarded.

## Verification
- `npm test`: **23/23** pass. That includes 10 core-library tests, 6 tests against `tools/fake-openai.js` and 7 HTTP tests.
  - Core tests cover validation, the schema strictness checker, prompt fencing, alias-tolerant grounding, the normaliser, a review that catches 7 planted defect classes, the 1680-combo offline matrix, renderers, lint and preview escaping.
  - The fake OpenAI enforces strict-schema rules like the real API and supports fault injection: an ungrounded draft (which triggers a repair), a repair that is still bad (first version kept), an obeyed injection (caught and repaired), 429 / 500 retries, 401, quota, refusal, bad JSON, and the GPT-5 temperature rule.
  - The HTTP tests cover the NDJSON stages, server key vs. user key vs. no key, 422/400/413, the injection warning stage, an error line in the stream, the rate limit, and static/traversal handling.
- `tools/ui_run.sh`: **81/81** headless Chromium checks with **0 JS errors**. They cover:
  - validation and focus handling, templates, arrow-key agent selection, the path hint
  - generation through the fake OpenAI, sections like the mock-up, highlighting and gutter, the status bar following scrolling
  - preview, raw and tab keys
  - live lint for a pasted secret, gutter marks, line jump, the fix, Ctrl+S, the edit surviving a reload
  - clipboard copy, download name and content, converting to JSON without an AI call
  - the repair round shown in the UI, a 401 error keeping the previous skill, the injection heads-up
  - the SKILL.md frontmatter and install path, offline mode via the model menu
  - favorites, search, the agent filter, delete/clear with undo
  - light theme persistence, budget and reset
  - a server with no key (offline fallback, then a user key sent in the header)
  - mobile at 390px with no overflow, and file:// mode

  Screenshots are in `solution/screenshots/`.

## Limits
- **No live OpenAI call was made** because no key is available on this machine. All OpenAI behaviour was tested against the strict fake endpoint.
- Install paths and agent notes for Antigravity and Gemini CLI follow current conventions (`.agent/skills`, `.gemini/skills`). They are shown as hints and may need adjusting for your agent version.
- The editor is a textarea with a highlighted backdrop, not a full code editor: no folding and no multi-cursor. Highlighting stops after 3000 lines.
- Converting a format rebuilds the file from the generated model, so manual edits do not carry over. You get a warning first, and the edited version stays in History.
