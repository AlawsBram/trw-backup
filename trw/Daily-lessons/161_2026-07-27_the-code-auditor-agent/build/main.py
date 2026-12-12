#!/usr/bin/env python3
"""
Code Auditor Loop - builder agent + independent auditor agent + hard budget.

What it does, per attempt (max N attempts):
  1. BUILDER  : runs a coding agent (default: Claude Code headless, `claude -p`)
                with the task, the definition of done, and the feedback from the
                previous failed attempt.
  2. CHECKS   : runs your real commands (tests, lint, type check, build) plus two
                built-in scans: secrets in the diff, and files changed outside
                the allowed paths.
  3. AUDITOR  : runs a SECOND agent with fresh context (it never saw the builder's
                chat) that reads task + criteria + check results + git diff and
                must answer APPROVE or REJECT as JSON.
  4. Approved and all checks green -> writes EVIDENCE.md and stops (exit 0).
     Otherwise the failures become feedback for the next attempt.
  After the budget is used up -> writes ESCALATION.md, optionally POSTs it to a
  webhook (e.g. an n8n Webhook node), and stops (exit 1).

Usage:
  python3 main.py --config audit.config.json
  python3 main.py --config audit.config.json --skip-builder   # just audit current changes

No pip packages needed (standard library only).
"""
import argparse
import datetime as dt
import json
import re
import shlex
import subprocess
import sys
import urllib.request
from fnmatch import fnmatch
from pathlib import Path

HERE = Path(__file__).resolve().parent

DEFAULT_BUILDER_CMD = "claude -p --permission-mode acceptEdits"
DEFAULT_AUDITOR_CMD = "claude -p --allowedTools Read,Grep,Glob"

SECRET_PATTERNS = [
    (r"sk-ant-[A-Za-z0-9_\-]{20,}", "Anthropic API key"),
    (r"sk-[A-Za-z0-9]{32,}", "OpenAI-style API key"),
    (r"AKIA[0-9A-Z]{16}", "AWS access key"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "Private key block"),
    (r"(?i)(api[_-]?key|secret|password|passwd|token)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]", "Hard-coded secret"),
    (r"\b0x[a-fA-F0-9]{64}\b", "Possible wallet private key (64 hex chars)"),
]


def run(cmd, cwd, stdin_text=None, timeout=1800):
    """Run a shell command, return (exit_code, combined_output)."""
    try:
        p = subprocess.run(
            cmd, cwd=cwd, shell=True, input=stdin_text, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
        )
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired as e:
        return 124, f"TIMEOUT after {timeout}s\n{e.stdout or ''}"


def tail(text, lines=25):
    return "\n".join((text or "").strip().splitlines()[-lines:])


def git_changes(repo, base):
    """Return (diff_text, list_of_changed_files) vs base ref, including untracked files."""
    _, diff = run(f"git diff {shlex.quote(base)}", repo)
    _, names = run(f"git diff --name-only {shlex.quote(base)}", repo)
    _, untracked = run("git ls-files --others --exclude-standard", repo)
    files = sorted({f for f in (names + "\n" + untracked).splitlines() if f.strip()})
    for f in untracked.splitlines():
        f = f.strip()
        if not f:
            continue
        try:
            raw = (Path(repo) / f).read_bytes()[:20000]
        except (OSError, IsADirectoryError):
            continue
        if b"\0" in raw:  # binary file (image, .pyc ...) - list it, don't paste it
            diff += f"\n+++ b/{f}  (NEW BINARY FILE)\n"
            continue
        body = raw.decode(errors="replace")
        diff += f"\n--- /dev/null\n+++ b/{f}  (NEW FILE)\n" + "\n".join("+" + l for l in body.splitlines())
    return diff, files


def scan_secrets(diff):
    hits = []
    for line in diff.splitlines():
        if not line.startswith("+") or line.startswith("+++"):
            continue
        for pat, label in SECRET_PATTERNS:
            if re.search(pat, line):
                hits.append(f"{label}: {line[:120]}")
    return hits


def scope_violations(files, allowed):
    if not allowed:
        return []
    return [f for f in files if not any(fnmatch(f, pat) for pat in allowed)]


def run_checks(cfg, repo, diff, files):
    results = []
    for c in cfg.get("checks", []):
        code, out = run(c["cmd"], repo, timeout=c.get("timeout", 900))
        results.append({"name": c["name"], "cmd": c["cmd"], "passed": code == 0, "output": tail(out)})
    secrets = scan_secrets(diff)
    results.append({"name": "no-secrets-in-diff", "cmd": "(built-in scan)", "passed": not secrets,
                    "output": "\n".join(secrets) or "clean"})
    outside = scope_violations(files, cfg.get("allowed_paths", []))
    results.append({"name": "only-allowed-files-changed", "cmd": "(built-in scan)", "passed": not outside,
                    "output": ("changed outside allowed_paths: " + ", ".join(outside)) if outside else "clean"})
    if not files:
        results.append({"name": "something-changed", "cmd": "(built-in)", "passed": False,
                        "output": "no files changed at all"})
    return results


def format_checks(results):
    return "\n".join(
        f"- {r['name']} [{r['cmd']}]: {'PASS' if r['passed'] else 'FAIL'}"
        + ("" if r["passed"] else f"\n```\n{r['output']}\n```")
        for r in results
    )


def criteria_text(cfg):
    return "\n".join(f"- {c}" for c in cfg["done_means"])


def builder_prompt(cfg, attempt, feedback):
    p = (f"TASK:\n{cfg['task']}\n\nDONE MEANS (every line must be true):\n{criteria_text(cfg)}\n\n"
         f"Only touch files matching: {', '.join(cfg.get('allowed_paths', [])) or 'whatever the task needs'}.\n"
         "Never write secrets/keys into code. Do not delete or weaken tests to make them pass.\n")
    if feedback:
        p += (f"\nThis is attempt {attempt}. The previous attempt was REJECTED. "
              f"Fix exactly these problems (do not start over):\n{feedback}\n")
    return p


def auditor_prompt(cfg, checks, diff):
    rules = (HERE / "auditor_prompt.md").read_text()
    max_diff = cfg.get("max_diff_chars", 60000)
    if len(diff) > max_diff:
        diff = diff[:max_diff] + "\n... [DIFF TRUNCATED - treat unseen parts as unverified]"
    return (f"{rules}\n\n=== TASK ===\n{cfg['task']}\n\n=== DONE MEANS ===\n{criteria_text(cfg)}\n\n"
            f"=== CHECK RESULTS ===\n{format_checks(checks)}\n\n=== DIFF ===\n{diff or '(empty)'}\n")


def parse_verdict(text):
    """Pull the JSON verdict out of the auditor's reply. Anything unreadable counts as REJECT."""
    m = re.search(r"\{.*\}", text or "", re.S)
    if m:
        try:
            v = json.loads(m.group(0))
            v["verdict"] = str(v.get("verdict", "REJECT")).upper()
            return v
        except json.JSONDecodeError:
            pass
    return {"verdict": "REJECT", "criteria": [], "problems": ["Auditor reply was not valid JSON: " + tail(text, 5)],
            "summary": "unreadable audit"}


def feedback_from(checks, verdict):
    parts = [f"- Check '{r['name']}' FAILED:\n{r['output']}" for r in checks if not r["passed"]]
    parts += [f"- Criterion not met: {c.get('criterion')} ({c.get('evidence', '')})"
              for c in verdict.get("criteria", []) if not c.get("met")]
    parts += [f"- Auditor: {p}" for p in verdict.get("problems", [])]
    return "\n".join(parts) or "- Auditor rejected without details; re-check every criterion."


def write_report(path, title, cfg, history, files):
    lines = [f"# {title}", "", f"Generated: {dt.datetime.now().isoformat(timespec='seconds')}", "",
             f"**Task:** {cfg['task']}", "", "## Definition of done", criteria_text(cfg), "",
             f"## Files changed ({len(files)})", *[f"- `{f}`" for f in files], ""]
    for h in history:
        v = h["verdict"]
        lines += [f"## Attempt {h['attempt']} - auditor said {v['verdict']}", "", "### Checks", format_checks(h["checks"]), "",
                  "### Criteria"]
        lines += [f"- [{'x' if c.get('met') else ' '}] {c.get('criterion')} - {c.get('evidence', '')}"
                  for c in v.get("criteria", [])] or ["- (auditor gave no per-criterion list)"]
        if v.get("problems"):
            lines += ["", "### Problems found", *[f"- {p}" for p in v["problems"]]]
        lines += ["", f"_Summary: {v.get('summary', '')}_", ""]
    Path(path).write_text("\n".join(lines))
    return "\n".join(lines)


def notify(url, title, body):
    if not url:
        return
    data = json.dumps({"title": title, "report": body[:15000]}).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=15)
        print(f"   notified {url}")
    except Exception as e:  # notification must never crash the loop
        print(f"   (notify failed: {e})")


def main():
    ap = argparse.ArgumentParser(description="Builder + independent auditor loop with a repair budget.")
    ap.add_argument("--config", required=True)
    ap.add_argument("--skip-builder", action="store_true", help="only audit the changes already in the repo (1 pass)")
    args = ap.parse_args()

    cfg = json.loads(Path(args.config).read_text())
    repo = str(Path(cfg["repo"]).expanduser().resolve())
    base = cfg.get("base_ref", "HEAD")
    max_attempts = 1 if args.skip_builder else int(cfg.get("max_attempts", 3))
    builder_cmd = cfg.get("builder_cmd", DEFAULT_BUILDER_CMD)
    auditor_cmd = cfg.get("auditor_cmd", DEFAULT_AUDITOR_CMD)
    out_dir = Path(cfg.get("report_dir", repo)).expanduser()

    history, feedback, files = [], "", []
    for attempt in range(1, max_attempts + 1):
        print(f"\n=== Attempt {attempt}/{max_attempts} ===")
        if not args.skip_builder:
            print("1) builder working...")
            code, out = run(builder_cmd, repo, stdin_text=builder_prompt(cfg, attempt, feedback))
            print("   " + tail(out, 3).replace("\n", "\n   "))
            if code != 0:
                print(f"   builder exited with code {code} (continuing to checks anyway)")

        diff, files = git_changes(repo, base)
        print(f"2) running checks on {len(files)} changed file(s)...")
        checks = run_checks(cfg, repo, diff, files)
        for r in checks:
            print(f"   {'PASS' if r['passed'] else 'FAIL'}  {r['name']}")

        print("3) independent auditor reviewing...")
        _, audit_out = run(auditor_cmd, repo, stdin_text=auditor_prompt(cfg, checks, diff))
        verdict = parse_verdict(audit_out)
        # The auditor can never override a red check.
        if verdict["verdict"] == "APPROVE" and not all(r["passed"] for r in checks):
            verdict["verdict"] = "REJECT"
            verdict.setdefault("problems", []).append("Auditor approved but at least one check is FAILING - overruled.")
        print(f"   verdict: {verdict['verdict']} - {verdict.get('summary', '')}")
        history.append({"attempt": attempt, "checks": checks, "verdict": verdict})

        if verdict["verdict"] == "APPROVE":
            path = out_dir / "EVIDENCE.md"
            write_report(path, "Evidence of completion - APPROVED", cfg, history, files)
            print(f"\nAPPROVED on attempt {attempt}. Proof written to {path}")
            return 0
        feedback = feedback_from(checks, verdict)

    path = out_dir / "ESCALATION.md"
    body = write_report(path, f"ESCALATION - not approved after {max_attempts} attempt(s)", cfg, history, files)
    body_tail = ("\n## Recommended next actions\n"
                 "1. Read the last attempt's failing checks above - they are the real blocker.\n"
                 "2. If the same problem repeats every attempt, the task or criteria are unclear: rewrite them.\n"
                 "3. Fix by hand or split the task smaller, then re-run.\n")
    Path(path).write_text(body + body_tail)
    print(f"\nSTOPPED: budget used up. Escalation written to {path}")
    notify(cfg.get("notify_webhook"), f"Code audit failed: {cfg['task'][:80]}", body + body_tail)
    return 1


if __name__ == "__main__":
    sys.exit(main())
