#!/usr/bin/env python3
"""Headless UI check of the PriceEngine dashboard + demo storefront (Playwright, real server).
Usage: PLAYWRIGHT_BROWSERS_PATH=... python3 tools/ui_check.py http://localhost:8172 [shots_dir]
Expects a freshly seeded server (RESET=1 LIVE_TRAFFIC=0, TRACK_RATE/CHECKOUT_RATE raised)."""
import sys, time, os, json, urllib.request
from playwright.sync_api import sync_playwright
B = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8172'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
res = []
def check(n, ok, info=''):
    res.append((n, bool(ok))); print(('PASS ' if ok else 'FAIL ') + n + (('  ' + str(info)) if info and not ok else ''))
def wait(pg, js, t=30):
    t0 = time.time()
    while time.time() - t0 < t:
        try:
            if pg.evaluate(js): return True
        except Exception: pass
        time.sleep(0.15)
    return False
def shot(pg, n, full=False):
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, n + '.png'), full_page=full)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu'])
    errors = []
    def watch(pg):
        pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: m.type == 'error' and not any(c in m.text for c in ('401', '403', '409', '400')) and errors.append('console: ' + m.text))
    ctx = br.new_context(viewport={'width': 1536, 'height': 1024}); pg = ctx.new_page(); watch(pg); pg.set_default_timeout(90000)

    pg.goto(B + '/')
    check('unauthenticated -> login page', wait(pg, "location.pathname === '/login'"))
    pg.fill('[name=password]', 'wrong'); pg.click('button[type=submit]')
    check('wrong password shows error', wait(pg, "!document.getElementById('err').hidden"))
    pg.fill('[name=password]', 'demo'); pg.click('button[type=submit]')
    check('login -> dashboard', wait(pg, "document.querySelectorAll('.kpi').length === 5", 60))
    kp = pg.evaluate("[...document.querySelectorAll('.kpi .v')].map(e => e.textContent)")
    check('KPIs: revenue, AOV, conversion, orders, products analyzed', kp[0].startswith('$') and '%' in kp[2] and kp[4].strip().startswith('36'), kp)
    check('KPI sparklines drawn', pg.evaluate("document.querySelectorAll('.kpi svg.spark polyline').length") == 4)
    n = pg.evaluate("document.querySelectorAll('#rec-card tbody tr[data-rec]').length")
    check('recommendations table rows (top 7)', n == 7, n)
    row = pg.evaluate("(() => { const r = document.querySelector('#rec-card tbody tr'); return [...r.children].map(td => td.textContent.trim()); })()")
    check('row shows demand/stock/conversion/prices/change/confidence', '$' in row[4] and '$' in row[5] and '%' in row[7], row)
    check('pending first: row 1 action is a menu button', pg.evaluate("!!document.querySelector('#rec-card tbody tr [data-menu]')"))
    check('AI insights (4) with counts', pg.evaluate("document.querySelectorAll('.insight').length") == 4)
    check('category performance + sparklines', pg.evaluate("document.querySelectorAll('.cat-spark').length") >= 6)
    check('impact simulation 4 cards + strategy donut', pg.evaluate("document.querySelectorAll('.sim .mini').length") == 4 and pg.evaluate("document.querySelectorAll('.strategy svg circle').length") == 3)
    check('recent activity listed', pg.evaluate("document.querySelectorAll('.acts .a').length") >= 5)
    check('smart pricing card ON + pending count', 'ON' in pg.inner_text('#smart'))
    shot(pg, 'dashboard')

    # filter chips + insight filter
    pg.evaluate("document.querySelector('[data-act=decrease]').click()")
    check('Decrease chip filters table', wait(pg, "[...document.querySelectorAll('#rec-card tbody tr[data-rec]')].every(r => r.textContent.includes('↓'))"))
    pg.evaluate("document.querySelector('[data-act=decrease]').click()")
    wait(pg, "!document.querySelector('[data-act=decrease].on')")
    pg.evaluate("document.querySelector('.insight[data-flag=fast_selling_low_stock]').click()")
    check('insight click filters to that detector', wait(pg, "document.querySelector('#clear-flag') && document.querySelectorAll('#rec-card tbody tr[data-rec]').length >= 1"))
    pg.evaluate("document.querySelector('#clear-flag').click()"); wait(pg, "!document.querySelector('#clear-flag')")

    # menu -> approve
    first = pg.evaluate("(() => { const b = document.querySelector('#rec-card [data-menu]'); const tr = b.closest('tr'); return {id: b.dataset.menu, name: tr.querySelector('.prod b').textContent, rec: tr.children[5].textContent.trim()}; })()")
    pg.evaluate("document.querySelector('#rec-card [data-menu]').click()")
    check('action menu opens', wait(pg, "!!document.querySelector('.menu')"))
    pg.evaluate("document.querySelector('.menu [data-do=approve]').click()")
    check('approve modal shows from -> to', wait(pg, "!!document.querySelector('.modal') && document.querySelector('.modal').textContent.includes('→')"))
    shot(pg, 'approve-modal')
    pg.evaluate("document.querySelector('.modal button[type=submit]').click()")
    check('approved -> toast', wait(pg, "[...document.querySelectorAll('.toast')].some(t => t.textContent.startsWith('Applied'))"))
    st = pg.evaluate(f"fetch('/api/recommendations/{first['id']}').then(r => r.json()).then(r => [r.status, r.product.price, r.recommended_price])")
    check('recommendation applied: status + new price stored', st[0] == 'applied' and st[1] == st[2], st)

    # reject with required reason
    pg.evaluate("document.querySelector('#rec-card [data-menu]').click()"); wait(pg, "!!document.querySelector('.menu')")
    pg.evaluate("document.querySelector('.menu [data-do=reject]').click()"); wait(pg, "!!document.querySelector('.modal textarea')")
    pg.evaluate("document.querySelector('.modal button[type=submit]').click()")
    check('reject needs a reason (form invalid)', pg.evaluate("!!document.querySelector('.modal') && !document.querySelector('.modal textarea').checkValidity()"))
    pg.fill('.modal textarea', 'Waiting for the supplier quote')
    pg.evaluate("document.querySelector('.modal button[type=submit]').click()")
    check('rejected -> toast', wait(pg, "[...document.querySelectorAll('.toast')].some(t => t.textContent.includes('rejected'))"))

    # drawer: details + explanation + signals
    pg.evaluate("document.querySelector('#rec-card tbody tr[data-rec]').click()")
    check('recommendation drawer opens', wait(pg, "!!document.querySelector('.drawer h2')"))
    check('plain-English explanation shown', len(pg.evaluate("document.querySelector('#exp-text').textContent")) > 120)
    check('5 signals with contributions', pg.evaluate("document.querySelectorAll('.drawer .sig').length") == 5)
    check('guard rails + data + history sections', all(k in pg.inner_text('.drawer') for k in ('GUARD RAILS', 'DATA', 'RECOMMENDATION HISTORY')))
    check('AI button disabled without API key', pg.evaluate("document.querySelector('#ai-explain').disabled"))
    shot(pg, 'rec-drawer')
    pg.keyboard.press('Escape'); wait(pg, "!document.querySelector('.drawer')")

    # edit price & approve: note required + limits
    pg.goto(B + '/#/recommendations'); wait(pg, "document.querySelectorAll('.rec-table tbody tr[data-rec]').length > 2")
    check('recommendations page lists open recs', pg.evaluate("document.querySelectorAll('.rec-table tbody tr[data-rec]').length") >= 5)
    pg.evaluate("document.querySelector('.rec-table [data-menu]').click()"); wait(pg, "!!document.querySelector('.menu')")
    pg.evaluate("document.querySelector('.menu [data-do=edit]').click()"); wait(pg, "!!document.querySelector('.modal [name=price]')")
    pg.evaluate("(() => { const i = document.querySelector('.modal [name=price]'); i.value = (Number(i.value) + 1).toFixed(2); })()")
    pg.evaluate("document.querySelector('.modal button[type=submit]').click()")
    check('edited price without note -> error toast', wait(pg, "[...document.querySelectorAll('.toast.err')].some(t => t.textContent.includes('note'))"))
    pg.fill('.modal [name=note]', 'Round to match the catalogue print')
    pg.evaluate("document.querySelector('.modal button[type=submit]').click()")
    check('edited price applied', wait(pg, "[...document.querySelectorAll('.toast.ok')].some(t => t.textContent.startsWith('Applied'))"))
    pg.evaluate("document.querySelector('[data-tab=applied]').click()")
    check('Applied tab shows decisions', wait(pg, "document.querySelectorAll('.rec-table tbody tr[data-rec]').length >= 2"))
    pg.evaluate("document.querySelector('[data-tab=open]').click()"); wait(pg, "document.querySelector('[data-tab=open].on')")

    # run analysis
    pg.goto(B + '/#/dashboard'); wait(pg, "document.querySelectorAll('.kpi').length === 5")
    pg.evaluate("document.querySelector('#run-analysis').click()")
    check('Run Pricing Analysis -> result toast', wait(pg, "[...document.querySelectorAll('.toast')].some(t => t.textContent.startsWith('Analysis done'))", 60))

    # products + drawer + manual price
    pg.goto(B + '/#/products'); wait(pg, "document.querySelectorAll('tr[data-prod]').length >= 30")
    check('products table (36)', pg.evaluate("document.querySelectorAll('tr[data-prod]').length") == 36)
    pg.fill('#p-q', 'yoga'); check('search filters', wait(pg, "document.querySelectorAll('tr[data-prod]').length === 1"))
    pg.evaluate("document.querySelector('tr[data-prod]').click()")
    check('product drawer + 28-day chart', wait(pg, "!!document.querySelector('.drawer svg polyline')"))
    pg.fill('#f-price [name=price]', '1'); pg.fill('#f-price [name=reason]', 'test')
    pg.evaluate("document.querySelector('#f-price button').click()")
    check('price below floor refused', wait(pg, "[...document.querySelectorAll('.toast.err')].some(t => t.textContent.includes('floor'))"))
    shot(pg, 'product-drawer')
    pg.keyboard.press('Escape'); wait(pg, "!document.querySelector('.drawer')")

    # rules
    pg.goto(B + '/#/rules'); wait(pg, "!!document.querySelector('#rules [name=cooldown_hours]')")
    pg.evaluate("document.querySelector('[name=auto_apply]').click()")
    pg.evaluate("document.querySelector('#preview').click()")
    check('rules preview (dry run) shows 0 auto-apply when off', wait(pg, "document.querySelector('#preview-out').textContent.includes('0 would auto-apply')"))
    pg.fill('[name=cooldown_hours]', '-5'); pg.evaluate("document.querySelector('#rules').requestSubmit()")
    check('invalid rule rejected', wait(pg, "[...document.querySelectorAll('.toast.err')].some(t => t.textContent.includes('cooldown_hours'))"))
    pg.fill('[name=cooldown_hours]', '48'); pg.evaluate("document.querySelector('[name=auto_apply]').click()"); pg.evaluate("document.querySelector('#rules').requestSubmit()")
    check('rules saved', wait(pg, "[...document.querySelectorAll('.toast.ok')].some(t => t.textContent.includes('Rules saved'))"))
    check('per-product limits table', pg.evaluate("document.querySelectorAll('.lim-min').length") == 36)
    shot(pg, 'rules', True)

    # analytics + history
    pg.goto(B + '/#/analytics'); check('analytics scatter 36 dots', wait(pg, "document.querySelectorAll('circle.dot').length === 36"))
    shot(pg, 'analytics')
    pg.goto(B + '/#/history'); wait(pg, "!!document.querySelector('#hist table')")
    check('history: price changes incl. approvals by admin', wait(pg, "document.querySelector('#hist').textContent.includes('approved') || document.querySelector('#hist').textContent.includes('override')"))
    rev = pg.evaluate("document.querySelectorAll('[data-revert]').length")
    pg.on('dialog', lambda d: d.accept())
    pg.evaluate("document.querySelector('[data-revert]').click()")
    check('revert latest change', wait(pg, "[...document.querySelectorAll('.toast.ok')].some(t => t.textContent.includes('Reverted'))"))
    pg.evaluate("document.querySelector('[data-t=recs]').click()")
    check('recommendation log tab', wait(pg, "document.querySelectorAll('#hist tr[data-rec]').length > 72"))
    check('CSV export link', pg.evaluate("document.querySelector('a[href=\"/api/history.csv\"]') !== null"))
    shot(pg, 'history')
    pg.goto(B + '/#/integrations'); check('integrations page', wait(pg, "document.body.textContent.includes('Server-to-server ingest')"))
    pg.goto(B + '/#/settings'); check('settings page', wait(pg, "document.body.textContent.includes('Live traffic simulator')"))

    # analyst role
    c2 = br.new_context(viewport={'width': 1400, 'height': 900}); a = c2.new_page(); watch(a); a.set_default_timeout(90000)
    a.goto(B + '/login'); a.fill('[name=username]', 'analyst'); a.fill('[name=password]', 'demo'); a.click('button[type=submit]')
    wait(a, "document.querySelectorAll('.kpi').length === 5", 60)
    a.evaluate("document.querySelector('#rec-card [data-menu]') && document.querySelector('#rec-card [data-menu]').click()")
    check('analyst: approve/reject disabled', wait(a, "!!document.querySelector('.menu') && document.querySelector('.menu [data-do=approve]').disabled && document.querySelector('.menu [data-do=reject]').disabled"))
    c2.close()

    # storefront: real tracking + checkout
    s = ctx.new_page(); watch(s)
    s.goto(B + '/shop'); wait(s, "document.querySelectorAll('.item').length === 36")
    check('shop lists 36 products', s.evaluate("document.querySelectorAll('.item').length") == 36)
    pid = s.evaluate("(() => { const it = [...document.querySelectorAll('.item')].find(i => !i.textContent.includes('Sold out')); it.click(); return it.dataset.id; })()")
    wait(s, "!document.getElementById('pd').hidden"); time.sleep(1.2)
    s.evaluate("document.getElementById('add').click()")
    s.evaluate("document.getElementById('cart-btn').click()"); wait(s, "!!document.getElementById('checkout')")
    s.evaluate("document.getElementById('checkout').click()")
    check('checkout places an order', wait(s, "document.getElementById('msg').textContent.includes('placed')"))
    shot(s, 'shop')
    sid = s.evaluate("PE.session")
    time.sleep(3.5)
    ev = pg.evaluate("fetch('/api/products/%s').then(r => r.json()).then(d => d.stock_moves[0].reason)" % pid)
    check('order decremented stock server-side', ev.startswith('order '), ev)

    # mobile
    m = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); mp = m.new_page(); watch(mp); mp.set_default_timeout(90000)
    mp.goto(B + '/login'); mp.fill('[name=password]', 'demo'); mp.click('button[type=submit]'); wait(mp, "document.querySelectorAll('.kpi').length === 5", 60)
    check('mobile: no horizontal overflow', mp.evaluate("document.documentElement.scrollWidth <= 392"), mp.evaluate("document.documentElement.scrollWidth"))
    shot(mp, 'mobile')
    m.close()
    check('no JS errors', not errors, errors[:5])
    br.close()
print(f"\n{sum(1 for _, o in res if o)}/{len(res)} passed")
sys.exit(0 if all(o for _, o in res) else 1)
