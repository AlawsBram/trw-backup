# RFT Pre-Flight Checklist - n8n workflows (flow.titanstudy.com)

Copy this into the workflow's **Notes** (sticky note) or your log before setting a workflow to **Active**.
Rule: every box gets ticked, or you write down why it doesn't apply.

Workflow name: ____________________   Date: __________

## A. Understand (read before you build)
- [ ] I wrote the job in one sentence: "When ___ happens, take ___, do ___, and the result is ___."
- [ ] I know what "done" looks like (which row, which email, which message, and where).
- [ ] I listed the exact input fields and their names (for a Webhook, these sit under `$json.body`).
- [ ] I read the doc page for every node I haven't used before (https://docs.n8n.io), start to finish, once.
- [ ] **Fine-line check:** I can explain each node's input and output out loud, so I've stopped reading.

## B. Plan the breakages (edge cases)
- [ ] **Empty or missing field:** handled by an `IF` / `Filter` node, with a clear outcome (skip, reply 400, alert).
- [ ] **Duplicate event:** handled (Sheets *Append or Update* matching on an ID column, or a de-dupe check).
- [ ] **Outside service down or rate-limited:** node *Settings → Retry On Fail* on, and/or *On Error* set on purpose.
- [ ] **Wrong type** (text where a number should be, or a date in the wrong format): converted or checked.
- [ ] An **Error Trigger** workflow is set as this workflow's *Error Workflow* (Workflow Settings) and alerts me.

## C. Test
- [ ] Ran it with a normal, realistic payload. The output is exactly what I expected.
- [ ] Ran it with the empty/missing case.
- [ ] Ran it with the duplicate case.
- [ ] Removed or unpinned the test data I don't want left on in production.
- [ ] Credentials are the production ones, not a personal or test account by mistake.

## D. Go live
- [ ] The caller (website, form, other app) uses the **Production URL** `/webhook/...`, not `/webhook-test/...`.
- [ ] The workflow is switched to **Active**.
- [ ] Watched the first real run in **Executions** and it went green.
- [ ] Added a row to `rft-log.csv`.

## E. Over-correction guard
- [ ] Planning took no more than about twice as long as building, for a simple workflow (under 6 nodes).
      If not: next time, cut the reading at the fine-line check.
