#!/usr/bin/env python3
"""
Context Preflight Auditor
-------------------------
Measures how "noisy" the context you send an AI agent is, BEFORE you blame the model.

Feed it a JSON file that describes one agent call (system prompt, tools,
chat history, memories, retrieved docs). It prints a scored report with
concrete things to cut. Standard library only: no API key, no internet.

Usage:
    python3 main.py sample/titanstudy_tutor_before.json
    python3 main.py sample/titanstudy_tutor_after.json
    python3 main.py my_context.json --json      # machine-readable output

Input JSON shape (every key optional):
{
  "name": "TitanStudy AI tutor",
  "current_task": "Student asks for help with a quadratic equations question",
  "system_prompt": "....",
  "tools": [{"name": "search_notes", "description": "..."}],
  "messages": [{"role": "user|assistant|tool", "content": "..."}],
  "memories": ["Student is in Year 10", "..."],
  "retrieved_docs": [{"title": "...", "content": "..."}]
}
"""
import json
import re
import sys
from difflib import SequenceMatcher

# Rough rule of thumb: about 4 characters of English per token.
CHARS_PER_TOKEN = 4

# Thresholds are deliberately simple so a beginner can tune them.
LIMITS = {
    "system_prompt_tokens": 1500,
    "total_tokens": 8000,
    "tool_count": 8,
    "tool_desc_min_chars": 40,
    "history_messages": 20,
    "tool_output_tokens": 300,   # a single old tool result larger than this is pruning bait
    "retrieved_docs": 5,
    "memories": 10,
}

STOPWORDS = set(
    "the a an and or of to in on for is are be with this that it as at by from you your "
    "i we they he she them our me my not do does if then than so can will should must "
    "about into what when which who how why all any each only just also".split()
)


def tokens(text: str) -> int:
    return max(0, round(len(text or "") / CHARS_PER_TOKEN))


def words(text: str) -> set:
    """Keywords, crudely stemmed to their first 6 letters so 'factorising' matches 'factorise'."""
    return {w[:6] for w in re.findall(r"[a-z0-9]+", (text or "").lower()) if w not in STOPWORDS and len(w) > 2}


def relevance(text: str, task_words: set) -> float:
    """Share of the task's keywords that appear in this text (0..1). Crude but useful."""
    if not task_words:
        return 1.0
    return len(task_words & words(text)) / len(task_words)


def split_rules(prompt: str) -> list:
    parts = re.split(r"(?:\n+|(?<=[.!?])\s+)", prompt or "")
    return [p.strip(" -*\t") for p in parts if len(p.strip()) > 15]


def audit(ctx: dict) -> dict:
    findings = []  # (severity, area, message)
    task = ctx.get("current_task", "")
    task_words = words(task)

    sp = ctx.get("system_prompt", "") or ""
    tools = ctx.get("tools", []) or []
    msgs = ctx.get("messages", []) or []
    mems = ctx.get("memories", []) or []
    docs = ctx.get("retrieved_docs", []) or []

    tool_text = "\n".join(f"{t.get('name','')}: {t.get('description','')}" for t in tools)
    breakdown = {
        "system_prompt": tokens(sp),
        "tools": tokens(tool_text),
        "messages": sum(tokens(m.get("content", "")) for m in msgs),
        "memories": sum(tokens(m) for m in mems),
        "retrieved_docs": sum(tokens(d.get("content", "")) for d in docs),
    }
    total = sum(breakdown.values())

    # 1. System prompt
    if breakdown["system_prompt"] > LIMITS["system_prompt_tokens"]:
        findings.append(("HIGH", "system prompt",
                         f"~{breakdown['system_prompt']} tokens. Over {LIMITS['system_prompt_tokens']}. "
                         "Move rare edge-case rules into the step/branch that needs them."))
    all_rules = split_rules(sp)
    repeats = {}
    for r in all_rules:
        repeats[r.lower()] = repeats.get(r.lower(), 0) + 1
    exact = [(r, n) for r, n in repeats.items() if n > 1]
    if exact:
        findings.append(("HIGH" if len(exact) > 3 else "MED", "system prompt",
                         f"{len(exact)} rules are pasted more than once (e.g. x{exact[0][1]}: '{exact[0][0][:70]}'). "
                         "Say each rule once."))
    # unique rules, original order; example lines are counted separately below
    rules = [r for r in dict.fromkeys(r.lower() for r in all_rules) if not r.startswith(("example", "student:", "tutor:"))]
    dupes = []
    for i in range(len(rules)):
        for j in range(i + 1, len(rules)):
            if SequenceMatcher(None, rules[i], rules[j]).ratio() > 0.75:
                dupes.append((rules[i], rules[j]))
    for a, b in dupes[:3]:
        findings.append(("MED", "system prompt", f"Near-duplicate rules:\n      - {a[:90]}\n      - {b[:90]}"))
    examples = len(re.findall(r"(?im)^\s*(example|e\.g\.|for example)", sp))
    if examples > 3:
        findings.append(("MED", "system prompt", f"{examples} examples found. 1-3 good ones usually beat many."))

    # 2. Tools
    if len(tools) > LIMITS["tool_count"]:
        findings.append(("HIGH", "tools", f"{len(tools)} tools visible. Over {LIMITS['tool_count']}. "
                                          "Only expose the tools this step needs."))
    for t in tools:
        d = t.get("description", "") or ""
        if len(d) < LIMITS["tool_desc_min_chars"]:
            findings.append(("MED", "tools", f"'{t.get('name')}' has a vague description ({len(d)} chars). "
                                             "Say WHEN to use it and what it returns."))
    for i in range(len(tools)):
        for j in range(i + 1, len(tools)):
            a = f"{tools[i].get('name','')} {tools[i].get('description','')}"
            b = f"{tools[j].get('name','')} {tools[j].get('description','')}"
            wa, wb = words(a), words(b)
            if wa and wb and len(wa & wb) / len(wa | wb) > 0.45:
                findings.append(("MED", "tools", f"'{tools[i].get('name')}' and '{tools[j].get('name')}' overlap. "
                                                 "Merge them or make the difference explicit."))

    # 3. History
    if len(msgs) > LIMITS["history_messages"]:
        findings.append(("HIGH", "history", f"{len(msgs)} messages sent every turn. Keep the last "
                                            f"~{LIMITS['history_messages'] // 2} and replace the rest with a summary."))
    old = msgs[:-4]  # anything except the last 4 messages counts as "old"
    fat_tools = [m for m in old if m.get("role") == "tool" and tokens(m.get("content", "")) > LIMITS["tool_output_tokens"]]
    if fat_tools:
        saved = sum(tokens(m["content"]) for m in fat_tools)
        findings.append(("HIGH", "history", f"{len(fat_tools)} old raw tool outputs (~{saved} tokens). "
                                            "Prune them: keep a one-line result instead."))

    # 4. Memories
    if len(mems) > LIMITS["memories"]:
        findings.append(("MED", "memory", f"{len(mems)} memories injected. Over {LIMITS['memories']}."))
    if task_words:
        irrelevant = [m for m in mems if relevance(m, task_words) == 0]
        if irrelevant and len(irrelevant) >= max(2, len(mems) // 2):
            findings.append(("MED", "memory", f"{len(irrelevant)}/{len(mems)} memories share no keywords with the "
                                              f"current task, e.g. '{irrelevant[0][:70]}'"))

    # 5. Retrieval
    if len(docs) > LIMITS["retrieved_docs"]:
        findings.append(("HIGH", "retrieval", f"{len(docs)} documents retrieved. Over {LIMITS['retrieved_docs']}. "
                                              "Lower top-k to 3-5 and test."))
    if task_words and docs:
        low = [d for d in docs if relevance(d.get("title", "") + " " + d.get("content", ""), task_words) < 0.2]
        if low:
            findings.append(("MED", "retrieval", f"{len(low)}/{len(docs)} docs look off-topic for the task, "
                                                 f"e.g. '{low[0].get('title','(untitled)')}'"))

    # Total
    if total > LIMITS["total_tokens"]:
        findings.append(("HIGH", "total", f"~{total} tokens of context per call. Over {LIMITS['total_tokens']}."))

    penalty = sum({"HIGH": 15, "MED": 5}[s] for s, _, _ in findings)
    score = max(0, 100 - penalty)
    return {
        "name": ctx.get("name", "agent"),
        "current_task": task,
        "total_tokens": total,
        "breakdown": breakdown,
        "counts": {"tools": len(tools), "messages": len(msgs), "memories": len(mems), "retrieved_docs": len(docs)},
        "score": score,
        "verdict": "LEAN - context is probably not your problem" if score >= 80
        else "NOISY - clean the context before changing the model" if score >= 50
        else "BURIED - the model is searching through noise every turn",
        "findings": [{"severity": s, "area": a, "message": m} for s, a, m in findings],
    }


def print_report(r: dict) -> None:
    print(f"\n=== Context Preflight: {r['name']} ===")
    if r["current_task"]:
        print(f"Task: {r['current_task']}")
    print(f"\nTotal context: ~{r['total_tokens']} tokens")
    for k, v in r["breakdown"].items():
        share = (v / r["total_tokens"] * 100) if r["total_tokens"] else 0
        bar = "#" * int(share / 4)
        print(f"  {k:<15} {v:>6} tok  {share:5.1f}%  {bar}")
    c = r["counts"]
    print(f"\nTools: {c['tools']}  Messages: {c['messages']}  Memories: {c['memories']}  Docs: {c['retrieved_docs']}")
    print(f"\nScore: {r['score']}/100  ->  {r['verdict']}\n")
    if not r["findings"]:
        print("No findings. Nice and lean.")
    for f in r["findings"]:
        print(f"[{f['severity']:<4}] {f['area']}: {f['message']}")
    print()


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    with open(args[0], encoding="utf-8") as fh:
        ctx = json.load(fh)
    report = audit(ctx)
    if "--json" in sys.argv:
        print(json.dumps(report, indent=2))
    else:
        print_report(report)


if __name__ == "__main__":
    main()
