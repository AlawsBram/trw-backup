# Puzzle #167: Lead Finder - Get Businesses (n8n)

**Deliverable:** `solution/workflow/lead-finder-get-businesses.json`. Import it into n8n (tested on n8n **1.123.106**). It has 27 nodes, including 2 sticky notes.

You enter a business type, a location, a radius and a number of results. The workflow geocodes the location, then runs a paginated Google Places search restricted to that area. Every page is merged into one clean stream with a fixed set of columns. Records are deduplicated by Place ID and routed by whether the business has a website. They are saved to two separate tabs in Google Sheets, and each run is logged.

```bash
cd solution
npm test            # 17 tests: library logic + the workflow file (n8n's own parameter checker + unknown-parameter check, graph, Code nodes in a sandbox)
npm run test:live   # 55 checks: real n8n runs the shipped workflow 7 times (2x `n8n execute`, 5x the real Form Trigger on `n8n start`) against Google service doubles
npm run build       # regenerate the workflow from lib/getbusinesses.js (only needed after editing the library)
```

## Flow

```
Run Manually -> Search Settings (edit me) --+
Search Form (type, location, radius km, N) --+-> Validate Search Input
-> Geocode Location (Google Geocoding API) -> Read Coordinates (+ plan search tiles) -> Location Found?
   yes -> One Request Per Search Tile -> Search Google Places (paginated) -> Combine, Clean & Dedupe -> Places Search OK?
            yes -> Read With Website Tab -> Read No Website Tab -+-> One Item Per Business -> Has Website? -> Save: With Website / Save: No Website
                                                                  +-> Rows To Remove (moved / duplicate) -> Remove From With Website / No Website
            yes/no -> Run Log Row -> Log Search Run -> Search Failed? -> Stop: Search Failed
   no  -> Run Log Row -> Log Search Run -> Stop: Search Failed
```

## How each requirement is met

| Requirement | How |
|---|---|
| User defines type, location, radius, number of results | The **Form Trigger** (`/form/lead-finder-get-businesses`) has those 4 required fields plus "Include closed businesses". For manual runs, edit the **Search Settings** node. `gbReadInput` accepts either source. It also accepts radius written as `5 km`, `3 miles` or `800 m`. The radius is clamped to 0.1–50 km and results are capped at 500. Invalid input stops the run before any API call. |
| Location → latitude/longitude | The **Google Geocoding API** returns the centre point. ZERO_RESULTS, REQUEST_DENIED and network errors become a *Failed* row in Search Runs, followed by a Stop and Error. Nothing is written to the lead tabs. |
| Coordinates control the Places search | A square around the circle, sized with the same sphere as the distance maths, becomes `locationRestriction.rectangle` for **Places API (New) Text Search**. Text Search returns at most 60 places per query, so a larger N splits the square into a 2×2 to 4×4 grid of slightly overlapping tiles. Each tile is its own restricted query. |
| Multiple pages | The HTTP Request node uses n8n's built-in pagination. `pageToken` in the body is set to `{{ $response.body.nextPageToken }}`. It stops when there is no token, after at most `maxPages` pages per tile (spare page included). `nextPageToken` is in the field mask; without it, Google never returns a token. |
| Extract name, address, phone, website, rating, status, lat, lng, Place ID | `gbNormalize` builds a fixed 21-column row: Place ID, Business Name, Address, Phone, International Phone, Website, Website Domain, Website Type, Has Website, Rating, Review Count, Business Status, Latitude, Longitude, Distance (km), Category, Google Maps URL, Search Query, Search Location, Run ID, Last Seen. Names are whitespace-cleaned. URLs are normalised and stripped of `utm_*`/`gclid`. Missing values are empty cells, never `undefined` or 0. |
| One clean stream | All pages from all tiles go into one Code node (`gbCombine`). |
| Dedupe by Place ID | Within a run: Place ID repeats across pages and tile overlaps are dropped. Across runs: both tabs are **append-or-update matched on Place ID**, so a re-run updates the row in place. Across tabs: a business that gained or lost a website is deleted from its old tab, and copies pasted by hand are removed (`gbCleanupPlan`, bottom-up row deletes). |
| Inside the selected area | A rectangle is a square, so each place's haversine distance is checked against the radius. Corner results are dropped. Permanently closed places are dropped unless the user asks for them. Results are sorted nearest-first and cut to N. |
| Detect website / route two branches | `gbWebsite` returns *Own website*, *Social / directory profile* (Facebook, Instagram, Linktree, business.site, Yell, …), *None* or *Invalid URL*. The **Has Website?** IF sends only *Own website* to the true branch. A Facebook page is not a website for this kind of lead. |
| Clearly separated Sheets outputs | The tabs **With Website** and **No Website** have identical columns. The **Search Runs** tab gets one row per run: counts for returned, duplicates, outside radius, closed, over limit, saved and split, plus status and notes. Values are written RAW, so phone numbers stay text and ratings stay numbers. An empty tab gets its header row on the first write. |

## Setup

1. In a Google Cloud project, enable the **Geocoding API** and **Places API (New)**, then create an API key.
2. Create these credentials in n8n:
   - *Google Maps API key (query: key)*: Query Auth, name `key`.
   - *Google Places API key (header: X-Goog-Api-Key)*: Header Auth, name `X-Goog-Api-Key`.
   - *Google Sheets (service account)*: share the spreadsheet with the service account's email.
3. Put the spreadsheet ID into the 7 Google Sheets nodes, or run `node tools/build-workflow.js --sheet <id>`. Create the tabs `With Website`, `No Website` and `Search Runs`. They can be empty.
4. To run it manually, edit **Search Settings (edit me)** and click Execute. To use the form, activate the workflow and open the Search Form's production URL.

## Verification (what was actually run)

- **`npm test` 17/17.** The library tests cover input parsing and units, geocode outcomes, distance and the search square, the tile plan, website classification, normalisation, combine/dedupe stats, the run-log row and the cleanup plan. The workflow tests check that the file matches the build. n8n's own `getNodeParametersIssues` reports no issues. A new check flags parameters that n8n silently ignores; it caught a real bug, the Form Trigger v2.2 `path` must be in `options`. They also check wiring, the pagination config and Sheets column parity, and run the Code nodes chained in a bare `vm` sandbox.
- **`npm run test:live` 55/55**, passing on 2 consecutive runs, about 90 s. The test uses a throwaway n8n user folder and the shipped workflow (identical except for the sheet ID; import/export round-trip checked). `mock/redirect.js` routes the Google hostnames to a local HTTPS double whose certificate is signed by a throwaway CA. The double covers the service-account JWT, which is verified; Sheets multi-tab; Geocoding; and Places Text Search with a field mask, a 60-result cap, page tokens bound to the original request, and a place repeated across pages. Its fake Leeds has about 1,080 places, including traps.
  - **Run 1** (manual): geocode before Places, 3 pages with tokens, the correct rectangle. The saved set equals an independently computed set. Every field matches the source data. The traps behaved correctly: a padded name, a bare domain, Linktree and business.site → No Website, a place at 5.09 km (inside the square) dropped, a corner place dropped, a closed place dropped, and a place without coordinates dropped.
  - **Run 2**: after a business gained a website, it moved tabs. A pasted duplicate was removed, a rating was updated in place, and the row count did not change.
  - **Run 3** (form): 10 km and 150 results gave 4 tiles × 3 pages = 240 places. 9 duplicates and 47 outside the radius were removed, and exactly 150 were saved. Earlier rows were updated, not duplicated.
  - **Runs 4–6**: an unknown location, a Places 429 and 0 requested results each failed loudly. They wrote no lead rows, and runs 4–5 logged a Failed row.
  - **Run 7**: include-closed, a second location.
- Example output is in `solution/samples/*.csv` and `samples/live-run-result.json`.

## Limits / notes

- The test doubles imitate Google's documented behaviour. No real Google key was used, so live quotas, billing and the exact ranking have not been exercised. The Places fields requested (phone, website, rating) are billed at the Enterprise SKU.
- Google returns at most 60 places per query, so very dense areas may hold more than the tile grid can fetch. The Search Runs note says so ("Google had more results than were fetched").
- Two executions writing to the same sheet at the same moment could each append the same new Place ID. Normal sequential use, including re-runs, never duplicates.

## Files

`lib/getbusinesses.js` holds the pure logic. `tools/build-workflow.js` builds the workflow and inlines only the functions each Code node uses. `tools/n8n-real.js` runs n8n's own validators plus the unknown-parameter check. `tools/harness.js` and `tools/live-run.js` run the real n8n end-to-end. `mock/` holds the service doubles and the fake world. `tests/` holds the unit and workflow tests.
