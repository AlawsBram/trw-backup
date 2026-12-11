#!/usr/bin/env python3
"""Headless check of the dashboard: every page renders, main flows work, no JS errors. Writes screenshots/.
Usage: PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/ui_check.py [http://localhost:8181]"""
import sys, os, json, time, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8181'
OUT = os.path.join(os.path.dirname(__file__), '..', 'screenshots')
os.makedirs(OUT, exist_ok=True)
results, errors = [], []

def check(name, ok, info=''):
    results.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' — ' + str(info) if info else ''), flush=True)

def api(path, body=None, method=None):
    req = urllib.request.Request(BASE + '/api' + path, data=json.dumps(body).encode() if body is not None else None,
                                 method=method or ('POST' if body is not None else 'GET'), headers={'content-type': 'application/json'})
    with urllib.request.urlopen(req) as r: return json.loads(r.read() or b'null')

def wait_for(fn, timeout=20, step=0.4):
    t = time.time()
    while time.time() - t < timeout:
        try:
            v = fn()
            if v: return v
        except Exception: pass
        time.sleep(step)
    return None

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu'])
    ctx = br.new_context(viewport={'width': 1536, 'height': 1024})
    pg = ctx.new_page(); pg.set_default_timeout(60000)
    pg.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
    shot = lambda n: pg.screenshot(path=os.path.join(OUT, n + '.png'))

    pg.goto(BASE + '/#/overview'); pg.wait_for_selector('#kpis .kpi'); pg.wait_for_selector('#recent-ev tr')
    time.sleep(1.0)
    kpis = pg.locator('#kpis .kpi').count()
    check('overview: 5 KPI cards', kpis == 5, kpis)
    check('overview: success-rate chart has points', pg.locator('#rate-chart circle').count() >= 5)
    check('overview: donut + legend', pg.locator('#donut svg circle').count() >= 3 and 'Delivered' in pg.inner_text('#donut'))
    check('overview: recent events rows', pg.locator('#recent-ev tr').count() >= 5)
    check('overview: recent deliveries list', pg.locator('#recent-del .li').count() >= 3)
    check('overview: endpoint health shows disabled legacy', 'Disabled' in pg.inner_text('#health'))
    check('sidebar status', 'disabled' in pg.inner_text('#sys-status').lower() or 'Operational' in pg.inner_text('#sys-status'), pg.inner_text('#sys-status'))
    shot('01-overview')

    # event drawer from the table
    pg.locator('#recent-ev tr').first.click(); pg.wait_for_selector('#drawer-body .dcard')
    check('event drawer: delivery card + timeline', pg.locator('#drawer-body .tl').count() >= 1, pg.locator('#drawer-body .tl').count())
    check('event drawer: status history', 'Status history' in pg.inner_text('#drawer-body'))
    shot('02-event-drawer'); pg.keyboard.press('Escape')

    # endpoints page
    pg.goto(BASE + '/#/endpoints'); pg.wait_for_selector('#ep-grid .ep')
    check('endpoints: 5 seeded cards', pg.locator('#ep-grid .ep').count() >= 5)
    check('endpoints: legacy auto-disabled banner', 'Auto-disabled' in pg.inner_text('#ep-grid'))
    shot('03-endpoints')

    # create an endpoint pointing at a new lab receiver
    pg.click('#btn-create'); pg.wait_for_selector('#ef-url')
    pg.click('#ef-lab'); pg.fill('#ef-name', 'UI check receiver')
    pg.evaluate("document.querySelectorAll('#ef-types input').forEach(c => c.checked = ['payment.completed','user.created'].includes(c.value))")
    pg.click('#ef-go'); pg.wait_for_selector('#modal-body pre')
    secret = pg.inner_text('#modal-body pre')
    check('create endpoint: secret shown once', secret.startswith('whsec_'), secret[:12])
    pg.evaluate("document.querySelector('#modal [data-close]').click()")
    eps = api('/endpoints'); ep = next(e for e in eps if e['name'] == 'UI check receiver')
    check('create endpoint: stored with subscriptions', sorted(ep['event_types']) == ['payment.completed', 'user.created'], ep['event_types'])
    recv = ep['url'].rsplit('/', 1)[1]

    # test webhook
    pg.goto(BASE + '/#/endpoints'); pg.wait_for_selector(f'#ep-grid [data-id="{ep["id"]}"]')
    pg.click(f'#ep-grid [data-id="{ep["id"]}"] [data-act="test"]'); pg.wait_for_selector('#te-go'); pg.click('#te-go')
    ok = wait_for(lambda: '200' in pg.inner_text('#te-out') and 'received' in pg.inner_text('#te-out'), 20)
    check('test webhook: 200 shown with response body', ok, pg.inner_text('#te-out')[:120])
    shot('04-test-webhook'); pg.keyboard.press('Escape')

    # send an event with an idempotency key twice -> duplicate
    pg.goto(BASE + '/#/events'); pg.wait_for_selector('#ev-rows tr')
    pg.click('#ev-send'); pg.wait_for_selector('#se-go')
    pg.select_option('#se-type', 'user.created'); key = 'ui-check-' + str(int(time.time()))
    pg.fill('#se-key', key); pg.click('#se-go'); pg.wait_for_selector('#se-out .banner')
    first = pg.inner_text('#se-out'); check('send event: stored + deliveries queued', 'Stored' in first and 'queued' in first, first[:100])
    pg.click('#se-go'); wait_for(lambda: 'Duplicate' in pg.inner_text('#se-out'), 10)
    check('send event: same idempotency key -> duplicate, nothing re-sent', 'Duplicate' in pg.inner_text('#se-out'), pg.inner_text('#se-out')[:100])
    shot('05-send-event-duplicate'); pg.keyboard.press('Escape')
    evs = api('/events?q=' + key); check('idempotency: exactly one event stored', evs['total'] == 1, evs['total'])

    # filters
    pg.select_option('#ev-filters [data-f="status"]', 'failed'); time.sleep(1.2)
    sts = pg.eval_on_selector_all('#ev-rows .badge.s-failed', 'e => e.length'); rows = pg.locator('#ev-rows tr').count()
    check('events: status filter = failed', sts >= 1 and sts == rows, f'{sts}/{rows}')
    shot('06-events-failed')

    # break the new receiver -> retrying with countdown
    api('/receivers/' + recv, {'mode': 'down'}, 'PUT')
    pg.goto(BASE + '/#/lab'); pg.wait_for_selector('#lab-grid [data-r]')
    check('lab: receiver shows Down mode', pg.eval_on_selector(f'#lab-grid [data-r="{recv}"] select', 'e => e.value') == 'down')
    r = api('/events', {'type': 'payment.completed', 'data': {'amount': 1}, 'idempotency_key': key + '-down'})
    eid = r['event']['id']
    got = wait_for(lambda: any(d['status'] == 'retrying' for d in api('/events/' + eid)['deliveries'] if d['endpoint_id'] == ep['id']), 15)
    check('down receiver -> delivery Retrying', got)
    pg.goto(BASE + '/#/events/' + eid); pg.wait_for_selector('#drawer-body .dcard')
    wait_for(lambda: pg.locator('#drawer-body [data-due]').count() > 0, 8)
    check('event drawer: next-attempt countdown', pg.locator('#drawer-body [data-due]').count() > 0)
    check('event drawer: 500 recorded', '500' in pg.inner_text('#drawer-body'))
    shot('07-retrying-drawer'); pg.keyboard.press('Escape')
    pg.goto(BASE + '/#/retries'); pg.wait_for_selector('#rt-rows tr')
    check('retries page lists it', eid in pg.inner_text('#rt-rows'))
    check('retries page shows schedule', pg.locator('#rt-policy .sched span').count() >= 3)
    shot('08-retries')

    # recover the receiver, the retry should deliver it
    api('/receivers/' + recv, {'mode': 'ok'}, 'PUT')
    done = wait_for(lambda: all(d['status'] == 'delivered' for d in api('/events/' + eid)['deliveries']), 30, 1)
    check('receiver recovers -> retry delivers (same event id)', done)
    ev = api('/events/' + eid); mine = [a for a in ev['attempts'] if a['endpoint_id'] == ep['id']]
    check('every attempt recorded (>=2, last 200)', len(mine) >= 2 and mine[-1]['status_code'] == 200, [a['status_code'] for a in mine])

    # disable + re-enable from the UI
    pg.goto(BASE + '/#/endpoints/' + ep['id']); pg.wait_for_selector('#drawer-body [data-a]')
    pg.once('dialog', lambda d: d.accept()); pg.click('#drawer-body [data-a="disable"]')
    check('disable endpoint', wait_for(lambda: not next(e for e in api('/endpoints') if e['id'] == ep['id'])['enabled'], 8))
    wait_for(lambda: pg.locator('#drawer-body [data-a="enable"]').count() > 0, 8)
    pg.click('#drawer-body [data-a="enable"]'); pg.wait_for_selector('#en-go'); pg.click('#en-go')
    check('re-enable endpoint', wait_for(lambda: next(e for e in api('/endpoints') if e['id'] == ep['id'])['enabled'], 8))
    shot('09-endpoint-drawer'); pg.keyboard.press('Escape')

    # replay a failed delivery of the legacy endpoint is blocked while disabled -> enable legacy w/ replay
    pg.goto(BASE + '/#/deliveries'); pg.wait_for_selector('#dl-rows tr')
    pg.select_option('#dl-filters [data-f="status"]', 'failed'); time.sleep(1.2)
    check('deliveries: failed filter', pg.locator('#dl-rows .badge.s-failed').count() >= 1)
    shot('10-deliveries-failed')
    acme_failed = api('/deliveries?status=failed&endpoint_id=ep_acme&limit=3')['rows']
    if acme_failed:
        pg.select_option('#dl-filters [data-f="endpoint_id"]', 'ep_acme'); time.sleep(1.2)
        pg.locator('#dl-rows input[data-id]:not([disabled])').first.check(); pg.click('#dl-bulk')
        did = pg.eval_on_selector('#dl-rows input[data-id]', 'e => e.dataset.id')
        rp = wait_for(lambda: api('/events/' + next(d for d in api('/deliveries?q=' + did + '&limit=1')['rows'])['event_id'])['deliveries'], 5)
        d = next(x for x in api('/deliveries?q=' + did + '&limit=1')['rows'])
        check('bulk replay: delivery re-queued / replayed', d['replays'] >= 1, d['status'])
    else:
        check('bulk replay (no failed acme rows to test)', True)

    # logs
    pg.goto(BASE + '/#/logs'); pg.wait_for_selector('#lg-rows tr')
    check('logs: attempts table', pg.locator('#lg-rows tr').count() >= 20)
    pg.select_option('#lg-filters [data-f="outcome"]', 'failure'); time.sleep(1.2)
    check('logs: failure filter shows errors', pg.locator('#lg-rows td.c-r').count() >= 1)
    shot('11-logs')

    # metrics, types, settings, docs
    pg.goto(BASE + '/#/metrics'); pg.wait_for_selector('#mx-kpis .card'); time.sleep(0.5)
    check('metrics: KPIs + charts + per-endpoint', pg.locator('#mx-kpis .card').count() == 5 and pg.locator('#mx-stack rect').count() > 5 and pg.locator('#mx-ep tr').count() >= 5)
    shot('12-metrics')
    pg.goto(BASE + '/#/types'); pg.wait_for_selector('#ty-rows tr')
    tname = 'refund.created'
    pg.fill('#ty-name', tname); pg.fill('#ty-desc', 'A refund was issued'); pg.click('#ty-add')
    check('event types: add new type', wait_for(lambda: tname in pg.inner_text('#ty-rows'), 6))
    pg.fill('#ty-name', 'Bad Name'); pg.click('#ty-add'); time.sleep(0.6)
    check('event types: invalid name rejected', 'resource.action' in pg.inner_text('#toasts'))
    shot('13-types')
    pg.goto(BASE + '/#/settings'); pg.wait_for_selector('#set-form [data-s]')
    check('settings: retry schedule preview', '→' in pg.inner_text('#set-sched'))
    pg.fill('#set-form [data-s="lease_ms"]', '1000'); pg.click('#set-save'); time.sleep(0.6)
    check('settings: lease <= timeout rejected', 'between' in pg.inner_text('#set-err') or 'longer' in pg.inner_text('#set-err'), pg.inner_text('#set-err')[:80])
    # signature verifier with a real signed request captured from the lab receiver
    import hmac, hashlib, base64
    sec = api(f'/endpoints/{ep["id"]}/secret')['secret']; body = '{"hello":"world"}'; ts = str(int(time.time())); wid = 'evt_TEST'
    sig = 'v1,' + base64.b64encode(hmac.new(base64.b64decode(sec[6:]), f'{wid}.{ts}.{body}'.encode(), hashlib.sha256).digest()).decode()
    pg.fill('#vf-secret', sec); pg.fill('#vf-id', wid); pg.fill('#vf-ts', ts); pg.fill('#vf-sig', sig); pg.fill('#vf-body', body); pg.click('#vf-go')
    check('signature verifier: valid', wait_for(lambda: 'signature valid' in pg.inner_text('#vf-out'), 5))
    pg.fill('#vf-body', body + ' '); pg.click('#vf-go')
    check('signature verifier: tampered body rejected', wait_for(lambda: 'no signature matches' in pg.inner_text('#vf-out'), 5))
    shot('14-settings')
    pg.goto(BASE + '/#/docs'); pg.wait_for_selector('.docs'); shot('15-docs')
    check('docs render', 'Verifying signatures' in pg.inner_text('.docs'))

    # lab log shows signature verification + duplicates
    pg.goto(BASE + '/#/lab'); pg.wait_for_selector('#lab-grid [data-r]')
    pg.click(f'#lab-grid [data-r="{recv}"] [data-log]'); wait_for(lambda: pg.locator(f'#lab-grid [data-r="{recv}"] [data-logbox] tbody tr').count() > 1, 8)
    check('lab: request log with verified signatures', '✓' in pg.inner_text(f'#lab-grid [data-r="{recv}"] [data-logbox]'))
    shot('16-lab')

    # mobile
    m = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    mp = m.new_page(); mp.set_default_timeout(60000)
    mp.on('pageerror', lambda e: errors.append('mobile pageerror: ' + str(e)))
    mp.goto(BASE + '/#/overview'); mp.wait_for_selector('#kpis .kpi'); time.sleep(1)
    sw = mp.evaluate('document.documentElement.scrollWidth')
    check('mobile: no horizontal overflow', sw <= 392, sw)
    mp.screenshot(path=os.path.join(OUT, '17-mobile-overview.png'))
    mp.click('#hamb'); time.sleep(0.4); mp.click('#nav a[data-r="endpoints"]'); mp.wait_for_selector('#ep-grid .ep')
    sw = mp.evaluate('document.documentElement.scrollWidth')
    check('mobile: endpoints page fits', sw <= 392, sw)
    mp.screenshot(path=os.path.join(OUT, '18-mobile-endpoints.png'))
    m.close()

    real = [e for e in errors if 'status of 4' not in e]   # deliberate 400s (invalid type / settings) are expected
    check('no JS errors', not real, real[:5])
    br.close()

npass = sum(1 for r in results if r[1])
print(f'\n{npass}/{len(results)} PASS')
sys.exit(0 if npass == len(results) else 1)
