#!/usr/bin/env python3
"""
paranoid-scan  -  a small, no-install security check for TitanStudy-style projects.

Built from the TRW lesson "Code Security": obscurity is dead, so
  (1) be paranoid about API boundaries, and
  (2) let a machine scan every push before it goes live.

What it hunts (all with plain pattern matching - no internet, no API key):
  SECRET      hard-coded API keys / private keys in your code
  PUBLIC-ENV  private keys put in NEXT_PUBLIC_ / VITE_ variables (shipped to every browser)
  OPEN-ROUTE  API route files with no sign of a login / authorization check
  OVERSHARE   "send the whole row" patterns: SELECT *, .select('*'), json(user)
  N8N-WEBHOOK n8n Webhook nodes with authentication = None (exported workflow .json)

It is a first-pass smoke alarm, NOT a full security audit. It will have false
alarms (read each one) and it cannot prove the code is safe.

Usage:
    python3 main.py /path/to/your/project            # human-readable report
    python3 main.py /path/to/project --fail-on high  # exit 1 if any HIGH (use in CI)
    python3 main.py /path/to/project --json          # machine-readable output
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, asdict

SKIP_DIRS = {
    ".git", "node_modules", ".next", "dist", "build", "out", ".venv", "venv",
    "__pycache__", ".turbo", ".vercel", "coverage", ".cache",
}
CODE_EXT = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".py", ".json",
            ".env", ".yml", ".yaml", ".toml", ".sh", ".html", ".vue", ".svelte"}
MAX_BYTES = 1_500_000  # skip huge files (bundles, data dumps)

# --- 1. Hard-coded secrets -------------------------------------------------
SECRET_PATTERNS = [
    ("Anthropic API key", re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")),
    ("OpenAI API key", re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    ("Stripe live secret key", re.compile(r"sk_live_[A-Za-z0-9]{16,}")),
    ("AWS access key id", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Google API key", re.compile(r"AIza[0-9A-Za-z_\-]{35}")),
    ("GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}")),
    ("Telegram bot token", re.compile(r"(?<![0-9])\d{8,10}:AA[A-Za-z0-9_\-]{33}(?![A-Za-z0-9_\-])")),
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("Wallet private key (64 hex)", re.compile(
        r"(?i)(?:private[_\-]?key|pk|secret)\s*[:=]\s*['\"]?(?:0x)?[0-9a-f]{64}\b")),
    ("Generic secret assignment", re.compile(
        r"(?i)\b(?:api[_\-]?key|secret|token|password|passwd)\b\s*[:=]\s*['\"][^'\"\s$]{16,}['\"]")),
]
PLACEHOLDER = re.compile(r"(?i)(your[_\-]?|xxx|example|placeholder|changeme|dummy|<|\.\.\.)")

# --- 2. Private things in browser-exposed env vars ------------------------
PUBLIC_ENV = re.compile(r"\b((?:NEXT_PUBLIC|VITE|REACT_APP|EXPO_PUBLIC)_[A-Z0-9_]+)")
PUBLIC_ENV_BAD = re.compile(r"SECRET|SERVICE_ROLE|PRIVATE|PASSWORD|ADMIN|OPENAI|ANTHROPIC|STRIPE_SK|WEBHOOK")

# --- 3. Route files and auth hints ----------------------------------------
ROUTE_FILE = re.compile(
    r"(?:^|/)(?:app/.*?/route\.(?:ts|js)|pages/api/.+\.(?:ts|js)|api/.+\.(?:ts|js|py)|routes?/.+\.(?:ts|js|py))$")
INLINE_ROUTE = re.compile(
    r"(?:\b(?:app|router)\.(?:get|post|put|patch|delete)\s*\(|@(?:app|router|bp)\.(?:route|get|post|put|patch|delete)\()")
AUTH_HINTS = re.compile(
    r"(?i)(getServerSession|auth\(\)|currentUser|getUser\(|requireAuth|requireUser|isAuthenticated|"
    r"verify(?:Token|Jwt|Signature)?|jwt\.|clerk|supabase\.auth|withAuth|authorize|authorization|"
    r"login_required|Depends\(|x-api-key|bearer|session\.user|req\.user|ensureAuth|PUBLIC_ROUTE_OK)")

# --- 4. Over-sharing -------------------------------------------------------
OVERSHARE = [
    ("SELECT * query", re.compile(r"(?i)\bselect\s+\*\s+from\b")),
    ("Supabase .select('*') / .select()", re.compile(r"\.select\(\s*(?:['\"`]\*['\"`])?\s*\)")),
    ("Returns a whole user/profile object", re.compile(
        r"(?i)(?:json|send|jsonify)\(\s*(?:user|profile|student|account|row|data\.user)\s*[,)]")),
    ("Prisma find without select", re.compile(r"\.(?:findUnique|findFirst|findMany)\(\s*\{\s*where")),
]


@dataclass
class Finding:
    severity: str  # HIGH / MEDIUM / LOW
    kind: str
    file: str
    line: int
    detail: str
    fix: str


def iter_files(root: str):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = os.path.join(dirpath, name)
            ext = os.path.splitext(name)[1].lower()
            if ext in CODE_EXT or name.startswith(".env"):
                try:
                    if os.path.getsize(path) <= MAX_BYTES:
                        yield path
                except OSError:
                    continue


def read(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as fh:
            return fh.read()
    except OSError:
        return ""


def scan_secrets(rel: str, text: str, out: list[Finding]):
    is_env_file = os.path.basename(rel).startswith(".env")
    for i, line in enumerate(text.splitlines(), 1):
        for label, pat in SECRET_PATTERNS:
            m = pat.search(line)
            if not m or PLACEHOLDER.search(m.group(0)):
                continue
            if is_env_file and not rel.endswith((".example", ".sample")):
                sev, fix = "MEDIUM", ("Fine on your machine, but make sure this .env file is in .gitignore "
                                      "and was never committed (git log --all -- " + rel + ").")
            else:
                sev, fix = "HIGH", ("Move it to an environment variable on the SERVER only, then ROTATE the key "
                                    "(make a new one, delete the old) - assume it is already stolen.")
            out.append(Finding(sev, "SECRET", rel, i, f"{label}: {m.group(0)[:12]}...", fix))
            break


def scan_public_env(rel: str, text: str, out: list[Finding]):
    for i, line in enumerate(text.splitlines(), 1):
        for name in PUBLIC_ENV.findall(line):
            if PUBLIC_ENV_BAD.search(name):
                out.append(Finding(
                    "HIGH", "PUBLIC-ENV", rel, i, f"{name} is bundled into browser JavaScript",
                    "Anything prefixed NEXT_PUBLIC_/VITE_ is readable by every visitor. Rename it without the "
                    "prefix and only use it inside a server route."))


def scan_routes(rel: str, text: str, out: list[Finding]):
    unix_rel = rel.replace(os.sep, "/")
    is_route_file = bool(ROUTE_FILE.search(unix_rel))
    has_inline = bool(INLINE_ROUTE.search(text))
    if not (is_route_file or has_inline):
        return
    if unix_rel.endswith(".json"):
        return
    if AUTH_HINTS.search(text):
        return
    line = 1
    m = INLINE_ROUTE.search(text)
    if m:
        line = text.count("\n", 0, m.start()) + 1
    out.append(Finding(
        "HIGH", "OPEN-ROUTE", rel, line, "API route with no visible login/authorization check",
        "Lock it: check the session AND that the user owns the record they ask for. If it really must be "
        "public, add a comment `// PUBLIC_ROUTE_OK: <reason>` so it is a decision, not an accident."))


def scan_overshare(rel: str, text: str, out: list[Finding]):
    if rel.endswith(".json"):
        return
    for i, line in enumerate(text.splitlines(), 1):
        for label, pat in OVERSHARE:
            if pat.search(line):
                out.append(Finding(
                    "MEDIUM", "OVERSHARE", rel, i, label,
                    "Name the exact fields you return (e.g. select('id, display_name, avatar_url')). "
                    "Never rely on React/CSS to hide a field - if it reaches the browser, it is public."))
                break


def scan_n8n(rel: str, text: str, out: list[Finding]):
    if not rel.endswith(".json") or '"nodes"' not in text:
        return
    try:
        data = json.loads(text)
    except ValueError:
        return
    workflows = data if isinstance(data, list) else [data]
    for wf in workflows:
        if not isinstance(wf, dict):
            continue
        for node in wf.get("nodes", []) or []:
            if not isinstance(node, dict):
                continue
            ntype = node.get("type", "")
            params = node.get("parameters", {}) or {}
            if ntype.endswith(".webhook") or ntype.endswith(".formTrigger"):
                auth = params.get("authentication", "none")
                if auth in ("none", None, ""):
                    out.append(Finding(
                        "HIGH", "N8N-WEBHOOK", rel, 1,
                        f"Webhook node '{node.get('name')}' (path: {params.get('path', '?')}) has Authentication = None",
                        "In the Webhook node set Authentication to Header Auth and require a long random "
                        "header token. A random-looking URL path is obscurity, not a lock."))
            blob = json.dumps(params)
            for label, pat in SECRET_PATTERNS[:-1]:
                m = pat.search(blob)
                if m and not PLACEHOLDER.search(m.group(0)) and "{{" not in m.group(0):
                    out.append(Finding(
                        "HIGH", "SECRET", rel, 1,
                        f"{label} typed straight into node '{node.get('name')}'",
                        "Use an n8n Credential instead of pasting the key into node parameters "
                        "(exported workflows and screenshots leak it)."))
                    break


def scan(root: str) -> list[Finding]:
    out: list[Finding] = []
    for path in iter_files(root):
        rel = os.path.relpath(path, root)
        text = read(path)
        if not text:
            continue
        is_n8n_export = rel.endswith(".json") and '"nodes"' in text
        if not is_n8n_export:  # n8n exports get their own, more specific secret check
            scan_secrets(rel, text, out)
        scan_public_env(rel, text, out)
        scan_routes(rel, text, out)
        scan_overshare(rel, text, out)
        scan_n8n(rel, text, out)
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    out.sort(key=lambda f: (order[f.severity], f.kind, f.file, f.line))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Paranoid first-pass security scan.")
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    ap.add_argument("--fail-on", choices=["high", "medium", "never"], default="never",
                    help="exit code 1 if findings at/above this level (for CI)")
    args = ap.parse_args()

    root = os.path.abspath(args.path)
    if not os.path.isdir(root):
        print(f"Not a folder: {root}", file=sys.stderr)
        return 2
    findings = scan(root)

    if args.json:
        print(json.dumps([asdict(f) for f in findings], indent=2))
    else:
        counts = {s: sum(1 for f in findings if f.severity == s) for s in ("HIGH", "MEDIUM", "LOW")}
        print(f"paranoid-scan: {root}")
        print(f"HIGH {counts['HIGH']}  |  MEDIUM {counts['MEDIUM']}  |  LOW {counts['LOW']}\n")
        if not findings:
            print("No pattern matches. Good sign - but this is a smoke alarm, not a full audit.")
        for f in findings:
            print(f"[{f.severity}] {f.kind}  {f.file}:{f.line}")
            print(f"    what: {f.detail}")
            print(f"    fix : {f.fix}\n")

    if args.fail_on == "high" and any(f.severity == "HIGH" for f in findings):
        return 1
    if args.fail_on == "medium" and any(f.severity in ("HIGH", "MEDIUM") for f in findings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
