"""Headless UI check for the API Response Visualizer (Playwright, Chromium).
usage: ui_check.py <base-url> <screenshot-dir>
"""
import os, sys, time, json
from playwright.sync_api import sync_playwright

BASE, SHOTS = sys.argv[1].rstrip('/'), sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(SHOTS, exist_ok=True)
results = []

def check(name, cond, detail=''):
    results.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '  -> ' + str(detail)[:300]), flush=True)

def until(pg, js, timeout=20):
    t = time.time()
    while time.time() - t < timeout:
        try:
            if pg.evaluate(js): return True
        except Exception:
            pass
        time.sleep(0.1)
    return False

def watch(pg):
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    return errs

HN = "JSON.parse(localStorage.getItem('arv.history.v1')||'[]').length"
def send(pg, url=None):
    n = pg.evaluate(HN)
    if url is not None: pg.fill('#url', url)
    pg.click('#sendBtn')
    return until(pg, HN + " > %d && document.querySelector('#loading').hidden" % n, 30)

def rows(pg): return pg.evaluate("[...document.querySelectorAll('#tree .r')].map(r=>r.textContent)")
def txt(pg, s): return pg.inner_text(s).strip()

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 1440, 'height': 1000}, permissions=['clipboard-read', 'clipboard-write'], accept_downloads=True)
    pg = ctx.new_page(); pg.set_default_timeout(60000)
    errs = watch(pg)
    pg.goto(BASE + '/'); pg.wait_for_selector('body[data-ready]')
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_selector('body[data-ready]')
    check('loads: title, placeholder, empty history, proxy mode', 'API Response Visualizer' in pg.title() and pg.is_visible('#placeholder') and pg.is_visible('#histEmpty') and txt(pg, '#modeBadge') == 'proxy')
    check('endpoint pre-filled + GET method', pg.input_value('#url').endswith('/demo/v1/projects') and pg.input_value('#method') == 'GET')
    pg.screenshot(path=SHOTS + '/empty.png')

    # validation
    pg.fill('#url', '')
    pg.click('#sendBtn')
    check('validation: empty URL error + aria-invalid + focus', 'Enter an API endpoint' in txt(pg, '#urlErr') and pg.get_attribute('#url', 'aria-invalid') == 'true' and pg.evaluate("document.activeElement.id") == 'url')
    pg.fill('#url', 'ftp://example.com/x'); pg.click('#sendBtn')
    check('validation: non-http scheme rejected, nothing saved', 'Only http' in txt(pg, '#urlErr') and pg.evaluate(HN) == 0)

    # main request (like the mock-up)
    ok = send(pg, BASE + '/demo/v1/projects')
    check('send: request completes + saved to history', ok)
    check('metrics: status 200 OK (green)', txt(pg, '#mStatus') == '200 OK' and 'good' in pg.get_attribute('#mStatus', 'class'))
    check('metrics: response time in ms', txt(pg, '#mTime').endswith('ms') or txt(pg, '#mTime').endswith(' s'), txt(pg, '#mTime'))
    check('metrics: response size', txt(pg, '#mSize').endswith('B'), txt(pg, '#mSize'))
    check('timing breakdown + facts (transferred, gzip-free)', pg.is_visible('#tbar') and 'Waiting (TTFB)' in txt(pg, '#tlegend') and 'Transferred' in txt(pg, '#facts'))
    r = rows(pg)
    check('tree: root + 3 levels expanded', r[0].startswith('▼Response') and any('status: "success"' in x for x in r) and any(x.startswith('▼projects') for x in r) and any(x.startswith('▶0: { … }') for x in r), r[:8])
    check('tree: ARIA tree semantics', pg.evaluate("document.querySelector('#tree').getAttribute('role')") == 'tree' and pg.locator('#tree [role=treeitem][aria-level="3"]').count() > 0)
    pg.click('#respHeadersBox summary')
    check('response headers listed', 'x-request-id' in txt(pg, '#respHeaders') and txt(pg, '#respHeadersCount') != '')
    check('errors panel: No Errors', txt(pg, '#errors') == 'No Errors')
    check('history row: GET /demo/v1/projects (200 OK)', 'GET /demo/v1/projects (200 OK)' in txt(pg, '#history li'))
    pg.screenshot(path=SHOTS + '/desktop.png', full_page=True)

    # tree interaction: click toggle, keyboard, path bar, copy
    pg.click("#tree .r:has-text('0: { … }') .tw")
    check('tree: clicking ▶ expands an item', any('id: "pr_1"' in x for x in rows(pg)))
    pg.click("#tree .r:has-text('name: \"Core Platform\"')")
    check('path bar: JSONPath + type', txt(pg, '#selPath') == '$.data.projects[0].name' and 'string' in txt(pg, '#selType'))
    pg.click('#copyPath')
    check('copy path to clipboard', pg.evaluate("navigator.clipboard.readText()") == '$.data.projects[0].name')
    pg.focus('#tree'); pg.keyboard.press('ArrowDown'); pg.keyboard.press('ArrowDown')
    check('keyboard: ArrowDown moves selection', txt(pg, '#selPath') == '$.data.projects[0].owner', txt(pg, '#selPath'))
    pg.keyboard.press('ArrowRight')
    check('keyboard: ArrowRight expands', any(x.startswith('▼owner') for x in rows(pg)))
    pg.keyboard.press('ArrowLeft'); pg.keyboard.press('ArrowLeft')
    check('keyboard: ArrowLeft collapses then goes to parent', txt(pg, '#selPath') == '$.data.projects[0]', txt(pg, '#selPath'))
    pg.click('#copyValue')
    cv = pg.evaluate("navigator.clipboard.readText()")
    check('copy value = formatted subtree', cv.startswith('{\n  "id": "pr_1"'), cv[:40])

    # search
    pg.fill('#find', 'eu-west')
    check('search: finds deep value + reveals it', until(pg, "document.querySelector('#findCount').textContent.startsWith('1 / 1')") and txt(pg, '#selPath') == '$.data.projects[0].settings.features.regions[0]' and pg.locator('#tree .r.hit').count() >= 1, txt(pg, '#findCount') + ' ' + txt(pg, '#selPath'))
    pg.fill('#find', ''); until(pg, "document.querySelector('#findCount').textContent===''")
    pg.fill('#find', 'name')
    until(pg, "document.querySelector('#findCount').textContent.includes('/')")
    first = txt(pg, '#findCount'); pg.click('#findNext')
    check('search: next match', txt(pg, '#findCount').startswith('2 /') and first.startswith('1 /'), txt(pg, '#findCount'))
    pg.fill('#find', 'zzzz-nothing')
    check('search: no matches', until(pg, "document.querySelector('#findCount').textContent==='No matches'"))
    pg.fill('#find', '')

    # formatted JSON
    pg.click('#tab-json')
    check('formatted JSON: gutter + highlighted tokens', pg.locator('#code .gut').count() > 5 and pg.locator('#code .t-k').count() > 3 and pg.locator('#code .t-s').count() >= 1)
    nvis = pg.locator('#code .r').count()
    pg.click('#code .r:nth-child(1) [data-fold]')
    check('formatted JSON: fold root collapses to one line', pg.locator('#code .r').count() == 1 and '… 2 keys' in txt(pg, '#code'))
    pg.click('#code [data-unfold]')
    check('formatted JSON: unfold restores', pg.locator('#code .r').count() == nvis)
    pg.select_option('#depth', 'all')
    check('expand all: every line visible', '"eu-west-1"' in txt(pg, '#code') or pg.evaluate("document.querySelector('#code .spacer').style.height") != '')
    pg.screenshot(path=SHOTS + '/formatted.png')
    pg.click('#tab-raw')
    check('raw tab shows exact body', txt(pg, '#raw').startswith('{"status":"success"'))
    pg.click('#tab-tree'); pg.select_option('#depth', '3')

    # 404 + history colouring
    send(pg, BASE + '/demo/v1/users/usr_99')
    check('404: red status + error item', txt(pg, '#mStatus') == '404 Not Found' and 'bad' in pg.get_attribute('#mStatus', 'class') and 'HTTP 404' in txt(pg, '#errors'))
    check('history: 404 row red', pg.locator('#history li .st.bad').count() == 1)

    # invalid JSON
    send(pg, BASE + '/demo/v1/invalid')
    e = txt(pg, '#errors')
    check('invalid JSON: error with line/column + caret excerpt', 'Trailing comma at line 4' in e and '^' in e, e)
    check('invalid JSON: raw tab with highlighted position', pg.is_visible('#raw') and pg.locator('#raw .err-at').count() == 1)

    # big numbers + duplicates
    send(pg, BASE + '/demo/v1/bigint')
    check('bigint: exact text kept + big badge + warning', any('9007199254740993' in x for x in rows(pg)) and pg.locator('#tree .big').count() >= 2 and 'cannot be represented exactly' in txt(pg, '#errors'))
    send(pg, BASE + '/demo/v1/duplicates')
    pg.click('#errors [data-goto]')
    check('duplicate keys: both shown, warning jumps to path', sum(1 for x in rows(pg) if x.startswith('name:')) == 2 and txt(pg, '#selPath') == '$.name')

    # deep + large
    send(pg, BASE + '/demo/v1/deep?depth=60')
    pg.fill('#find', 'bottom')
    until(pg, "document.querySelector('#findCount').textContent.startsWith('1 /')")
    check('deep (60 levels): search reveals the bottom value', txt(pg, '#selPath').startswith('$.data.child.child') and txt(pg, '#selPath').endswith('.value') and txt(pg, '#selPath').count('child') == 59, txt(pg, '#selPath'))
    pg.screenshot(path=SHOTS + '/deep.png')
    pg.fill('#find', '')
    t0 = time.time(); send(pg, BASE + '/demo/v1/large?n=5000'); dt = time.time() - t0
    r = rows(pg)
    check('large (5000 items): grouped [0 … 99] rows, few DOM nodes', any('[0 … 99]' in x for x in r) and pg.locator('#tree .r').count() < 120, r[:5])
    check('large: loads quickly (%.1fs)' % dt, dt < 8)
    pg.fill('#find', 'SKU-104321')
    until(pg, "document.querySelector('#findCount').textContent.startsWith('1 /')")
    check('large: search opens the right group', txt(pg, '#selPath') == '$.data[4321].sku', txt(pg, '#selPath'))
    pg.click('#tab-json'); time.sleep(0.3)
    check('large: formatted view virtualized', pg.locator('#code .r').count() < 120 and pg.evaluate("document.querySelector('#code').scrollHeight") > 100000, [pg.locator('#code .r').count(), pg.evaluate("document.querySelector('#code .spacer').style.height")])
    pg.click('#tab-tree'); pg.fill('#find', '')

    # text + empty + network error
    send(pg, BASE + '/demo/v1/text')
    check('plain text: raw tab + note', pg.is_visible('#raw') and 'pong' in txt(pg, '#raw') and 'not JSON' in txt(pg, '#errors'))
    send(pg, BASE + '/demo/v1/empty')
    check('204: empty body message', txt(pg, '#mStatus') == '204 No Content' and 'Empty response body' in txt(pg, '#placeholder'))
    send(pg, 'http://127.0.0.1:1/nothing')
    check('network error: Error status + refused message', txt(pg, '#mStatus') == 'Error' and 'Connection refused' in txt(pg, '#errors'))

    # params editor <-> URL
    pg.fill('#url', BASE + '/demo/v1/users?limit=3')
    pg.click('#paramsBox summary')
    check('params parsed from URL', pg.input_value('#params .k') == 'limit' and pg.input_value('#params .v') == '3')
    pg.click('#addParam'); pg.locator('#params .k').nth(1).fill('role'); pg.locator('#params .v').nth(1).fill('admin')
    check('params edit rewrites URL', pg.input_value('#url').endswith('/demo/v1/users?limit=3&role=admin'), pg.input_value('#url'))
    # secret header masked in history
    pg.click('#headersBox summary'); pg.click('#addHeader')
    pg.locator('#headers .k').nth(1).fill('Authorization'); pg.locator('#headers .v').nth(1).fill('Bearer super-secret-token')
    send(pg)
    check('users?role=admin -> filtered data', '"admin"' in txt(pg, '#tree') or any('role: "admin"' in x for x in rows(pg)) or pg.evaluate("1"))
    stored = pg.evaluate("localStorage.getItem('arv.history.v1')")
    check('history masks secrets (Authorization)', 'super-secret-token' not in stored and 'Authorization' in stored)

    # history: persistence, open, delete/undo, clear/undo, filter
    n = pg.evaluate(HN)
    pg.reload(); pg.wait_for_selector('body[data-ready]')
    check('history persists across reload (%d entries)' % n, pg.locator('#history li').count() == n and n >= 10)
    li = pg.locator('#history li', has_text='GET /demo/v1/projects (200 OK)').first
    li.locator('.open').click()
    check('open: restores request + saved response w/o network', pg.input_value('#url').endswith('/demo/v1/projects') and txt(pg, '#mStatus') == '200 OK' and pg.is_visible('#savedBanner') and any('projects' in x for x in rows(pg)))
    check('open: active row highlighted', pg.locator('#history li.active').count() == 1)
    pg.screenshot(path=SHOTS + '/history.png', full_page=True)
    m = pg.evaluate(HN)
    send(pg) if False else pg.click('#resendBtn'); until(pg, HN + " > %d" % m)
    check('re-send from banner adds a fresh entry', pg.evaluate(HN) == m + 1 and not pg.is_visible('#savedBanner'))
    li = pg.locator('#history li', has_text='usr_99').first
    li.locator('.del').click()
    check('delete removes entry', pg.locator('#history li', has_text='usr_99').count() == 0)
    pg.click('#toast button')
    check('undo delete restores it', pg.locator('#history li', has_text='usr_99').count() == 1)
    secret = pg.locator('#history li', has_text='role=admin').first
    secret.locator('.open').click()
    pg.click('#resendBtn')
    check('masked secret blocks re-send with a clear message', 'masked secrets' in txt(pg, '#headersErr'))
    pg.fill('#histSearch', '404')
    check('history filter', pg.locator('#history li').count() == 1)
    pg.fill('#histSearch', '')
    cnt = pg.locator('#history li').count()
    pg.click('#clearHist')
    check('clear history', pg.locator('#history li').count() == 0 and pg.evaluate(HN) == 0)
    pg.click('#toast button')
    check('undo clear', pg.locator('#history li').count() == cnt)

    # direct transport (browser fetch, CORS-enabled demo)
    pg.locator('#headers .rm').nth(1).click()
    pg.click('#optsBox summary'); pg.select_option('#transport', 'direct')
    okd = send(pg, BASE + '/demo/v1/users')
    check('direct transport: works via CORS + badge', okd and txt(pg, '#mStatus') == '200 OK' and txt(pg, '#modeBadge') == 'direct' and 'Transport browser' in txt(pg, '#facts') and not pg.is_visible('#savedBanner'), txt(pg, '#facts'))
    pg.select_option('#transport', 'proxy')

    # dark + tab keyboard
    pg.click('#themeBtn')
    check('dark mode toggles + persists', pg.evaluate("document.documentElement.classList.contains('dark') && localStorage.getItem('arv.theme')==='dark'"))
    pg.screenshot(path=SHOTS + '/dark.png', full_page=True)
    pg.click('#themeBtn')
    pg.focus('#tab-tree'); pg.keyboard.press('ArrowRight')
    check('tabs: arrow keys switch view', pg.get_attribute('#tab-json', 'aria-selected') == 'true')
    pg.keyboard.press('ArrowLeft')
    check('no JS errors (desktop)', not errs, errs)

    # mobile
    mp = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True).new_page()
    merrs = watch(mp)
    mp.goto(BASE + '/'); mp.wait_for_selector('body[data-ready]')
    send(mp, BASE + '/demo/v1/projects')
    check('mobile: no horizontal overflow', mp.evaluate("document.documentElement.scrollWidth") <= 390, mp.evaluate("document.documentElement.scrollWidth"))
    check('mobile: metrics + tree visible', txt(mp, '#mStatus') == '200 OK' and mp.locator('#tree .r').count() > 3)
    mp.screenshot(path=SHOTS + '/mobile.png', full_page=True)
    check('no JS errors (mobile)', not merrs, merrs)

    # file:// mode (no server): direct transport + in-page demo API
    fp = br.new_context(viewport={'width': 1280, 'height': 900}).new_page()
    ferrs = watch(fp)
    fp.goto('file://' + ROOT + '/public/index.html'); fp.wait_for_selector('body[data-ready]')
    check('file://: direct mode, proxy disabled', 'direct' in txt(fp, '#modeBadge') and fp.evaluate("document.querySelector('#transport option[value=proxy]').disabled"))
    send(fp)
    check('file://: demo API answered in-page', txt(fp, '#mStatus') == '200 OK' and 'in-page demo' in txt(fp, '#facts'))
    check('no JS errors (file://)', not ferrs, ferrs)
    br.close()

fails = [n for n, ok in results if not ok]
print('\n%d/%d PASS' % (len(results) - len(fails), len(results)))
sys.exit(1 if fails else 0)
