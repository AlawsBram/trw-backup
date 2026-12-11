#!/usr/bin/env python3
"""Headless UI check of the Affinity dashboard + Meridian storefront (Playwright, real server).
Usage: PLAYWRIGHT_BROWSERS_PATH=... python3 tools/ui_check.py http://localhost:8171 [shots_dir]
Expects a freshly seeded server (RESET=1 LIVE_TRAFFIC=0 AUTH_RATE=1000)."""
import sys, time, os, json, urllib.request
from playwright.sync_api import sync_playwright
B = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8171'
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
def ev(pg, js): return pg.evaluate(js)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu'])
    errors = []
    def watch(pg, tag):
        pg.on('pageerror', lambda e: errors.append(tag + ' pageerror: ' + str(e)))
        pg.on('console', lambda m: m.type == 'error' and not any(c in m.text for c in ('401', '409', '400')) and errors.append(tag + ' console: ' + m.text))

    # ================= storefront =================
    sctx = br.new_context(viewport={'width': 1440, 'height': 960}); sp = sctx.new_page(); watch(sp, 'shop'); sp.set_default_timeout(90000)
    sp.goto(B + '/shop')
    check('shop: consent banner shown to a new visitor', wait(sp, "!document.getElementById('consent').hidden"))
    shot(sp, 'shop-consent')
    sp.click('#c-ess')
    check('essential only: non-personalised recs', wait(sp, "document.querySelector('#recs-home .mode') && document.querySelector('#recs-home .mode').textContent.includes('non')"))
    sp.click('#cats a:has-text("Electronics")'); time.sleep(1)
    st = json.loads(ev(sp, "fetch('/api/me/profile').then(r => r.text())"))
    check('essential only: nothing recorded', st['events'] == 0, st)
    sp.goto(B + '/shop#/me'); wait(sp, "!!document.getElementById('tog')")
    sp.click('#tog')
    check('turn personalisation on from Your profile', wait(sp, "document.querySelector('.consentbox') && document.querySelector('.consentbox').textContent.includes('ON')"))
    sp.goto(B + '/shop#/')
    check('cold start mode for a new profile', wait(sp, "document.querySelector('#recs-home .mode') && document.querySelector('#recs-home .mode').textContent.includes('cold')"))
    sp.click('#cats a:has-text("Shoes")')
    wait(sp, "document.querySelectorAll('#grid .card').length >= 8")
    check('category page lists Shoes', ev(sp, "document.getElementById('gtitle').textContent") == 'Shoes')
    sp.click('#filters label:has-text("Summit") input'); time.sleep(0.8)
    check('brand filter narrows the grid', wait(sp, "[...document.querySelectorAll('#grid .cb')].every(e => e.textContent.includes('SUMMIT') || e.textContent.toLowerCase().includes('summit'))"))
    sp.click('#clearf'); time.sleep(0.5)
    sp.click('#grid .card a[data-pid="sh-trail"]')
    check('product page opens', wait(sp, "document.querySelector('.info h1') && document.querySelector('.info h1').textContent.includes('Ridge')"))
    for i in range(8): sp.mouse.wheel(0, 220); sp.mouse.move(300 + i * 10, 300); time.sleep(0.9)
    sp.click('#rev-tab'); sp.click('.thumbs .t1'); sp.click('.sizes .chip >> nth=2')
    check('live meter shows active seconds + scroll', wait(sp, "/Measuring interest: \\d+ s/.test(document.getElementById('live').textContent) && +document.getElementById('live').textContent.match(/(\\d+) s/)[1] >= 5", 20), ev(sp, "document.getElementById('live').textContent"))
    shot(sp, 'shop-product', True)
    sp.click('#atc')
    check('add to cart updates cart count', wait(sp, "document.getElementById('cart-n').textContent === '1'"))
    sp.goto(B + '/shop#/')
    wait(sp, "document.querySelectorAll('#recs-home .card').length >= 6")
    ids = ev(sp, "[...document.querySelectorAll('#recs-home .card')].map(c => c.dataset.id)")
    check('in-cart product is not recommended', 'sh-trail' not in ids, ids)
    cats = ev(sp, "[...document.querySelectorAll('#recs-home .cb')].map(e => e.textContent)")
    check('recs explain themselves (reason chips)', ev(sp, "document.querySelectorAll('#recs-home .why').length") == len(ids))
    check('profile summary line shown above recs', 'Shoes' in ev(sp, "document.querySelector('#recs-home .psum').textContent"))
    shot(sp, 'shop-home', True)
    first = ids[0]
    sp.click(f'#recs-home .card[data-id="{first}"] .dismiss')
    time.sleep(2)
    check('"Not interested" removes it and it does not come back', wait(sp, f"document.querySelectorAll('#recs-home .card').length >= 6 && ![...document.querySelectorAll('#recs-home .card')].some(c => c.dataset.id === '{first}')", 15))
    sp.goto(B + '/shop#/me'); wait(sp, "document.querySelectorAll('.tbl tbody tr').length >= 1")
    me = ev(sp, "({cat: document.querySelector('.pbox .bar span').textContent, rows: [...document.querySelectorAll('.tbl tbody tr')].map(r => r.textContent)})")
    check('Your profile: Shoes is the top category', me['cat'] == 'Shoes', me)
    check('Your profile: Ridge Trail Runner is In cart', any('Ridge Trail Runner' in r and 'In cart' in r for r in me['rows']), me)
    shot(sp, 'shop-profile', True)
    sp.click('#acct-btn'); sp.fill('#lf [name=email]', 'leo@example.com'); sp.fill('#lf [name=password]', 'demo1234'); sp.click('#lf button')
    check('sign in merges anonymous behaviour', wait(sp, "document.getElementById('toast').textContent.includes('merged')"), ev(sp, "document.getElementById('toast').textContent"))
    check('account button shows the customer', wait(sp, "document.getElementById('acct-btn').textContent === 'Leo'"))
    sp.goto(B + '/shop#/me'); wait(sp, "document.querySelectorAll('.tbl tbody tr').length >= 1")
    check('merged profile contains the anonymous cart product', 'Ridge Trail Runner' in ev(sp, "document.querySelector('.tbl').textContent"))
    sp.click('#cart-btn'); sp.click('#checkout')
    check('checkout places the order', wait(sp, "document.getElementById('toast').textContent.includes('Order placed')") and ev(sp, "document.getElementById('cart-n').textContent") == '0')
    sp.click('#acct-btn'); sp.click('#logout')
    check('sign out -> fresh anonymous profile', wait(sp, "document.getElementById('acct-btn').textContent === 'Sign in'") and json.loads(ev(sp, "fetch('/api/me/profile').then(r => r.text())"))['events'] <= 2)
    # mobile shop
    mctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); mp = mctx.new_page(); watch(mp, 'mshop'); mp.set_default_timeout(90000)
    mp.goto(B + '/shop'); wait(mp, "!document.getElementById('consent').hidden"); mp.click('#c-all'); wait(mp, "document.querySelectorAll('#grid .card').length > 10")
    check('mobile shop: no horizontal overflow', ev(mp, "document.documentElement.scrollWidth") <= 392, ev(mp, "document.documentElement.scrollWidth"))
    mp.goto(B + '/shop#/p/el-earbuds'); wait(mp, "!!document.querySelector('.info h1')"); time.sleep(1)
    check('mobile product page: no horizontal overflow', ev(mp, "document.documentElement.scrollWidth") <= 392, ev(mp, "document.documentElement.scrollWidth"))
    shot(mp, 'shop-mobile')
    mctx.close()

    # ================= dashboard =================
    ctx = br.new_context(viewport={'width': 1536, 'height': 1024}); pg = ctx.new_page(); watch(pg, 'dash'); pg.set_default_timeout(90000)
    pg.goto(B + '/')
    check('dashboard: unauthenticated -> login', wait(pg, "location.pathname === '/login'"))
    pg.fill('[name=password]', 'wrong'); pg.click('button[type=submit]')
    check('wrong password -> error', wait(pg, "!document.getElementById('err').hidden"))
    pg.fill('[name=password]', 'demo'); pg.click('button[type=submit]')
    check('overview: 6 KPI cards', wait(pg, "document.querySelectorAll('.kpi').length === 6", 60))
    kp = ev(pg, "[...document.querySelectorAll('.kpi .v')].map(e => e.textContent)")
    check('KPIs formatted (users, mm:ss, %, $)', kp[0].replace(',', '').isdigit() and ':' in kp[3] and kp[4].endswith('%') and kp[5].startswith('$'), kp)
    check('KPI sparklines', ev(pg, "document.querySelectorAll('.kpi svg.spark polyline').length") == 6)
    check('activity chart with 3 series', ev(pg, "document.querySelectorAll('svg.line polyline').length") == 3)
    check('3 donuts (sources, devices, segments)', ev(pg, "document.querySelectorAll('svg.donut').length") == 3)
    check('traffic sources legend', ev(pg, "document.querySelector('.r1 .card:nth-child(2) .legend').textContent").count('%') >= 4)
    check('interests by category (6 bars)', ev(pg, "document.querySelectorAll('.r2 .card:nth-child(2) .bars li').length") == 6)
    check('purchase funnel 5 steps', ev(pg, "document.querySelectorAll('svg.funnel polygon').length") == 5)
    check('top viewed products 5 rows', ev(pg, "document.querySelectorAll('.r3 .tbl tbody tr').length") == 5)
    check('AI insights (>= 2)', ev(pg, "document.querySelectorAll('.insight').length") >= 2)
    shot(pg, 'dashboard')
    s7 = ev(pg, "document.querySelectorAll('.kpi .v')[2].textContent")
    pg.select_option('#days', '30')
    check('date range 30 days re-renders', wait(pg, "document.querySelectorAll('svg.line circle').length === 90") and ev(pg, "document.querySelectorAll('.kpi .v')[2].textContent") != s7)
    for href in ('#pdf', '#csv'):
        u = ev(pg, f"document.querySelector('{href}').href")
        st = ev(pg, f"fetch('{u}').then(r => r.status + ' ' + r.headers.get('content-type'))")
        check(f'export {href[1:]} link works', st.startswith('200') and ('pdf' in st if href == '#pdf' else 'csv' in st), st)
    # users
    pg.click('#nav a[href="#/users"]')
    check('users table', wait(pg, "document.querySelectorAll('#utbl tbody tr').length > 50"))
    pg.fill('#uq', 'Maya')
    check('user search', wait(pg, "document.querySelectorAll('#utbl tbody tr').length === 1 && document.querySelector('#utbl tbody tr').textContent.includes('Maya')"))
    pg.click('#utbl tbody tr')
    check('user detail: summary + interests + 8 recs', wait(pg, "document.querySelector('.aibox .sum') && document.querySelectorAll('.recs li').length === 8"))
    check('user detail: score breakdown stacks + stages', ev(pg, "document.querySelectorAll('.stack em').length") > 3 and ev(pg, "document.querySelectorAll('.u2 .stage').length") > 1)
    check('user detail: merged anonymous history noted', 'Merged anonymous history' in ev(pg, "document.querySelector('.aibox').textContent"))
    check('user detail: timeline', ev(pg, "document.querySelectorAll('.tl li').length") > 10)
    shot(pg, 'user-profile', True)
    # segments / funnels / products / audiences
    pg.click('#nav a[href="#/segments"]'); check('segments: 5 cards', wait(pg, "document.querySelectorAll('.seg-card').length === 5"))
    pg.click('.seg-card >> nth=2'); check('segment card -> filtered users', wait(pg, "location.hash.includes('segment=') && document.querySelectorAll('#utbl tbody tr').length >= 1"))
    pg.click('#nav a[href="#/funnels"]'); wait(pg, "!!document.getElementById('fcat')")
    pg.select_option('#fcat', 'Shoes'); check('funnel by category', wait(pg, "document.querySelectorAll('.fun .card:nth-child(2) tbody tr').length === 6"))
    pg.click('#nav a[href="#/products"]'); check('products engagement table', wait(pg, "document.querySelectorAll('.tbl tbody tr').length >= 30"))
    pg.click('#nav a[href="#/audiences"]'); check('audiences', wait(pg, "document.querySelectorAll('.tbl tbody tr').length >= 4"))
    # reports
    pg.click('#nav a[href="#/reports"]'); wait(pg, "document.querySelectorAll('.bars.big li').length === 3")
    ev_ = ev(pg, "[...document.querySelectorAll('.bars.big li b')].map(b => parseFloat(b.textContent))")
    check('evaluation: behaviour beats purchases-only and popularity', ev_[0] > ev_[1] and ev_[0] > ev_[2], ev_)
    r1 = ev(pg, "document.getElementById('ratio').textContent")
    pg.fill('#l-d', '20'); pg.dispatch_event('#l-d', 'input'); pg.uncheck('#l-c')
    check('intent lab reacts to sliders', wait(pg, f"document.getElementById('ratio').textContent !== {json.dumps(r1)}") and '×' in r1, r1)
    shot(pg, 'reports')
    # events (live SSE)
    pg.click('#nav a[href="#/events"]'); wait(pg, "document.querySelectorAll('#etbl tbody tr').length > 10")
    sp.goto(B + '/shop#/p/hl-throw'); time.sleep(1)
    check('events: live row arrives over SSE', wait(pg, "[...document.querySelectorAll('#etbl tbody tr')].slice(0, 6).some(r => r.textContent.includes('Waffle Knit Throw'))", 20))
    shot(pg, 'events')
    # settings
    pg.click('#nav a[href="#/settings"]'); wait(pg, "!!document.querySelector('#sf input[data-k=half_life_days]')")
    pg.fill('#sf input[data-k=accidental_points]', '5'); pg.click('#sf button[type=submit]')
    check('settings: invalid weight refused', wait(pg, "!document.getElementById('serr').hidden && document.getElementById('serr').textContent.includes('Accidental')"))
    pg.fill('#sf input[data-k=accidental_points]', '0.05'); pg.fill('#sf input[data-k=half_life_days]', '10'); pg.click('#sf button[type=submit]')
    check('settings: saved', wait(pg, "[...document.querySelectorAll('.toast')].some(t => t.textContent.includes('saved'))"))
    saved = json.loads(ev(pg, "fetch('/api/admin/settings').then(r => r.text())"))['settings']['half_life_days']
    check('settings persisted', saved == 10, saved)
    pg.click('#sreset'); wait(pg, "[...document.querySelectorAll('.toast')].some(t => t.textContent.includes('Defaults'))")
    shot(pg, 'settings')
    # mobile dashboard
    m2 = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); m2.add_cookies(ctx.cookies()); mp2 = m2.new_page(); watch(mp2, 'mdash'); mp2.set_default_timeout(90000)
    mp2.goto(B + '/'); wait(mp2, "document.querySelectorAll('.kpi').length === 6", 60); time.sleep(1)
    check('mobile dashboard: no horizontal overflow', ev(mp2, "document.documentElement.scrollWidth") <= 392, ev(mp2, "document.documentElement.scrollWidth"))
    mp2.click('#menu'); check('mobile: menu opens nav', wait(mp2, "getComputedStyle(document.getElementById('nav')).display !== 'none'"))
    shot(mp2, 'dashboard-mobile')
    m2.close()
    check('no JS errors', not errors, errors[:5])
    br.close()

print(f"\n{sum(1 for _, ok in res if ok)}/{len(res)} PASS")
sys.exit(0 if all(ok for _, ok in res) else 1)
