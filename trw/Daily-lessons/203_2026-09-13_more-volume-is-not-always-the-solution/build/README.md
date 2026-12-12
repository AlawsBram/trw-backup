# Build - More Volume is Not Always the Solution

This is an IDEA lesson, so the build is two reusable assets you can use today:

| File | What it is | How to use |
|---|---|---|
| `index.html` | **Bottleneck Finder** - a self-contained page (no internet, no API key, no server). Enter counts for each step of your funnel; it calculates each step's conversion %, compares to a target, and names the **first step that is below target with enough data**. If a step has too few attempts, it says so (that's when more volume IS the answer). | Double-click to open in a browser. Pick a preset (agency outreach / TitanStudy) or edit your own steps. Click "Copy summary" and paste into your notes each week. Data stays in your browser's localStorage. |
| `bottleneck-checklist.md` | The weekly 15-minute review routine + a list of specific suspects to check for each step of the funnel. | After the Finder names the bottleneck, open that step's section, pick ONE suspect, test it. |

## How the Finder decides
1. For each step: actual % = this step's count / previous step's count.
2. If a count is bigger than the step above it, it asks you to check your numbers.
3. A step is only judged if the step above it has at least the "min attempts" (default 30). Otherwise it's marked "too little data".
4. Verdict = the earliest step that is below target with enough data. If an earlier step lacks data, the verdict is "get more volume there first". If everything passes, it tells you to scale up.

Default targets are rough rules of thumb for cold outreach (replies 3%, positive 30%, booked 40%, show-up 70%, proposals 50%, close 30%, retention 70%). Change them once you have your own history.

## Optional next step (not built here)
Automate the counting on flow.titanstudy.com: a weekly `Schedule Trigger` -> `Google Sheets: Get Rows` (your lead sheet with a status column: sent / replied / positive / booked / held / proposal / client) -> `Code` node that counts each status -> `Gmail` or `Telegram` node that sends you the counts on Monday morning. Then paste them into the Finder.
