# Puzzle #164 — AI UI Generator

**Status: DONE** — full app in `solution/` (zero npm dependencies, Node ≥ 22). Vendored from npm tarballs into `public/vendor/`: React 18.3.1 + ReactDOM (UMD), @babel/standalone 7.29.19, lucide 1.90.0 (icon set), @tailwindcss/browser 4.3.5 (licenses in `LICENSES.txt`).

```bash
cd solution
OPENAI_API_KEY=sk-... node server.js      # http://localhost:8164  (the key stays on the server)
node server.js                            # no key: offline engineer, or paste your own key in Settings (gear)
open public/index.html                    # file:// also works (offline engineer + preview run in the browser)
npm test                                  # 22 node tests (fake OpenAI)
tools/ui_run.sh                           # headless Playwright check with real Chromium: 61 checks, 0 JS errors
```

## How the clue is implemented
*"Treat the AI like a frontend engineer. Separate prompt creation, code generation, and preview rendering into independent parts so the generated UI can be reviewed before being exported."*

The three parts are separate modules, and they only pass data to each other:

1. **Prompt creation** (`lib/ui.js`, shared by Node and the browser): it validates the input, works out whether the brief is a page or a component (landing, dashboard, pricing, sign-in, contact, marketing, navbar, card, modal, table, footer), and builds a **file plan** for each framework and Tailwind setting. For example, `LandingPage.tsx` + `index.css`, `app/page.tsx` + `app/page.module.css`, or `index.html` + `input.css` + `script.js`. The system prompt casts the model as a *senior frontend engineer* and includes:
   - the framework rules (allowed imports only, `"use client"` rules, CSS Modules, no CDN)
   - the chosen design-style guide and the option rules (responsive breakpoints, animations with reduced-motion)
   - an engineering bar: accessibility, real copy, no network, must compile
   - the output contract: a **strict `json_schema`** with files[path/language/role/content], dependencies, notes and accessibility
   
   The brief is fenced as untrusted data.
2. **Code generation** (`lib/openai.js`; `lib/offline.js` when there is no key). It uses Chat Completions with structured outputs, with retries and backoff on 429/5xx/invalid JSON, and fails fast with clear messages on 401, quota or refusal. The output is then **normalised**: unsafe paths are cleaned, markdown fences stripped, duplicates and unsupported files dropped, and exactly one entry file kept. A **code review** follows:
   - a real TypeScript/JSX parse with Babel
   - imports checked against the allow-list, and every lucide icon name checked against the real icon set
   - entry file has a default export; `"use client"`; `class=` vs `className`
   - no `dangerouslySetInnerHTML`, eval, fetch or cookies
   - HTML basics: doctype, viewport, lang, CDN scripts, linked files exist, h1
   - accessibility: img alt, input labels, icon-only buttons
   - the chosen options and style are actually present: breakpoints, animations + `prefers-reduced-motion`, backdrop blur for glass, gradients for modern, Tailwind utilities when Tailwind is on
   
   Errors and warnings go back to the engineer in **one repair round**, listed with `file:line`, and the better version is kept. Progress is streamed to the UI as NDJSON stages.
3. **Preview rendering** (`public/preview.html` + `preview.js` + `preview-agent.js`): the files run in an `<iframe sandbox="allow-scripts allow-forms">`, which has an opaque origin. Its own CSP sets `connect-src 'none'` and `form-action 'none'`, so generated code cannot touch the dashboard, its localStorage, or the network (the UI check proves both).
   - **React / Next.js:** each file is transpiled TSX → CommonJS with Babel and linked by a small `require()`. The shims cover react / react-dom, lucide-react (components built from the lucide icon nodes), next/link, next/image, next/navigation and next/font. Relative imports resolve to the other generated files. CSS is injected as plain CSS, CSS Modules (class names pass through) or a Tailwind v4 entry fed to `@tailwindcss/browser`.
   - **HTML:** local CSS and JS are inlined (`defer` scripts are moved to the end of the body), the Tailwind CLI `output.css` link is replaced by the in-browser compiler, and the document is written in place.
   - The runner reports compile errors (with file:line:col), runtime errors (via an error boundary and `onerror`), console warnings, and a "rendered" signal. Links and form posts never navigate. It also returns a wireframe of the first screen, which is used for the history thumbnails.

**Reviewed before export.** Every version starts as **"Not approved"**:
- The Notes tab lists the static review findings, preview errors and console warnings, each linked to its code line. Gutter lines are marked red or amber.
- Editing re-renders the preview and re-runs the review on the server (`/api/review` re-parses with Babel).
- **Copy Code** and **Download** open a *Review before export* gate. It shows a checklist (static review, preview result, console, edited vs. generated) and offers *Approve & download .zip* / *Approve & copy*, or exporting the single current file without approving.
- Approval is stored with the history entry, and any edit after approval withdraws it.

## Features (puzzle checklist)
- **Developer dashboard** laid out like the mock-up:
  - **Left:** describe (with a 0/500 counter and example chips), framework cards (React TSX / Next.js / HTML-CSS / Tailwind CSS), style chips (SaaS / Dashboard / Modern / Glassmorphism / Minimal), option toggles (Use Tailwind CSS — fixed on for the Tailwind framework and off for HTML/CSS — animations, responsive), Generate UI, model select, and "Ask for a change".
  - **Centre:** code panel with Code / Tailwind Config / Notes tabs, a file bar (edited files marked) and a status bar (Ln/Col, Spaces, language, review pill, Ready / Rendering / Preview error).
  - **Right:** Live Preview with Desktop 1100px / Tablet 768px / Mobile 390px (scaled to fit) and re-render.
  - **Bottom:** History cards with thumbnails, framework pill and time-ago, plus "View all".
- **OpenAI**: models GPT-4o / GPT-4.1 / GPT-4.1 mini / GPT-5 (no temperature for GPT-5), plus the offline engineer. The key stays server-side, or the user's key is kept in sessionStorage and sent as the `X-OpenAI-Key` header (forwarded, never stored). The server also has a per-IP rate limit, a 600 KB body cap (returns 413) and field-level 422 errors. **Refine** sends the *edited* files plus the change request, so manual edits survive.
- **Code editor**: syntax highlighting for TSX/HTML/CSS/JS, line numbers, Tab / Shift+Tab indent, Ctrl+S save, error/warning gutter marks, and jump-to-line from findings.
- **Copy / download**: copy the current file; download a STORE zip (own CRC32 writer) with all files plus a README (setup steps for each framework, dependencies, notes, review status), or download the current file only.
- **History in localStorage**:
  - autosaves on generate, refine and edits (debounced); thumbnails come from the preview wireframe
  - rename / duplicate / delete with undo; View all with search (title, brief and code) and framework/style filters
  - export/import JSON, clear all with undo; quota handling (drops old thumbnails, then old entries); every entry is sanitised on load
  - the first visit seeds 5 examples (SaaS Landing Page, Dashboard UI, Pricing Page in Next.js, Sign In Page, Marketing Website in HTML/CSS) and reload restores the current generation
- **Offline engineer** (no key, or file://): it builds a section tree from the brief, using domain copy (project / analytics / finance / fitness / shop / AI / generic, or the brand named in the brief) and the requested landing sections. It then emits real code for every framework: typed data arrays with `.map()`, `useState` for the mobile menu, billing toggle, dialog and form success, Escape to close the dialog, `next/link`, CSS Modules, or vanilla `script.js`.
  - Styles are written **once** as a Tailwind table per design style. `lib/tw2css.js` translates that Tailwind subset into plain CSS (exact v4 palette, variants, media queries, gradients, merged ring and shadow, brand custom properties), so the Tailwind and plain-CSS versions look the same.
  - Turning responsive off lifts breakpoint variants into the base classes; turning animations off drops the animation tokens.

## Verification
- `npm test` 22/22:
  - prompt, schema and validation tests
  - the review catches syntax errors (with line), foreign packages, unknown icons, `use client`, CDN scripts, a11y and option gaps
  - tw2css units
  - the **offline matrix**: 11 briefs × 4 frameworks × 5 styles × Tailwind on/off × options = 660 outputs, all passing the review including the Babel parse
  - the OpenAI pipeline against `tools/fake-openai.js`, which enforces the strict-schema rules: a repair round that is kept, a repair that is not better (first version kept), refine keeping edits, fences, 429/500/bad JSON retries, quota/401/refusal fail-fast, timeout, network failure, GPT-5
  - the server: CSPs, static/vendor files, `lib/openai.js` not served, traversal, NDJSON, offline, 422/400/413/429, user key, `/api/review`
- `tools/ui_run.sh`: Playwright with real Chromium, covering:
  - seeded history and thumbnails
  - fake-OpenAI generation with React+Tailwind, Next.js+CSS Modules, HTML glass, and Tailwind HTML (offline)
  - Tailwind brand colour, CSS Module styles and React state applied in the preview; `script.js` menu at 390px; billing toggles; responsive-off layout
  - live edit → preview; syntax error → gutter + Notes → jump-to-line → recovery; runtime error; sandbox blocks storage and network; links do not navigate
  - the review gate: zip contents validated, approval recorded, direct download once approved, clipboard, approval withdrawn on edit, single-file download
  - refine keeping edits, the repair stage, an OpenAI outage that keeps the previous code
  - history: reload, rename, duplicate, delete/undo, search/filter, export/clear/import
  - New Generation, validation, mobile 390px with no overflow, the no-key server + Settings key, file:// mode, and 0 JS errors in the dashboard
  
  Screenshots are in `solution/screenshots/`.

## Limits
- **No live OpenAI call was made** (there is no API key on this machine). The OpenAI path is tested against a fake that validates requests the way the strict structured-outputs API does.
- The preview supports what the prompt allows: react, lucide-react, next/link|image|navigation|font, relative files, CSS / CSS Modules / Tailwind v4. Any other package is reported as a preview error and a review error rather than being fetched. Next.js `layout.tsx` and server-only features are not executed.
- In **file://** mode Chromium will not load `file://` scripts into an opaque-origin frame, so there the preview frame keeps the file origin. Only locally generated or user-edited code runs in that mode (no OpenAI). Over http(s) the preview is fully isolated.
- The browser-side review (file:// only) has no Babel pre-parse; syntax errors there come from the preview compile step.
