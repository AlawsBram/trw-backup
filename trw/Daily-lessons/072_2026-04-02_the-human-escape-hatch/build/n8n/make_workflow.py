"""Builds workflow.json from the JS files in code/ so the logic can be unit-tested with node."""
import json, pathlib
here = pathlib.Path(__file__).parent
js = lambda f: (here / 'code' / f).read_text()
nodes = [
 {"id": "wh", "name": "Webhook: Support Message", "type": "n8n-nodes-base.webhook", "typeVersion": 2,
  "position": [0, 0], "webhookId": "titan-support-escalation",
  "parameters": {"httpMethod": "POST", "path": "titan/support-escalation", "responseMode": "responseNode", "options": {}}},
 {"id": "chk", "name": "Check escalation triggers", "type": "n8n-nodes-base.code", "typeVersion": 2,
  "position": [240, 0], "parameters": {"jsCode": js('check_triggers.js')}},
 {"id": "if", "name": "Escalate?", "type": "n8n-nodes-base.if", "typeVersion": 2,
  "position": [480, 0], "parameters": {
   "conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose"},
    "conditions": [{"id": "c1", "leftValue": "={{ $json.escalate }}", "rightValue": True,
                    "operator": {"type": "boolean", "operation": "true", "singleValue": True}}],
    "combinator": "and"}, "options": {}}},
 {"id": "brief", "name": "Build handoff brief", "type": "n8n-nodes-base.code", "typeVersion": 2,
  "position": [720, -120], "parameters": {"jsCode": js('build_brief.js')}},
 {"id": "tg", "name": "Telegram: ping support", "type": "n8n-nodes-base.telegram", "typeVersion": 1.2,
  "position": [960, -120], "onError": "continueRegularOutput",
  "parameters": {"chatId": "REPLACE_WITH_YOUR_CHAT_ID", "text": "={{ $json.brief }}",
                 "additionalFields": {"appendAttribution": False}}},
 {"id": "r1", "name": "Respond: hand to human", "type": "n8n-nodes-base.respondToWebhook", "typeVersion": 1.1,
  "position": [1200, -120], "parameters": {"respondWith": "json",
   "responseBody": "={{ JSON.stringify({ escalate: true, ai_must_stop: true, priority: $('Build handoff brief').item.json.priority, reasons: $('Build handoff brief').item.json.reasons, reply_to_user: $('Build handoff brief').item.json.reply_to_user }) }}",
   "options": {}}},
 {"id": "r2", "name": "Respond: AI may continue", "type": "n8n-nodes-base.respondToWebhook", "typeVersion": 1.1,
  "position": [720, 120], "parameters": {"respondWith": "json",
   "responseBody": "={{ JSON.stringify({ escalate: false, ai_must_stop: false }) }}", "options": {}}},
]
conn = lambda n: {"main": [[{"node": n, "type": "main", "index": 0}]]}
connections = {
 "Webhook: Support Message": conn("Check escalation triggers"),
 "Check escalation triggers": conn("Escalate?"),
 "Escalate?": {"main": [[{"node": "Build handoff brief", "type": "main", "index": 0}],
                        [{"node": "Respond: AI may continue", "type": "main", "index": 0}]]},
 "Build handoff brief": conn("Telegram: ping support"),
 "Telegram: ping support": conn("Respond: hand to human"),
}
wf = {"name": "TitanStudy - Human Escape Hatch (escalation + handoff brief)", "nodes": nodes,
      "connections": connections, "settings": {"executionOrder": "v1"}, "pinData": {}, "active": False}
(here / 'workflow.json').write_text(json.dumps(wf, indent=2))
print('wrote', here / 'workflow.json')
