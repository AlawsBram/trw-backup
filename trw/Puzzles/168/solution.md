# Puzzle #168: Find People Lead Finder in n8n

**Deliverable:** `solution/workflow/find-people-lead-finder.json`. Import it into n8n (tested on n8n **1.123.106**). It has 33 nodes. It reads businesses from Google Sheets, finds and verifies a decision maker and a business email for each one, and writes the result back into the same row.

```bash
cd solution
npm test            # 18 tests: decision logic + the workflow file (n8n's own parameter checker, graph, Code nodes in a sandbox)
npm run test:live   # 45 checks: real n8n runs the shipped workflow 5 times (one is two executions racing) against service doubles
npm run build       # regenerate the workflow from lib/leadfinder.js (only needed after editing the library)
```

## The clue: never trust the first result

At each stage, the workflow checks that the business, the person, the role and the email all belong together. It only writes to the sheet after those checks pass.

| Stage | What is checked |
|---|---|
| **Business** | The website is normalised to a domain. Facebook, Linktree, Yell and free-site hosts are not accepted as a company domain. |
| **Person ↔ business** | The company text on the profile or snippet must match the business name or domain (score of at least 0.6). The tokens "Ltd", "Group" and "Services" are ignored. "Bright Horizons" does not match "Bright Smile Dental". |
| **Person ↔ place** | If a profile shows a location that is a different city, the candidate is rejected. Example: Apex Roofing *Sydney* vs Apex Roofing *Manchester*. |
| **Role** | Roles are ranked: owner/CEO/MD/president 1.0 > founder 0.9 > director/partner 0.8 > manager 0.45. Junior roles, "assistant to the CEO" and **former/ex-** roles are rejected. |
| **Winner** | The overall score must be at least 0.70. A second plausible person within 0.05 of the winner, in an equal or higher role, makes the result **ambiguous**, so it is not accepted. |
| **AI cross-check** (optional) | Claude `claude-opus-5-5` gets the business and the gated shortlist only. It uses a JSON schema where `choice` is limited to the shortlist indices or −1, and the web evidence is marked as untrusted. Claude can confirm a candidate, break a tie, or **veto**. It cannot add a person. If Claude is down or refuses, the rules decide alone. |
| **Email ↔ business** | The email must be on the business domain or a subdomain of it. Shared mailboxes (`info@`, `sales@` …) are rejected. |
| **Email ↔ person** | The local part must match the person's name, e.g. `first.last`, `flast` or `f.last`. |
| **Email is real** | The Hunter verifier must return `valid`. `accept_all` (catch-all) is only accepted when the finder score is at least 70 **and** the address follows a name pattern. In that case it is labelled "Catch-all (likely)". |

## Flow

```
Run Manually / Every Hour → Settings (rows per run 25, attempts 3, lock 30 min, min score 0.7, useAI)
→ Get Businesses → Select Rows To Process
→ Claim Rows (lock + close duplicates) → wait 3 s → Re-read Sheet → Keep Rows This Run Owns
→ Loop Over Businesses (1 at a time) ─┐
   Build Search Queries → Search LinkedIn (SearchAPI) → Verify LinkedIn Results → reliable?
      no → Fallback Web Search (SearchAPI) → Collect Web Results → Hunter Domain Search → Re-score All Sources
   → Ask Claude To Cross-check? → Claude Cross-check → Read Claude Verdict → Decide Decision Maker → found?
      yes → Hunter Email Finder → Pick Email To Verify → have one? → Hunter Verify Email → Check Email Belongs To Person
   → Build Clean Row → Update Business Row ─┘  (loop)          done → Run Summary
```

* **Primary search:** `site:linkedin.com/in "<Business>" (owner OR founder OR CEO OR "managing director") <city> <country>`. Only `/in/` profiles are parsed. Company pages and posts are skipped.
* **Fallback** (only when the primary result is not reliable):
  * a broader web search (finds "Meet the team: Tom Hughes, founder…" on the company's own site);
  * Hunter domain search (people seen on the domain, plus the email pattern).
  * All sources are merged by person and **re-scored together**. A person found in several sources gets an agreement bonus, which settles cases like two equal "Co-Founders" where the website and Hunter both say one of them is CEO.
* **Email order:**
  1. the finder result, if it is on the domain;
  2. otherwise the address found by the Hunter domain search;
  3. otherwise the domain pattern (`{first}.{last}`).

  Whichever is picked still goes through the verifier. With no website, no email is guessed.

## Requirements → how

| Requirement | How |
|---|---|
| Start from Google Sheets | Google Sheets node v4.5 (service account), tab `Businesses`. Headers are in `samples/sheet-template.csv`. |
| Only rows not completed | `Done` ≠ Yes. `Lead Status` says what happened. |
| Most relevant decision maker | Role ranking + company/location gates + ambiguity rule + optional Claude check |
| Fallback search when unreliable | IF `LinkedIn Result Reliable?` → web search + Hunter domain search → re-score |
| Find and verify the email | Hunter finder → pattern fallback → Hunter verifier + domain/name/mailbox checks |
| Update the original row | `Update Business Row` matches on `row_number`. It updates cells in place, never appends, and never adds columns. |
| Mark every processed row complete | `Done = Yes` on every outcome: found, no email, not found, duplicate, invalid, gave up. The one exception is a transient failure that still has attempts left. |
| Failed searches don't stop the run | Every HTTP node retries (3×, Claude 2×) and then continues with an error item. Errors are collected in `ctx.errors`. All sources failed → `Search Failed - Will Retry`, `Done` left empty and the attempt count increased. After 3 attempts → `Search Failed`, `Done = Yes`. A failed sheet write leaves the row locked; the lock expires after 30 min. |
| No repeated processing | `Done` flag + attempts cap + dedupe (same domain, or same name+city) → `Duplicate of row N` + `Processing` lock with Run ID / Locked At (stale locks are reclaimed) + claim → wait → re-read guard against two executions at once |
| Clean sheet for outreach | Fixed column set and one status vocabulary. Names are title-cased, titles are cleaned (CEO/MD), LinkedIn URLs are canonical, and emails are lower-cased. The Email column only ever holds a verified or likely address. Notes are short (at most 300 characters), and there is a Confidence column (0–100). |

## How it is built and tested

* **`lib/leadfinder.js`** holds all the decision logic as pure functions. n8n Code nodes cannot `require` files, so `tools/build-workflow.js` inlines into each Code node only the declarations it uses. It computes that dependency set from the library source. `tests/workflow.test.js` fails if the JSON is out of date with the library.
* **Data flow:** every Code node rebuilds its context from the Code node before the HTTP call (`$('X').item`, paired items). Branches then pass the context along in `$json`, so a loop iteration never reads stale data from an earlier business. The live run checks this with 17 businesses in one execution.
* **`npm test`** (18 tests) covers:
  * parsing, scoring, the traps, AI veto and out-of-range choices, email rules, row selection (locks, stale locks, duplicates, attempts, batch size), the claim guard, and the final row format;
  * n8n's own `getNodeParametersIssues` + `Workflow` constructor: 0 issues;
  * graph reachability, and that HTTP nodes fail soft and carry no inline secrets;
  * each Code node run in a bare `vm` sandbox.
* **`npm run test:live`** (`samples/live-run-result.json`, **45/45**):
  * A throwaway n8n 1.123.106 imports the 4 credentials and the **shipped workflow**. The only difference is the spreadsheet id, and the test checks this. The import → export round trip is identical.
  * It runs `n8n execute` 5 times. The `samples/sheet-*.csv` files show the sheet after each run.
  * External APIs are replaced by `mock/server.js`, a local HTTPS server whose certificate covers the real hostnames and is signed by a throwaway CA (`NODE_EXTRA_CA_CERTS`). `mock/redirect.js` is a test-only preload that redirects TCP connections for those 5 hosts to it, like an /etc/hosts entry. TLS and SNI still use the real names.
  * The mock checks real request shapes:
    * the Google **service-account JWT** is signature-checked before a token is issued;
    * Sheets calls need that token;
    * SearchAPI needs the Bearer key and Hunter needs `api_key`;
    * Claude requests must use `claude-opus-5-5` with a `json_schema` and `anthropic-version`.
  * `mock/world.js` has 17 rows, each built around one trap. The results:
    * receptionist listed first → owner found;
    * former owner → current MD;
    * same-name companies in Australia → found by the fallback;
    * only junior staff → not found;
    * catch-all mail server → accepted with the "likely" label;
    * `info@` → refused;
    * bouncing address → refused;
    * duplicate row → closed, never searched;
    * always failing → retried in runs 1–3, then closed;
    * failing in run 1 only → found in run 2;
    * already done → untouched;
    * live lock → skipped;
    * stale lock → reclaimed;
    * no name → Invalid Row;
    * ambiguous co-founders → resolved by sources agreeing;
    * plausible but wrong-city profile → **Claude veto**;
    * no website → person found, no email guessed.
  * Run 4 makes **zero** search calls, and every business is searched exactly once over all runs.
  * **Run 5** appends 4 rows. A barrier in the mock makes **two executions read the same unclaimed rows**, then both claim. The re-read guard leaves each row with one owner, and each new business is searched exactly once.

## Setup (production)

1. Create the sheet with the headers in `samples/sheet-template.csv`. Share it with the Google service account's email.
2. Import the workflow. Put the spreadsheet id in the 4 Google Sheets nodes.
3. Create the credentials:
   * **Google API** (service account);
   * **Header Auth** `Authorization: Bearer <SearchAPI key>`;
   * **Query Auth** `api_key=<Hunter key>`;
   * **Anthropic** API key. Set `useAI` = false in **Settings** to run without Claude.
4. Tune **Settings** if needed, then activate the workflow. It runs hourly and processes up to 25 rows per run.

## Limits / honest notes

* External APIs were **not called for real**: there are no API keys on this machine. The real n8n nodes ran against service doubles that follow the documented request and response shapes, so real responses may contain fields the parsers don't use yet.
* The LinkedIn title format ("Name - Role - Company | LinkedIn") and the web-snippet name patterns are heuristics. Results with odd formats fall through to "not reliable", then to the fallback, and then to "No Decision Maker Found". They are never guessed.
* The claim guard is optimistic locking on a spreadsheet, not a database transaction. It is safe as long as a competing execution writes its claim within the 3-second settle window. The race test covers simultaneous reads.
* Testing tip (from building this): an HTTPS **CONNECT proxy** in front of n8n caused intermittent "connection closed unexpectedly" errors. These came from n8n's per-request proxy agent aborting requests while connecting, not from the workflow. A hosts-style TCP redirect preload fixed it.
