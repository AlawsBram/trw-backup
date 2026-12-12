# Puzzle #166: AI Project Planner

**Deliverable:** `solution/`, a developer dashboard modelled on the mock-up. You describe a software project, pick its type and tech stack, and OpenAI acts as the technical project manager. It drafts a **roadmap first**, then organises that roadmap into **milestones and actionable tasks**, each with a difficulty and an hour estimate. The tasks can be tracked on an interactive timeline, and projects and progress are saved in `localStorage`.

It has no dependencies: Node ≥ 22 for the small proxy server, plain JS/CSS in the browser, and no build step.

```bash
cd solution
OPENAI_API_KEY=sk-... npm start        # http://localhost:8166  (PORT to change)
npm start                              # no key: paste one in Settings, or use "Offline planner"
npm test                               # 22 tests: planner core, OpenAI client vs fake API, HTTP server
tools/ui_run.sh                        # 59 headless browser checks (starts a fake OpenAI + 2 servers)
```

You can also open `public/index.html` directly from disk (`file://`). In that mode only the offline planner is available, since there is no server to keep the API key.

## How it works

```
Browser (public/app.js)                     server.js                         OpenAI
 form: name, type, stack, description  ->  POST /api/plan (validate, rate-limit)
                                            stage 1  ----------------------->  chat/completions  json_schema "project_roadmap" (strict)
   overlay: 1 Roadmap ✓                 <-  NDJSON {stage}                       phases, architecture, risks, assumptions, open questions
                                            stage 2  ----------------------->  json_schema "milestones_and_tasks" (roadmap embedded)
   overlay: 2 Milestones & tasks ✓      <-  normalise + validate                 milestones -> tasks {difficulty, est min/max h, deps, acceptance}
                                            issues? one repair round ------->  same schema + list of problems
   overlay: 3 Validate ✓                <-  {type:'result', roadmap, plan}
 localStorage  <- project + progress + activity
```

- **Key stays on the server.** `OPENAI_API_KEY` is never sent to the browser. If the server has no key, you can paste one in *Settings*. It is kept in `sessionStorage` only and sent per request in `X-OpenAI-Key`. The server forwards it and never stores or logs it. Set `ALLOW_USER_KEY=0` to turn this off.
- **Models:** GPT-4o, GPT-4o mini, GPT-4.1 and GPT-4.1 mini (`OPENAI_MODELS=a,b` adds more), plus **Offline planner**, a deterministic rule-based planner. `OPENAI_BASE_URL` points the client at any compatible endpoint.
- **Structured outputs:** both calls use `response_format: json_schema, strict: true`. The schemas follow the strict-mode rules (every property required, `additionalProperties:false`, enums for difficulty, category and impact), and a test checks this.
- **"Treat the AI like a technical PM"** (`lib/planner.js` prompts): the system prompt asks for a senior PM/architect planning for one mid-level developer. It must use **only the chosen stack** and treat the brief as data, not instructions (the brief is wrapped in `<<< >>>`).
  - **Step 1** returns the roadmap only.
  - **Step 2** gets the *approved roadmap* and has to turn it into 3–8 sequential milestones of 2–10 tasks each. Each task takes 1–24 h with a min ≤ max range. Difficulty is defined, and dependencies may only point to earlier tasks (`M.T` refs). The first milestone sets up the stack, the last covers testing, deployment and monitoring, and every phase deliverable must become a task.
- **Validation and repair** (`normalizeBreakdown`) checks for:
  - tasks over 24 h
  - duplicate titles
  - dependencies on unknown or later tasks, and milestones depending on later milestones
  - too few or too many milestones or tasks
  - roadmap phases not covered by any milestone

  Any issues go back to the model **once** as a repair message, and the better of the two attempts is kept. Remaining problems are clamped (hours rounded to 0.5, min/max swapped, bad dependencies dropped), so the UI always gets a consistent plan.
- **Errors:**
  - 429 and 5xx responses, timeouts and invalid JSON are retried with backoff (Retry-After is honoured).
  - 401, 403, 404, quota errors and refusals get a plain-English message.
  - An error toast offers **Use offline planner**, or **Add key** when the key was missing or rejected.
  - Generation can be cancelled.
  - The server rate-limits AI calls per IP (`RATE_LIMIT`, default 30 per 10 minutes) and caps the request body at 64 KB.

## Dashboard (like the mock-up)

- **Left panel:**
  - Project Details: name, type (6 types with a coloured dot), and a tech-stack grid with logo badges and checkboxes. The suggested stack changes with the type, and **+ Add custom** adds your own items, which can be removed.
  - Description with a live `97/500` counter, **Generate Roadmap** (becomes **Regenerate Roadmap** for an existing project), AI model picker with a key-status note, and a Tip box.
  - **Saved Projects** shows type, relative time and a progress bar. Click a project to open it; a delete button appears on hover.
- **Centre, *AI Generated Roadmap*:** OpenAI/Offline source badge, **Estimated Total** (e.g. `4.5-6.5 weeks`) and **Total Tasks**. Four tabs:
  - **Roadmap:** one card per milestone with a coloured dot, description, progress ring, `4 / 5 tasks` and `Est. 1-1.5 weeks`. The task table has a checkbox, `1.1`-style ref, title, Easy/Medium/Hard badge, `2-3h` estimate and a status circle that cycles pending → in progress → done. Tasks waiting on unfinished dependencies show an `after 2.2` hint. Click a task to see what to do, the "done when" criteria, status, editable difficulty and estimate, category, dependencies, completion time and **Delete task**. The ⋮ menu on each milestone offers mark all complete, reset progress, **Add task…** and show in timeline.
  - **Timeline:** interactive Gantt chart with Weeks/Days scale and a **Today** marker. Milestone bars fill with progress. ▶ expands a milestone into task bars laid out by their dependencies. Hovering or focusing a bar shows a tooltip, and clicking it jumps to that milestone or task in the roadmap. Start date, hours per week per developer, and number of developers are editable and re-plan everything.
  - **Tasks:** flat list with search and filters for status, difficulty and milestone, plus a count and hour total.
  - **Summary:** project summary and users, roadmap phases (step 1) mapped to milestones (step 2), estimate (effort, duration, planned dates, schedule status), tasks by difficulty, architecture decisions, risks with impact, assumptions, open questions, and generation details (model, token usage, time, whether a repair round ran).
- **Right column:**
  - **Timeline View:** mini Gantt with a Weeks/Days selector and Today marker.
  - **Project Progress:** donut chart with completed, in-progress, pending and total counts, plus "Week 2 of 6 · 0.5 weeks behind schedule". This compares hours completed with hours planned by today.
  - **AI Insights:** suggestions from the plan. **Regenerate Suggestions** asks OpenAI with the current plan and progress, and falls back to local insights (next task, schedule drift, open Hard tasks, wide estimates, missing tests).
  - **Activity Log:** project created, roadmap generated or regenerated, task started/completed/reopened, *Milestone 1 completed: 5 tasks*, re-estimates, exports and shares. *View all* shows the full list.
- **Header:** **Export** (Markdown roadmap, CSV of tasks with planned dates and a guard against spreadsheet formula injection, JSON backup, and **Import**). **Share** packs the whole project into a link (`#share=` with deflate-raw and base64url, nothing uploaded); opening the link imports a copy with its progress. **New Project** clears the form. The avatar opens Settings (API key, storage use).
- **Persistence:** `localStorage['aipp.v1']` holds projects, order and the current project. The form draft and UI state (tab, scales) are saved too. Every load or import goes through `sanitizeProject`, so a corrupted or hand-edited entry is cleaned or skipped instead of breaking the app. A quota error shows a toast, and other tabs stay in sync through the `storage` event.
- **Regenerating keeps progress:** tasks whose normalised title is unchanged keep their status. The activity log says how many kept their status, and a confirmation is shown first if there is any progress.
- **Estimates and scheduling:** each task's range rolls up into milestone ranges (`fmtWeeks`, in half-week steps at the team's capacity). The timeline places milestones in dependency order and tasks within a milestone by their own dependencies, using the midpoint of each estimate.
- **Security and accessibility:**
  - Strict CSP (`script-src 'self'`, no inline code). All AI or user text goes into the DOM through `textContent` and nothing uses `innerHTML`. A test checks that sanitising keeps an `<img onerror>` task title as literal text.
  - Real checkboxes, labelled buttons, keyboard-operable menus and bars, Escape closes menus and modals, and reduced motion is respected.
- **Responsive:** 3 columns at 1536 px, 2 below 1380 px, 1 below 900 px. On phones the milestone info stacks above its tasks and the Gantt scrolls inside its own box; 390 px has no page overflow.

## Offline planner

`offlinePlan()` builds a plan from the type, stack and description without calling any API:

- **Setup tasks** come from the stack, e.g. *Setup Next.js project with TypeScript*, *Configure Tailwind CSS*, *Setup Supabase project & database*, *Containerise services with Docker Compose*. Each unknown custom item becomes *Spike: integrate X*.
- **Feature milestones** come from keywords in the brief: auth, payments, AI, dashboard, analytics, notifications, search, uploads, real-time, teams, booking, maps, offline sync and i18n.
- **The core milestone** depends on the project type, e.g. SaaS CRUD, API endpoints with an OpenAPI spec, an n8n workflow with retries and idempotency, the AI pipeline with guardrails, or the e-commerce catalogue and cart.
- **A Testing & Deployment milestone** comes last, with a hosting target chosen from the stack.

The output goes through the same normaliser as AI output, and a test checks that it produces zero issues for all 6 types. The UI labels these plans "Offline planner", and their risks say the estimates come from templates.

## Files

| Path | What |
|---|---|
| `server.js` | Static files plus `/api/config`, `/api/plan` (NDJSON progress stream) and `/api/insights`; security headers, body limit, rate limit |
| `lib/planner.js` | Shared UMD core for Node and the browser: types and stack catalogue, validation, JSON schemas, prompts, normalisers, offline planner, estimates and schedule, progress and events, merge on regenerate, insights, sanitising, Markdown/CSV export |
| `lib/openai.js` | Chat Completions client (strict `json_schema`, retries, timeouts, error mapping) and the 2-stage `generatePlan` with one repair round, plus `generateInsights` |
| `public/index.html`, `style.css`, `app.js` | The dashboard |
| `tools/fake-openai.js` | OpenAI stand-in that enforces strict-schema rules and Bearer `sk-` keys and records calls. Fault injection: `bad_breakdown`, `http_429`, `http_500`, `http_401`, `refusal`, `slow` |
| `tools/ui_check.py`, `tools/ui_run.sh` | Headless Playwright check |
| `tests/` | `planner.test.js` (11), `openai.test.js` (5), `server.test.js` (6) |
| `screenshots/` | Dashboard, welcome screen, generation in progress, roadmap, timeline, summary, mobile |

## Verification

- `npm test` → **22/22 pass**:
  - Strict-schema compliance, and prompt order and content (roadmap → breakdown with the roadmap embedded, brief fenced as data).
  - Normaliser catches oversize, duplicate and forward-dependency problems and fixes refs and ranges.
  - Offline planner produces valid plans for all 6 types.
  - Schedule maths: sequential milestones, 2 developers halve the duration, behind/ahead status, dependency order within a milestone.
  - Status events, including milestone completed and reopened; merge on regenerate; sanitising; CSV formula guard.
  - OpenAI client: 2 calls in order with the Bearer key; the repair round lists all 3 issues and the result has no task over 24 h; 429 and 500 retried, 401 not; refusal, timeout and network errors.
  - Server: CSP and traversal, key never exposed in config, NDJSON stages, 422/400/413, user key forwarded only when allowed, error events, rate limit, insights with local fallback.
- `tools/ui_run.sh` → **59/59 pass, 0 JS errors**, stable over 3 consecutive runs. It runs real Chromium against the real server and the fake OpenAI and covers:
  - Validation, the example fill, adding a custom stack item, the stage overlay, and both OpenAI calls carrying the chosen stack.
  - 5 milestones and 27 tasks; ticking tasks gives an 80% ring, the in-progress cycle, donut and legend, the `after 2.2` hint and the milestone-completed log entry.
  - Task detail re-estimate typed with the keyboard (focus survives), and adding a task.
  - Reload restores everything from localStorage.
  - Timeline bars, Today marker, task expansion, the capacity change re-plans the estimate, Days scale, and clicking a bar jumps to its milestone.
  - Tasks filters and search; Summary; OpenAI suggestions.
  - Markdown, CSV and JSON downloads; a share link opened in a fresh browser context imports with progress.
  - Offline Mobile App plan (offline sync and maps milestones, Expo/Firebase tasks, no API call); switching projects; regenerate keeps status.
  - A 401 shows the toast, and its *Use offline planner* fallback works; JSON import; delete.
  - 390 px with no overflow, plus tapping a task.
  - A server without a key: the warning note, *Add key* → Settings → key in sessionStorage only and forwarded to OpenAI.
  - `file://` mode with the offline planner.

## Limits

- **No live OpenAI call was made: no API key was available on this machine.** The request format follows the Chat Completions structured-outputs API and is checked against a fake that enforces the strict-schema rules. The first real run should be watched for model-specific parameter differences. `temperature` is only sent to `gpt-4*` models, and the token limit uses `max_completion_tokens`.
- Projects live in one browser's localStorage (with Export/Import/Share to move them). There are no accounts and no server-side storage.
- Estimates are for one developer at the configured focused hours per week. With more developers the plan is still sequential, just at a higher capacity. Milestones are not parallelised.
- Regenerating matches progress by task title. Renamed tasks start as pending.
