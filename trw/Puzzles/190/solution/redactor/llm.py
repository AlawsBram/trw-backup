"""Optional Claude pass (AI layer #2).

Off by default. It runs only when ALL of these are true:
  * the user switched "Cloud AI (Claude)" on in Settings,
  * the document is NOT marked confidential (confidential text never leaves the machine),
  * the anthropic SDK is installed and credentials resolve
    (ANTHROPIC_API_KEY, or `ant auth login`).

Claude returns exact substrings + type + confidence via structured output;
each one is located in the page text, so every AI finding still maps to
exact rectangles and goes through the same merge / review flow. The summary
call receives only aggregate counts, never values.
"""
import json
import os

MODEL = os.environ.get("REDACT_MODEL", "claude-opus-5-5")

TYPES = ["name", "address", "email", "phone", "dob", "national_id", "passport", "id_number", "iban",
         "account_number", "card", "amount", "organisation", "health", "clause", "legal_clause",
         "case_number", "credential"]

SCHEMA = {
    "type": "object",
    "properties": {
        "entities": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "text": {"type": "string"},
                    "type": {"type": "string", "enum": TYPES},
                    "confidence": {"type": "number"},
                    "reason": {"type": "string"},
                },
                "required": ["text", "type", "confidence", "reason"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["entities"],
    "additionalProperties": False,
}

PROMPT = """You are a redaction assistant. Find every piece of private or sensitive information in the page text below
that should be removed before the document is shared externally: people's names, postal addresses, emails, phone
numbers, dates of birth, government IDs, passport numbers, account / card / IBAN numbers, other identifiers,
health information, salary or compensation, confidential business terms, privileged legal content, credentials.

Rules:
- "text" must be copied EXACTLY as it appears in the page text (same spelling, spacing and punctuation), short as possible.
- One entity per occurrence type; do not include labels such as "Email:" in the text.
- confidence is 0..1: how sure you are this should be redacted.
- Return an empty list if nothing is sensitive.

<page_text>
{text}
</page_text>"""


def available():
    try:
        import anthropic  # noqa: F401
    except Exception:
        return False, "anthropic SDK not installed"
    if os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN") or \
            os.path.isdir(os.path.expanduser("~/.config/anthropic")):
        return True, MODEL
    return False, "no Anthropic credentials (run `ant auth login` or set ANTHROPIC_API_KEY)"


def _client():
    import anthropic
    return anthropic.Anthropic()


def find_entities(page_text, client=None):
    """Return a list of (type, start, end, confidence, reason) located in page_text."""
    client = client or _client()
    resp = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": PROMPT.replace("{text}", page_text)}],
    )
    if getattr(resp, "stop_reason", None) == "refusal":
        return []
    txt = next((b.text for b in resp.content if getattr(b, "type", "") == "text"), "{}")
    data = json.loads(txt)
    out = []
    for e in data.get("entities", []):
        needle = (e.get("text") or "").strip()
        if len(needle) < 2:
            continue
        start = 0
        while True:
            i = page_text.find(needle, start)
            if i < 0:
                break
            conf = max(0.0, min(float(e.get("confidence", 0.7)), 0.99))
            out.append((e["type"], i, i + len(needle), conf, "Claude: " + (e.get("reason") or "")[:120]))
            start = i + len(needle)
    return out


def summarise(stats, client=None):
    """Rewrite an aggregate-only summary. `stats` contains counts per type/category/page, no values."""
    client = client or _client()
    resp = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content":
                   "Write a 2-3 sentence risk summary for a reviewer about to share a document. Use only these "
                   "aggregate statistics (you do not have the values and must not invent any):\n" + json.dumps(stats)}],
    )
    if getattr(resp, "stop_reason", None) == "refusal":
        return None
    return next((b.text for b in resp.content if getattr(b, "type", "") == "text"), None)
