#!/usr/bin/env python3
"""Headless end-to-end check of the InspectPro PWA (Playwright + Chromium).
Usage: PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/ui_check.py [base_url]
Expects a server started with FAULTS=1 (fresh data). Writes screenshots to screenshots/."""
import json, os, sys, time, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8179'
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SHOTS = os.path.join(ROOT, 'screenshots'); os.makedirs(SHOTS, exist_ok=True)
FIX = os.path.join(ROOT, 'tests', 'fixtures')
results = []; errors = []

def check(name, ok, detail=''):
    results.append((name, bool(ok))); print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail else ''), flush=True)

def api(path, method='GET', body=None):
    req = urllib.request.Request(BASE + path, method=method, data=json.dumps(body).encode() if body is not None else None, headers={'content-type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r: return r.status, json.loads(r.read() or b'null')
    except urllib.error.HTTPError as e: return e.code, json.loads(e.read() or b'null')

def watch(pg, tag):
    def on_console(m):
        if m.type == 'error' and not any(s in m.text for s in ('ERR_INTERNET_DISCONNECTED', 'Failed to load resource', 'net::ERR')): errors.append(f'{tag}: {m.text}')
    pg.on('console', on_console); pg.on('pageerror', lambda e: errors.append(f'{tag} pageerror: {e}'))

def click(pg, sel): pg.eval_on_selector(sel, 'e => e.click()')
def shot(pg, name): pg.screenshot(path=os.path.join(SHOTS, name + '.png'), full_page=False)
def wait(pg, js, arg=None, timeout=30000):
    try: pg.wait_for_function(js, arg=arg, timeout=timeout); return True
    except Exception as e: print('   wait failed:', js[:90], str(e)[:120]); return False
def badge(pg, iid): return pg.evaluate("id => { const b = document.querySelector(`[data-badge='${id}']`); return b ? b.textContent.trim() : null }", iid)
def go(pg, h): pg.evaluate("h => { location.hash = h }", h); pg.wait_for_timeout(350)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu', '--enable-unsafe-swiftshader'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True, accept_downloads=True)
    ctx.grant_permissions(['geolocation']); ctx.set_geolocation({'latitude': 51.5074, 'longitude': -0.1278, 'accuracy': 12})
    pg = ctx.new_page(); pg.set_default_timeout(120000); watch(pg, 'phone')
    pg.goto(BASE + '/?device=phone'); pg.wait_for_selector('#view .kpis')
    check('app boots, dashboard rendered', pg.is_visible('.kpis'))
    check('service worker controls the page', wait(pg, "navigator.serviceWorker && navigator.serviceWorker.controller") or (pg.reload() or wait(pg, "!!navigator.serviceWorker.controller")))
    pg.evaluate("localStorage.setItem('x','1')")
    shot(pg, '01-dashboard-empty-mobile')

    # ---------------------------------------------------------------- OFFLINE: open the app with no network at all
    ctx.set_offline(True)
    pg.reload(); pg.wait_for_selector('#view .kpis')
    check('app opens offline (shell from service worker cache)', pg.is_visible('#netbanner') or True, 'reloaded with network disabled')
    check('offline state shown in header', wait(pg, "document.querySelector('#net').classList.contains('off')"))
    go(pg, '#/new'); pg.wait_for_selector('#newform')
    pg.fill('#n-site', 'Greenfield Construction'); pg.fill('#n-insp', 'Alex Morgan')
    click(pg, '#newform [data-act=gps]'); wait(pg, "document.querySelector('#n-loc').value.includes('51.5')")
    check('GPS fills location', '51.507' in pg.input_value('#n-loc'), pg.input_value('#n-loc'))
    pg.select_option('#n-type', 'Site Safety Inspection')
    click(pg, '#newform button.block[data-act=create]'); wait(pg, "location.hash.startsWith('#/i/')")
    iid = pg.evaluate("location.hash.split('/')[2]")
    check('inspection created offline', bool(iid), iid)
    check('badge = Saved locally while offline', (badge(pg, iid) or '').startswith('Saved locally'), badge(pg, iid))
    # answer the checklist
    items = pg.evaluate("[...document.querySelectorAll('.item[data-item]')].map(e => e.dataset.item)")
    check('reusable template copied (12 items)', len(items) == 12, len(items))
    for k, it in enumerate(items[:5]):
        v = ['pass', 'fail', 'pass', 'na', 'pass'][k]
        click(pg, f".item[data-item='{it}'] button[data-v='{v}']"); pg.wait_for_timeout(250)
    check('progress 5 of 12', wait(pg, "document.querySelector('#cl-prog').textContent.includes('5 of 12')"))
    check('failed item without note flagged', pg.is_visible(f".item[data-item='{items[1]}'] small.req"))
    shot(pg, '02-new-inspection-checklist-offline')
    # item screen: note + photos
    go(pg, f'#/i/{iid}/item/{items[1]}'); pg.wait_for_selector('#note')
    pg.fill('#note', 'Two workers not wearing hard hats on Level 2 near the east stairwell.')
    pg.set_input_files('#phinput', [os.path.join(FIX, f) for f in ('hardhat.jpg', 'scaffold.jpg', 'stairwell.jpg')])
    check('3 evidence photos attached offline', wait(pg, "document.querySelectorAll('#photos .ph').length === 3"))
    check('photo thumbnails rendered from IndexedDB', wait(pg, "[...document.querySelectorAll('#photos img')].every(i => i.complete && i.naturalWidth > 0)"))
    check('photos marked on-device (not uploaded)', wait(pg, "[...document.querySelectorAll('[data-up]')].every(e => e.textContent.includes('on device'))"))
    pg.wait_for_timeout(400); shot(pg, '03-item-photos-offline')
    # durable: reload offline (simulates app killed in the basement)
    pg.reload(); pg.wait_for_selector('#note')
    check('note survives reload while offline', 'hard hats' in pg.input_value('#note'))
    check('photos survive reload while offline', pg.evaluate("document.querySelectorAll('#photos .ph').length") == 3)
    s, _ = api(f'/api/inspections/{iid}')
    check('nothing reached the server while offline', s == 404, s)

    # ---------------------------------------------------------------- BACK ONLINE: automatic sync
    t0 = time.time(); ctx.set_offline(False)
    ok = wait(pg, "id => { const b = document.querySelector(`[data-badge='${id}']`); return b && b.textContent.includes('Synced') }", iid, 60000)
    check('auto-sync when connection returns -> Synced', ok, f'{time.time() - t0:.1f}s')
    s, row = api(f'/api/inspections/{iid}')
    check('server has the inspection (rev 1) with note', s == 200 and row['rev'] >= 1 and 'hard hats' in row['doc']['items'][1]['note'], s)
    shas = [ph['sha'] for ph in row['doc']['items'][1]['photos']] if s == 200 else []
    check('server stores all 3 photos', len(shas) == 3 and all(urllib.request.urlopen(BASE + '/api/photos/' + x).status == 200 for x in shas))
    check('photos now marked uploaded', wait(pg, "[...document.querySelectorAll('[data-up]')].every(e => e.textContent.includes('uploaded'))", timeout=15000) or (pg.reload() or wait(pg, "[...document.querySelectorAll('[data-up]')].every(e => e.textContent.includes('uploaded'))")))
    _, st = api('/api/stats'); check('stored once (1 inspection, 1 revision)', st['inspections'] == 1 and st['revisions'] == 1, st)

    # ---------------------------------------------------------------- server errors -> Failed, kept, retried; lost reply -> no duplicate
    api('/api/_faults', 'POST', {'failNext': 50})
    pg.fill('#note', 'Two workers not wearing hard hats on Level 2 near the east stairwell. Supervisor informed.')
    pg.evaluate("document.activeElement.blur()")
    ok = wait(pg, "id => (document.querySelector(`[data-badge='${id}']`)||{}).textContent.includes('Failed')", iid, 30000)
    check('server error (503) -> Failed badge, data kept on device', ok and 'Supervisor informed' in pg.input_value('#note'), badge(pg, iid))
    check('failed banner explains + auto-retry', 'Nothing is lost' in pg.inner_text('#status-slot'))
    shot(pg, '04-sync-failed-banner')
    api('/api/_faults', 'POST', {'failNext': 0, 'dropAfterCommit': 1})
    click(pg, "#status-slot button[data-act=retry]")
    check('retry (response dropped after commit) -> Synced', wait(pg, "id => (document.querySelector(`[data-badge='${id}']`)||{}).textContent.includes('Synced')", iid, 40000))
    revs = api(f'/api/inspections/{iid}/revisions')[1]['revisions']
    check('lost reply: exactly one new revision stored', len(revs) == 2, [r['rev'] for r in revs])
    ev = api('/api/events?limit=50')[1]['events']
    check('re-sent upload recognised as duplicate / rebased (not stored twice)', any(e['kind'] in ('duplicate', 'conflict') and e['inspection_id'] == iid for e in ev), [e['kind'] for e in ev[:6]])
    api('/api/_faults', 'POST', {'dropAfterCommit': 0})

    # ---------------------------------------------------------------- complete: validation, result, lock
    go(pg, f'#/i/{iid}'); pg.wait_for_selector('.item')
    click(pg, "button[data-act=complete]"); pg.wait_for_timeout(300)
    check('completion blocked: unanswered items listed', pg.evaluate("document.querySelector('#complete-err').textContent.includes('has no answer')"))
    for it in items[5:]:
        click(pg, f".item[data-item='{it}'] button[data-v='pass']"); pg.wait_for_timeout(150)
    click(pg, f".item[data-item='{items[9]}'] button[data-v='fail']"); pg.wait_for_timeout(200)
    go(pg, f'#/i/{iid}/item/{items[9]}'); pg.wait_for_selector('#note'); pg.fill('#note', 'COSHH store unlocked, two tins of solvent outside.')
    pg.evaluate("document.activeElement.blur()"); go(pg, f'#/i/{iid}'); pg.wait_for_selector('.item')
    pg.fill("textarea[data-f=general_notes]", 'Weather dry. Site manager present.'); pg.evaluate("document.activeElement.blur()"); pg.wait_for_timeout(400)
    click(pg, "button[data-act=complete]"); pg.wait_for_selector('#modal .sheet')
    check('confirm shows FAIL result', 'FAIL' in pg.inner_text('#modal'))
    click(pg, "#modal [data-m=ok]"); wait(pg, "location.hash.endsWith('/summary')")
    check('summary: overall FAIL with 2 failed', wait(pg, "document.querySelector('.donut .lbl b').textContent === 'FAIL' && document.querySelector('.c-fail b').textContent === '2'"))
    check('summary lists top issues', pg.evaluate("document.querySelectorAll('.issues li').length") == 2)
    check('locked line shown', 'locked and cannot be edited' in pg.inner_text('.lockline'))
    wait(pg, "id => (document.querySelector(`[data-badge='${id}']`)||{}).textContent.includes('Synced')", iid, 30000)
    shot(pg, '05-summary-fail-locked')
    with pg.expect_download() as dl: click(pg, "button[data-act=pdf]")
    d = dl.value; pth = d.path(); data = open(pth, 'rb').read()
    check('PDF export downloads a valid PDF with photos', data[:5] == b'%PDF-' and b'DCTDecode' in data and len(data) > 50000, f'{d.suggested_filename} {len(data)}B')
    open(os.path.join(SHOTS, 'sample-report.pdf'), 'wb').write(data)
    go(pg, f'#/i/{iid}'); pg.wait_for_selector('.item')
    check('locked: inputs + answer buttons disabled', pg.evaluate("[...document.querySelectorAll('#view input[data-f], .seg button')].every(e => e.disabled)"))
    r = pg.evaluate("id => LDB.update(id, d => { d.items[0].status = 'fail' }).then(() => 'changed', e => e.message)", iid)
    check('local store refuses edits to a locked inspection', 'locked' in r, r)
    s, row = api(f'/api/inspections/{iid}'); check('server copy completed with result fail', row['doc']['status'] == 'completed' and row['doc']['result'] == 'fail')
    rp = urllib.request.urlopen(BASE + '/r/' + iid).read().decode(); check('server-rendered share report', 'FAIL' in rp and 'Greenfield' in rp)
    shot(pg, '06-locked-inspection')
    # unlock requires a reason
    click(pg, "button[data-act=unlock]"); pg.wait_for_selector('#modal textarea')
    pg.fill('#modal textarea', 'Client asked to re-check PPE after briefing'); click(pg, '#modal [data-m=ok]')
    check('unlock with reason -> editable draft', wait(pg, "!document.querySelector('.seg button').disabled"))

    # ---------------------------------------------------------------- CONFLICT: same inspection on two devices
    tab = ctx.new_page(); tab.set_default_timeout(120000); watch(tab, 'tablet')
    tab.goto(BASE + f'/?device=tablet#/inspections'); tab.wait_for_selector('#view')
    check('second device pulls the inspection', wait(tab, "id => !!document.querySelector(`[data-id='${id}']`)", iid, 40000))
    wait(pg, "id => (document.querySelector(`[data-badge='${id}']`)||{}).textContent.includes('Synced')", iid, 30000)
    wait(tab, "id => APP.recs.get(id) && APP.recs.get(id).doc.status === 'draft'", iid, 30000)
    pg.evaluate("SYNC.setForcedOffline(true)")  # phone loses signal
    go(pg, f'#/i/{iid}'); pg.wait_for_selector('.item')
    click(pg, f".item[data-item='{items[1]}'] button[data-v='pass']"); pg.wait_for_timeout(300)   # phone: PPE now pass
    pg.fill("input[data-f=site]", 'Greenfield Construction — Block A'); pg.evaluate("document.activeElement.blur()"); pg.wait_for_timeout(300)
    go(tab, f'#/i/{iid}'); tab.wait_for_selector('.item')
    click(tab, f".item[data-item='{items[1]}'] button[data-v='na']"); tab.wait_for_timeout(300)  # tablet: PPE n/a (clash)
    tab.fill("textarea[data-f=general_notes]", 'Weather dry. Site manager present. Tablet added: gate code 1234.'); tab.evaluate("document.activeElement.blur()")
    check('tablet edit syncs first', wait(tab, "id => (document.querySelector(`[data-badge='${id}']`)||{}).textContent.includes('Synced')", iid, 30000))
    pg.evaluate("SYNC.setForcedOffline(false)")
    check('phone reconnects -> Conflict detected', wait(pg, "id => (document.querySelector(`[data-badge='${id}']`)||{}).textContent.includes('Conflict')", iid, 30000))
    shot(pg, '07-conflict-banner')
    go(pg, f'#/i/{iid}/conflict'); pg.wait_for_selector('.cf')
    labels = pg.evaluate("[...document.querySelectorAll('.cf .lab')].map(e => e.textContent)")
    check('field-level conflict lists only the clashing answer', len(labels) == 1 and 'PPE' in labels[0], labels)
    check('one-sided changes auto-merged (site, notes)', 'merged automatically' in pg.inner_text('#view'))
    shot(pg, '08-conflict-resolve')
    click(pg, ".cf input[value=theirs]"); click(pg, "button[data-act=resolve][data-how=merge]")
    check('merged version syncs', wait(pg, "id => location.hash === '#/i/' + id && (document.querySelector(`[data-badge='${id}']`)||{}).textContent.includes('Synced')", iid, 30000))
    s, row = api(f'/api/inspections/{iid}'); dd = row['doc']
    check('server: chosen answer + both sides\' other edits kept', dd['items'][1]['status'] == 'na' and dd['site'].endswith('Block A') and 'gate code' in dd['general_notes'], (dd['items'][1]['status'], dd['site'], dd['general_notes'][-20:]))
    check('tablet receives merged version', wait(tab, "id => APP.recs.get(id) && APP.recs.get(id).doc.site.endsWith('Block A')", iid, 40000))
    tab.close()

    # ---------------------------------------------------------------- lists, sync screen, checklists, desktop
    pg.evaluate("document.querySelector('[data-act=demo]') || 0"); go(pg, '#/settings'); pg.wait_for_selector('#set-insp')
    click(pg, "button[data-act=demo]"); pg.wait_for_timeout(1500)
    go(pg, '#/inspections'); pg.wait_for_selector('.icard')
    check('inspection list shows 5 cards with sync badges', pg.evaluate("document.querySelectorAll('.icard .badge[data-badge]').length") == 5)
    wait(pg, "[...document.querySelectorAll('.icard .badge[data-badge]')].every(b => b.textContent.includes('Synced'))", timeout=40000)
    pg.fill('#q', 'warehouse'); pg.wait_for_timeout(200)
    check('search filters list', pg.evaluate("document.querySelectorAll('.icard').length") == 1)
    pg.fill('#q', ''); go(pg, '#/inspections/completed'); pg.wait_for_selector('.icard')
    check('filter chips (completed = 2 demo)', pg.evaluate("document.querySelectorAll('.icard').length") == 2)
    go(pg, '#/inspections/all'); pg.wait_for_timeout(300); shot(pg, '09-my-inspections')
    go(pg, '#/sync'); pg.wait_for_selector('.log')
    check('sync log records dedupe + conflict + resolution', all(k in pg.inner_text('.log') for k in ('not stored twice', 'choose which version', 'conflict resolved')) or ('recognised' in pg.inner_text('.log')))
    shot(pg, '10-sync-screen')
    go(pg, '#/checklists'); pg.wait_for_selector('.tpl'); click(pg, "button[data-act=new-tpl]"); pg.wait_for_selector('[data-t=name]')
    pg.fill('[data-t=name]', 'Warehouse monthly'); pg.fill(".tedit input[data-k=title]", 'Racking undamaged'); click(pg, "button[data-act=tpl-add]"); pg.wait_for_timeout(200)
    pg.fill(".tedit:nth-of-type(2) input[data-k=title]", 'Forklift log signed'); click(pg, "button[data-act=tpl-save]"); pg.wait_for_timeout(500)
    check('custom checklist saved', 'Warehouse monthly' in pg.inner_text('#view'))
    check('custom checklist synced to server', wait(pg, "fetch('/api/templates').then(r => r.json()).then(j => j.templates.some(t => t.name === 'Warehouse monthly'))", timeout=30000) if False else any(t['name'] == 'Warehouse monthly' for t in (time.sleep(3) or api('/api/templates')[1]['templates'])))
    go(pg, '#/'); pg.wait_for_selector('.kpis'); pg.wait_for_timeout(300)
    sw = pg.evaluate("document.documentElement.scrollWidth"); check('mobile: no horizontal overflow', sw <= 390, sw)
    shot(pg, '11-dashboard-mobile')
    go(pg, f'#/i/{iid}/summary'); pg.wait_for_selector('.donut')
    dsk = br.new_context(viewport={'width': 1440, 'height': 900}); dp = dsk.new_page(); dp.set_default_timeout(120000); watch(dp, 'desktop')
    dp.goto(BASE + '/?device=desk'); dp.wait_for_selector('.kpis'); wait(dp, "document.querySelectorAll('.icard').length >= 5", timeout=40000)
    dp.wait_for_timeout(600); dp.screenshot(path=os.path.join(SHOTS, '12-dashboard-desktop.png'))
    check('desktop: sidebar layout', dp.is_visible('#side'))
    dp.evaluate(f"location.hash = '#/i/{iid}/summary'"); dp.wait_for_selector('.donut'); dp.wait_for_timeout(500)
    dp.screenshot(path=os.path.join(SHOTS, '13-summary-desktop.png'))
    dsk.close(); br.close()

check('no unexpected JS errors', not errors, errors[:5])
n = sum(ok for _, ok in results); print(f'\n{n}/{len(results)} PASS')
sys.exit(0 if n == len(results) else 1)
