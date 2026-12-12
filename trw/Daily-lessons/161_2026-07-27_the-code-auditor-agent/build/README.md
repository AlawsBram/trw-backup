# Code Auditor Loop - what is in this folder

Built from the lesson "The Code Auditor Agent". Lesson type: **BUILD** (it teaches a working agent system: builder -> checks -> independent auditor -> retry, with a budget).

| File | What it is | Use it how |
|---|---|---|
| `main.py` | The full loop: builder agent, real checks, fresh-context auditor agent, max 3 attempts, EVIDENCE.md on success, ESCALATION.md + webhook ping on failure | `python3 main.py --config my.audit.config.json` |
| `auditor_prompt.md` | The auditor's rules (its job is to find reasons NOT to approve; replies in JSON) | Used by `main.py`; also paste into any chat to audit a diff by hand |
| `.claude/agents/code-auditor.md` | Same auditor as a Claude Code **subagent** (a helper agent with its own fresh context) | Copy the `.claude` folder into your repo root; then in Claude Code say "use the code-auditor agent to review my changes" |
| `examples/titanstudy.audit.config.json` | A real config: TitanStudy quiz results page, 8 done-criteria, npm checks, allowed paths, n8n webhook | Copy, edit `repo`, `task`, `done_means`, `checks` |
| `requirements.txt` | Nothing to install - standard library only | - |

## Needs
- Python 3.9+, git, and Claude Code (`claude` CLI, logged in). No extra API key if Claude Code is already logged in.
- The project must be a git repo with a commit to compare against (`base_ref`, default `HEAD`). Commit before you start so the diff shows only the new work.

## Config fields
- `repo` - path to the project. `base_ref` - what to diff against (default `HEAD`).
- `task` - one paragraph: what to build.
- `done_means` - the acceptance criteria, one measurable line each.
- `checks` - list of `{name, cmd, timeout?}`; exit code 0 = pass.
- `allowed_paths` - glob patterns; any changed file outside them fails the scope check.
- `max_attempts` - the budget (default 3).
- `notify_webhook` - optional URL; on escalation it gets a POST `{"title", "report"}`. Point it at an n8n **Webhook** node, then a **Telegram** or **Send Email** node.
- `report_dir` - where EVIDENCE.md / ESCALATION.md are written (default: the repo).
- `builder_cmd` / `auditor_cmd` - optional overrides (any command that reads the prompt on stdin).

## Built-in safety rules
- The auditor can **never** approve over a red check (the script overrules it).
- Secrets scan on every added line (Anthropic/OpenAI/AWS keys, private keys, 64-hex wallet keys, `password="..."`).
- Binary new files are listed but not pasted into the prompt.
- Unreadable auditor reply = REJECT.

## Tested
Self-tested on a throwaway git repo: attempt 1 (bug + hard-coded `sk-ant-...` key) was rejected even though a fake auditor said APPROVE; attempt 2 (fixed) passed tests and scans, was approved, and `EVIDENCE.md` was written. A real `claude -p` auditor run (`--skip-builder`) also returned valid JSON and APPROVE.
