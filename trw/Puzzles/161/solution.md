# Puzzle #161 — API Response Visualizer

**Response Lens** is a developer dashboard. You enter an API endpoint and send a GET request. The dashboard then shows the response as a **tree**, as **formatted JSON** or as the **raw body**, together with the **status code, response time and response size**. Every request is saved to **localStorage**, and you can reopen any of them later.

The app has no dependencies. It runs on Node 22 or later, and it also works when you open `public/index.html` straight from `file://`.

```
cd solution
npm start            # http://127.0.0.1:8161   (PORT / HOST / ALLOW_PRIVATE / MAX_BODY / RATE_LIMIT env)
npm test             # 28 node tests
tools/ui_run.sh      # headless Playwright check, 67/67, writes screenshots/
```

![desktop](solution/screenshots/desktop.png)

## The clue: three separate layers

The puzzle's clue asks for the request, the response and the visualization to be kept separate. Each layer is its own UMD module under `lib/`. The browser and the Node tests load the same files, and the layers talk to each other only through plain data.

| Layer | File | Input → Output |
|---|---|---|
| **Request** | `lib/request.js` | form → validated **request spec** `{method, url, headers, transport, timeoutMs, followRedirects}` → transport → **RAW envelope** `{status, headers, body bytes, timing, transferSize, redirects}` or `{error:{kind,message,hint}}` |
| **Response** | `lib/response.js` | RAW envelope → **response model**: status meta, timing, sizes, headers, charset decode, content kind, **lossless JSON AST**, issues, stats |
| **Visualization** | `lib/viz.js` | AST → tree rows / formatted lines / paths / search results (pure functions, no DOM) |

`public/app.js` is only wiring. It reads the form, calls the three layers and draws the result. A request reopened from history goes back through the response layer (`snapshot → rawFromSnapshot → analyze`), so a saved response looks exactly like a live one.

### Request layer
- **Endpoint normalisation.** You can type `api.example.com/v1` and it becomes `https://…`. `localhost:3000/x` becomes `http://…`. Relative paths like `/demo/v1/users` and protocol-relative `//host/x` also work. It rejects non-http(s) URLs, text like "GET https://…" typed into the URL box, and empty input. It encodes spaces and drops `#fragment`, with a warning each time.
- **Query params editor.** It stays in sync with the URL in both directions, and keeps duplicate keys in order. You can switch a param off without deleting it.
- **Headers editor.** It rejects invalid header names and CR/LF injection. It skips headers it can't send (`Host`, `Content-Length`, …), and in direct mode also `Cookie`/`Origin`, with a note saying why.
- **Two transports, one envelope:**
  - **Server proxy** (`POST /api/proxy`, the default): there are no CORS limits. Every request uses a fresh socket, so the **DNS / connect / TLS / TTFB / download** timings are real. Other proxy features:
    - gzip, deflate and br bodies are decoded, and both the wire size and the decoded size are reported
    - up to 5 redirects are followed and the chain is recorded; this can be turned off
    - the timeout is enforced
    - bodies over `MAX_BODY` (20 MB) are cut off and flagged as truncated
    - network errors are sorted into kinds (dns, refused, reset, tls, timeout, redirects, blocked)
    - a rate limit applies per IP
    - when the server is exposed (`HOST` is not loopback), an SSRF guard checks the **resolved** address in the socket's lookup step, which also stops DNS rebinding; the app's own demo API stays allowed
  - **Browser (direct fetch)**: this mode uses AbortController for the timeout and Resource Timing for the transfer size. When a fetch fails, the hint explains that CORS, mixed content or an unreachable host is the likely cause.
- **Secret masking for history** is on by default. `Authorization`, `X-API-Key`, `Cookie`, and query params such as `api_key` or `token` are stored as `Bear••••`. If you reopen a masked entry and try to re-send it, the app stops and asks you to re-enter the secret, so the placeholder is never sent.

### Response layer
- **Status.** Each code gets its reason phrase, a class (success, redirect, client or server error) and a colour tone, e.g. `200 OK` in green and `404 Not Found` in red.
- **Time.** The total is shown with a colour band (<300 ms green, <1 s amber, slower red). A breakdown bar shows DNS, connect, TLS, waiting and download.
- **Size.** The headline is the decoded body size, e.g. "1.2 KB". It also reports the bytes actually transferred (and the encoding), and the header size.
- **Lossless JSON parser.** It is iterative, so 100,000 levels of nesting parse without a stack overflow.
  - **Big numbers keep their exact text.** `9007199254740993` and `1e400` survive and get a "big" badge.
  - **Duplicate keys are kept and flagged.** `JSON.parse` would silently drop all but the last value.
  - **Errors give the message, line and column, plus an excerpt with a caret.** Examples: trailing comma, single quotes, unescaped control character, NaN, trailing data.
  - `stringify(ast)` reproduces the source numbers exactly.
- **Content detection.** JSON (including `+json` types), JSON with the wrong Content-Type (shown with a note), NDJSON (one item per line), text, HTML/XML, binary and empty bodies are each handled separately.

### Visualization layer — small or deeply nested
- **Tree view**, styled like the mock-up:
  - icons for the root, objects, arrays and scalars
  - `{ … } 3 keys` counts with a short preview of collapsed nodes
  - **virtualized**: only the rows on screen are in the DOM
  - containers with more than 100 children are split into `[0 … 99]` groups, nested again above 10,000, so a 5,000-item array opens instantly
  - full keyboard control with ARIA tree roles: ↑ ↓ ← → Home End PgUp PgDn Enter `*`
- **Formatted JSON**: a virtualized code view with line numbers, syntax colours, and a ▶/▼ fold toggle on every object and array. A folded block shows `… 3 keys`.
- **Raw**: the exact body. For invalid JSON, the error position is highlighted.
- **Shared controls:**
  - Expand to 1, 2, 3 or 5 levels, or All (capped for huge documents), and Collapse
  - **search across keys and values**, which opens the right groups and folds to reveal each match, with ↑/↓ to step through matches
  - a path bar showing the selected node's **JSONPath** (`$.data.projects[0]["a b"]`) and its type and size, with Copy path / Copy value
  - Copy and Download of the whole body
  - clicking a warning in the Errors panel jumps to that node

### History (localStorage)
- Each sent request is saved as an entry (`arv.history.v1`, up to 50 entries). An entry holds:
  - the masked request spec
  - a snapshot of the response: status, timing, sizes, headers, and the body if it is ≤512 KB
- **If storage runs out**, the oldest entries lose their stored bodies first; only then are whole entries removed.
- The list shows `GET /v1/users (200 OK)` coloured by status, how long ago it was sent and how long it took. You can filter it, delete entries, or Clear the whole list; both can be undone.
- **Open** puts the request back in the form and shows the saved response with a "Saved response from … · Re-send" banner, without making a network call.

### Built-in demo API
`/demo/v1/...` is served by the server with CORS, so direct mode works too. When the dashboard runs from `file://`, the same module (`lib/demo.js`) answers these requests in the page. Available endpoints:
- projects (the mock-up data)
- users (`?limit`, `?role`) and a single user
- a 404
- `deep?depth=60`
- `large?n=5000` (gzip)
- bigint, duplicates, invalid JSON, ndjson, unicode, text, html
- a 204
- status codes from 200 to 599
- `slow?ms=`

## Verification
- `npm test`: **28/28**.
  - Request layer: normalisation, params, header validation, redaction, the direct and proxy transports with a fake fetch.
  - Response layer: the parser matches `JSON.parse` on a test corpus, lossless big numbers, duplicate keys, 8 error cases with line and column, 100k-deep nesting, `analyze` for every content kind, the history snapshot round trip.
  - Visualization layer: row flattening, nested groups for 25k items, `revealIds`, paths, search, formatted text identical to `stringify`, folding.
  - Server: against a real local upstream server it covers headers and timings, gzip transfer size, redirect chain, redirects off and redirect loops, timeout, refused connection, DNS failure, 500 passthrough, truncation, 422 errors, the SSRF guard, the demo API and CORS, the static file allow-list and path traversal, and the 429 rate limit.
- `tools/ui_run.sh`: **67/67 checks pass with 0 JS errors**, covering:
  - desktop: validation, metrics, tree clicks and keyboard, path copy, search, formatted fold/unfold, raw view, 404, invalid JSON, bigint, duplicates, 60-level search, 5,000 items (grouped and virtualized), text, 204, refused connection, params sync, masked secrets, history persisting across reload, open, re-send, delete/undo, filter, clear/undo, direct transport, dark mode, tab keys
  - mobile at 390 px: no horizontal overflow
  - `file://` mode
- Live requests through the proxy succeeded:
  - `jsonplaceholder.typicode.com/users`: 200 OK, 187 ms (DNS 138, TLS 160, TTFB 173), 5.5 KB body / 2.7 KB transferred
  - `api.github.com/repos/nodejs/node`: 200 OK, 409 ms

Screenshots: `solution/screenshots/` (empty, desktop, formatted, deep, history, dark, mobile).

## Limits
- Only GET is offered, as the puzzle asks. The spec and the proxy reject other methods.
- Direct mode can only show the headers that CORS exposes, and can't show phase timings. The app says this in the Errors panel and suggests the proxy.
- Bodies over 512 KB are not stored in history. Opening such an entry shows its metrics and a "Re-send to view" message.
