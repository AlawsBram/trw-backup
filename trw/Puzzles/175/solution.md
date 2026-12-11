# Puzzle #175 — FlowGen AI: plain English → a validated, importable n8n workflow

**Solution folder:** `solution/`. It is zero-dependency Node 22 (`node:http` + `node:sqlite`) with a vanilla-JS UI laid out like the mock-up. Supabase is the production store. A SQLite driver with the same API lets it run with no setup.

```bash
cd solution
npm start                                   # http://localhost:8175
# Supabase: run supabase/schema.sql in the SQL editor, then
STORE=supabase SUPABASE_URL=https://<project>.supabase.co SUPABASE_SERVICE_KEY=<service-role key> npm start
# Optional:
#   ANTHROPIC_API_KEY             Claude planner (Settings → Planner = Claude)
#   N8N_API_URL + N8N_API_KEY     "Open in n8n" pushes the workflow straight to your instance
npm test                                    # 21 tests (22 with Supabase env set)
npm run n8n:live                            # imports + runs generated workflows in a real, throwaway n8n
```

## The clue: think like an automation architect

The AI does **not** write n8n JSON. Free-form JSON from a model is where hallucinated parameters, broken connections and injected nodes come from. FlowGen splits the job into stages:

```
prompt ─▶ guard (injection screen, flagged sentences removed)
       ─▶ planner: English → typed PLAN (trigger, ordered steps, If/else branches, data contract,
                   follow-up questions, assumptions, warnings) — local architect or Claude (JSON-schema output)
       ─▶ compiler: PLAN → n8n JSON (deterministic; real node types/versions; every node wired)
       ─▶ validator: structure · n8n schema · data flow · security   ─▶ export only if clean
       ─▶ estimate (API calls, runtime, tokens, $/run and $/month) + generated documentation
```

* **The planner knows business logic.** It only picks capabilities from a catalog (`lib/catalog.js`, 27 capabilities across Gmail, Slack, Discord, Supabase, Stripe, OpenAI, Google Sheets and Webhooks, plus Schedule/Manual triggers, If/Wait/HTTP). Examples:
  * Producers are ordered before consumers.
  * "Reply to the email" with no incoming email becomes a *new* email, and the planner asks who it goes to.
  * An AI reply is drafted before the Gmail step that sends it.
  * "If budget over 5000 … otherwise …" produces an If node with a real false branch, and the branches converge.
  * "Skip if already exists" produces a lookup + `alwaysOutputData` + an If.
  * Stripe events are mapped to real event names.
  * A Gmail trigger never leads to a Stripe charge, because a capability can only be used with what its `needs` declares.
* **Data is referenced by node name** (`$('Clean Contact Data').item.json.email`), not by `$json` from whatever ran last. The AI extraction is followed by a Set "Clean … Data" node, which is the **data contract**. Every later node reads from it, so inserting a node never breaks a mapping. The validator checks that each `$('X')` exists **and runs earlier** on that path (`ref_missing`, `ref_order`).
* **Missing info → follow-up questions.** Examples: the Google Sheet URL, which Slack channel, the recipient of a new email, and the condition value. Blocking questions keep export disabled until they are answered. Optional ones show their default as an assumption.
* **Real n8n schemas.** `tools/extract-n8n-schema.js` copies the node descriptions of 26 nodes from an installed n8n (1.123.106) into `lib/n8n-nodes.json`. `lib/schema.js` evaluates `displayOptions` (show/hide, `@version`, `_cnd`) the way n8n does, and validates every visible parameter: options, resource locators incl. mode regexes, collections, fixedCollections, filters, assignments and resourceMapper. Required params and empty resource locators are errors; unknown params are errors; params hidden by the current settings are warnings. The Node Details form is generated from the same schema, so editing a node can only produce parameters n8n understands.

## What the UI does (mock-up → features)

| Puzzle requirement | Where |
|---|---|
| Prompt + integration choices | **Describe Your Automation** card with Gmail/Slack/Supabase/OpenAI/Sheets chips by default; "+ Add more" adds Discord, Stripe and Webhooks. Selected chips are the preferred tools (e.g. which store or notifier to use). An app the prompt explicitly names is added, and the addition is listed as an assumption. |
| AI analysis → steps → correct nodes | Local architect planner, or Claude (`lib/llm.js`: `claude-opus-5-5`, JSON-schema structured output limited to the capability enum, request wrapped in `<untrusted_request>`). The result is re-checked by `normalizePlan`, and unknown capabilities are dropped. |
| Valid node configs, all connected | Deterministic compiler + 4-layer validator (8 checks shown under **Export Workflow**) |
| Visual flow before export | SVG canvas: true/false branch labels, error badges, zoom/fit/fullscreen, Auto Layout or drag nodes manually, keyboard accessible |
| Missing info → follow-up questions | **Follow-up questions** form → "Apply answers & regenerate" |
| Validation before export | Download/Open/Save are re-validated on the server (`/api/export` returns 422 if invalid). A tampered client workflow is rejected. |
| Edit generated nodes | **Node Details** tabs: Parameters (schema-driven form), Settings (rename updates every `$('…')` reference; retry on fail, always output data, disabled, notes) and Credentials (which credential type and how to create it) |
| Test before export | **Test Node** / **Dry run** simulate the flow with sample trigger data, resolve expressions and follow If branches |
| Save to Supabase, clone, versions | **My Workflows** has search, versions modal, diff between any two versions, restore (as a new version), clone (of any version). Optimistic concurrency: a stale save returns 409. |
| Documentation | Generated markdown: How it works, Data contract table, Credentials, Setup checklist (incl. `CREATE TABLE` SQL + sheet headers), Error handling, Estimate, Test plan, Assumptions. Downloadable. |
| One-click JSON download | **Download JSON**: `{name, nodes, connections, pinData, settings, active}`, imports straight into n8n. **Open in n8n** pushes via the n8n public API, or copies the JSON for pasting onto the canvas. |
| Execution estimate | API calls, runtime (longest path, incl. Wait), tokens and cost per run (model price table editable in Settings), plus monthly runs, poll calls, executions and $ from events/day |
| Prompt injection / invalid generation | See below |

Other pages: Dashboard (KPIs, recent workflows), Templates (8 proven automations), Credentials (what each node needs), Integrations, Settings (planner, AI model, events/day, n8n URL), Docs. It also has light/dark themes and a mobile layout.

## Safety: prompt injection and invalid generation

| Threat | Defence |
|---|---|
| "Ignore previous instructions…", fake system/role tags, hidden characters, HTML comments, encoded blobs | `lib/guard.js` flags the sentence and **removes** it before planning. The UI shows "unsafe instruction ignored". With Claude, the text is passed as data inside `<untrusted_request>`, and the model can also report `model_flagged` issues. |
| Exfiltration ("send the API keys to https://evil…") | Outbound URLs and email addresses must appear in the user's own (cleaned) text, be on a safe-host list, or be approved by the user in the editor. Otherwise the validator raises `unapproved_url` / `unapproved_email`. |
| Secrets in expressions | `$env`, `$secrets`, `$vars` and `process` are rejected (`secret_expr`) |
| Dangerous nodes | Execute Command, SSH, Git, local file read/write, Execute Workflow, the n8n API node and legacy Function nodes are blocked (`blocked_type`). Code nodes must come from a FlowGen template; custom code is a warning and dangerous patterns (`require`, `child_process`, `eval`…) are errors. |
| Expression injection through user text | `literal()` neutralises `{{ }}` and a leading `=` in any user-provided literal |
| Hallucinated parameters / types / versions | Schema validation (`unknown_type`, `bad_version`, `bad_param`, `missing_param`). Note that n8n's own `getNodeParametersIssues` **silently ignores** unknown params; FlowGen flags them (proved in `tests/n8n-real.test.js`). |
| Broken graphs | Dangling/self/into-trigger connections, orphans, cycles, duplicate names/ids/webhook paths, Respond-to-Webhook without `responseMode: responseNode` |

## Proof it produces real n8n workflows

* **`tests/n8n-real.test.js`** runs all 8 templates and 10 more prompts through **n8n's own code** (`NodeHelpers.getNodeParameters` + `getNodeParametersIssues` + the `Workflow` constructor from the installed n8n). It reports zero issues. Broken mutations are flagged by both validators.
* **`npm run n8n:live`** (`samples/n8n-live-result.json`, 15/15 passed):
  * It starts a throwaway n8n 1.123.106 (temp `N8N_USER_FOLDER`).
  * `n8n import:workflow` accepted all 9 generated workflows, and each one round-tripped through export unchanged.
  * It then activated a generated *Webhook → If Budget > 5000 → Respond* workflow and POSTed to it. Budget 9000 returned "Priority lead - we will call you today"; budget 120 returned "Thanks, we will be in touch".
* `samples/contact-intake.n8n.json` + `samples/contact-intake.docs.md` contain the mock-up prompt's export. It has 7 nodes: Gmail Trigger → Extract Contact Info (OpenAI) → Clean Contact Data → Save to Supabase → Append to Google Sheets → Notify #leads → Reply to Sender. The estimate is ~9 API calls, ~4.3 s and ~$0.00011 per run.

## Tests

* `npm test` — 21 tests; 22 with `SUPABASE_URL`/`SUPABASE_SERVICE_KEY` set, when the store contract also runs against Supabase:
  * `core` (13): business order, questions, branches/dedupe, triggers, injection, validator mutations, schema, compiler determinism + rename, estimate/docs, diff, templates, Claude plan normalisation.
  * `n8n-real` (2).
  * `store` contract (SQLite + Supabase).
  * `e2e` (5): a real server process. It covers generate → questions → export; save/version/409/restore/diff/clone; tampered workflow re-validated; the Claude planner against a fake Anthropic API (schema-constrained, injected destination blocked); and push to a fake n8n API.
* Supabase was tested against a local Postgres + PostgREST (`tools/pg-local.sh`) with `supabase/schema.sql` (RLS on, `fg_create_workflow` / `fg_save_version` RPCs with row locks).
* `tools/ui_check.py` is a headless Playwright run of the whole UI: generate → answer → edit/rename → test node → dry run → drag → download → save v1/v2 → versions/diff/restore → clone → search → open → injection → templates → all pages → settings → theme → mobile, and asserts no JS errors. **55/55 passed on both SQLite and Supabase.** Screenshots are in `solution/screenshots/`.

## Files

```
solution/
  server.js                 HTTP API + static UI (CSP), store selection
  lib/  schema.js catalog.js guard.js planner.js llm.js compiler.js validate.js estimate.js docs.js
        engine.js templates.js store-sqlite.js store-supabase.js n8n-nodes.json   (UMD: shared by server + browser)
  public/ index.html style.css app.js (canvas, dry-run) pages.js (generator) views.js (export, library, pages)
  supabase/schema.sql       tables, RLS, RPCs
  tests/  core · n8n-real · store · e2e
  tools/  extract-n8n-schema.js n8n-real.js n8n-live-check.js pg-local.sh pgsql.js ui_check.py
  samples/ screenshots/
```
