#!/usr/bin/env python3
"""
prompt_lint.py - a "harness linter" for system prompts.
(A linter is a tool that scans text/code and flags likely mistakes.)

Lesson: "Smart Model. Dumb Harness" - weak wording, bloat and contradictions
make a smart model look dumb. This script finds those three problems.

Usage:
    python3 prompt_lint.py my_prompt.txt
    cat my_prompt.txt | python3 prompt_lint.py -

No libraries, no API key, no internet. Python 3.8+ only.
Exit code 0 = clean, 1 = problems found (so you can use it in scripts).
"""
import re
import sys

# 1) Weak / optional wording -> the model treats the rule as a suggestion.
WEAK = {
    r"\btry(ing)? to\b": "'try to' -> state it as a requirement: 'You must ...' / 'Ensure ...'",
    r"\battempt(s|ing)? to\b": "'attempt to' -> 'You must ...'",
    r"\bif possible\b": "'if possible' -> make it a rule, or delete it",
    r"\bif you can\b": "'if you can' -> make it a rule, or delete it",
    r"\bmaybe\b": "'maybe' -> decide: required or not?",
    r"\bperhaps\b": "'perhaps' -> decide: required or not?",
    r"\bfeel free\b": "'feel free' -> permission, not an instruction; say exactly when to do it",
    r"\byou (should|could|might)\b": "'should/could/might' -> 'must' (or delete if it isn't a rule)",
    r"\bideally\b": "'ideally' -> say what is required",
    r"\bkind of\b|\bsort of\b": "vague hedge -> be specific",
    r"\bsome(times|what)?\b": "vague amount -> give a number or a condition",
    r"\bas needed\b|\bwhen appropriate\b": "vague trigger -> state the exact condition",
    r"\bdo your best\b": "'do your best' -> state the finish line (what 'done' looks like)",
}

# 2) Emotional / filler language -> bloat that adds no instruction.
FLUFF = [
    r"\bvery important\b", r"\bextremely important\b", r"\bplease\b",
    r"\bi beg\b", r"\byou are (amazing|the best|brilliant)\b",
    r"\bmy (job|career|life) depends\b", r"!!+", r"\breally really\b",
]

# 3) Contradiction pairs -> rules that pull opposite ways.
#    Each pair: (pattern A, pattern B, explanation)
CONFLICTS = [
    (r"\b(concise|brief|short|one sentence|few words)\b",
     r"\b(thorough(ly)?|in detail|every (single )?detail|comprehensive|exhaustive|long)\b",
     "SHORT vs DETAILED - say when each applies, or pick one (give a word/line limit)"),
    (r"\bnever (give|reveal|tell)[^.]*\banswer",
     r"\b(always|just) (give|tell|provide)[^.]*\banswer",
     "NEVER give the answer vs ALWAYS give the answer - define the exact condition"),
    (r"\b(casual|friendly|fun|playful)\b",
     r"\b(formal|strict|professional tone)\b",
     "CASUAL vs FORMAL tone - pick one"),
    (r"\b(only|never) use (simple|plain)\b|\bavoid jargon\b",
     r"\b(technical terms|use jargon|precise terminology)\b",
     "PLAIN vs TECHNICAL language - say which, or 'technical term + plain explanation in brackets'"),
]

MAX_WORDS = 600  # beyond this, check hard for bloat


def lint(text: str):
    problems = []
    lines = text.splitlines()
    low = text.lower()

    for i, line in enumerate(lines, 1):
        l = line.lower()
        for pat, fix in WEAK.items():
            if re.search(pat, l):
                problems.append(("WEAK", i, line.strip(), fix))
        for pat in FLUFF:
            if re.search(pat, l):
                problems.append(("FLUFF", i, line.strip(),
                                 "emotional/filler words do not instruct - delete"))
                break

    for a, b, why in CONFLICTS:
        la = [i for i, ln in enumerate(lines, 1) if re.search(a, ln.lower())]
        lb = [i for i, ln in enumerate(lines, 1) if re.search(b, ln.lower())]
        if la and lb:
            problems.append(("CONFLICT", la[0], f"line {la[0]} vs line {lb[0]}", why))

    words = len(re.findall(r"\w+", text))
    if words > MAX_WORDS:
        problems.append(("BLOAT", 0, f"{words} words",
                         f"over {MAX_WORDS} words - cut every sentence that doesn't change the output"))

    if not re.search(r"\b(must|always|never|ensure)\b", low):
        problems.append(("NO-RULES", 0, "-",
                         "no hard rules found - add MUST / NEVER / ENSURE statements"))
    if not re.search(r"before (finishing|answering|responding|you (answer|reply|finish))", low):
        problems.append(("NO-CHECK", 0, "-",
                         "no self-check - add 'Before answering, verify ...'"))
    return problems, words


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    src = sys.argv[1]
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    problems, words = lint(text)
    print(f"Harness lint: {src}  ({words} words)")
    if not problems:
        print("CLEAN - no weak wording, contradictions or bloat found.")
        sys.exit(0)
    for kind, line, where, fix in problems:
        loc = f"line {line}" if line else "whole prompt"
        print(f"\n[{kind}] {loc}: {where[:100]}\n   fix: {fix}")
    print(f"\n{len(problems)} problem(s). Fix them, re-run until CLEAN, then test on real inputs.")
    sys.exit(1)


if __name__ == "__main__":
    main()
