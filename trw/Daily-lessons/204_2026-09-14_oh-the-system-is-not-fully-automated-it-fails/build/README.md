# Build - audit gate for the AI outreach friction system

This was an IDEA lesson ("check your automation's output, and understand it manually"), so the build is two assets you can use today.

## Files
- `outreach-audit-checklist.md` - the 1-2 minute per-lead check (input good? output good?), spot-check rates, weekly review and the "do I understand it manually?" test.
- `n8n/workflow.json` - an importable n8n workflow: Manual Trigger -> sample leads (Code) -> **Friction sanity check** (Code) -> **needs_review is true?** (IF) -> two No-Op ends.

## How to use the n8n workflow
1. In n8n (flow.titanstudy.com): **Workflows -> Import from File** -> pick `n8n/workflow.json`.
2. Click **Test workflow**. Expected result (tested with Node.js on the same code):
   - Northside Gym -> **needs review** (tiny screenshot, "checking your browser" page, vague "no content")
   - Bright Smile Dental -> **ready**
   - Swift Plumbing -> **needs review** (cookie banner only, vague "improve user experience", "checkout" for a plumber)
3. Copy the **Friction sanity check** and **IF** nodes into your real outreach workflow, right after the AI step.
4. Rename your fields to match, or change the node: it reads `friction`, `page_text`, `screenshot_bytes`, `industry` (any can be missing).
5. Swap the two No-Op nodes for **Google Sheets -> Update row** (status = `needs review` + `review_reasons`, or status = `ready`). Only send emails for `ready` rows.

## Tuning
- Lists at the top of the Code node (`BLOCK_PHRASES`, `VAGUE_PHRASES`, `OFFLINE_INDUSTRIES`) are plain text: add whatever your `fail_reason` log keeps showing.
- `MIN_SCREENSHOT_BYTES = 30000` is a rough guess for "blank or near blank". Check a few real screenshots and adjust.
- Short phrases like "404" or "not found" can sometimes flag a fine site. That's OK: a false flag costs you 1 minute of checking, while a missed bad lead costs you a prospect.

## Not built on purpose (lesson says: later, once you have money)
Paid scraping or proxy service, automatic retry with a different screenshot tool, a second AI "judge" that grades the first one, auto-clicking cookie banners with a headless browser. Pick from these using your `fail_reason` counts once the agency is stable.
