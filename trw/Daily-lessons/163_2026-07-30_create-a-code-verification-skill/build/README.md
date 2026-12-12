# Build: `verify-work` - a reusable code verification skill for Claude Code

This is the actual skill the lesson describes, ready to drop into any repo (TitanStudy first).

```
build/
├── verify-work/
│   ├── SKILL.md              # the 8-step mandatory verification routine
│   └── scripts/
│       └── scope_check.py    # step 3: flags out-of-scope files, deletions, new deps, secrets
└── agents/
    └── code-auditor.md       # step 6: the separate, skeptical auditor agent (read-only)
```

## Install into a project (2 minutes)
From the project's root folder (for example your TitanStudy repo):

```bash
mkdir -p .claude/skills .claude/agents
cp -r /root/trw/Daily-lessons/163_2026-07-30_create-a-code-verification-skill/build/verify-work .claude/skills/
cp /root/trw/Daily-lessons/163_2026-07-30_create-a-code-verification-skill/build/agents/code-auditor.md .claude/agents/
echo "verification-report.md" >> .gitignore
```

Then add this to the project's `CLAUDE.md` so it becomes **mandatory** and not optional:

```markdown
## Definition of done
Before saying any task is complete or opening a pull request, you MUST run the
`verify-work` skill and show its report. Only a PASS result counts as done.
After 3 failed fix rounds, stop and escalate to me.
```

To install it for **every** project on this machine, copy into `~/.claude/skills/` and `~/.claude/agents/` instead.

## Use it
- In Claude Code: type `/verify-work`, or just say "verify this before the PR". The skill's description makes Claude pick it up by itself after it finishes a task.
- The checker on its own: `python3 .claude/skills/verify-work/scripts/scope_check.py --base main --allow "app/quiz/**"`
  - exit `0` = CLEAN, exit `1` = REVIEW (something to justify), exit `2` = could not run.

## Tested
`scope_check.py` was run on a throwaway git repo here. It correctly flagged an edit to an unrelated `src/auth/login.js` (55 lines removed), a new `left-pad` dependency in `package.json`, a hard-coded `api_key` in a brand-new file, and an added `.env.local`. It returned CLEAN with exit 0 when only the allowed `src/quiz/` file changed. Python 3 standard library only, nothing to install.

## Limits (be honest about them)
- The secret scan is a quick regex net, not a full scanner. For more, add `gitleaks` (https://github.com/gitleaks/gitleaks) as a Step 4 check.
- Step 5 (browser) needs a browser tool connected to Claude Code, for example the Playwright MCP (https://github.com/microsoft/playwright-mcp). Without one, the skill marks Step 5 as NOT RUN, which is honest but means UI work cannot reach PASS.
