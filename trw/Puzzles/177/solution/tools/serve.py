"""Serve the demo site (site/) on http://127.0.0.1:PORT with real 404s, plus a fake Claude endpoint
(/v1/messages) used by the e2e test to exercise the AI path without a real key."""
import http.server, json, sys, os, re, threading
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
LOG = []

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def do_OPTIONS(self):
        self.send_response(204); self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Access-Control-Allow-Headers', '*'); self.send_header('Access-Control-Allow-Methods', 'POST'); self.end_headers()
    def do_POST(self):
        if self.path != '/v1/messages': self.send_error(404); return
        body = json.loads(self.rfile.read(int(self.headers.get('content-length', 0))))
        LOG.append({'headers': dict(self.headers), 'body': body})
        if self.headers.get('x-api-key') != 'sk-ant-test':
            return self._json(401, {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}})
        issues = json.loads(body['messages'][0]['content'].split('ISSUES:\n', 1)[1])
        items = []
        for i in issues:
            rep = {'text': 'Claude: ' + (i.get('evidence', {}).get('text') or 'improved text')[:40], 'attr': 'Claude alt text for this image', 'heading': '2', 'style': '#3b2fc9',
                   'title': 'Digital Marketing Agency for UK SMEs | BrightGrowth', 'meta': 'BrightGrowth helps UK businesses grow with SEO, paid ads and conversion optimisation. Book a free strategy call.',
                   'insert-heading': 'What clients say', 'canonical': 'http://x/', 'attr-root': 'en'}.get(i['fix_kind'], '')
            items.append({'id': i['id'], 'why': f"[AI] Why {i['title']} matters on this page.", 'suggestion': f"[AI] Fix {i['title'].lower()}.", 'replacement': rep})
        out = {'id': 'msg_test', 'type': 'message', 'role': 'assistant', 'model': body['model'], 'stop_reason': 'end_turn', 'stop_details': None,
               'content': [{'type': 'text', 'text': json.dumps({'summary': '[AI] BrightGrowth has a strong offer but no H1 and weak CTAs.', 'items': items})}], 'usage': {'input_tokens': 1000, 'output_tokens': 500}}
        self._json(200, out)
    def do_GET(self):
        if self.path == '/__ai_log':
            return self._json(200, LOG)
        super().do_GET()
    def _json(self, code, obj):
        b = json.dumps(obj).encode(); self.send_response(code); self.send_header('content-type', 'application/json'); self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('content-length', str(len(b))); self.end_headers(); self.wfile.write(b)

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8177
    print(f'Demo site on http://127.0.0.1:{port}/', flush=True)
    http.server.ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
