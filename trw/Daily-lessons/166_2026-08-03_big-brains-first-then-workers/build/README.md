# Build kit - Big Brains First Then Workers

This lesson is an IDEA lesson (a way of working), so the "build" is a reusable kit you can use today on any repo - the Polymarket bot, TitanStudy's code, or a client project.

| File | What it's for |
|---|---|
| `01-planner-prompt.md` | Paste into your strongest model. Forces it to plan only, give alternatives, cover risks/dependencies/affected files/edge cases/verification, then output issues as JSON. |
| `02-model-picking-rubric.md` | 5-question score that decides small / mid / top model per issue (token management). |
| `03-worker-prompt.md` | Paste into a fresh session with the recommended model to do ONE issue on its own branch. |
| `.github/ISSUE_TEMPLATE/worker-task.md` | Copy into your repo's `.github/ISSUE_TEMPLATE/` so hand-written issues follow the same shape. |
| `create_issues.py` | Validates the planner's `plan.json` (refuses issues with missing acceptance criteria, checks, files, model...) and creates the GitHub issues with `gh`. Standard library Python, no installs. |
| `examples/plan.example.json` | A complete worked plan: exposure cap + kill switch for the Polymarket bot, 3 issues routed haiku / sonnet / opus. |

## Quick start
```bash
# 1. Validate (dry run - nothing is sent anywhere)
python3 create_issues.py examples/plan.example.json

# 2. Real run on your own plan (needs https://cli.github.com/ + `gh auth login`)
python3 create_issues.py plan.json --create --repo YOUR_USER/YOUR_REPO
```
Issues are labelled `worker-task` and `model:<name>` (if those labels don't exist in the repo, the script retries without labels).

## The loop
1. Top model + `01-planner-prompt.md` -> argue -> "plan approved" -> `plan.json`
2. `python3 create_issues.py plan.json` -> fix anything it rejects -> `--create`
3. Per issue: `git checkout dev && git checkout -b issue-N-name`, fresh session with the recommended model, `03-worker-prompt.md`
4. Tick every check yourself -> merge into `dev`
5. All issues merged and `dev` verified -> merge `dev` into `main`
