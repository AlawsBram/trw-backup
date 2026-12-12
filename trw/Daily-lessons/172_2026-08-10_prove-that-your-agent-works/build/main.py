#!/usr/bin/env python3
"""
Agent Eval Scorecard - "Prove That Your Agent Works"

Turns a set of agent runs into hard numbers you can show a client.

Inputs
  --cases  CSV  : the "answer key". One row per real business case, with what a
                  correct run SHOULD produce (company, qualified yes/no, decision maker).
  --runs   JSONL: one line per agent run. What the agent actually output, the
                  trace (every tool it called, in order), whether a human had to
                  fix it, and what the run cost in USD.
  --baseline JSON (optional): a scorecard.json from an older version. If any
                  metric got worse by more than --tolerance, the script prints a
                  REGRESSION warning and exits with code 1 (so n8n / CI can alert you).

Outputs (in --out folder)
  scorecard.md   : human-readable report for you and the client
  scorecard.json : the same numbers, machine-readable (use as next --baseline)

Only uses the Python standard library. No API key, no server, no money.

Example
  python3 main.py --cases sample/cases.csv --runs sample/runs.jsonl --out report
  python3 main.py --cases sample/cases.csv --runs sample/runs.jsonl \
                  --baseline sample/baseline_v1.json --out report
"""
import argparse
import csv
import json
import os
import sys
from collections import Counter

# Tools that WRITE to the client's systems. Calling one of these twice with the
# same argument inside one run = a duplicate record in the CRM.
WRITE_TOOLS = {"crm_create", "crm_update", "send_email", "sheet_append"}

# Metrics where HIGHER is better, and where LOWER is better (for regression checks).
HIGHER_BETTER = ["qualification_accuracy", "company_accuracy", "decision_maker_accuracy",
                 "full_success_rate"]
LOWER_BETTER = ["duplicate_write_rate", "wasted_step_rate", "human_correction_rate",
                "false_positive_rate", "cost_per_successful_lead"]


def norm(s):
    return " ".join(str(s or "").lower().replace("&", "and").split())


def load_cases(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {row["case_id"]: row for row in csv.DictReader(f)}


def load_runs(path):
    runs = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                runs.append(json.loads(line))
            except json.JSONDecodeError as e:
                sys.exit(f"runs file line {n} is not valid JSON: {e}")
    return runs


def grade_run(run, case):
    """Grade ONE run against its answer-key row. Returns a dict of checks."""
    out = run.get("output", {})
    trace = run.get("trace", [])
    exp_q = norm(case["expected_qualified"]) == "yes"
    got_q = norm(out.get("qualified")) == "yes"

    company_ok = norm(out.get("company")) == norm(case["expected_company"])
    qual_ok = exp_q == got_q
    # Decision maker only matters when the lead SHOULD be qualified.
    dm_ok = (norm(out.get("decision_maker")) == norm(case["expected_decision_maker"])) if exp_q else True

    calls = [(t.get("tool"), json.dumps(t.get("args"), sort_keys=True)) for t in trace]
    counts = Counter(calls)
    repeated = sum(c - 1 for c in counts.values() if c > 1)
    dup_writes = sum(c - 1 for (tool, _), c in counts.items() if tool in WRITE_TOOLS and c > 1)
    # Writing a lead to the CRM that should NOT be there is its own bad mistake.
    wrote_unqualified = (not exp_q) and any(tool in WRITE_TOOLS for tool, _ in calls)
    skipped_rules = not any(tool == "check_rules" for tool, _ in calls)

    human = bool(run.get("human_corrected"))
    full_ok = company_ok and qual_ok and dm_ok and dup_writes == 0 and not human and not wrote_unqualified

    problems = []
    if not company_ok: problems.append(f"wrong company ({out.get('company')!r})")
    if not qual_ok: problems.append(f"qualified={out.get('qualified')} but expected {case['expected_qualified']}")
    if not dm_ok: problems.append(f"decision maker {out.get('decision_maker')!r}, expected {case['expected_decision_maker']!r}")
    if dup_writes: problems.append(f"{dup_writes} duplicate CRM write(s)")
    if wrote_unqualified: problems.append("wrote an UNQUALIFIED lead into the CRM")
    if skipped_rules: problems.append("never called check_rules (skipped the client's rules)")
    if repeated - dup_writes > 0: problems.append(f"{repeated - dup_writes} repeated research call(s)")
    if human: problems.append("human had to fix it")

    return {
        "run_id": run.get("run_id"), "case_id": run.get("case_id"),
        "company_ok": company_ok, "qual_ok": qual_ok, "dm_ok": dm_ok, "exp_q": exp_q,
        "got_q": got_q, "steps": len(calls), "repeated": repeated, "dup_writes": dup_writes,
        "wrote_unqualified": wrote_unqualified, "skipped_rules": skipped_rules,
        "human": human, "full_ok": full_ok, "cost": float(run.get("cost_usd", 0) or 0),
        "problems": problems,
    }


def pct(a, b):
    return round(100.0 * a / b, 1) if b else 0.0


def score(graded):
    n = len(graded)
    expected_neg = [g for g in graded if not g["exp_q"]]
    total_steps = sum(g["steps"] for g in graded)
    successes = [g for g in graded if g["full_ok"] and g["exp_q"]]
    total_cost = sum(g["cost"] for g in graded)
    return {
        "runs": n,
        "qualification_accuracy": pct(sum(g["qual_ok"] for g in graded), n),
        "company_accuracy": pct(sum(g["company_ok"] for g in graded), n),
        "decision_maker_accuracy": pct(sum(g["dm_ok"] for g in graded if g["exp_q"]),
                                       sum(1 for g in graded if g["exp_q"])),
        "false_positive_rate": pct(sum(g["got_q"] for g in expected_neg), len(expected_neg)),
        "duplicate_write_rate": pct(sum(1 for g in graded if g["dup_writes"]), n),
        "wasted_step_rate": pct(sum(g["repeated"] for g in graded), total_steps),
        "human_correction_rate": pct(sum(g["human"] for g in graded), n),
        "full_success_rate": pct(sum(g["full_ok"] for g in graded), n),
        "avg_steps_per_run": round(total_steps / n, 1) if n else 0,
        "total_cost_usd": round(total_cost, 2),
        # ALL money spent (including failed runs) divided by leads that were 100% right.
        "cost_per_successful_lead": round(total_cost / len(successes), 3) if successes else None,
        "successful_qualified_leads": len(successes),
    }


def check_regressions(now, base, tol):
    found = []
    for k in HIGHER_BETTER:
        if k in base and base[k] is not None and now[k] < base[k] - tol:
            found.append(f"{k}: {base[k]} -> {now[k]} (worse)")
    for k in LOWER_BETTER:
        b, c = base.get(k), now.get(k)
        if b is None or c is None:
            continue
        limit = b * 1.10 if k == "cost_per_successful_lead" else b + tol
        if c > limit:
            found.append(f"{k}: {b} -> {c} (worse)")
    return found


def write_report(path, s, graded, missing, regressions, label):
    cpl = f"${s['cost_per_successful_lead']:.2f}" if s["cost_per_successful_lead"] is not None else "n/a (no fully correct leads)"
    L = [f"# Agent scorecard - {label}", "",
         f"Tested on **{s['runs']} real cases**. Total spend ${s['total_cost_usd']:.2f}.", "",
         "| Metric | Result | Good means |", "|---|---|---|",
         f"| Qualification accuracy | **{s['qualification_accuracy']}%** | high |",
         f"| Correct company found | **{s['company_accuracy']}%** | high |",
         f"| Correct decision maker | **{s['decision_maker_accuracy']}%** | high |",
         f"| Bad leads marked qualified (false positives) | **{s['false_positive_rate']}%** | low |",
         f"| Runs with a duplicate CRM write | **{s['duplicate_write_rate']}%** | low |",
         f"| Wasted (repeated) tool calls | **{s['wasted_step_rate']}%** of all steps | low |",
         f"| Human correction rate | **{s['human_correction_rate']}%** | low |",
         f"| Fully correct runs | **{s['full_success_rate']}%** | high |",
         f"| Avg steps per run | {s['avg_steps_per_run']} | stable |",
         f"| **Cost per successful qualified lead** | **{cpl}** | low |", ""]
    if regressions:
        L += ["## REGRESSIONS vs baseline", ""] + [f"- {r}" for r in regressions] + [""]
    elif regressions is not None:
        L += ["## Regression check", "", "No metric got worse than the baseline.", ""]
    bad = [g for g in graded if g["problems"]]
    L += ["## Runs to inspect (read these traces)", ""]
    L += [f"- **{g['run_id']}** (case {g['case_id']}, {g['steps']} steps, ${g['cost']:.2f}): " + "; ".join(g["problems"]) for g in bad] or ["- None - every run was clean."]
    if missing:
        L += ["", f"Warning: runs referenced unknown case_ids: {', '.join(missing)}"]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser(description="Score agent runs against an answer key.")
    ap.add_argument("--cases", required=True)
    ap.add_argument("--runs", required=True)
    ap.add_argument("--baseline")
    ap.add_argument("--tolerance", type=float, default=2.0, help="allowed drop in percentage points")
    ap.add_argument("--label", default="lead qualification agent")
    ap.add_argument("--out", default="report")
    a = ap.parse_args()

    cases, runs = load_cases(a.cases), load_runs(a.runs)
    missing = sorted({r.get("case_id") for r in runs if r.get("case_id") not in cases})
    graded = [grade_run(r, cases[r["case_id"]]) for r in runs if r.get("case_id") in cases]
    if not graded:
        sys.exit("No runs matched any case_id - nothing to score.")
    s = score(graded)

    regressions = None
    if a.baseline:
        with open(a.baseline, encoding="utf-8") as f:
            regressions = check_regressions(s, json.load(f), a.tolerance)

    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "scorecard.json"), "w", encoding="utf-8") as f:
        json.dump(s, f, indent=2)
    write_report(os.path.join(a.out, "scorecard.md"), s, graded, missing, regressions, a.label)

    print(json.dumps(s, indent=2))
    print(f"\nReport written to {os.path.join(a.out, 'scorecard.md')}")
    if regressions:
        print("\nREGRESSION DETECTED:\n  " + "\n  ".join(regressions))
        sys.exit(1)


if __name__ == "__main__":
    main()
