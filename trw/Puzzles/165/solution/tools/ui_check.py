#!/usr/bin/env python3
"""Headless UI check for the AI Architecture Diagram Generator.
Needs: fake OpenAI on FAKE, server WITH key on BASE (OPENAI_BASE_URL=FAKE/v1), server WITHOUT key on BASE2.
Usage: PLAYWRIGHT_BROWSERS_PATH=... python3 tools/ui_check.py [base] [base_nokey] [fake] [shots]"""
import sys, re, json, os, urllib.request, tempfile
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8265'
BASE2 = sys.argv[2] if len(sys.argv) > 2 else 'http://localhost:8266'
FAKE = sys.argv[3] if len(sys.argv) > 3 else 'http://127.0.0.1:8799'
SHOTS = sys.argv[4] if len(sys.argv) > 4 else 'screenshots'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(SHOTS, exist_ok=True)
results, errors = [], []
def check(name, cond, detail=''):
    results.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + (f' - {detail}' if detail and not cond else ''), flush=True)
def fake(path, body=None):
    req = urllib.request.Request(FAKE + path, data=json.dumps(body or {}).encode(), method='POST', headers={'content-type': 'application/json'})
    return json.loads(urllib.request.urlopen(req).read())

DESC = 'An online marketplace where sellers list handmade products, buyers search the catalog, checkout with Stripe, track orders and get email notifications.'

with sync_playwright() as p:
    b = p.chromium.launch(args=['--disable-gpu'])
    def wait_js(pg, expr, ms=30000):
        for _ in range(ms // 100):
            try:
                if pg.evaluate(expr): return True
            except Exception: pass
            pg.wait_for_timeout(100)
        raise AssertionError('timeout waiting for: ' + expr)
    def newpage(ctx, w=1536, h=1024):
        pg = ctx.new_page(); pg.set_viewport_size({'width': w, 'height': h}); pg.set_default_timeout(60000)
        pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: m.type == 'error' and not re.search(r'status of (400|401|413|422|429)', m.text) and errors.append(m.text))
        return pg
    ev = lambda pg, js, *a: pg.evaluate(js, *a)
    nodes = lambda pg: ev(pg, "document.querySelectorAll('#stage g.node').length")
    status = lambda pg: ev(pg, "document.querySelector('#status em').textContent")
    def ready(pg): wait_js(pg, "document.querySelector('#status em').textContent === 'Ready' || document.querySelector('#status em').textContent === 'Saved'", 30000)
    def toasts(pg, cls): return ev(pg, f"document.querySelectorAll('.toast.{cls}').length")
    def generate(pg):
        n0, e0 = toasts(pg, 'ok'), toasts(pg, 'err')
        pg.click('#genBtn')
        wait_js(pg, f"document.querySelectorAll('.toast.ok').length > {n0} || document.querySelectorAll('.toast.err').length > {e0}", 40000)
        return toasts(pg, 'err') == e0
    def set_code(pg, code):
        ev(pg, "(c)=>{const t=document.querySelector('#code'); t.value=c; t.dispatchEvent(new Event('input'))}", code)
        pg.wait_for_timeout(500)

    # ---------------- server with key ----------------
    ctx = b.new_context(permissions=['clipboard-read', 'clipboard-write'], accept_downloads=True)
    pg = newpage(ctx)
    pg.goto(BASE + '/'); ready(pg)
    wait_js(pg, "document.querySelectorAll('#histList .hcard').length === 5")
    check('first visit: 5 example diagrams seeded in history', True)
    check('first example loaded + rendered', nodes(pg) > 8 and ev(pg, "document.querySelector('#desc').value.length > 20"), str(nodes(pg)))
    check('legend derived from classDefs', ev(pg, "document.querySelectorAll('#legend span').length") >= 5)
    wait_js(pg, "document.querySelectorAll('#histList img').length === 5", 40000)
    check('history thumbnails rendered for all examples', True)
    check('model defaults to OpenAI when the server has a key', ev(pg, "document.querySelector('#model').value") == 'gpt-4.1-mini')
    pg.screenshot(path=f'{SHOTS}/01-dashboard.png')

    # form
    pg.fill('#desc', DESC)
    check('character counter', ev(pg, "document.querySelector('#descCount').textContent") == f'{len(DESC)}/1000')
    pg.click('[data-style="event-driven"]')
    check('style card radio', ev(pg, "document.querySelector('[data-style=\"event-driven\"]').getAttribute('aria-checked')") == 'true' and ev(pg, "document.querySelectorAll('.style-card[aria-checked=\"true\"]').length") == 1)
    pg.select_option('#st_cache', 'Apache Kafka'); pg.select_option('#st_database', 'MongoDB')
    check('stack icon follows the selection', ev(pg, "document.querySelector('#ic_cache').textContent") == 'Kf')

    # generate via OpenAI (fake)
    fake('/__reset')
    ok = generate(pg); ready(pg)
    calls = json.loads(urllib.request.urlopen(FAKE + '/__calls').read())
    check('generate via OpenAI succeeds', ok and len(calls) == 1)
    check('request carries style + stack + brief', calls and calls[0]['parsed']['style'] == 'event-driven' and calls[0]['parsed']['stack']['cache'] == 'Apache Kafka' and calls[0]['parsed']['stack']['database'] == 'MongoDB' and calls[0]['parsed']['description'] == DESC, json.dumps(calls[0]['parsed'] if calls else {})[:300])
    code = ev(pg, "document.querySelector('#code').value")
    check('Mermaid code shown in the editor', code.startswith('%% ') and 'flowchart TD' in code and 'Kafka' in code and 'MongoDB' in code)
    n_parsed = ev(pg, "window.ARCH.parseMermaid(document.querySelector('#code').value).nodes.length")
    check('diagram rendered from the code (node count matches)', nodes(pg) == n_parsed and n_parsed > 6, f'{nodes(pg)} vs {n_parsed}')
    check('stage list was streamed', ev(pg, "document.querySelectorAll('#stages li').length") >= 3)
    check('saved as newest history entry + active', ev(pg, "document.querySelectorAll('#histList .hcard').length") == 6 and ev(pg, "document.querySelector('#histList .hcard').classList.contains('active')"))
    pg.screenshot(path=f'{SHOTS}/02-generated-event-driven.png')

    # notes
    pg.click('#tabNotes')
    check('notes tab: summary, components, decisions', ev(pg, "(()=>{const t=document.querySelector('#paneNotes').textContent; return /fake OpenAI/.test(t) && /Architecture decisions/.test(t) && document.querySelectorAll('#paneNotes tr.jump').length > 6})()"))
    pg.screenshot(path=f'{SHOTS}/03-notes.png')
    pg.click('#tabCode')

    # live edit -> preview sync
    before = nodes(pg)
    set_code(pg, code.replace('  %% Connections', '    fraud_service("Fraud Service<br/>(Node.js)")\n  %% Connections\n  api_gateway --> fraud_service'))
    wait_js(pg, f"document.querySelectorAll('#stage g.node').length === {before + 1}", 15000)
    check('editing code re-renders the preview live', True)
    pg.click('#tabNotes')
    check('notes follow edited code ("added in code")', ev(pg, "document.querySelector('#paneNotes').textContent.includes('added in code')"))
    pg.click('#tabCode')

    # syntax error
    good = ev(pg, "document.querySelector('#code').value")
    set_code(pg, good + '  web_app -->\n')
    wait_js(pg, "document.querySelector('#status').classList.contains('err')", 15000)
    bad_line = good.count('\n') + 1
    check('syntax error: status + gutter line + banner, last render kept (stale)', ev(pg, "!document.querySelector('#pvErr').hidden && document.querySelector('#stage').classList.contains('stale') && document.querySelectorAll('#stage g.node').length > 0") and ev(pg, "document.querySelector('#gutter .err') && +document.querySelector('#gutter .err').textContent") == bad_line, str(ev(pg, "document.querySelector('#gutter .err') && document.querySelector('#gutter .err').textContent")) + ' vs ' + str(bad_line))
    check('syntax error detail shown under the editor', ev(pg, "!document.querySelector('#codeErr').hidden && /Line \\d+/.test(document.querySelector('#codeErr').textContent)"))
    pg.screenshot(path=f'{SHOTS}/04-syntax-error.png')
    set_code(pg, good); ready(pg)
    check('fixing the code clears the error', ev(pg, "document.querySelector('#pvErr').hidden && !document.querySelector('#stage').classList.contains('stale')"))

    # node -> code line, caret -> node
    target = ev(pg, "document.querySelector('#stage g.node[data-nid=\"event_bus\"]') ? 'event_bus' : document.querySelectorAll('#stage g.node')[2].dataset.nid")
    ev(pg, f"document.querySelector('#stage g.node[data-nid=\"{target}\"]').dispatchEvent(new MouseEvent('click', {{bubbles: true}}))")
    pg.wait_for_timeout(300)
    sel = ev(pg, "(()=>{const t=document.querySelector('#code'); return t.value.slice(t.selectionStart, t.selectionEnd)})()")
    check('clicking a diagram node selects its definition line in the code', re.match(r'^\s*' + re.escape(target) + r'[\[\(\{]', sel or '') is not None, repr(sel))
    check('clicked node highlighted + line flashed', ev(pg, f"document.querySelector('#stage g.node[data-nid=\"{target}\"]').classList.contains('sync-hl') && !!document.querySelector('#hl .flash')"))
    line = ev(pg, "document.querySelector('#code').value.split('\\n').findIndex(l => /^\\s*\\w+ -->\\|HTTPS\\| api_gateway/.test(l))")
    ev(pg, "(ln)=>{const t=document.querySelector('#code'); const lines=t.value.split('\\n'); let pos=0; for(let i=0;i<ln;i++) pos+=lines[i].length+1; t.focus(); t.setSelectionRange(pos+3,pos+3); t.dispatchEvent(new Event('keyup'))}", line)
    pg.wait_for_timeout(200)
    hl = ev(pg, "[...document.querySelectorAll('#stage g.node.sync-hl')].map(g=>g.dataset.nid).sort()")
    check('caret on an edge line highlights both nodes', 'api_gateway' in hl and len(hl) == 2, str(hl))
    check('status bar shows Ln/Col', ev(pg, "document.querySelector('#cursorPos').textContent") == f'Ln {line + 1}, Col 4')
    pg.keyboard.press('Tab'); pg.wait_for_timeout(100)
    check('Tab in the editor inserts 2 spaces', ev(pg, "(()=>{const t=document.querySelector('#code'); return t.value.slice(t.selectionStart-5, t.selectionStart)})()").endswith('  '))
    set_code(pg, good); ready(pg)

    # refine via OpenAI
    n_hist = ev(pg, "document.querySelectorAll('#histList .hcard').length")
    pg.fill('#refine', 'Add a CDN in front of the web app')
    n0 = toasts(pg, 'ok'); pg.click('#refineBtn')
    wait_js(pg, f"document.querySelectorAll('.toast.ok').length > {n0} || document.querySelector('.toast.err')", 30000); ready(pg)
    calls = json.loads(urllib.request.urlopen(FAKE + '/__calls').read())
    check('refine sends the edited code model + request', 'fraud_service' in calls[-1]['user'] and calls[-1]['parsed']['refine'] == 'Add a CDN in front of the web app')
    check('refined diagram has the CDN and keeps manual edits', ev(pg, "!!document.querySelector('#stage g.node[data-nid=\"cdn\"]') && !!document.querySelector('#stage g.node[data-nid=\"fraud_service\"]')"))
    check('refine updates the same history entry', ev(pg, "document.querySelectorAll('#histList .hcard').length") == n_hist)
    pg.screenshot(path=f'{SHOTS}/05-refined.png')

    # repair round surfaced
    fake('/__fault', {'mode': 'bad_model', 'count': 1})
    pg.click('[data-style="microservices"]'); pg.select_option('#st_database', 'PostgreSQL')
    generate(pg); ready(pg)
    pg.click('#tabNotes')
    check('architecture review repair round reported in notes', ev(pg, "document.querySelector('#paneNotes').textContent.includes('revised once after the architecture review')"))
    pg.click('#tabCode')
    # OpenAI failure keeps the current diagram
    cur = ev(pg, "document.querySelector('#code').value")
    fake('/__fault', {'mode': 'http_500', 'count': 5})
    ok = generate(pg)
    check('OpenAI outage: error toast, busy cleared, diagram intact', (not ok) and ev(pg, "document.querySelector('#busy').hidden && !document.querySelector('#genBtn').disabled") and ev(pg, "document.querySelector('#code').value") == cur)
    fake('/__reset')

    # preview tools
    z0 = ev(pg, "document.querySelector('#zoomPct').textContent")
    pg.click('#zoomIn'); z1 = ev(pg, "document.querySelector('#zoomPct').textContent")
    pg.click('#fitBtn'); z2 = ev(pg, "document.querySelector('#zoomPct').textContent")
    check('zoom in / fit', int(z1[:-1]) > int(z0[:-1]) and z2 == z0, f'{z0} {z1} {z2}')
    box = pg.locator('#canvas').bounding_box()
    t0 = ev(pg, "document.querySelector('#stage').style.transform")
    pg.mouse.move(box['x'] + 30, box['y'] + 30); pg.mouse.down(); pg.mouse.move(box['x'] + 130, box['y'] + 90, steps=5); pg.mouse.up()
    check('drag pans the canvas', ev(pg, "document.querySelector('#stage').style.transform") != t0)
    pg.click('#themeBtn'); pg.wait_for_timeout(1500); ready(pg)
    check('light diagram theme re-renders', ev(pg, "document.querySelector('#canvas').classList.contains('light') && document.querySelectorAll('#stage g.node').length > 5"))
    pg.screenshot(path=f'{SHOTS}/06-light-theme.png')
    pg.click('#themeBtn'); pg.wait_for_timeout(1200); ready(pg)
    pg.click('#fsBtn'); pg.wait_for_timeout(600)
    check('fullscreen preview', ev(pg, "!!document.fullscreenElement || document.querySelector('#previewCard').classList.contains('fs')"))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    ev(pg, "document.fullscreenElement && document.exitFullscreen()"); pg.wait_for_timeout(300)

    # copy
    code = ev(pg, "document.querySelector('#code').value")
    pg.click('#copyBtn'); pg.click('[data-copy="code"]'); pg.wait_for_timeout(300)
    check('Copy -> Mermaid code to clipboard', ev(pg, "navigator.clipboard.readText()") == code)
    pg.click('#copyBtn'); pg.click('[data-copy="markdown"]'); pg.wait_for_timeout(300)
    check('Copy -> markdown block', ev(pg, "navigator.clipboard.readText()").startswith('```mermaid\n'))
    n0 = toasts(pg, 'ok'); pg.click('#copyBtn'); pg.click('[data-copy="png"]')
    wait_js(pg, f"document.querySelectorAll('.toast.ok').length > {n0} || document.querySelector('.toast.warn')", 20000)
    check('Copy -> PNG image to clipboard', ev(pg, "navigator.clipboard.read().then(items => items.some(i => i.types.includes('image/png')))"))

    # downloads
    def dl(kind):
        pg.click('#downloadBtn')
        with pg.expect_download() as d: pg.click(f'[data-dl="{kind}"]')
        path = d.value.path(); return d.value.suggested_filename, open(path, 'rb').read()
    fn, data = dl('png'); check('Download PNG (valid, 2x)', fn.endswith('.png') and data[:8] == b'\x89PNG\r\n\x1a\n' and int.from_bytes(data[16:20], 'big') > 1000, f'{fn} {len(data)}')
    fn, data = dl('svg'); check('Download SVG', fn.endswith('.svg') and b'<svg' in data and b'flowchart' in data)
    fn, data = dl('mmd'); check('Download .mmd = editor code', data.decode() == code)
    fn, data = dl('md'); check('Download .md with code + components table', data.decode().count('```mermaid') == 1 and '| Component |' in data.decode())

    # persistence + history management
    cur_id = ev(pg, "window.__aadg.st.id")
    pg.reload(); ready(pg)
    check('reload restores the current diagram from localStorage', ev(pg, "window.__aadg.st.id") == cur_id and ev(pg, "document.querySelector('#code').value") == code and nodes(pg) > 5)
    title2 = ev(pg, "document.querySelectorAll('#histList .hcard')[2].querySelector('b').textContent")
    pg.locator('#histList .hcard').nth(2).click(); ready(pg)
    check('clicking a history card loads that diagram + its form', ev(pg, "document.querySelector('#histList .hcard.active b').textContent") == title2 and ev(pg, "document.querySelector('#desc').value.length > 10"))
    n = ev(pg, "document.querySelectorAll('#histList .hcard').length")
    pg.locator('#histList .hcard').nth(1).hover(); pg.locator('#histList .hcard').nth(1).locator('[data-act="del"]').click()
    check('delete history entry', ev(pg, "document.querySelectorAll('#histList .hcard').length") == n - 1)
    pg.locator('.toast button', has_text='Undo').last.click()
    check('undo delete', ev(pg, "document.querySelectorAll('#histList .hcard').length") == n)
    pg.locator('#histList .hcard').nth(0).hover(); pg.locator('#histList .hcard').nth(0).locator('[data-act="rename"]').click()
    pg.fill('#renameInput', 'Renamed Marketplace'); pg.click('#renameSave')
    check('rename entry', ev(pg, "document.querySelector('#histList .hcard b').textContent") == 'Renamed Marketplace' and 'Renamed Marketplace' in json.dumps(ev(pg, "localStorage.getItem('aadg.history.v1')")))
    pg.click('#viewAllBtn')
    check('View all modal lists every diagram', ev(pg, "document.querySelectorAll('#allGrid .hcard').length") == n)
    pg.fill('#histSearch', 'Renamed'); pg.wait_for_timeout(100)
    check('search filters', ev(pg, "document.querySelectorAll('#allGrid .hcard').length") == 1)
    pg.fill('#histSearch', ''); pg.select_option('#histStyle', 'serverless')
    check('style filter', ev(pg, "[...document.querySelectorAll('#allGrid .hmeta span:first-of-type')].every(s => s.textContent.startsWith('Serverless'))") and ev(pg, "document.querySelectorAll('#allGrid .hcard').length") >= 1)
    pg.select_option('#histStyle', '')
    with pg.expect_download() as d: pg.click('#exportHist')
    exported = json.loads(open(d.value.path()).read())
    check('export history JSON', len(exported['diagrams']) == n)
    pg.click('#clearHist')
    check('clear all', ev(pg, "document.querySelectorAll('#allGrid .hcard').length") == 0)
    tmp = os.path.join(tempfile.mkdtemp(), 'h.json'); open(tmp, 'w').write(json.dumps(exported))
    pg.set_input_files('#importHist', tmp); pg.wait_for_timeout(800)
    check('import history JSON', ev(pg, "document.querySelectorAll('#allGrid .hcard').length") == n)
    pg.screenshot(path=f'{SHOTS}/07-all-diagrams.png')
    pg.keyboard.press('Escape')
    pg.click('#newBtn'); pg.wait_for_timeout(500)
    check('New Diagram clears editor + preview, keeps history', ev(pg, "document.querySelector('#code').value === '' && !document.querySelector('#empty').hidden && document.querySelector('#desc').value === ''") and ev(pg, "document.querySelectorAll('#histList .hcard').length") == min(n, 12))
    pg.fill('#desc', 'short'); generate(pg)
    check('validation error shown for a too-short description', ev(pg, "document.querySelector('#descErr').textContent.length > 5"))
    pg.fill('#desc', DESC); pg.focus('#desc'); n0 = toasts(pg, 'ok'); pg.keyboard.press('Control+Enter')
    wait_js(pg, f"document.querySelectorAll('.toast.ok').length > {n0}", 30000)
    check('Ctrl+Enter generates', nodes(pg) > 5 or (ready(pg) or nodes(pg) > 5))
    # hand-written mermaid from scratch
    pg.click('#newBtn'); set_code(pg, 'flowchart LR\n  user((User)) --> app[App] --> db[(DB)]\n'); ready(pg)
    pg.wait_for_timeout(1500)
    check('typing Mermaid from scratch renders + autosaves', nodes(pg) == 3 and ev(pg, "!!window.__aadg.st.id"))
    ctx.close()

    # ---------------- server without key ----------------
    ctx = b.new_context()
    pg = newpage(ctx)
    pg.goto(BASE2 + '/'); ready(pg)
    check('no server key: model defaults to offline architect', ev(pg, "document.querySelector('#model').value") == 'offline')
    pg.fill('#desc', DESC); pg.click('[data-style="serverless"]')
    ok = generate(pg); ready(pg)
    check('offline architect generates a serverless diagram', ok and ev(pg, "document.querySelector('#code').value.includes('Function')") and nodes(pg) > 6)
    pg.fill('#refine', 'add a search index'); n0 = toasts(pg, 'ok'); pg.click('#refineBtn')
    wait_js(pg, f"document.querySelectorAll('.toast.ok').length > {n0}", 20000); ready(pg)
    check('offline refine adds a search index', ev(pg, "!!document.querySelector('#stage g.node[data-nid=\"search_index\"]')"))
    ev(pg, "document.querySelector('#adv').open = true"); pg.select_option('#model', 'gpt-4.1')
    ok = generate(pg)
    check('OpenAI model without any key -> clear error', (not ok) and ev(pg, "[...document.querySelectorAll('.toast.err')].some(t => /No OpenAI API key/.test(t.textContent))"))
    pg.click('#settingsBtn'); pg.fill('#userKey', 'sk-user-abcdefghijklmnop'); pg.click('#saveKey')
    check('user key saved in sessionStorage only', ev(pg, "sessionStorage.getItem('aadg.key')") == 'sk-user-abcdefghijklmnop' and 'sk-user' not in (ev(pg, "JSON.stringify(localStorage)") or ''))
    check('models usable after adding a key', ev(pg, "document.querySelector('#model').value") == 'gpt-4.1-mini' and not ev(pg, "document.querySelector('#model option[value=\"gpt-4.1\"]').dataset.nokey"))
    fake('/__reset'); ok = generate(pg); ready(pg)
    calls = json.loads(urllib.request.urlopen(FAKE + '/__calls').read())
    check('user key forwarded to OpenAI via the server', ok and calls and calls[-1]['auth'] == 'Bearer sk-us')
    ctx.close()

    # ---------------- mobile ----------------
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    pg = newpage(ctx, 390, 844)
    pg.goto(BASE2 + '/'); ready(pg)
    check('mobile: no horizontal overflow', ev(pg, "document.documentElement.scrollWidth") <= 390, str(ev(pg, "document.documentElement.scrollWidth")))
    check('mobile: diagram rendered', nodes(pg) > 5)
    pg.screenshot(path=f'{SHOTS}/08-mobile.png', full_page=True)
    ctx.close()

    # ---------------- file:// ----------------
    ctx = b.new_context()
    pg = newpage(ctx)
    pg.goto('file://' + os.path.join(ROOT, 'public', 'index.html')); ready(pg)
    check('file:// mode: renders the seeded example', nodes(pg) > 5)
    pg.fill('#desc', DESC); pg.click('[data-style="mvc"]')
    ok = generate(pg); ready(pg)
    check('file:// mode: offline architect in the browser (MVC)', ok and ev(pg, "document.querySelector('#code').value.includes('Controller')") and nodes(pg) > 6)
    ctx.close()
    b.close()

errs = [e for e in errors if 'favicon' not in e]
check('no JS errors', not errs, ' | '.join(errs[:5]))
passed = sum(1 for _, ok in results if ok)
print(f'\n{passed}/{len(results)} passed')
sys.exit(0 if passed == len(results) else 1)
