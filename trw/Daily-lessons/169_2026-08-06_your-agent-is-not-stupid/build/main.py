#!/usr/bin/env python3
"""
Handoff Auditor - "Your Agent Is Not Stupid" (TRW daily 169)

Checks the "baton" one AI agent passes to the next. Feed it a handoff JSON
file (see handoff_schema.json) and it tells you what the next agent will be
MISSING: evidence, tool results, errors, paths already tried, uncertainty.

Usage:
    python3 main.py example_bad.json
    python3 main.py example_good.json
    python3 main.py my_handoff.json --json      # machine-readable output
    cat handoff.json | python3 main.py -        # read from stdin

Exit code: 0 = PASS (score >= 70), 1 = FAIL, 2 = file/JSON error.
Only the Python standard library is used. No API key, no server.
"""
import json
import sys

REQUIRED = ["from_agent", "to_agent", "task", "findings", "tool_results",
            "errors", "paths_tried", "open_questions", "status"]
VALID_STATUS = {"done", "partial", "failed"}


def audit(h):
    """Return (score, problems, warnings). Score starts at 100."""
    score = 100
    problems, warnings = [], []

    def hit(points, msg, hard=True):
        nonlocal score
        score -= points
        (problems if hard else warnings).append(msg)

    if not isinstance(h, dict):
        return 0, ["Handoff is not a JSON object."], []

    for key in REQUIRED:
        if key not in h:
            hit(10, f"Missing field '{key}' - the next agent cannot see it at all.")

    findings = h.get("findings") or []
    tools = h.get("tool_results") or []
    errors = h.get("errors")
    tried = h.get("paths_tried") or []
    unsure = h.get("open_questions") or []
    status = h.get("status")

    # 1. Vague summary instead of evidence
    if not findings:
        hit(20, "No findings. The next agent gets nothing to build on.")
    for i, f in enumerate(findings):
        claim = (f.get("claim") or "").strip() if isinstance(f, dict) else ""
        ev = f.get("evidence") if isinstance(f, dict) else None
        if not claim:
            hit(5, f"Finding #{i+1} has no claim text.")
        if not ev:
            hit(10, f"Finding #{i+1} ('{claim[:50]}') has NO evidence - a claim the next agent must trust blindly.")
        else:
            for e in ev:
                if isinstance(e, dict) and not (e.get("source") and e.get("raw")):
                    hit(3, f"Finding #{i+1}: an evidence item lacks 'source' or 'raw' (the actual quote/number).")
        conf = f.get("confidence") if isinstance(f, dict) else None
        if conf is None:
            hit(3, f"Finding #{i+1} has no confidence (0-1). Guesses look like facts.", hard=False)

    # 2. Tool results stripped out
    if not tools:
        hit(15, "No tool_results. Raw outputs were thrown away; only the summary survives.")
    for t in tools:
        if isinstance(t, dict) and not t.get("output"):
            hit(4, f"Tool '{t.get('tool','?')}' result has no output - the next agent cannot re-check it.")

    # 3. Errors hidden
    if errors is None:
        pass  # already penalised as missing
    elif errors == [] and any(isinstance(t, dict) and t.get("ok") is False for t in tools):
        hit(10, "A tool failed (ok=false) but 'errors' is empty - the failure is hidden.")

    # 4. What was already checked
    if not tried:
        hit(10, "No paths_tried. The next agent will repeat work or miss gaps.")

    # 5. Uncertainty
    if not unsure and status != "done":
        hit(8, "Status is not 'done' but there are no open_questions - what exactly is unresolved?")
    elif not unsure:
        warnings.append("No open_questions at all. Is the agent really 100% sure? Usually suspicious.")

    # 6. Status + plan B
    if status not in VALID_STATUS:
        hit(5, f"status must be one of {sorted(VALID_STATUS)}, got {status!r}.")
    if status in ("partial", "failed") and not h.get("next_suggested_paths"):
        hit(8, "Investigation partial/failed but no next_suggested_paths - the graph has no plan B.")

    # 7. Summary-only smell
    summary = h.get("summary", "") or ""
    if summary and not findings and not tools:
        hit(10, "Only a free-text summary was passed. This is the 'empty baton' failure.")
    if len(summary) > 1500:
        warnings.append("Summary is very long - put facts in findings/tool_results instead of prose.")

    return max(score, 0), problems, warnings


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    path = argv[1]
    as_json = "--json" in argv
    try:
        raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        handoff = json.loads(raw)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Could not read handoff: {e}")
        return 2

    score, problems, warnings = audit(handoff)
    verdict = "PASS" if score >= 70 else "FAIL"

    if as_json:
        print(json.dumps({"score": score, "verdict": verdict,
                          "problems": problems, "warnings": warnings}, indent=2))
    else:
        name = handoff.get("from_agent", "?") + " -> " + handoff.get("to_agent", "?") if isinstance(handoff, dict) else "?"
        print(f"Handoff audit: {name}")
        print(f"Score: {score}/100  ->  {verdict}")
        if problems:
            print("\nProblems (fix these before blaming the model):")
            for p in problems:
                print(f"  - {p}")
        if warnings:
            print("\nWarnings:")
            for w in warnings:
                print(f"  - {w}")
        if not problems and not warnings:
            print("Clean baton. If the next agent still fails, NOW look at the model/prompt.")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
