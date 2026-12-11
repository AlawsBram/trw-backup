#!/usr/bin/env python3
"""Headless check of the dashboard: every page renders, main flows work, no JS errors. Writes screenshots/.
Usage: PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/ui_check.py [http://localhost:8180]"""
import sys, os, json, time, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8180'
OUT = os.path.join(os.path.dirname(__file__), '..', 'screenshots')
os.makedirs(OUT, exist_ok=True)
results, errors = [], []

def check(name, ok, info=''):
    results.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' — ' + str(info) if info else ''), flush=True)

def api(path, body=None, method=None):
    req = urllib.request.Request(BASE + '/api' + path, data=json.dumps(body).encode() if body is not None else None,
                                 method=method or ('POST' if body is not None else 'GET'), headers={'content-type': 'application/json', 'x-actor': 'ui-check'})
    with urllib.request.urlopen(req) as r: return json.loads(r.read() or b'null')

def wait_for(fn, timeout=20, step=0.3):
    t = time.time()
    while time.time() - t < timeout:
        try:
            v = fn()
            if v: return v
        except Exception: pass
        time.sleep(step)
    return None

def flag(key, env='production'):
    return next(f for f in api('/flags?env=' + env)['flags'] if f['key'] == key)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu'])
    ctx = br.new_context(viewport={'width': 1600, 'height': 1000})
    pg = ctx.new_page(); pg.set_default_timeout(60000)
    pg.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
    pg.on('dialog', lambda d: d.accept())
    shot = lambda n: pg.screenshot(path=os.path.join(OUT, n + '.png'))
    ev = lambda js: pg.evaluate(js)

    # ---- flags page like the mock-up
    pg.goto(BASE + '/#/flags'); pg.wait_for_selector('#flags-table tbody tr[data-key]'); pg.wait_for_selector('#t-res .result')
    time.sleep(0.8)
    n = pg.locator('#flags-table tbody tr[data-key]').count()
    check('flags table lists >=5 flags', n >= 5, n)
    check('analytics: impressions bars + bucket donut', pg.locator('.analytics svg rect[data-tip]').count() >= 5 and pg.locator('.analytics circle[data-tip]').count() >= 3)
    check('test card: user_12345 premium gets/denied with explanation', 'Premium' in pg.inner_text('#t-res') or 'premium' in pg.inner_text('#t-res'), pg.inner_text('#t-res')[:160])
    check('rule logic preview shows IF/ELSE pseudo-code', 'ELSE' in pg.inner_text('#pseudo') and 'bucket(' in pg.inner_text('#pseudo'))
    check('change history card populated', pg.locator('.tl li').count() >= 2)
    shot('01-flags')

    # same user/same flag evaluated client-side == server-side
    srv = api('/evaluate', {'env': 'production', 'user': {'id': 'user_12345', 'groups': ['premium', 'us']}, 'flags': ['new_checkout']})['results'][0]
    cli = ev("FF.evaluate(S.flags.find(f=>f.key==='new_checkout'), S.flags.find(f=>f.key==='new_checkout').config, {id:'user_12345',groups:['premium','us']}, S.segMap)")
    check('browser evaluator == server evaluator', srv['value'] == cli['value'] and srv['bucket'] == cli['bucket'] and srv['reason'] == cli['reason'], (srv['reason'], srv['bucket']))

    # change test user to internal -> always on
    pg.fill('#t-id', 'someone_new'); ev("document.querySelectorAll('[data-chips=t-groups] .chip').forEach(c=>c.remove())")
    pg.locator('[data-chips=t-groups] input').fill('internal'); pg.locator('[data-chips=t-groups] input').press('Enter')
    check('internal group always receives new_checkout', wait_for(lambda: 'Internal users' in pg.inner_text('#t-res') and 'gets the feature' in pg.inner_text('#t-res'), 5))

    # toggle off/on instantly from the table
    v0 = flag('smart_search')['config']['enabled']
    pg.click('[data-toggle=smart_search]')
    check('toggle switch disables flag instantly', wait_for(lambda: flag('smart_search')['config']['enabled'] != v0, 8))
    wait_for(lambda: pg.locator('[data-toggle=smart_search]').count(), 5); time.sleep(0.5)
    pg.click('[data-toggle=smart_search]')
    check('toggle switch re-enables flag', wait_for(lambda: flag('smart_search')['config']['enabled'] == v0, 8))

    # kill switch via kebab menu
    pg.click('[data-menu=ai_assistant]'); pg.click('#menu button:has-text("Kill switch")')
    pg.fill('#k-reason', 'ui-check incident'); pg.click('#k-go')
    check('kill switch engaged from UI', wait_for(lambda: flag('ai_assistant')['killed'], 8))
    r = api('/evaluate', {'env': 'production', 'user': {'id': 'qa_lead_anna', 'groups': ['internal']}, 'flags': ['ai_assistant']})['results'][0]
    check('killed flag off even for internal user', r['value'] is False and r['reason'] == 'KILLED', r['reason'])
    wait_for(lambda: pg.locator('[data-kill=ai_assistant]').count(), 8)
    pg.click('[data-kill=ai_assistant]'); pg.click('#k-go')
    check('kill switch released', wait_for(lambda: not flag('ai_assistant')['killed'], 8))

    # sort + filter + search
    pg.select_option('#f-status', 'disabled'); wait_for(lambda: pg.locator('#flags-table tbody tr').count() < 6, 8); time.sleep(0.5)
    check('status filter', all(pg.locator('#flags-table tbody tr[data-key]').nth(i).inner_text().find('Disabled') >= 0 for i in range(pg.locator('#flags-table tbody tr[data-key]').count())))
    pg.click('#f-clear'); time.sleep(0.8)

    # ---- flag page: targeting editor
    pg.goto(BASE + '/#/flag/referral_program/targeting'); pg.wait_for_selector('#tg-editor .card')
    before = flag('referral_program')['config']
    pg.click('#add-rule'); time.sleep(0.3)
    last = pg.locator('.rulecard').last
    last.locator('[data-f=name]').fill('Premium first')
    last.locator('[data-f=values]').fill('premium'); last.locator('[data-f=values]').dispatch_event('change')
    last.locator('button[data-a=rq][data-p="100"]').click(); time.sleep(0.2)
    pg.click('#add-rule'); time.sleep(0.3)
    last = pg.locator('.rulecard').last
    last.locator('[data-f=name]').fill('Beta early'); last.locator('[data-f=values]').fill('beta'); last.locator('[data-f=values]').dispatch_event('change')
    last.locator('button[data-a=rq][data-p="50"]').click(); time.sleep(0.2)
    pg.click('button[data-a=fq][data-p="25"]'); time.sleep(0.3)
    check('pseudo preview reflects draft', 'premium' in pg.inner_text('#pseudo').lower() and '< 25' in pg.inner_text('#pseudo'))
    check('impact preview computed', wait_for(lambda: 'Gain access' in pg.inner_text('#impact'), 10), pg.inner_text('#impact')[:80])
    shot('02-targeting')
    pg.click('#ed-save')
    cfg = wait_for(lambda: (lambda c: c if len(c['rules']) == len(before['rules']) + 2 else None)(flag('referral_program')['config']), 8)
    check('multiple rules saved to store', cfg and cfg['fallthrough'] == 25 and cfg['rules'][-2]['rollout'] == 100 and cfg['rules'][-1]['rollout'] == 50, cfg and [r['name'] for r in cfg['rules']])
    h = api('/history?flag=referral_program&limit=1')['rows'][0]
    check('history row recorded with actor', h['actor'] == 'Admin' and 'Rule added' in json.dumps(h['changes']), h['action'])

    # conflict: someone else saves while a draft is open
    pg.goto(BASE + '/#/flag/referral_program/targeting'); pg.wait_for_selector('#tg-editor .card')
    pg.click('button[data-a=fq][data-p="50"]'); time.sleep(0.2)
    api('/flags/referral_program/rollout?env=production', {'percent': 10})
    time.sleep(1.2)
    pg.click('#ed-save')
    check('stale draft rejected (409) and banner shown', wait_for(lambda: pg.is_visible('#stale'), 8) and flag('referral_program')['config']['fallthrough'] == 10)
    pg.click('#ed-discard'); time.sleep(0.5)

    # ---- progressive rollout + stability
    if flag('referral_program')['config'].get('plan'): api('/flags/referral_program/plan?env=production', {'action': 'stop'})  # re-runnable on the same DB
    api('/flags/referral_program/rollout?env=production', {'percent': 10})
    pg.goto(BASE + '/#/flag/referral_program/rollout'); pg.reload(); pg.wait_for_selector('.stages')
    check('stability: no user loses access when % increases', pg.locator('.matrix tbody tr').count() >= 10 and 'lose access when the % goes up: 0' in pg.inner_text('#view'))
    pg.click('[data-plan=start]')
    c = wait_for(lambda: (lambda c: c if c.get('plan') else None)(flag('referral_program')['config']), 8)
    check('progressive plan started at 25%', c and c['fallthrough'] == 25 and c['plan']['active'], c and c['fallthrough'])
    in25 = [u for u in ['user_%05d' % i for i in range(1, 400)] if api('/evaluate', {'user': {'id': u, 'groups': ['free', 'us']}, 'flags': ['referral_program']})['results'][0]['value']]
    for target in (50, 100):
        wait_for(lambda: pg.locator('[data-plan=advance]:not([disabled])').count(), 8); time.sleep(0.4)
        pg.click('[data-plan=advance]')
        wait_for(lambda: flag('referral_program')['config']['fallthrough'] == target, 8)
        still = [u for u in in25 if api('/evaluate', {'user': {'id': u, 'groups': ['free', 'us']}, 'flags': ['referral_program']})['results'][0]['value']]
        check(f'advance to {target}%: all {len(in25)} users from 25% keep access', len(still) == len(in25) and flag('referral_program')['config']['fallthrough'] == target)
    shot('03-rollout')

    # ---- assignments
    pg.goto(BASE + '/#/flag/new_checkout/assignments'); pg.wait_for_selector('.hist')
    check('assignments: rollout groups + bucket histogram + user list', pg.locator('.grp-table tbody tr').count() >= 3 and pg.locator('[data-user]').count() >= 5)
    shot('04-assignments')

    # ---- test console with recorded exposure
    pg.goto(BASE + '/#/test'); pg.wait_for_selector('.tc-res')
    pg.fill('#tc-id', 'ui_probe_77'); pg.check('#tc-rec'); pg.click('#tc-go')
    wait_for(lambda: 'Exposures recorded' in pg.inner_text('#tc-out'), 10)
    check('test console: one card per flag with explanation', pg.locator('.tc-res').count() >= 5 and pg.locator('.tc-res .expl').count() >= 5)
    api('/flush', {})
    check('exposure recorded for tested user', wait_for(lambda: len(api('/exposures?user=ui_probe_77')) >= 5, 8))
    pg.click('#tc-repeat')
    check('refresh x20 is stable', wait_for(lambda: 'identical every time' in pg.inner_text('#tc-out'), 30))
    pg.click('#bt-go'); time.sleep(0.4)
    check('batch matrix', pg.locator('#bt-out tbody tr').count() == 7)
    shot('05-test-console')

    # ---- other pages render
    for route, sel in [('overview', '.kpi'), ('segments', '.card h3'), ('rules', 'tbody tr'), ('experiments', 'tbody tr'), ('environments', '.matrix tbody tr'),
                       ('metrics', 'svg polyline'), ('users', 'tbody tr[data-user]'), ('audit', '#audit-table tbody tr'), ('integrations', '.demo-flag'), ('settings', '#sim-go'),
                       ('flag/new_checkout', '.grp-table'), ('flag/new_checkout/history', 'tbody tr'), ('flag/new_checkout/exposures', 'tbody tr'), ('flag/new_checkout/settings', '#s-save')]:
        pg.goto(BASE + '/#/' + route); ok = wait_for(lambda: pg.locator(sel).count() > 0, 20)
        check(f'page {route} renders', ok); time.sleep(0.3)
        if route in ('overview', 'segments', 'experiments', 'integrations', 'audit', 'metrics'): shot('06-' + route.replace('/', '-'))

    # live SDK stream reacts to kill switch
    pg.goto(BASE + '/#/integrations'); pg.wait_for_selector('.demo-flag')
    api('/flags/smart_search/kill', {'killed': True, 'reason': 'stream test'})
    check('SDK stream pushes kill switch', wait_for(lambda: 'Kill switch' in pg.locator('.demo-flag:has-text("smart_search")').inner_text(), 8))
    api('/flags/smart_search/kill', {'killed': False})

    # audit detail + revert
    pg.goto(BASE + '/#/audit'); pg.wait_for_selector('#audit-table tbody tr[data-hid]')
    hid = api('/history?flag=referral_program&q=Rollout&limit=1')['rows'][0]['id']
    pg.click(f'#audit-table tr[data-hid="{hid}"]'); pg.wait_for_selector('#modal .diff')
    check('history detail shows before/after', pg.locator('#modal pre.code').count() == 2)
    pg.click('#h-rev')
    check('revert applied', wait_for(lambda: api('/history?flag=referral_program&limit=1')['rows'][0]['action'] in ('Change reverted',), 8))

    # segments edit
    pg.goto(BASE + '/#/segments'); pg.wait_for_selector('#seg-new'); pg.click('#seg-new')
    pg.fill('#sg-name', 'APAC mobile'); pg.fill('#sg-vals', 'apac'); pg.click('#sg-go')
    check('segment created', wait_for(lambda: any(s['key'] == 'apac_mobile' for s in api('/segments')['segments']), 8))

    # create flag
    pg.goto(BASE + '/#/flags'); pg.wait_for_selector('#create'); pg.click('#create'); pg.fill('#c-name', 'Dark Mode UI ' + str(int(time.time()) % 10000)); pg.click('#c-go')
    check('flag created + navigates to targeting', wait_for(lambda: '#/flag/dark_mode_ui_' in ev('location.hash') and '/targeting' in ev('location.hash') and pg.locator('#tg-editor .card').count() > 0, 15), (ev('location.hash'), pg.inner_text('#toasts')[:200], pg.is_visible('#modal')))

    # mobile
    m = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True); mp = m.new_page(); mp.set_default_timeout(60000)
    mp.on('pageerror', lambda e: errors.append('mobile pageerror: ' + str(e)))
    mp.goto(BASE + '/#/flags'); mp.wait_for_selector('#flags-table tbody tr'); time.sleep(0.8)
    sw = mp.evaluate('document.documentElement.scrollWidth')
    check('mobile: no horizontal overflow', sw <= 392, sw)
    mp.screenshot(path=os.path.join(OUT, '07-mobile.png'))
    mp.click('#hamb'); time.sleep(0.4); check('mobile: hamburger opens nav', mp.evaluate("getComputedStyle(document.querySelector('#side')).transform") in ('none', 'matrix(1, 0, 0, 1, 0, 0)'))
    m.close()
    br.close()

errs = [e for e in errors if 'status of 409' not in e and 'status of 400' not in e]
check('no JS errors', not errs, errs[:5])
print(f"\n{sum(1 for r in results if r[1])}/{len(results)} PASS")
sys.exit(0 if all(r[1] for r in results) else 1)
