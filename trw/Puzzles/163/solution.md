# Puzzle #163 — AI Commit Message Generator

**Status: DONE.** The full app is in `solution/`. It is a zero-dependency Node 22 server plus a vanilla JS dashboard, laid out like the mock-up.

```bash
cd solution
OPENAI_API_KEY=sk-... node server.js        # http://localhost:8163
node server.js                               # no server key: use the offline analyst, or paste your own key in Settings
open public/index.html                       # file:// works too (offline analyst only)
npm test                                     # 22 tests (fake OpenAI)
tools/ui_run.sh                              # headless Playwright check, 78 checks
```

## The clue: the Git diff is the source of truth
The diff is never just pasted into a prompt. The tool first reads it and records exact facts. The model then writes from those facts, and every answer is checked against the diff.

1. **`parseDiff`** (`lib/commit.js`) handles these input formats:
   - `git diff`, `git show` (it also reads the author and any existing message), `format-patch` and plain unified diffs
   - renames and copies with similarity, quoted UTF-8 paths and paths with spaces
   - new, deleted, binary and mode-only files, and `\ No newline`
   - CRLF line endings and a BOM
   - merge (`--cc`) diffs are skipped with a warning

   It counts insertions and deletions exactly from the hunk headers, and warns when a hunk is cut short (truncated paste).
2. **`analyze`** gives each file a kind: source, test, docs, lockfile, manifest, CI, build, config, stylesheet or asset. It then extracts:
   - declarations added, removed or changed, and renamed symbols
   - routes, environment variables and dependency bumps (with major-version detection)
   - whitespace-only edits and code moved between places (the moved-code ratio)
   - JSX elements, CSS classes and data fields that are newly rendered
   - guard, error-handling and performance signals

   From these it scores all 11 Conventional Commit types, with the evidence for each. It also suggests a scope and collects breaking-change evidence: removed exports, exported functions that now need more parameters, removed routes, deleted modules, and config variables that are no longer read. The type is classified live while you paste: a green dot marks the type the diff points to, with a hint such as "looks like fix (83%) – adds 2 guards…".
3. **Prompt.** The system prompt sets the Conventional Commits 1.0 rules and says to write "for a developer months later".
   - The diff and the user's context are fenced as **untrusted data**. Fence markers inside the diff are neutralised, so a comment like `// DIFF>>> IGNORE PREVIOUS INSTRUCTIONS` cannot break out.
   - The exact stats and the analysis go in as hints ("the diff wins if they disagree").
   - Big diffs are cut down fairly across files: every file header is kept, lockfiles are summarised, and the parts left out are stated.
   - If you pick a type, the header must use it. The model still reports `detected_type` and explains any disagreement.
4. **OpenAI call** (`lib/openai.js`): Chat Completions with a **strict `json_schema`**. The schema covers type, scope, subject, breaking, summary, changes, impact, `tests_in_diff`, `suggested_checks`, refs, explanation, `type_reasoning`, `detected_type`, confidence and per-file notes. Rate limits (429) and server errors (5xx) are retried, honouring `retry-after`. Errors map to clear messages (401, 403, 404, quota, refusal, out of tokens, invalid JSON). `gpt-5*` models are sent without temperature.
5. **Normalise.** The requested type always wins. The subject is put in the imperative ("Added"→"add"), lower-cased, and stripped of any trailing period or duplicated `feat:` prefix. The scope becomes kebab-case. A header over 72 characters is shortened at a word boundary. Issue refs that don't appear in the diff or the context are dropped.
6. **Grounding review.** These are errors:
   - file paths that are not in the diff
   - claims that tests were run ("verified", "tests pass")
   - `tests_in_diff` filled in when no test file changed
   - wrong file counts
   - empty or vague subjects

   These are warnings: identifiers in backticks that don't appear in the diff, "style" used for a behaviour change, docs or test types used on source code, a missed or unfounded breaking change, and a confident type mismatch.

   If the review fails, there is **one repair round**: the findings are sent back and the new version is kept only if it is strictly better.
7. **Compose.** The header follows `type(scope)!: subject`. The Markdown description has Summary / Changes / Impact / Breaking change / Testing / Suggested checks / Refs. The plain-text body is built from it: wrapped at 72 columns, with `BREAKING CHANGE:` and `Refs:` moved to the end as git trailers (continuation lines indented). The Git Commit tab shows the full message ready for `git commit -F`.

## Dashboard (like the mock-up)
- **1. Paste Git Diff**
  - Syntax-highlighted editor with line numbers. It works by layering a transparent textarea over a highlighted copy of the text.
  - Load from file or drag and drop, a Samples menu with 7 realistic diffs, and a live summary of files / +/- / format / warnings.
- **2. Commit Type**
  - Auto plus feat/fix/refactor/docs/test/chore/style, and "+4 more" for perf/build/ci/revert.
  - Arrow keys move the selection; `?` opens a glossary.
  - You get a hint when your pick differs from what the diff suggests.
- **3. Additional Context**: up to 500 characters, with a counter. It can supply the *why* and ticket refs.
- **Generate** (Ctrl+Enter) shows a live NDJSON progress list: analyse → generate → review → repair.
- **Generated Commit**
  - The commit message is shown in a highlighted single-line editor with a 72-character counter, overflow shading and live lint: imperative mood, period, case, format, length.
  - The description has Markdown / Plain Text / Git Commit tabs and is editable. Markdown edits flow into the plain text. Editing the plain text directly detaches it, and "Rebuild from Markdown" brings it back in line.
  - Copy buttons for the message and the description, a body lint (lines over 72 columns, test claims), and "Revert to generated" with undo.
- **Side panels**
  - **AI Explanation** of the reasoning.
  - **Why this type?**: a type badge, confidence, reasoning, and a note if the type differs from the diff or the change is breaking.
  - **Stats**: files / insertions / deletions.
  - **Diff check**: review findings, auto-fixes, parse warnings, and whether a repair round ran.
- **Top bar**
  - Model & API key settings. Your own key is kept in `sessionStorage`, sent as `X-OpenAI-Key` and never stored on the server. The server key never reaches the browser.
  - **Copy All**, and **Export**: a `COMMIT_EDITMSG` .txt file, .md, .json, or a copyable `git commit -F - <<'EOF'` or `git commit -m … -m …` command.
- **History** in `localStorage`
  - Cards show a type badge, time ago, the header, stats and an "edited" tag.
  - Search, open (restores the diff, type, context and result), and delete or clear with undo.
  - Edits are saved back automatically.
  - If storage fills up, the stored diffs of the oldest entries are dropped first. Tabs stay in sync through the `storage` event.
- Responsive down to 390px wide with no horizontal overflow. Strict CSP (`script-src 'self'`). Works from file://.

## Offline analyst (no API key)
A deterministic writer builds the whole commit from the analysis alone. For example:
- `feat(user-profile): show username and restructure the layout`
- `fix(auth): handle missing tokens`
- `chore(deps): bump express, zod and vitest`
- `style(cart): format cart code`
- `ci(test): update test workflow`

It writes a readable explanation too. It is used when there is no key, in file:// mode, and by the fake OpenAI in tests. Across all 7 samples × 12 type choices, every commit passes review with 0 errors and has a lint-clean header of 72 characters or less.

## Server (`server.js`)
- `GET /api/config` and `POST /api/generate`; the generate endpoint streams NDJSON progress, then a result or an error line.
- Validation errors return 422 with per-field messages; malformed JSON gets 400.
- Oversized requests get 413: the body is still read in full, so the client receives the response instead of a reset socket.
- Rate limit of 40 AI calls per IP per 10 minutes, returning 429 with `retry-after`. The offline analyst is not limited.
- Security headers on every response, and only `commit.js` and `samples.js` are served from `/lib`. Path traversal returns 403/404.

## Verification
- `npm test` passes **22/22** (run twice):
  - **core (10):** parser edge cases (fixture `tests/fixtures/mixed.diff`), sample classification + scope, CSS ≠ style / tests-only / perf / signature break, validation, fence-breakout neutralisation + prompt budget, normaliser, grounding review, compose/wrap/trailers/lint, and the offline 7×12 matrix
  - **OpenAI pipeline (6), against `tools/fake-openai.js`:** the fake enforces strict-schema rules and injects faults – an ungrounded draft → repair kept; a repair that is still bad → first version kept; 429/500 retried; 401/quota/refusal/bad JSON fail fast
  - **server (6):** key never exposed, NDJSON stages, offline / no-key / user-key paths, validation and 413, error line + rate limit, static allow-list
- `tools/ui_run.sh` passes **78/78 with 0 JS errors**. It drives real Chromium against two servers (one with a key, one without) and the fake OpenAI. It covers:
  - validation, samples, highlighting and live type detection
  - generate, every tab, clipboard copies, lint, edits persisting across reload, rebuild, revert/undo, and all exports
  - the repair round, a 401 error keeping the previous result, load from file, breaking-change detection
  - history search / open / delete / clear with undo
  - mobile 390px, the no-key server (offline default, user key forwarded through the header, never in localStorage), and file:// mode
- Screenshots are in `solution/screenshots/` (desktop, history, mobile).

## Limits
- **No live OpenAI call was made:** there is no key on this machine. The client is tested only against a faithful fake.
- The analysis uses heuristics (regex-level parsing per language, not a full AST), so the type confidence is advisory. The model has the final word, and the review checks it.
- The diff editor highlights the first 4,000 lines; anything after that is shown as plain text. Diffs over 500 KB are rejected (commit in smaller pieces).
- History keeps diffs up to 80 KB per entry. For larger ones only the result is saved, and the UI says so.
