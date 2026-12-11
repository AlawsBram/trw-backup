"""Headless check of the dashboard against a running server.
Usage: DATA=/tmp/jq PORT=8182 node server.js &
       PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/ui_check.py [base]
"""
import os, sys, time, json, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8182'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.join(ROOT, 'screenshots'); os.makedirs(SHOTS, exist_ok=True)
results, errors = [], []

def ok(name, cond, extra=''):
    results.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''), flush=True)

def until(pg, js, timeout=20000):
    end = time.time() + timeout / 1000
    while time.time() < end:
        try:
            v = pg.evaluate(js)
            if v: return v
        except Exception: pass
        pg.wait_for_timeout(200)
    return pg.evaluate(js)

def api(path, method='GET', body=None):
    req = urllib.request.Request(BASE + path, method=method, data=json.dumps(body).encode() if body is not None else None, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req) as r: return json.loads(r.read())

def shot(pg, name, full=False): pg.screenshot(path=os.path.join(SHOTS, name), full_page=full)
def click(pg, sel): pg.evaluate("s => document.querySelector(s).click()", sel)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu'])
    ctx = br.new_context(viewport={'width': 1600, 'height': 1050})
    pg = ctx.new_page(); pg.set_default_timeout(120000)
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.on('console', lambda m: m.type == 'error' and errors.append(m.text))

    # ------------------------------------------------ overview
    pg.goto(BASE + '/#/overview')
    until(pg, "document.querySelectorAll('#kpis .kpi').length === 6 && document.querySelectorAll('#recent tbody tr[data-id]').length === 7")
    k = pg.evaluate("[...document.querySelectorAll('#kpis .lbl')].map(e => e.textContent)")
    ok('overview: 6 KPI cards like the mock-up', k == ['Total Jobs', 'Completed', 'Running', 'Retrying', 'Failed', 'Avg. Duration'], k)
    ok('overview: donut with all 6 states', pg.evaluate("document.querySelectorAll('#donut .legend .li').length") == 6)
    ok('overview: queue depth bars for High/Normal/Low', pg.evaluate("document.querySelectorAll('#depth rect.bar').length") == 3)
    until(pg, "document.querySelectorAll('#rate polyline').length === 3")
    ok('overview: processing-rate chart with 3 series', pg.evaluate("document.querySelectorAll('#rate polyline').length") == 3)
    ok('overview: active workers listed', until(pg, "document.querySelectorAll('#wlist .wk').length >= 4"))
    ok('overview: recent activity + DLQ panel', pg.evaluate("document.querySelectorAll('#activity .act').length > 0 && document.querySelectorAll('#dlqmini .act').length > 0"))
    total = pg.evaluate("document.querySelector('#recent .pg-info').textContent")
    ok('overview: recent jobs paginated (Showing 1 to 7 of N)', total.startswith('Showing 1 to 7 of'), total)
    pg.select_option('#recent [data-f=status]', 'failed')
    ok('overview: status filter works', until(pg, "[...document.querySelectorAll('#recent tbody tr[data-id] .badge.s-failed')].length > 0 && [...document.querySelectorAll('#recent tbody tr[data-id]')].every(r => r.querySelector('.s-failed'))"))
    pg.select_option('#recent [data-f=status]', 'all')
    pg.wait_for_timeout(2500)
    shot(pg, '01-overview.png')

    # ------------------------------------------------ create job via modal -> 202 + id -> drawer
    click(pg, '#create-btn')
    until(pg, "!document.querySelector('#modal').hidden")
    pg.select_option('#cf-type', 'process_image')
    pg.select_option('select[name=priority]', 'high')
    pg.fill('input[name=idem]', 'ui-check-%d' % int(time.time()))
    shot(pg, '02-create-job.png')
    click(pg, '#cf-submit')
    res = until(pg, "!document.querySelector('#cf-result').hidden && document.querySelector('#cf-result').textContent")
    jid = pg.evaluate("document.querySelector('#cf-result [data-open]').dataset.open")
    ok('create: job id returned immediately (Accepted)', 'Accepted' in res and len(jid) == 12, res[:90])
    click(pg, '#cf-result [data-open]')
    until(pg, "!document.querySelector('#drawer').hidden")
    ok('drawer: job completes and shows output image + history', until(pg, "!!document.querySelector('#drawer img.thumb') && document.querySelector('#drawer').textContent.includes('Completed by')", 40000))
    ok('drawer: started/completed timestamps + duration', pg.evaluate("document.querySelector('#drawer .kv').textContent.includes('First started') && /\\d/.test(document.querySelector('#drawer .kv').textContent)"))
    shot(pg, '03-job-drawer.png')
    click(pg, '#drawer [data-close]')

    # ------------------------------------------------ crash scenario from the quick menu
    click(pg, '#create-more'); click(pg, '[data-quick=crash]')
    until(pg, "!document.querySelector('#drawer').hidden && document.querySelector('#drawer h2 .mono')")
    cid = pg.evaluate("document.querySelector('#drawer h2 .mono').textContent")
    ok('crash job: worker dies, job recovered + resumed from checkpoint', until(pg, "document.querySelector('#drawer').textContent.includes('returned to the queue') && document.querySelector('#drawer').textContent.includes('Completed by')", 60000), cid)
    d = api('/api/jobs/' + cid)
    ok('crash job: 2 attempts (abandoned, succeeded) on different workers, rows not duplicated', [a['outcome'] for a in d['attempts']] == ['abandoned', 'succeeded'] and d['attempts'][0]['worker_id'] != d['attempts'][1]['worker_id'] and d['imported'] == d['job']['result']['imported'])
    shot(pg, '04-crash-recovered.png')
    click(pg, '#drawer [data-close]')

    # ------------------------------------------------ jobs page: cancel a delayed pending job
    pend = api('/api/jobs', 'POST', {'type': 'send_email', 'payload': {'to': 'later@example.com'}, 'delay_ms': 600000})['id']
    pg.goto(BASE + '/#/jobs')
    until(pg, "document.querySelectorAll('#jt tbody tr[data-id]').length === 20")
    pg.fill('#jt [data-f=q]', pend)
    until(pg, "document.querySelectorAll('#jt tbody tr[data-id]').length === 1")
    click(pg, '#jt [data-more="%s"]' % pend)
    until(pg, "!!document.querySelector('.rowmenu')")
    click(pg, '.rowmenu [data-a=cancel]')
    ok('jobs: pending job cancelled from the row menu', until(pg, "document.querySelector('#jt tbody tr[data-id] .s-cancelled')") and api('/api/jobs/' + pend)['job']['status'] == 'cancelled')
    pg.fill('#jt [data-f=q]', '')
    pg.wait_for_timeout(1500)
    shot(pg, '05-jobs.png')

    # ------------------------------------------------ workers page: kill a busy worker
    api('/api/jobs/bulk', 'POST', {'type': 'generate_report', 'payload': {'report': 'sales_summary', 'rows': 60000}, 'count': 3, 'priority': 'high'})
    pg.goto(BASE + '/#/workers')
    wid = until(pg, "(document.querySelector('.wcard .wjob') || {}).closest && document.querySelector('.wcard .wjob').closest('.wcard').dataset.wid", 30000)
    ok('workers: cards show the jobs each worker is processing', bool(wid), wid)
    shot(pg, '06-workers.png', True)
    held = [j['id'] for w in api('/api/workers') if w['id'] == wid for j in w['jobs']]
    pg.on('dialog', lambda dlg: dlg.accept())
    pg.click('[data-wa=kill][data-w="%s"]' % wid)
    ok('workers: killed worker shows as crashed', until(pg, "document.querySelector('.wcard[data-wid=\"%s\"]')?.textContent.includes('Crashed')" % wid, 20000))
    def recovered():
        end = time.time() + 40
        while time.time() < end:
            ds = [api('/api/jobs/' + h) for h in held]
            if all(any(a['outcome'] == 'abandoned' and a['worker_id'] == wid for a in d['attempts']) and d['job']['worker_id'] != wid for d in ds): return True
            time.sleep(0.5)
        return False
    ok('workers: its jobs are recovered by other workers once the leases expire', bool(held) and recovered(), held)
    ok('workers: supervisor starts a replacement', until(pg, "[...document.querySelectorAll('.wcard')].filter(c => /Idle|Processing/.test(c.textContent) && c.querySelector('[data-wa=kill]')).length >= 4", 20000))

    # ------------------------------------------------ job types: edit a cap
    pg.goto(BASE + '/#/types')
    until(pg, "document.querySelectorAll('#tt tr').length === 4")
    pg.fill('#tt tr[data-t=import_data] [data-k=max_running]', '1')
    click(pg, '#tt [data-save=import_data]')
    ok('types: per-type concurrency limit saved', until(pg, "1") and (lambda: (time.sleep(1), [t for t in api('/api/types') if t['type'] == 'import_data'][0]['max_running'] == 1)[1])())
    ok('types: retry delay schedule shown', 'DLQ' in pg.evaluate("document.querySelector('#tt').textContent"))
    shot(pg, '07-types.png')
    api('/api/types/import_data', 'PATCH', {'max_running': 2})

    # ------------------------------------------------ DLQ: inspect + retry
    pg.goto(BASE + '/#/dlq')
    until(pg, "document.querySelectorAll('#dt tbody tr[data-id]').length > 0")
    did = pg.evaluate("document.querySelector('#dt tbody tr[data-id]').dataset.id")
    shot(pg, '08-dlq.png')
    pg.evaluate("document.querySelector('#dt tbody tr[data-id] td.mono').click()")
    until(pg, "!document.querySelector('#drawer').hidden && document.querySelector('#drawer').textContent.includes('Dead Letter')")
    ok('dlq: drawer shows attempts + final error', pg.evaluate("document.querySelectorAll('#drawer table tbody tr').length >= 1 && !!document.querySelector('#drawer .alert-row')"))
    click(pg, '#drawer [data-ja=retry]')
    ok('dlq: manual retry puts the job back in the queue', until(pg, "1") and (lambda: (time.sleep(1.2), not api('/api/jobs/' + did)['job']['in_dlq'])[1])())
    click(pg, '#drawer [data-close]')

    # ------------------------------------------------ metrics / schedules / settings / alerts
    pg.goto(BASE + '/#/metrics')
    until(pg, "document.querySelectorAll('#mk .card').length === 5 && document.querySelectorAll('#m3 tr').length >= 4")
    mk = pg.evaluate("[...document.querySelectorAll('#mk .card > div:first-child')].map(e => e.textContent)")
    ok('metrics: completion rate, failure rate, avg time, retries, queue size', mk == ['Completion rate', 'Failure rate', 'Avg processing time', 'Retry count', 'Current queue size'], mk)
    shot(pg, '09-metrics.png')
    pg.goto(BASE + '/#/schedules')
    until(pg, "document.querySelectorAll('#st tr').length >= 2")
    pg.fill('#sf input[name=name]', 'UI check digest'); pg.fill('#sf input[name=every]', '30')
    pg.evaluate("document.querySelector('#sf').requestSubmit()")
    ok('schedules: new schedule added', until(pg, "document.querySelector('#st').textContent.includes('UI check digest')"))
    shot(pg, '10-schedules.png')
    pg.goto(BASE + '/#/settings')
    until(pg, "document.querySelectorAll('#sg input').length >= 10")
    pg.fill('#sg input[name=heartbeat_ms]', '5000')
    pg.evaluate("document.querySelector('#setf').requestSubmit()")
    ok('settings: unsafe heartbeat (> lease/2) is rejected', until(pg, "document.querySelector('#set-err').textContent.includes('half the lease')"))
    pg.fill('#sg input[name=heartbeat_ms]', '1500')
    pg.evaluate("document.querySelector('#setf').requestSubmit()")
    until(pg, "document.querySelector('#set-err').textContent === ''")
    shot(pg, '11-settings.png')
    pg.goto(BASE + '/#/alerts')
    ok('alerts: system events listed', until(pg, "document.querySelectorAll('#sev .act').length > 0"))
    shot(pg, '12-alerts.png')

    # ------------------------------------------------ env filter + mobile
    pg.goto(BASE + '/#/overview')
    pg.select_option('#env-top', 'staging')
    ok('environment filter: staging jobs only', until(pg, "document.querySelectorAll('#recent tbody tr[data-id]').length > 0") and all(j['env'] == 'staging' for j in api('/api/jobs?env=staging&limit=7')['rows']))
    pg.select_option('#env-top', 'all')
    m = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True).new_page(); m.set_default_timeout(120000)
    m.on('pageerror', lambda e: errors.append('mobile: ' + str(e)))
    m.goto(BASE + '/#/overview')
    until(m, "document.querySelectorAll('#kpis .kpi').length === 6")
    m.wait_for_timeout(1500)
    ok('mobile: no horizontal overflow', m.evaluate("document.documentElement.scrollWidth <= 390"), m.evaluate("document.documentElement.scrollWidth"))
    m.screenshot(path=os.path.join(SHOTS, '13-mobile.png'))
    m.evaluate("document.querySelector('#menu-btn').click()")
    ok('mobile: menu opens the sidebar', until(m, "document.querySelector('#side').classList.contains('open')"))

    errs = [e for e in errors if 'ERR_' not in e and 'status of 400' not in e]   # 400 = the deliberately rejected unsafe setting
    ok('no JS errors', not errs, errs[:5])
    br.close()

print('\n%d/%d PASS' % (sum(r for _, r in results), len(results)))
sys.exit(0 if all(r for _, r in results) else 1)
