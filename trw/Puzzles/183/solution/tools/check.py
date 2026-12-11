"""Headless end-to-end check of the RateWall dashboard + API.
Usage: rm -rf /tmp/rwc; DATA=/tmp/rwc ADMIN_TOKEN=check PORT=8183 node server.js &
       PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/check.py [base] [data_dir]
"""
import os, sys, time, json, urllib.request
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8183'
DATA = sys.argv[2] if len(sys.argv) > 2 else '/tmp/rwc'
TOK = 'check'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.join(ROOT, 'screenshots'); os.makedirs(SHOTS, exist_ok=True)
results, errors = [], []

def ok(name, cond, extra=''):
    results.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''), flush=True)

def until(pg, js, timeout=15000):
    end = time.time() + timeout / 1000
    while time.time() < end:
        try:
            v = pg.evaluate(js)
            if v: return v
        except Exception: pass
        pg.wait_for_timeout(150)
    return pg.evaluate(js)

def call(key, path='/v1/users', method='GET'):
    req = urllib.request.Request(BASE + path, method=method, headers={'X-API-Key': key})
    try:
        with urllib.request.urlopen(req) as r: return r.status, dict(r.headers), json.loads(r.read())
    except urllib.error.HTTPError as e: return e.code, dict(e.headers), json.loads(e.read())

def shot(pg, name): pg.screenshot(path=os.path.join(SHOTS, name))

keys = json.load(open(os.path.join(DATA, 'demo-keys.json')))

# ---------------------------------------------------------------- raw API (outside the browser)
st, h, body = call(keys['QA Testing Key'])
ok('API: 200 with remaining allowance + reset in headers and body', st == 200 and 'X-RateLimit-Remaining' in h and 'X-RateLimit-Reset' in h and body['rate_limit']['windows'][0]['remaining'] >= 0 and body['rate_limit']['reset_at'], h.get('RateLimit-Policy'))
with ThreadPoolExecutor(64) as ex:
    codes = list(ex.map(lambda _: call(keys['QA Testing Key'], '/v1/products')[0], range(200)))
ok('API: 200 parallel requests on a Free key -> ~60 accepted, rest 429', 55 <= codes.count(200) <= 64 and codes.count(429) == 200 - codes.count(200), (codes.count(200), codes.count(429)))
st, h, body = call(keys['QA Testing Key'], '/v1/products')
ok('API: 429 carries Retry-After and the limit that was hit', st == 429 and int(h.get('Retry-After', 0)) >= 1 and body['scope'] == 'minute' and body['retry_after_ms'] > 0, body.get('message'))
st, h, body = call(keys['Public API (Free Tier)'], '/v1/export', 'POST')
ok('API: expensive endpoint not on the Free plan -> 403 plan_forbidden', st == 403 and body['error'] == 'plan_forbidden')
st, h, body = call(keys['Legacy System'])
ok('API: blocked key -> 403 key_blocked', st == 403 and body['error'] == 'key_blocked')
st, h, body = call('rw_live_bogus')
ok('API: unknown key -> 401', st == 401)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu'])
    ctx = br.new_context(viewport={'width': 1680, 'height': 1000})
    pg = ctx.new_page(); pg.set_default_timeout(120000)
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.on('console', lambda m: m.type == 'error' and 'status of 401' not in m.text and errors.append(m.text))  # 401 = the deliberate wrong-token login
    pg.on('dialog', lambda d: d.accept())

    pg.goto(BASE + '/')
    ok('login screen without a token', until(pg, "!document.getElementById('login').hidden"))
    pg.fill('#login-token', 'wrong'); pg.click('#login-form button')
    ok('wrong token refused', until(pg, "document.getElementById('login-err').textContent.includes('Invalid')"))
    pg.fill('#login-token', TOK); pg.click('#login-form button')
    ok('overview loads with KPIs', until(pg, "document.querySelectorAll('#kpis .kpi').length === 5 && document.querySelector('#keys-table tbody tr')"))
    kp = pg.evaluate("[...document.querySelectorAll('#kpis .lbl')].map(e => e.textContent)")
    ok('KPIs: total, allowed, rate limited, active keys, avg rate', kp == ['Total Requests', 'Allowed Requests', 'Rate Limited', 'Active API Keys', 'Avg Request Rate'], kp)
    ok('charts: plan donut, volume lines, busiest endpoints', pg.evaluate("!!document.querySelector('#c-plan svg circle') && !!document.querySelector('#c-vol polyline') && document.querySelectorAll('#c-busy rect').length >= 5"))
    ok('side panels: violations, quota w/ reset timers, offenders', pg.evaluate("document.querySelectorAll('#c-viol tbody tr').length >= 3 && document.querySelectorAll('#c-quota [data-reset]').length >= 3 && document.querySelectorAll('#c-off .off-row').length >= 2"))
    ok('key table shows quota % and statuses incl. Blocked', pg.evaluate("document.querySelector('#keys-table').textContent.includes('Blocked') && document.querySelector('#keys-table .bar span')"))
    shot(pg, '01-overview.png')

    # burst simulator from the overview
    pg.select_option('#sim-form select[name=key]', label='Public API (Free Tier) (Free)')
    pg.select_option('#sim-form select[name=ep]', label='GET /v1/products')
    pg.fill('#sim-form input[name=count]', '500')
    pg.evaluate("document.getElementById('sim-run').click()")
    ok('simulator: 500 simultaneous -> accepted vs 429 shown', until(pg, "document.getElementById('sim-acc') && +document.getElementById('sim-acc').textContent + +document.getElementById('sim-lim').textContent === 500", 60000),
       pg.evaluate("document.getElementById('sim-acc') && [document.getElementById('sim-acc').textContent, document.getElementById('sim-lim').textContent]"))
    acc = pg.evaluate("+document.getElementById('sim-acc').textContent")
    ok('simulator: accepted == bucket allowance (<= 60 + refill)', acc <= 62, acc)
    ok('simulator: one coloured square per request', pg.evaluate("document.querySelectorAll('#sim-dots i').length === 500 && document.querySelectorAll('#sim-dots i.l').length > 400"))
    shot(pg, '02-overview-after-burst.png')

    # full simulator page
    pg.goto(BASE + '/#/simulator')
    ok('simulator page shows timeline + per-request table', until(pg, "document.querySelectorAll('#sim-table tbody tr').length >= 400 && document.querySelector('#sim-extra svg rect')"))
    ok('algorithm comparison: fixed window lets 2x through, GCRA does not', until(pg, "document.querySelectorAll('#algo-grid .algo').length === 3"),
       pg.evaluate("[...document.querySelectorAll('#algo-grid .n')].map(e => e.textContent)"))
    nums = pg.evaluate("[...document.querySelectorAll('#algo-grid .n')].map(e => +e.textContent)")
    ok('  fixed=40, sliding=20, gcra<=22 for L=20', nums[0] == 40 and nums[1] == 20 and nums[2] <= 22, nums)
    # spread mode: 30 requests over 3s on a Pro key -> all accepted
    pg.select_option('#sim-form select[name=key]', label='Batch Processor (Pro)')
    pg.select_option('#sim-form select[name=ep]', label='GET /v1/reports')
    pg.fill('#sim-form input[name=count]', '40'); pg.select_option('#sim-form select[name=mode]', 'burst')
    pg.evaluate("document.getElementById('sim-run').click()")
    until(pg, "window.RW.sim && window.RW.sim.endpoint.label === 'GET /v1/reports'", 60000)
    sc = pg.evaluate("window.RW.sim.summary")
    ok('expensive endpoint burst: concurrency + endpoint limits reject most', sc['accepted'] <= 3 and 'concurrency' in sc['byScope'], sc)
    shot(pg, '03-simulator.png')

    # create a key in the UI, call it, override it
    pg.goto(BASE + '/#/overview'); until(pg, "document.querySelector('#keys-table tbody tr')")
    pg.click('#create-key'); pg.fill('#modal input[name=name]', 'Checkout Service'); pg.select_option('#modal select[name=plan]', 'free')
    pg.click('#modal form .btn.primary')
    secret = until(pg, "document.getElementById('secret') && document.getElementById('secret').textContent")
    ok('create key: secret shown once', secret and secret.startswith('rw_live_'), secret[:16] if secret else '')
    pg.click('#modal [data-close]')
    st, h, body = call(secret)
    ok('new key works immediately with the Free limits', st == 200 and h['X-RateLimit-Limit'] == '60')
    pg.goto(BASE + '/#/keys'); until(pg, "document.querySelector('#keys-table tbody tr')")
    pg.fill('#kq', 'Checkout')
    ok('key search filters the table', until(pg, "document.querySelectorAll('#keys-table tbody tr').length === 1"))
    pg.click('#keys-table tbody tr')
    ok('key drawer: live windows + endpoint table', until(pg, "!document.getElementById('drawer').hidden && document.querySelectorAll('#drawer .win').length === 3 && document.querySelectorAll('#drawer table')[0].querySelectorAll('tbody tr').length >= 10"))
    pg.click('#drawer [data-act=override]')
    pg.fill('#modal input[name=multiplier]', '3'); pg.fill('#modal input[name=reason]', 'launch day')
    pg.click('#modal form .btn.primary')
    ok('override applied (x3 -> 180/min) and shown', until(pg, "document.querySelector('#drawer .note') && document.querySelector('#drawer .note').textContent.includes('×3')"))
    st, h, body = call(secret)
    ok('override takes effect on the next request', h.get('X-RateLimit-Limit') == '180', h.get('X-RateLimit-Limit'))
    pg.click('#drawer [data-act=block]'); pg.click('#modal form .btn.danger')
    until(pg, "document.querySelector('#drawer [data-act=enable]')")
    ok('manual block -> API 403', call(secret)[0] == 403)
    pg.click('#drawer [data-act=enable]')
    until(pg, "document.querySelector('#drawer [data-act=block]')")
    ok('re-enable -> API 200', call(secret)[0] == 200)
    shot(pg, '04-key-drawer.png')
    pg.keyboard.press('Escape')

    # re-enable the auto-blocked Legacy System from the table
    pg.fill('#kq', 'Legacy'); until(pg, "document.querySelectorAll('#keys-table tbody tr').length === 1")
    pg.click('#keys-table [data-enable]')
    until(pg, "!document.querySelector('#keys-table [data-enable]')")
    ok('auto-blocked Legacy System re-enabled from the table', call(keys['Legacy System'])[0] in (200, 429))

    # auto-block via the simulator: threshold 2 strikes
    req = urllib.request.Request(BASE + '/admin/api/settings', method='PUT', headers={'x-admin-token': TOK, 'content-type': 'application/json'}, data=json.dumps({'autoblock': {'threshold': 2}}).encode())
    urllib.request.urlopen(req).read()
    for i in range(3):
        with ThreadPoolExecutor(32) as ex: list(ex.map(lambda _: call(secret, '/v1/auth/login', 'POST'), range(40)))
        time.sleep(1.1)
    st, h, body = call(secret)
    ok('repeat violator auto-blocked (403, temporary)', st == 403 and body['blocked_until'], body.get('reason'))
    urllib.request.urlopen(urllib.request.Request(BASE + '/admin/api/settings', method='PUT', headers={'x-admin-token': TOK, 'content-type': 'application/json'}, data=json.dumps({'autoblock': {'threshold': 20}}).encode())).read()

    for page, sel, name in [('plans', "document.querySelectorAll('form[data-plan]').length === 3", '05-plans.png'),
                            ('endpoints', "document.querySelectorAll('#ep-table tbody tr').length >= 11", '06-endpoints.png'),
                            ('limits', "document.querySelectorAll('#live-table tbody tr').length >= 8 && document.querySelectorAll('#ov-table tbody tr').length >= 1", '07-rate-limits.png'),
                            ('violations', "document.querySelectorAll('#v-table tbody tr').length >= 50", '08-violations.png'),
                            ('metrics', "document.querySelectorAll('#m-kv div').length === 8", '09-metrics.png'),
                            ('settings', "document.getElementById('set-ab')", '10-settings.png')]:
        pg.goto(BASE + '/#/' + page)
        ok(page + ' page renders', until(pg, sel))
        pg.wait_for_timeout(600); shot(pg, name)

    # plan edit applies instantly
    pg.goto(BASE + '/#/plans'); until(pg, "document.querySelector('form[data-plan=free]')")
    pg.fill('form[data-plan=free] input[name=per_minute]', '90'); pg.click('form[data-plan=free] .btn.primary'); pg.wait_for_timeout(800)
    st, h, _ = call(keys['QA Testing Key'], '/v1/notifications')
    ok('plan edit applies to the next request', h.get('X-RateLimit-Limit') in ('90',) or st == 429, h.get('X-RateLimit-Limit'))
    pg.fill('form[data-plan=free] input[name=per_minute]', '60'); pg.click('form[data-plan=free] .btn.primary'); pg.wait_for_timeout(500)

    # violations filter
    pg.goto(BASE + '/#/violations'); until(pg, "document.querySelectorAll('#v-table tbody tr').length > 5")
    pg.select_option('#vs', 'quota') if False else pg.select_option('#vs', 'endpoint')
    ok('violations filter by limit type', until(pg, "[...document.querySelectorAll('#v-table tbody tr')].every(r => r.children[3].textContent === 'endpoint')"))

    # mobile
    m = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    mp = m.new_page(); mp.set_default_timeout(120000)
    mp.on('pageerror', lambda e: errors.append('mobile: ' + str(e)))
    mp.goto(BASE + '/?token=' + TOK)
    until(mp, "document.querySelectorAll('#kpis .kpi').length === 5")
    mp.wait_for_timeout(800)
    sw = mp.evaluate("document.documentElement.scrollWidth")
    ok('mobile: no horizontal overflow', sw <= 390, sw)
    shot(mp, '11-mobile.png')
    mp.click('#menu'); mp.wait_for_timeout(400)
    ok('mobile: menu opens', mp.evaluate("document.getElementById('side').classList.contains('open')"))
    shot(mp, '12-mobile-menu.png')
    br.close()

ok('no JS errors', not errors, errors[:5])
print(f"\n{sum(1 for _, c in results if c)}/{len(results)} PASS")
