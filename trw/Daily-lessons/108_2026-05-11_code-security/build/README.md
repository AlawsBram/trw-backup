# Build - Code Security (lesson 108)

This is an IDEA lesson (mindset: "obscurity is dead"), but it implies two reusable things: a **paranoid checklist** and an **automatic scanner on every push**. Both are here and working.

| File | What it is | How to use it |
|---|---|---|
| `main.py` | **paranoid-scan** - a no-install Python scanner (standard library only, no API key, no internet). Flags hard-coded keys, private keys in `NEXT_PUBLIC_`/`VITE_` variables, API routes with no auth check, `select *` / "return the whole user" over-sharing, and n8n Webhook nodes with Authentication = None. | `python3 main.py /path/to/titanstudy` (add `--fail-on high` in CI, `--json` for machine output) |
| `requirements.txt` | Empty on purpose - nothing to install. | - |
| `github-actions/security-scan.yml` | GitHub Actions pipeline: Gitleaks (secrets in Git history) + `npm audit` (vulnerable packages) + paranoid-scan. Fails the push if anything HIGH. | Copy to `.github/workflows/`, copy `main.py` to `scripts/paranoid_scan.py` |
| `github-actions/dependabot.yml` | Weekly automatic update PRs for npm packages. | Copy to `.github/dependabot.yml` |
| `titanstudy-security-checklist.md` | The full before-launch / monthly checklist for TitanStudy + n8n. | Tick through it |
| `ai-review-prompt.md` | "Fight AI with AI" prompt for reviewing one route at a time with Claude/ChatGPT. | Paste + add code |
| `example-bad-app/` | Deliberately broken mini TitanStudy (open profile route, `select("*")`, hard-coded key, service-role key in `NEXT_PUBLIC_`, open n8n webhook with a Telegram token). **Fake keys only.** | `python3 main.py example-bad-app` → 5 HIGH, 2 MEDIUM |
| `example-fixed-app/` | The same thing done the paranoid way. | `python3 main.py example-fixed-app` → 0 findings |

Tested: both example runs give the results above; `--fail-on high` exits 1 on the bad app (so CI would block it) and 0 on the fixed one.

**Limits, honestly:** paranoid-scan is pattern matching - a smoke alarm, not a security audit. It will give some false alarms (read each one) and it cannot spot logic bugs like "checks login but not ownership" in every form. That's why the pipeline also runs Gitleaks and npm audit, and why the checklist has a manual "log in as a second student and try to see the first student's data" test.
