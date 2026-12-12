#!/usr/bin/env python3
"""scope_check.py - step 3 of the verify-work skill.

Looks at what changed on the current branch compared with a base branch and flags:
  * files changed OUTSIDE the paths the task was supposed to touch
  * files that were DELETED
  * files with big chunks of code REMOVED
  * NEW dependencies added to package.json / requirements*.txt / pyproject.toml
  * likely secrets (API keys, private keys, .env files) added to the diff

Plain Python 3, no extra installs. Run from inside the git repo:

    python3 scope_check.py --base main --allow "src/quiz/**" --allow "tests/quiz/**"

Exit code 0 = nothing suspicious, 1 = something needs a human or auditor look,
2 = could not run (not a git repo, bad base branch...). Prints a JSON report.
"""
import argparse
import fnmatch
import json
import re
import subprocess
import sys

DEP_FILES = ("package.json", "requirements.txt", "requirements-dev.txt", "pyproject.toml")
SECRET_PATTERNS = [
    (r"sk-[A-Za-z0-9_\-]{20,}", "OpenAI/Anthropic-style secret key"),
    (r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----", "private key"),
    (r"(?i)(api[_-]?key|secret|password|private[_-]?key)\s*[:=]\s*['\"][^'\"]{8,}['\"]", "hard-coded credential"),
    (r"0x[a-fA-F0-9]{64}\b", "possible wallet private key"),
]


def git(*args):
    out = subprocess.run(["git", *args], capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip() or f"git {' '.join(args)} failed")
    return out.stdout


def matches_any(path, patterns):
    return any(fnmatch.fnmatch(path, p) for p in patterns)


def added_deps(base, path):
    """Return dependency names present now but not on the base branch."""
    def parse(text):
        names = set()
        if path.endswith("package.json"):
            try:
                data = json.loads(text or "{}")
            except json.JSONDecodeError:
                return names
            for key in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
                names.update((data.get(key) or {}).keys())
        elif path.endswith(".txt"):
            for line in text.splitlines():
                line = line.split("#")[0].strip()
                if line and not line.startswith("-"):
                    names.add(re.split(r"[<>=!~\[; ]", line, maxsplit=1)[0].lower())
        else:  # pyproject.toml - rough but dependency-free
            for m in re.finditer(r"^\s*['\"]([A-Za-z0-9_.\-]+)", text, re.M):
                names.add(m.group(1).lower())
        return names

    try:
        old = git("show", f"{base}:{path}")
    except RuntimeError:
        old = ""
    try:
        with open(path, encoding="utf-8") as fh:
            new = fh.read()
    except FileNotFoundError:
        new = ""
    return sorted(parse(new) - parse(old))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", default="main", help="branch to compare against (default: main)")
    ap.add_argument("--allow", action="append", default=[],
                    help="glob of paths the task is allowed to touch; repeat for more")
    ap.add_argument("--big-delete", type=int, default=40,
                    help="flag a file if it lost at least this many lines (default 40)")
    a = ap.parse_args()

    try:
        git("rev-parse", "--is-inside-work-tree")
        merge_base = git("merge-base", a.base, "HEAD").strip()
        # compare base to the WORKING TREE so uncommitted agent edits are included
        numstat = git("diff", "--numstat", merge_base)
        status = git("diff", "--name-status", merge_base)
        untracked = git("ls-files", "--others", "--exclude-standard").split()
        patch = git("diff", "-U0", merge_base)
    except RuntimeError as e:
        print(json.dumps({"result": "ERROR", "error": str(e)}, indent=2))
        sys.exit(2)

    changed, deleted, big_removals = [], [], []
    for line in status.splitlines():
        parts = line.split("\t")
        code, path = parts[0], parts[-1]
        changed.append(path)
        if code.startswith("D"):
            deleted.append(path)
    changed += [u for u in untracked if u not in changed]

    for line in numstat.splitlines():
        added, removed, path = line.split("\t")[:3]
        if removed.isdigit() and int(removed) >= a.big_delete:
            big_removals.append({"file": path, "lines_removed": int(removed),
                                 "lines_added": int(added) if added.isdigit() else None})

    out_of_scope = [p for p in changed if a.allow and not matches_any(p, a.allow)]

    new_deps = {}
    for p in changed:
        if p.split("/")[-1] in DEP_FILES:
            deps = added_deps(merge_base, p)
            if deps:
                new_deps[p] = deps

    secrets = []
    added_lines = [l[1:] for l in patch.splitlines() if l.startswith("+") and not l.startswith("+++")]
    for u in untracked:  # brand-new files are not in `git diff`, so read them directly
        try:
            with open(u, encoding="utf-8", errors="ignore") as fh:
                added_lines += fh.read(200_000).splitlines()
        except OSError:
            pass
    for pat, label in SECRET_PATTERNS:
        if any(re.search(pat, l) for l in added_lines):
            secrets.append(label)
    secrets += [f"env file added: {p}" for p in changed if p.split("/")[-1].startswith(".env")]

    flags = []
    if not a.allow:
        flags.append("no --allow paths given: scope was NOT checked")
    if out_of_scope:
        flags.append(f"{len(out_of_scope)} file(s) changed outside the allowed paths")
    if deleted:
        flags.append(f"{len(deleted)} file(s) deleted")
    if big_removals:
        flags.append(f"{len(big_removals)} file(s) lost {a.big_delete}+ lines")
    if new_deps:
        flags.append("new dependencies added")
    if secrets:
        flags.append("possible secrets in the diff")

    report = {
        "result": "REVIEW" if flags else "CLEAN",
        "base": a.base,
        "changed_files": changed,
        "out_of_scope": out_of_scope,
        "deleted_files": deleted,
        "big_removals": big_removals,
        "new_dependencies": new_deps,
        "possible_secrets": secrets,
        "flags": flags,
    }
    print(json.dumps(report, indent=2))
    sys.exit(1 if flags else 0)


if __name__ == "__main__":
    main()
