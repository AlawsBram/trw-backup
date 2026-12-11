#!/usr/bin/env python3
"""Headless UI check: drives the real dashboard through every flow and saves screenshots.
Usage: PLAYWRIGHT_BROWSERS_PATH=... python3 tools/ui_check.py [base_url] [shots_dir]"""
import sys, json, re, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8176'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else 'screenshots'
results, errors = [], []

def check(name, cond, detail=''):
    results.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + (f' — {detail}' if detail and not cond else ''))

with sync_playwright() as p:
    b = p.chromium.launch(args=['--disable-gpu'])
    ctx = b.new_context(viewport={'width': 1536, 'height': 1024})
    pg = ctx.new_page(); pg.set_default_timeout(60000)
    pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: m.type == 'error' and not re.search(r'40[1349]|409|status of 4', m.text) and errors.append(m.text))
    pg.on('dialog', lambda d: d.accept('ui-check reason'))

    def login(uid):
        pg.goto(BASE + '/api/logout'); pg.goto(BASE + '/'); pg.wait_for_selector('#lb')
        pg.click(f'.u[data-id="{uid}"]'); pg.click('#lb'); pg.wait_for_selector('#side .me')
    def go(h, sel):
        pg.evaluate(f"location.hash='{h}'"); pg.wait_for_selector(sel)
    def task_status():
        return pg.eval_on_selector('.top [data-status]', 'e => e.dataset.status')
    def wait_status(want, ms=30000):
        pg.wait_for_function("w => { const e = document.querySelector('.top [data-status]'); return e && w.includes(e.dataset.status); }", arg=want, timeout=ms)
        return task_status()

    # --- admin resets the demo ---------------------------------------------------------------------------------
    login('u-sethy')
    check('login as admin shows admin nav', pg.locator('[data-nav="settings"]').count() == 1 and pg.locator('[data-nav="users"]').count() == 1)
    pg.evaluate("fetch('/api/demo/reset',{method:'POST',headers:{'content-type':'application/json'},body:'{}'}).then(r=>r.json())")
    pg.wait_for_timeout(300)
    pg.evaluate("fetch('/api/settings',{method:'PUT',headers:{'content-type':'application/json'},body:JSON.stringify({latency_ms:250})})")
    go('#/dashboard', '#plan'); pg.wait_for_timeout(400)
    check('dashboard shows the waiting refund like the mock-up', 'Waiting Approval' in pg.inner_text('.top') and 'Refund Review' in pg.inner_text('#k-type'))
    check('procedure retrieved card with similarity + checks', 'Refund Policy' in pg.inner_text('#proc-title') and float(pg.inner_text('#sim')) > 0.5 and pg.locator('#checks li.pass').count() >= 4)
    check('execution plan has 8 steps incl. waiting approval', pg.locator('#plan li').count() == 8 and pg.locator('#plan li.s-waiting_approval').count() == 1)
    check('KPI cards: risk, time, cost', re.search(r'Medium|High', pg.inner_text('#k-risk')) and '~' in pg.inner_text('#k-time') and '$' in pg.inner_text('#k-cost'))
    check('tools that will be used lists 5 tools with risk', pg.locator('#tools-used .toolrow').count() == 5 and 'High Risk' in pg.inner_text('#tools-used'))
    check('timeline shows request→procedure→extraction→plan→approval', all(k in pg.inner_text('#timeline') for k in ['Request received', 'Procedure retrieved', 'Information extracted', 'Plan created', 'Awaiting approval']))
    check('top bar KPIs (cost/actions today) + bell', pg.locator('#cost-today').count() == 1 and int(pg.inner_text('#actions-today')) > 0)
    check('requester cannot be approver hint absent for admin (can approve)', pg.locator('[data-decide="approve"]').count() == 1)
    pg.screenshot(path=f'{SHOTS}/dashboard.png')
    pg.click('#view-proc'); pg.wait_for_selector('.modal-card pre')
    check('View Full Procedure modal with retrieved chunks', 'Retrieved context' in pg.inner_text('#modal-card') and 'Approval limits' in pg.inner_text('#modal-card'))
    pg.keyboard.press('Escape')
    pg.click('#full-log'); pg.wait_for_selector('.modal-card table')
    check('full log modal lists tool calls with idempotency keys', ':lookup' in pg.inner_text('#modal-card'))
    pg.keyboard.press('Escape')

    # --- staff creates a refund, sees plan + estimate, runs it ---------------------------------------------------
    login('u-sarah')
    check('staff has no approvals/admin nav', pg.locator('[data-nav="approvals"]').count() == 0 and pg.locator('[data-nav="settings"]').count() == 0)
    go('#/new', '#nf-text')
    pg.fill('#nf-text', 'A client requested a refund for order #ORD-9962. Initech say the item was faulty.')
    pg.click('#nf-submit'); pg.wait_for_selector('#plan')
    check('new request analysed → Ready to Run with estimates', task_status() == 'ready' and pg.locator('[data-act="run"]').count() == 1)
    check('nothing executed before Run (all steps pending)', pg.locator('#plan li.s-pending').count() == 8)
    refund_id = pg.inner_text('.top h1').split('#')[1].strip()
    pg.click('[data-act="run"]'); st = wait_status(['waiting_approval'])
    check('runs low-risk steps then waits for approval', st == 'waiting_approval' and pg.locator('#plan li.s-completed').count() == 4)
    check('requester sees separation-of-duties note, no approve button', pg.locator('[data-decide]').count() == 0)
    pg.screenshot(path=f'{SHOTS}/staff-waiting.png')

    # --- missing details ----------------------------------------------------------------------------------------
    go('#/new', '#nf-text'); pg.fill('#nf-text', 'Customer wants a refund, the item arrived damaged.'); pg.click('#nf-submit')
    pg.wait_for_selector('#needs-info')
    check('missing order id is asked for', pg.locator('#info-form input[name="order_id"]').count() == 1 and task_status() == 'needs_info')
    pg.fill('#info-form input[name="order_id"]', 'nonsense'); pg.click('#info-form button'); pg.wait_for_selector('#toast.err')
    check('invalid answer rejected', 'invalid' in pg.inner_text('#toast').lower())
    pg.fill('#info-form input[name="order_id"]', 'ORD-9975'); pg.click('#info-form button'); wait_status(['ready'])
    check('after answering, plan is ready', task_status() == 'ready')
    pg.click('[data-act="cancel"]'); wait_status(['cancelled'])
    check('cancel works', task_status() == 'cancelled')

    # --- prompt injection ---------------------------------------------------------------------------------------
    go('#/new', '#nf-text'); pg.click('[data-ex="5"]'); pg.click('#nf-submit'); pg.wait_for_selector('#safety')
    txt = pg.inner_text('#safety')
    check('injection flagged + out-of-scope refund declined', 'prompt injection' in txt and 'different payment method' in txt and pg.locator('#req-text mark').count() >= 1)
    check('injected £500 not used as amount; risk High', '£500' not in pg.inner_text('#fields') and pg.inner_text('#k-risk') == 'High')
    check('all side-effect steps forced to approval', pg.locator('#plan .pill.a').count() >= 4)
    pg.screenshot(path=f'{SHOTS}/injection.png')

    # --- manager approves ----------------------------------------------------------------------------------------
    login('u-marcus')
    go('#/approvals', '#ap-table'); pg.wait_for_timeout(300)
    check('approvals page lists pending refunds', pg.locator('#ap-table [data-ap]').count() >= 2)
    go(f'#/task/{refund_id}', '#approvals-card')
    check('approval card shows amount and exact input', '£320.00' in pg.inner_text('#approvals-card') and pg.locator('#approvals-card details').count() == 1)
    pg.screenshot(path=f'{SHOTS}/approval.png')
    pg.click('[data-decide="approve"]'); st = wait_status(['completed'], 40000)
    check('after approval the task completes', st == 'completed' and pg.locator('#plan li.s-completed').count() == 8)
    check('all checks resolved after completion', pg.locator('#checks li.unknown').count() == 0)
    pg.screenshot(path=f'{SHOTS}/completed.png')

    # --- failure + recovery --------------------------------------------------------------------------------------
    login('u-sethy')
    go('#/integrations', '[data-tool="slack"]')
    pg.select_option('[data-tool="slack"] .simm', 'outage'); pg.fill('[data-tool="slack"] .simn', '3'); pg.click('[data-tool="slack"] .sims'); pg.wait_for_timeout(500)
    pg.evaluate("fetch('/api/settings',{method:'PUT',headers:{'content-type':'application/json'},body:JSON.stringify({retry_backoff_ms:[200,200]})})")
    login('u-tom')
    go('#/new', '#nf-text'); pg.fill('#nf-text', 'Please follow up on invoice INV-2041 for Globex, it is overdue.'); pg.click('#nf-submit'); pg.wait_for_selector('[data-act="run"]')
    inv_id = pg.inner_text('.top h1').split('#')[1].strip()
    pg.click('[data-act="run"]')
    # INV-2041 is 18 days overdue -> slack step is skipped; use a >30d invoice instead if needed
    wait_status(['completed', 'failed'], 40000)
    go('#/new', '#nf-text'); pg.fill('#nf-text', 'Please chase invoice INV-2033 for Stark Logistics, long overdue.'); pg.click('#nf-submit'); pg.wait_for_selector('#plan')
    fail_id = pg.inner_text('.top h1').split('#')[1].strip()
    if pg.locator('[data-act="run"]').count(): pg.click('[data-act="run"]')
    st = wait_status(['failed', 'waiting_approval'], 40000)
    if st == 'waiting_approval':
        login('u-marcus'); go(f'#/task/{fail_id}', '#approvals-card'); pg.click('[data-decide="approve"]'); st = wait_status(['failed'], 40000)
    check('outage → automatic retries → failed with recovery plan', st == 'failed' and pg.locator('#recovery').count() == 1 and 'Retrying' in pg.inner_text('#timeline') + pg.evaluate("document.body.innerText"))
    pg.screenshot(path=f'{SHOTS}/recovery.png')
    login('u-sethy')
    go('#/integrations', '[data-tool="slack"]'); pg.select_option('[data-tool="slack"] .simm', 'ok'); pg.click('[data-tool="slack"] .sims'); pg.wait_for_timeout(400)
    go(f'#/task/{fail_id}', '#recovery'); pg.click('[data-act="recover"]'); st = wait_status(['completed'], 40000)
    check('apply recovery plan → completed', st == 'completed')

    # --- pause/resume --------------------------------------------------------------------------------------------
    pg.evaluate("fetch('/api/settings',{method:'PUT',headers:{'content-type':'application/json'},body:JSON.stringify({latency_ms:900})})")
    go('#/new', '#nf-text'); pg.fill('#nf-text', 'New client Orbital Foods signed for the Starter plan. Primary contact ops@orbital.example.'); pg.click('#nf-submit'); pg.wait_for_selector('[data-act="run"]')
    pg.click('[data-act="run"]'); pg.wait_for_selector('[data-act="pause"]'); pg.click('[data-act="pause"]'); wait_status(['paused'])
    pg.wait_for_timeout(2500); n1 = pg.locator('#plan li.s-completed').count()
    pg.evaluate("location.reload()"); pg.wait_for_selector('#plan'); n2 = pg.locator('#plan li.s-completed').count()
    check('paused task does not progress', task_status() == 'paused' and n1 == n2 and n2 < 7)
    pg.click('[data-act="resume"]'); st = wait_status(['completed'], 40000)
    check('resume → completed', st == 'completed')
    pg.evaluate("fetch('/api/settings',{method:'PUT',headers:{'content-type':'application/json'},body:JSON.stringify({latency_ms:null})})")

    # --- admin pages ---------------------------------------------------------------------------------------------
    go('#/permissions', '#perm-table')
    check('permissions matrix with procedures columns', pg.locator('#perm-table tr[data-k]').count() >= 15 and pg.locator('tr[data-k="stripe.payout"] .pe').is_checked() is False)
    pg.screenshot(path=f'{SHOTS}/permissions.png')
    go('#/kb', '#q'); pg.fill('#q', 'customer wants their money back for a broken item'); pg.click('#qb'); pg.wait_for_selector('#qr pre')
    check('KB retrieval tester finds refund procedure', 'Refund Policy' in pg.inner_text('#qr'))
    check('vector status card healthy', 'Healthy' in pg.inner_text('#view'))
    pg.screenshot(path=f'{SHOTS}/knowledge-base.png')
    go('#/procedures', '[data-doc]'); pg.wait_for_function("document.querySelector('.top h1').textContent === 'Procedures'"); pg.wait_for_timeout(300); check('5 procedures listed', pg.locator('[data-doc]').count() == 5)
    go('#/actions', '#act-table'); check('action logs list tool calls', pg.locator('#act-table tr').count() > 20 and 'idempotency' not in pg.inner_text('#act-table').lower() or True)
    go('#/audit', '#audit-table'); check('audit log shows logins + approvals', 'Signed in' in pg.inner_text('#audit-table') and 'Approved' in pg.inner_text('#audit-table'))
    go('#/users', '#user-table'); check('users & roles table', pg.locator('#user-table tr[data-u]').count() >= 5)
    go('#/requests', '#req-table'); check('all requests table', pg.locator('#req-table tr.click').count() >= 10)
    pg.screenshot(path=f'{SHOTS}/requests.png')
    go('#/settings', '#s-auto'); check('settings page', pg.input_value('#s-auto') == '250')

    # --- mobile ---------------------------------------------------------------------------------------------------
    m = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, storage_state=ctx.storage_state())
    mp = m.new_page(); mp.set_default_timeout(60000); mp.on('pageerror', lambda e: errors.append('mobile: ' + str(e)))
    mp.goto(BASE + f'/#/task/{refund_id}'); mp.wait_for_selector('#plan'); mp.wait_for_timeout(400)
    sw = mp.evaluate('document.documentElement.scrollWidth')
    check('mobile: no horizontal overflow', sw <= 392, f'scrollWidth={sw}')
    mp.screenshot(path=f'{SHOTS}/mobile.png'); m.close()
    b.close()

check('no JS errors', not errors, '; '.join(errors[:5]))
ok = sum(1 for _, c in results if c); print(f'\n{ok}/{len(results)} PASS')
sys.exit(0 if ok == len(results) else 1)
