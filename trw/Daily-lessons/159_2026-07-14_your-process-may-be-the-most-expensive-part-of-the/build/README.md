# Build kit - coding-agent process (lesson 159)

This lesson is an IDEA lesson, so the build is a set of reusable process files you can drop into any repo today. They're written for the Polymarket bot, but they work for TitanStudy or any other code project too.

| File | Where it goes | What it does |
|---|---|---|
| `CLAUDE.md.template` | repo root as `CLAUDE.md` (Claude Code) or `AGENTS.md` (Codex) | Project rules the agent reads at the start of every thread |
| `task-brief-template.md` | copy per task, paste into the agent | Turns "add X" into a specific, checkable instruction |
| `auditor-agent.md` | `.claude/agents/auditor.md` | Review-only sub-agent that challenges the builder's work |
| `model-routing.md` | keep open / paste into CLAUDE.md | Which model size for which task |
| `scorecard.md` | repo `docs/` or your notes | Track code survival, missed requirements, correction rounds |

## Quick install (Claude Code, inside the bot repo)
```bash
LESSON="/root/trw/Daily-lessons/159_2026-07-14_your-process-may-be-the-most-expensive-part-of-the/build"
cp "$LESSON/CLAUDE.md.template" ./CLAUDE.md            # then edit the <placeholders>
mkdir -p .claude/agents && cp "$LESSON/auditor-agent.md" .claude/agents/auditor.md
mkdir -p docs && cp "$LESSON/scorecard.md" docs/agent-scorecard.md
git add CLAUDE.md .claude/agents/auditor.md docs/agent-scorecard.md && git commit -m "Add agent process files"
```

## Per-task loop
```bash
git checkout main && git pull
git checkout -b feat/<short-name>
# fill task-brief-template.md, paste into the agent, let it build
git push -u origin feat/<short-name>
gh pr create --fill
# NEW thread:  "Use the auditor agent. Requirements: <brief>. Review: git diff main...feat/<short-name>"
# fix findings -> paper-trade -> merge -> add a scorecard row
```
