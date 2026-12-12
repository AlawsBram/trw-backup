"""Generates build/n8n/workflow.json (run: python3 -I make_workflow.py). Kept so the workflow can be regenerated/edited."""
import json, pathlib

SB = "https://YOUR-PROJECT.supabase.co"   # find/replace this before importing
SUPA_CRED = {"supabaseApi": {"id": "REPLACE_ME", "name": "Supabase TitanStudy"}}
CLAUDE_CRED = {"httpHeaderAuth": {"id": "REPLACE_ME_2", "name": "Anthropic x-api-key"}}

def supa(name, method, url, pos, body=None, prefer=True, extra=None):
    p = {
        "method": method, "url": url,
        "authentication": "predefinedCredentialType", "nodeCredentialType": "supabaseApi",
        "sendHeaders": True,
        "headerParameters": {"parameters": [{"name": "Prefer", "value": "return=representation"}] if prefer else [{"name": "Accept", "value": "application/json"}]},
        "options": {},
    }
    if body:
        p.update({"sendBody": True, "specifyBody": "json", "jsonBody": body})
    n = {"id": name.lower().replace(" ", "-").replace(":", ""), "name": name,
         "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": pos,
         "parameters": p, "credentials": SUPA_CRED}
    if extra: n.update(extra)
    return n

def code(name, js, pos):
    return {"id": name.lower().replace(" ", "-"), "name": name, "type": "n8n-nodes-base.code",
            "typeVersion": 2, "position": pos, "parameters": {"jsCode": js}}

MAKE_JOB = r"""// Turn the student's request into a queue ticket. Runs in milliseconds.
const b = $json.body || {};
const missing = ['student_name', 'subject', 'exam_date'].filter(k => !b[k]);
if (missing.length) throw new Error('Missing fields: ' + missing.join(', '));
const id = 'job_' + Date.now().toString(36) + '_' + Math.random().toString(36).slice(2, 6);
return [{ json: {
  id,
  kind: 'study_pack',
  status: 'queued',
  input: {
    student_name: String(b.student_name).slice(0, 80),
    subject: String(b.subject).slice(0, 80),
    exam_date: String(b.exam_date).slice(0, 20),
    weak_topics: String(b.weak_topics || '').slice(0, 1000),
    hours_per_week: Number(b.hours_per_week || 5)
  }
}}];"""

EXTRACT = r"""// Pull the text out of Claude's reply (thinking blocks come first; keep only text blocks).
const r = $json;
const job = $('Did We Win The Claim?').first().json;
if (r.stop_reason === 'refusal') throw new Error('Claude declined this request');
const text = (r.content || []).filter(c => c.type === 'text').map(c => c.text).join('\n').trim();
if (!text) throw new Error('Empty reply from Claude (stop_reason: ' + r.stop_reason + ')');
return [{ json: { id: job.id, result: text, truncated: r.stop_reason === 'max_tokens' } }];"""

GUARD = r"""// Supabase returns [] if the queue was empty or another run already claimed this job.
// Returning [] here stops the workflow, so Claude is never called twice for one job.
return $input.all().filter(i => i.json && i.json.id && i.json.status === 'processing');"""

SHAPE = r"""// Shape the status answer the website polls every few seconds.
const row = $input.first().json;
if (!row || !row.id) return [{ json: { found: false, status: 'unknown' } }];
return [{ json: {
  found: true, jobId: row.id, status: row.status,
  result: row.status === 'done' ? row.result : null,
  error: row.status === 'failed' ? row.error : null,
  created_at: row.created_at, finished_at: row.finished_at
}}];"""

CLAUDE_BODY = r"""={{ JSON.stringify({
  model: 'claude-opus-5-5',
  max_tokens: 16000,
  thinking: { type: 'adaptive' },
  output_config: { effort: 'medium' },
  fallbacks: 'default',
  system: 'You are TitanStudy\'s AI tutor. You write clear, encouraging, realistic revision plans for teenage students. Use simple language. Output GitHub-flavoured markdown only.',
  messages: [{ role: 'user', content:
    'Write a personalised 5-section study pack for ' + $json.input.student_name + '.\n' +
    'Subject: ' + $json.input.subject + '\n' +
    'Exam date: ' + $json.input.exam_date + ' (today is ' + $now.toFormat('yyyy-MM-dd') + ')\n' +
    'Weak topics (student\'s own words): ' + ($json.input.weak_topics || 'not given') + '\n' +
    'Hours available per week: ' + $json.input.hours_per_week + '\n\n' +
    'Sections: 1) Where you are now, 2) Week-by-week plan up to the exam, 3) The weak topics explained simply with one worked example each, ' +
    '4) 10 practice questions with answers at the end, 5) Exam-day checklist.'
  }]
}) }}"""

nodes = [
    # ---------- PATH A: intake (the cashier) ----------
    {"id": "wh-new", "name": "Webhook: New Study Pack", "type": "n8n-nodes-base.webhook", "typeVersion": 2,
     "position": [0, 0], "webhookId": "titan-study-pack-new",
     "parameters": {"httpMethod": "POST", "path": "titan/study-pack", "responseMode": "responseNode",
                    "options": {"allowedOrigins": "*"}}},
    code("Make Job Ticket", MAKE_JOB, [220, 0]),
    supa("Queue: Insert Job", "POST", SB + "/rest/v1/jobs", [440, 0],
         body="={{ JSON.stringify({ id: $json.id, kind: $json.kind, status: 'queued', input: $json.input }) }}"),
    {"id": "respond-202", "name": "Respond: 202 Got It", "type": "n8n-nodes-base.respondToWebhook", "typeVersion": 1.1,
     "position": [660, 0],
     "parameters": {"respondWith": "json",
                    "responseBody": "={{ JSON.stringify({ jobId: $json.id, status: 'queued', message: 'Got it! Your study pack is being written. Check back in about a minute.', statusUrl: '/webhook/titan/study-pack-status?id=' + $json.id }) }}",
                    "options": {"responseCode": 202, "responseHeaders": {"entries": [{"name": "Access-Control-Allow-Origin", "value": "*"}]}}}},

    # ---------- PATH B: sweeper (catches anything left in the queue) ----------
    {"id": "sched", "name": "Every 2 Minutes: Sweep Queue", "type": "n8n-nodes-base.scheduleTrigger", "typeVersion": 1.2,
     "position": [440, 220],
     "parameters": {"rule": {"interval": [{"field": "minutes", "minutesInterval": 2}]}}},
    supa("Queue: Oldest Queued Job", "GET",
         SB + "/rest/v1/jobs?status=eq.queued&order=created_at.asc&limit=1", [660, 220], prefer=False),

    # ---------- WORKER (the chef) ----------
    supa("Claim Job", "PATCH",
         "=" + SB + "/rest/v1/jobs?id=eq.{{ $json.id }}&status=eq.queued", [900, 100],
         body="={{ JSON.stringify({ status: 'processing', started_at: $now.toISO(), attempts: ($json.attempts || 0) + 1 }) }}"),
    code("Did We Win The Claim?", GUARD, [1010, 260]),
    {"id": "claude", "name": "Claude: Write Study Pack", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2,
     "position": [1120, 100], "onError": "continueErrorOutput",
     "retryOnFail": True, "maxTries": 2, "waitBetweenTries": 5000,
     "credentials": CLAUDE_CRED,
     "parameters": {"method": "POST", "url": "https://api.anthropic.com/v1/messages",
                    "authentication": "genericCredentialType", "genericAuthType": "httpHeaderAuth",
                    "sendHeaders": True,
                    "headerParameters": {"parameters": [
                        {"name": "anthropic-version", "value": "2026-10-21"},
                        {"name": "anthropic-beta", "value": "server-side-fallback-2026-07-01"},
                        {"name": "content-type", "value": "application/json"}]},
                    "sendBody": True, "specifyBody": "json", "jsonBody": CLAUDE_BODY,
                    "options": {"timeout": 300000}}},
    code("Extract Study Pack Text", EXTRACT, [1340, 40]),
    supa("Queue: Mark Done", "PATCH", "=" + SB + "/rest/v1/jobs?id=eq.{{ $json.id }}", [1560, 40],
         body="={{ JSON.stringify({ status: 'done', result: $json.result, finished_at: $now.toISO() }) }}"),
    supa("Queue: Mark Failed", "PATCH", "=" + SB + "/rest/v1/jobs?id=eq.{{ $('Did We Win The Claim?').first().json.id }}", [1340, 220],
         body="={{ JSON.stringify({ status: 'failed', error: String($json.error && ($json.error.message || JSON.stringify($json.error)) || 'unknown error').slice(0, 500), finished_at: $now.toISO() }) }}"),

    # ---------- PATH C: status check (the buzzer) ----------
    {"id": "wh-status", "name": "Webhook: Job Status", "type": "n8n-nodes-base.webhook", "typeVersion": 2,
     "position": [0, 460], "webhookId": "titan-study-pack-status",
     "parameters": {"httpMethod": "GET", "path": "titan/study-pack-status", "responseMode": "responseNode",
                    "options": {"allowedOrigins": "*"}}},
    supa("Queue: Read Job", "GET",
         "=" + SB + "/rest/v1/jobs?id=eq.{{ encodeURIComponent($json.query.id || 'none') }}&select=id,status,result,error,created_at,finished_at",
         [220, 460], prefer=False, extra={"alwaysOutputData": True}),
    code("Shape Status", SHAPE, [440, 460]),
    {"id": "respond-status", "name": "Respond: Status", "type": "n8n-nodes-base.respondToWebhook", "typeVersion": 1.1,
     "position": [660, 460],
     "parameters": {"respondWith": "json", "responseBody": "={{ JSON.stringify($json) }}",
                    "options": {"responseHeaders": {"entries": [
                        {"name": "Access-Control-Allow-Origin", "value": "*"},
                        {"name": "Cache-Control", "value": "no-store"}]}}}},

    {"id": "note", "name": "Sticky Note", "type": "n8n-nodes-base.stickyNote", "typeVersion": 1,
     "position": [-40, -300],
     "parameters": {"width": 760, "height": 260, "content":
        "## TitanStudy async study-pack queue\n"
        "**A (top):** website POSTs -> ticket saved in Supabase `jobs` -> answers 202 + jobId in milliseconds -> worker starts.\n"
        "**B (middle):** every 2 min, pick up any job still `queued` (crash safety net).\n"
        "**Worker:** Claim (queued->processing, only one wins) -> Claude (can take 1-2 min, fine here) -> done/failed.\n"
        "**C (bottom):** website polls GET status?id=... every 3 s.\n"
        "Setup: replace YOUR-PROJECT.supabase.co, pick Supabase + Header Auth (x-api-key) credentials, run supabase_jobs.sql, Activate."}},
]

def link(*targets):
    return [[{"node": t, "type": "main", "index": 0} for t in targets]]

connections = {
    "Webhook: New Study Pack": {"main": link("Make Job Ticket")},
    "Make Job Ticket": {"main": link("Queue: Insert Job")},
    "Queue: Insert Job": {"main": link("Respond: 202 Got It")},
    "Respond: 202 Got It": {"main": link("Claim Job")},
    "Every 2 Minutes: Sweep Queue": {"main": link("Queue: Oldest Queued Job")},
    "Queue: Oldest Queued Job": {"main": link("Claim Job")},
    "Claim Job": {"main": link("Did We Win The Claim?")},
    "Did We Win The Claim?": {"main": link("Claude: Write Study Pack")},
    "Claude: Write Study Pack": {"main": [
        [{"node": "Extract Study Pack Text", "type": "main", "index": 0}],
        [{"node": "Queue: Mark Failed", "type": "main", "index": 0}]]},
    "Extract Study Pack Text": {"main": link("Queue: Mark Done")},
    "Webhook: Job Status": {"main": link("Queue: Read Job")},
    "Queue: Read Job": {"main": link("Shape Status")},
    "Shape Status": {"main": link("Respond: Status")},
}

wf = {"name": "TitanStudy - Async Study Pack Queue", "nodes": nodes, "connections": connections,
      "settings": {"executionOrder": "v1", "executionTimeout": 600}, "pinData": {}, "active": False}

out = pathlib.Path(__file__).resolve().parent.parent / "n8n" / "workflow.json"
out.write_text(json.dumps(wf, indent=2))
print("wrote", out, len(nodes), "nodes")
