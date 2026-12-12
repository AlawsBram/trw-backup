#!/usr/bin/env python3
"""
TitanStudy AI tutor - vendor-independent chat core.

The lesson's idea, as working code:
  * WE own the memory   -> every message is saved in our own database (SQLite here, Postgres in production)
  * WE own the prompt   -> the tutor system prompt lives in this file, not in a vendor dashboard
  * the model is a pipe -> load history, send it, save the reply. Nothing else lives with the vendor.
  * swap the provider by changing ONE environment variable: LLM_PROVIDER=openai | anthropic | deepseek | mock
  * optional LLM_FALLBACK: if the main provider fails, try the backup automatically.

Standard library only (no pip install needed).

Usage:
  python main.py ask   --session alex "Explain photosynthesis in 3 lines"
  python main.py history --session alex
  python main.py export  --session alex > alex.json     # your data, portable JSON
  LLM_PROVIDER=mock python main.py selftest             # offline proof that the swap works
"""
import argparse
import json
import os
import sqlite3
import sys
import time
import urllib.error
import urllib.request

DB_PATH = os.environ.get("TUTOR_DB", os.path.join(os.path.dirname(os.path.abspath(__file__)), "tutor_memory.db"))
HISTORY_LIMIT = int(os.environ.get("HISTORY_LIMIT", "20"))  # last N messages sent as context

SYSTEM_PROMPT = (
    "You are TitanStudy's AI tutor. Explain things simply, step by step, for a secondary-school student. "
    "Ask one short check-question at the end so the student proves they understood. "
    "Never just hand over homework answers - guide the student to them."
)

# Default model per provider. Override any of them with LLM_MODEL.
DEFAULT_MODELS = {
    "openai": "gpt-4o-mini",
    "deepseek": "deepseek-chat",
    "anthropic": "claude-sonnet-5-5",
    "mock": "mock-1",
}


# --------------------------------------------------------------------------- our database (the "album")
def db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS messages (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               session_id TEXT NOT NULL,
               role TEXT NOT NULL CHECK (role IN ('user','assistant')),
               content TEXT NOT NULL,
               provider TEXT,
               model TEXT,
               created_at REAL NOT NULL
           )"""
    )
    conn.execute("CREATE INDEX IF NOT EXISTS idx_session ON messages(session_id, id)")
    return conn


def save_message(session_id, role, content, provider=None, model=None):
    with db() as conn:
        conn.execute(
            "INSERT INTO messages (session_id, role, content, provider, model, created_at) VALUES (?,?,?,?,?,?)",
            (session_id, role, content, provider, model, time.time()),
        )


def load_history(session_id, limit=HISTORY_LIMIT):
    with db() as conn:
        rows = conn.execute(
            "SELECT role, content, provider, model, created_at FROM messages WHERE session_id=? ORDER BY id DESC LIMIT ?",
            (session_id, limit),
        ).fetchall()
    rows.reverse()
    return [{"role": r[0], "content": r[1], "provider": r[2], "model": r[3], "created_at": r[4]} for r in rows]


# --------------------------------------------------------------------------- providers (the replaceable "spark plugs")
def _post_json(url, headers, payload, timeout=60):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode()[:300]}") from None


def _need_key(name):
    key = os.environ.get(name)
    if not key:
        raise RuntimeError(f"missing environment variable {name}")
    return key


def call_openai_compatible(base_url, key_env, model, system, messages):
    """OpenAI and DeepSeek share the same Chat Completions format."""
    payload = {"model": model, "messages": [{"role": "system", "content": system}] + messages}
    data = _post_json(
        f"{base_url}/chat/completions",
        {"Authorization": f"Bearer {_need_key(key_env)}", "Content-Type": "application/json"},
        payload,
    )
    return data["choices"][0]["message"]["content"]


def call_anthropic(model, system, messages):
    payload = {"model": model, "max_tokens": 1024, "system": system, "messages": messages}
    data = _post_json(
        "https://api.anthropic.com/v1/messages",
        {
            "x-api-key": _need_key("ANTHROPIC_API_KEY"),
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        payload,
    )
    return "".join(block.get("text", "") for block in data["content"] if block.get("type") == "text")


def call_mock(model, system, messages):
    """Offline stand-in: proves memory comes from OUR database, not the vendor."""
    last = messages[-1]["content"]
    return f"[mock tutor] I can see {len(messages)} message(s) of history from your own DB. You last asked: {last!r}"


def call_llm(provider, system, messages):
    model = os.environ.get("LLM_MODEL") or DEFAULT_MODELS.get(provider)
    if provider == "openai":
        return call_openai_compatible("https://api.openai.com/v1", "OPENAI_API_KEY", model, system, messages), model
    if provider == "deepseek":
        return call_openai_compatible("https://api.deepseek.com", "DEEPSEEK_API_KEY", model, system, messages), model
    if provider == "anthropic":
        return call_anthropic(model, system, messages), model
    if provider == "mock":
        return call_mock(model, system, messages), model
    raise RuntimeError(f"unknown LLM_PROVIDER {provider!r}")


# --------------------------------------------------------------------------- the pipe
def ask(session_id, user_text):
    save_message(session_id, "user", user_text)
    history = [{"role": m["role"], "content": m["content"]} for m in load_history(session_id)]
    # Anthropic requires the first message to be from the user - trim any leading assistant turns.
    while history and history[0]["role"] != "user":
        history.pop(0)

    primary = os.environ.get("LLM_PROVIDER", "mock").lower()
    fallback = (os.environ.get("LLM_FALLBACK") or "").lower()
    errors = []
    for provider in [p for p in (primary, fallback) if p]:
        try:
            # LLM_MODEL only applies to the primary; the fallback uses its own default.
            if provider == fallback and provider != primary:
                os.environ.pop("LLM_MODEL", None)
            reply, model = call_llm(provider, SYSTEM_PROMPT, history)
            save_message(session_id, "assistant", reply, provider, model)
            return reply, provider, model
        except Exception as e:  # provider down, bad key, rate limit...
            errors.append(f"{provider}: {e}")
            print(f"! {provider} failed: {e}", file=sys.stderr)
    raise SystemExit("All providers failed:\n  " + "\n  ".join(errors))


def selftest():
    """Same conversation, provider swapped mid-way. History must survive the swap."""
    global DB_PATH
    DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "selftest.db")
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    os.environ["LLM_PROVIDER"] = "mock"
    ask("t1", "What is a mitochondria?")
    ask("t1", "Give me a quiz question on it.")
    # Simulate "OpenAI is down": primary is broken, fallback is mock.
    os.environ["LLM_PROVIDER"] = "openai"
    os.environ.pop("OPENAI_API_KEY", None)
    os.environ["LLM_FALLBACK"] = "mock"
    reply, provider, _ = ask("t1", "Was my answer right?")
    hist = load_history("t1")
    assert provider == "mock", provider
    assert len(hist) == 6, len(hist)
    assert "5 message(s)" in reply, reply
    os.remove(DB_PATH)
    print("SELFTEST PASSED: primary failed, fallback answered, all 6 messages kept in our own DB.")


def main():
    ap = argparse.ArgumentParser(description="TitanStudy vendor-independent tutor core")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("ask"); a.add_argument("--session", required=True); a.add_argument("text")
    h = sub.add_parser("history"); h.add_argument("--session", required=True)
    e = sub.add_parser("export"); e.add_argument("--session", required=True)
    sub.add_parser("selftest")
    args = ap.parse_args()

    if args.cmd == "ask":
        reply, provider, model = ask(args.session, args.text)
        print(f"[{provider}/{model}]\n{reply}")
    elif args.cmd == "history":
        for m in load_history(args.session, limit=10_000):
            tag = f" ({m['provider']}/{m['model']})" if m["provider"] else ""
            print(f"{m['role']}{tag}: {m['content']}\n")
    elif args.cmd == "export":
        print(json.dumps({"session": args.session, "messages": load_history(args.session, limit=10_000)}, indent=2))
    elif args.cmd == "selftest":
        selftest()


if __name__ == "__main__":
    main()
