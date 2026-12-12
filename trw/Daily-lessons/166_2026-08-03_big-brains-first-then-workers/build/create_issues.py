#!/usr/bin/env python3
"""Turn the planner's plan.json into GitHub issues.

Default is a DRY RUN: validates every issue and prints what would be created.
Add --create --repo owner/name to actually create them (needs the GitHub CLI `gh`,
logged in with `gh auth login`). Standard library only - no pip install needed.

Usage:
  python3 create_issues.py plan.json
  python3 create_issues.py plan.json --create --repo you/polymarket-bot
"""
import argparse
import json
import shutil
import subprocess
import sys

REQUIRED_TEXT = ["title", "what", "why", "expected_behavior", "recommended_model", "model_reason"]
REQUIRED_LISTS = ["files", "acceptance_criteria", "checks"]
MODELS = {"haiku", "sonnet", "opus"}


def validate(issue, i):
    errors = []
    for key in REQUIRED_TEXT:
        if not str(issue.get(key, "")).strip():
            errors.append(f"issue {i}: missing '{key}'")
    for key in REQUIRED_LISTS:
        val = issue.get(key)
        if not isinstance(val, list) or not [v for v in val if str(v).strip()]:
            errors.append(f"issue {i}: '{key}' must be a non-empty list")
    model = str(issue.get("recommended_model", "")).lower().strip()
    if model and model not in MODELS:
        errors.append(f"issue {i}: recommended_model '{model}' not one of {sorted(MODELS)}")
    if len(str(issue.get("title", ""))) > 70:
        errors.append(f"issue {i}: title longer than 70 characters")
    for dep in issue.get("depends_on", []) or []:
        if not isinstance(dep, int) or dep < 1 or dep >= i:
            errors.append(f"issue {i}: depends_on {dep!r} must be an earlier issue number (1..{i-1})")
    return errors


def body(issue, created_numbers):
    def bullets(items, box=False):
        return "\n".join(f"- {'[ ] ' if box else ''}{x}" for x in items)
    deps = issue.get("depends_on") or []
    dep_text = ", ".join(f"#{created_numbers.get(d, f'(plan issue {d})')}" for d in deps) or "none"
    return f"""## What
{issue['what']}

## Why
{issue['why']}

## Expected behaviour
{issue['expected_behavior']}

## Files / systems affected
{bullets(issue['files'])}

## Acceptance criteria
{bullets(issue['acceptance_criteria'], box=True)}

## Checks before merge
{bullets(issue['checks'], box=True)}

## Depends on
{dep_text}

## Recommended model
**{issue['recommended_model']}** - {issue['model_reason']}

---
_Branch: `issue-<number>-...` off `dev`. Merge to `dev` only when every box above is ticked._
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan", help="path to plan.json from the planner model")
    ap.add_argument("--create", action="store_true", help="actually create issues with gh")
    ap.add_argument("--repo", help="owner/name of the GitHub repo (required with --create)")
    args = ap.parse_args()

    with open(args.plan, encoding="utf-8") as f:
        plan = json.load(f)
    issues = plan.get("issues") or []
    if not issues:
        sys.exit("No issues found in plan.")

    errors = [e for i, iss in enumerate(issues, 1) for e in validate(iss, i)]
    if errors:
        print("Plan is NOT ready - send it back to the planner:\n  " + "\n  ".join(errors))
        sys.exit(1)

    print(f"Feature: {plan.get('feature', '(unnamed)')}")
    cost = {"haiku": 0, "sonnet": 0, "opus": 0}
    for i, iss in enumerate(issues, 1):
        m = iss["recommended_model"].lower().strip()
        cost[m] += 1
        print(f"  {i}. [{m:6}] {iss['title']}  ({len(iss['acceptance_criteria'])} criteria, {len(iss['checks'])} checks)")
    print(f"All issues valid. Model mix: {cost}")

    if not args.create:
        print("\nDry run only. Add --create --repo owner/name to post them to GitHub.")
        return
    if not args.repo:
        sys.exit("--repo owner/name is required with --create")
    if not shutil.which("gh"):
        sys.exit("GitHub CLI 'gh' not found. Install from https://cli.github.com/ and run 'gh auth login'.")

    created = {}
    for i, iss in enumerate(issues, 1):
        cmd = ["gh", "issue", "create", "--repo", args.repo,
               "--title", iss["title"], "--body", body(iss, created)]
        for label in ["worker-task", f"model:{iss['recommended_model'].lower()}"] + list(iss.get("labels") or []):
            cmd += ["--label", label]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 and "not found" in res.stderr.lower() and "label" in res.stderr.lower():
            # labels don't exist yet in the repo - retry without them
            cmd = [c for j, c in enumerate(cmd) if not (c == "--label" or (j > 0 and cmd[j - 1] == "--label"))]
            res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            sys.exit(f"Failed on issue {i}: {res.stderr.strip()}")
        url = res.stdout.strip().splitlines()[-1]
        created[i] = url.rstrip("/").split("/")[-1]
        print(f"  created #{created[i]}: {url}")


if __name__ == "__main__":
    main()
