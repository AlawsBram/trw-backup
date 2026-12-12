"""Rebuilds workflow.json from code/*.js and ../prompts/*.md.
Edit a prompt or a code file, then run:  python3 make_workflow.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROMPTS = HERE.parent / "prompts"


def code(name):
    src = (HERE / "code" / name).read_text()
    src = src.replace("__BOUNCER_PROMPT__", json.dumps((PROMPTS / "bouncer-system-prompt.md").read_text()))
    src = src.replace("__TUTOR_PROMPT__", json.dumps((PROMPTS / "tutor-system-prompt.md").read_text()))
    return src


ANTHROPIC_CRED = {"httpHeaderAuth": {"id": "REPLACE_ME", "name": "Anthropic API key (x-api-key)"}}


def claude_call(name, body_field, pos):
    return {
        "parameters": {
            "method": "POST",
            "url": "https://api.anthropic.com/v1/messages",
            "authentication": "genericCredentialType",
            "genericAuthType": "httpHeaderAuth",
            "sendHeaders": True,
            "headerParameters": {"parameters": [
                {"name": "anthropic-version", "value": "2023-06-01"},
                {"name": "content-type", "value": "application/json"},
            ]},
            "sendBody": True,
            "specifyBody": "json",
            "jsonBody": "={{ JSON.stringify($json.%s) }}" % body_field,
            "options": {"timeout": 30000},
        },
        "name": name,
        "type": "n8n-nodes-base.httpRequest",
        "typeVersion": 4.2,
        "position": pos,
        "credentials": ANTHROPIC_CRED,
        # Fail closed: if the API errors, the item continues with an error body,
        # which the parse step can't read -> treated as ATTACK / fallback reply.
        "onError": "continueRegularOutput",
    }


nodes = [
    {
        "parameters": {"httpMethod": "POST", "path": "titan-tutor", "responseMode": "responseNode", "options": {}},
        "name": "Webhook (from TitanStudy backend)",
        "type": "n8n-nodes-base.webhook", "typeVersion": 2, "position": [0, 300],
        "webhookId": "7f1c2b9e-0d34-4a51-9a3e-titan-tutor",
    },
    {
        "parameters": {"jsCode": code("1_normalise_input.js")},
        "name": "Normalise input", "type": "n8n-nodes-base.code", "typeVersion": 2, "position": [220, 300],
    },
    claude_call("Layer 1: Bouncer (Haiku)", "bouncer_body", [440, 300]),
    {
        "parameters": {"jsCode": code("2_parse_bouncer_verdict.js")},
        "name": "Parse bouncer verdict", "type": "n8n-nodes-base.code", "typeVersion": 2, "position": [660, 300],
    },
    {
        "parameters": {
            "conditions": {
                "options": {"caseSensitive": True, "leftValue": "", "typeValidation": "strict"},
                "conditions": [{
                    "id": "c1",
                    "leftValue": "={{ $json.safe }}",
                    "rightValue": True,
                    "operator": {"type": "boolean", "operation": "true", "singleValue": True},
                }],
                "combinator": "and",
            },
            "options": {},
        },
        "name": "Safe?", "type": "n8n-nodes-base.if", "typeVersion": 2, "position": [880, 300],
    },
    claude_call("Layer 2: Tutor (sandboxed XML)", "tutor_body", [1100, 200]),
    {
        "parameters": {"jsCode": code("3_hardcoded_boundary.js")},
        "name": "Layer 3: Hard-coded boundary", "type": "n8n-nodes-base.code", "typeVersion": 2, "position": [1320, 200],
    },
    {
        "parameters": {"respondWith": "json", "responseBody": "={{ JSON.stringify($json) }}", "options": {}},
        "name": "Respond: tutor reply", "type": "n8n-nodes-base.respondToWebhook", "typeVersion": 1.1, "position": [1540, 200],
    },
    {
        "parameters": {
            "respondWith": "json",
            "responseBody": "={{ JSON.stringify({ reply: \"I can't help with that one. Want to get back to your revision? Ask me about any topic!\", approved_action: { type: 'none' }, blocked: true, blocked_reason: $json.bouncer_reason, student_id: $json.student_id }) }}",
            "options": {},
        },
        "name": "Respond: blocked", "type": "n8n-nodes-base.respondToWebhook", "typeVersion": 1.1, "position": [1100, 420],
    },
    {
        "parameters": {
            "content": "## TitanStudy tutor guard (3 layers)\n1. **Bouncer** – cheap Haiku call + regex tripwire decides SAFE/ATTACK. Fails closed.\n2. **Sandbox** – student text wrapped in <user_message>, angle brackets neutralised so the tag can't be closed.\n3. **Boundary** – plain JS allowlist: XP 1-10, no answers during an active quiz, unknown actions denied.\n\nSet the `Anthropic API key (x-api-key)` Header Auth credential on BOTH HTTP nodes. Only call this webhook from your server, never from the browser.",
            "height": 260, "width": 460,
        },
        "name": "Sticky Note", "type": "n8n-nodes-base.stickyNote", "typeVersion": 1, "position": [0, 0],
    },
]

connections = {
    "Webhook (from TitanStudy backend)": {"main": [[{"node": "Normalise input", "type": "main", "index": 0}]]},
    "Normalise input": {"main": [[{"node": "Layer 1: Bouncer (Haiku)", "type": "main", "index": 0}]]},
    "Layer 1: Bouncer (Haiku)": {"main": [[{"node": "Parse bouncer verdict", "type": "main", "index": 0}]]},
    "Parse bouncer verdict": {"main": [[{"node": "Safe?", "type": "main", "index": 0}]]},
    "Safe?": {"main": [
        [{"node": "Layer 2: Tutor (sandboxed XML)", "type": "main", "index": 0}],
        [{"node": "Respond: blocked", "type": "main", "index": 0}],
    ]},
    "Layer 2: Tutor (sandboxed XML)": {"main": [[{"node": "Layer 3: Hard-coded boundary", "type": "main", "index": 0}]]},
    "Layer 3: Hard-coded boundary": {"main": [[{"node": "Respond: tutor reply", "type": "main", "index": 0}]]},
}

wf = {
    "name": "TitanStudy Tutor Guard - prompt injection defence",
    "nodes": nodes,
    "connections": connections,
    "active": False,
    "settings": {"executionOrder": "v1"},
    "pinData": {},
}

(HERE / "workflow.json").write_text(json.dumps(wf, indent=2))
print("wrote", HERE / "workflow.json", "with", len(nodes), "nodes")
