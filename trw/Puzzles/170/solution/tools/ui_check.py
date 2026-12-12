#!/usr/bin/env python3
"""Headless UI check for AI Website Critic. Drives the real dashboard in Chromium against a running server.
Usage: PLAYWRIGHT_BROWSERS_PATH=... python3 tools/ui_check.py [base_url] [password]
Needs a server with the 3 demo sites seeded (default `npm start`). Runs one real audit through the UI."""
import sys, time, json, urllib.request
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8170'
PW = sys.argv[2] if len(sys.argv) > 2 else 'demo'
OUT = '/tmp/critic-ui'
results, errors = [], []

def check(name, ok, detail=''):
    results.append((name, bool(ok), detail)); print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail and not ok else ''), flush=True)

def poll(pg, js, timeout=30, every=0.3):
    t = time.time()
    while time.time() - t < timeout:
        try:
            v = pg.evaluate(js)
            if v: return v
        except Exception:
            pass
        time.sleep(every)
    return None

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 1536, 'height': 1024}, accept_downloads=True)
    pg = ctx.new_page(); pg.set_default_timeout(120000)
    pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: m.type == 'error' and errors.append('console: ' + m.text))
    pg.on('dialog', lambda d: d.accept())

    # --- login ---
    pg.goto(B + '/'); check('unauthenticated / redirects to login', '/login' in pg.url, pg.url)
    pg.fill('#pw', 'wrong'); pg.click('button.btn.pri')
    check('wrong password shows an error', poll(pg, "document.querySelector('#msg').textContent.toLowerCase().includes('password') || document.querySelector('#msg').textContent.toLowerCase().includes('invalid')", 10))
    errors.clear()  # the deliberate 401 logs a console error
    pg.fill('#pw', PW); pg.click('button.btn.pri')
    check('login lands on the dashboard', poll(pg, "!!document.querySelector('.ring b')", 30))

    # --- dashboard like the mock-up ---
    st = pg.evaluate("""() => ({ ring: document.querySelector('.ring b').textContent, tiles: document.querySelectorAll('.tile').length,
      imps: document.querySelectorAll('.imp').length, thumbs: document.querySelectorAll('.thumbs button').length,
      recent: document.querySelectorAll('#recent a').length, nav: [...document.querySelectorAll('#nav a')].map(a => a.textContent.trim()),
      summary: document.querySelector('.summary p').textContent, band: document.querySelector('.band').textContent })""")
    check('overall score ring shows x.x', len(st['ring']) == 3 and st['ring'][1] == '.', st['ring'])
    check('10 category score tiles', st['tiles'] == 10, st['tiles'])
    check('>= 10 improvements listed', st['imps'] >= 10, st['imps'])
    check('6 screenshot thumbnails', st['thumbs'] >= 6, st['thumbs'])
    check('3 recent audits in the sidebar', st['recent'] >= 3, st['recent'])
    check('nav has the mock-up sections', st['nav'] == ['Dashboard', 'New Audit', 'Audits History', 'Reports', 'Templates', 'Settings'], st['nav'])
    check('summary is real text (no placeholder)', len(st['summary']) > 80 and '{{' not in st['summary'] and 'undefined' not in st['summary'], st['summary'][:80])
    check('score band label', any(b in st['band'] for b in ['Excellent', 'Good', 'Fair', 'Poor', 'Critical', 'Weak']), st['band'])
    imgs = poll(pg, "[...document.querySelectorAll('#pimg, .thumbs img, #recent img')].every(i => i.complete && i.naturalWidth > 100) && document.querySelectorAll('.thumbs img').length", 30)
    check('preview + thumbnails + sidebar images all load', imgs)
    pg.screenshot(path=f'{OUT}/ui_dashboard.png')

    # device toggle
    src0 = pg.get_attribute('#pimg', 'src')
    pg.click('[data-dev=mobile]'); time.sleep(0.4)
    check('device toggle -> phone screenshot', 'mobile_hero' in pg.get_attribute('#pimg', 'src') and pg.get_attribute('[data-dev=mobile]', 'aria-pressed') == 'true')
    pg.click('[data-dev=tablet]'); time.sleep(0.4); check('device toggle -> tablet screenshot', 'tablet_hero' in pg.get_attribute('#pimg', 'src'))
    pg.click('.thumbs button:nth-child(2)'); time.sleep(0.4); check('thumbnail click swaps the preview', pg.get_attribute('#pimg', 'src') != src0 and pg.evaluate("document.querySelector('.thumbs button:nth-child(2)').classList.contains('on')"))
    pg.click('#pimg'); check('preview opens a lightbox', poll(pg, "!!document.querySelector('.lightbox img') && document.querySelector('.lightbox img').complete", 10))
    pg.keyboard.press('Escape'); poll(pg, "!document.querySelector('.lightbox')", 3)
    if pg.evaluate("!!document.querySelector('.lightbox')"): pg.click('.lightbox')
    check('lightbox closes', poll(pg, "!document.querySelector('.lightbox')", 5))
    pg.click('[data-dev=desktop]')

    # priority filter + expand
    pg.select_option('#prio', 'high'); time.sleep(0.3)
    chips = pg.evaluate("[...document.querySelectorAll('#tabbody .imp .chip')].map(c => c.textContent)")
    check('priority filter shows only High', len(chips) >= 1 and all(c == 'High' for c in chips), chips)
    pg.select_option('#prio', 'all'); time.sleep(0.3)
    pg.locator('#tabbody .imp button').first.click(); time.sleep(0.3)
    det = pg.evaluate("(document.querySelector('#tabbody .det')||{}).textContent || ''")
    check('improvement expands: problem / why / recommendation / outcome / evidence', all(k in det for k in ['Problem:', 'Why it matters:', 'Recommendation:', 'Expected outcome:', 'evidence:']), det[:120])

    # tabs
    pg.click('[data-tab=categories]'); time.sleep(0.3)
    check('category review tab: 10 categories with verdicts', pg.evaluate("document.querySelectorAll('#tabbody [id^=cat-]').length") == 10)
    pg.click('[data-tab=checks]'); time.sleep(0.3)
    n = pg.evaluate("document.querySelectorAll('#tabbody .chk').length"); check('measured checks tab lists >= 30 checks', n >= 30, n)
    pg.click('#showprompt'); check('prompt transparency modal shows the expert-panel prompt', poll(pg, "(document.querySelector('.modal pre')||{}).textContent?.includes('CONVERSION RATE')", 10))
    pg.click('.modal [data-close]'); time.sleep(0.3)
    pg.click('[data-tab=context]'); time.sleep(0.3)
    check('business context tab has a 5-second-test first impression', 'First impression' in pg.inner_text('#tabbody'))
    pg.click('.tile[data-cat=accessibility]'); time.sleep(0.4)
    check('clicking a score tile opens that category review', pg.evaluate("document.querySelector('[data-tab=categories]').classList.contains('on') && !!document.querySelector('#cat-accessibility')"))

    # PDF export
    with pg.expect_download() as dl:
        pg.click('a.btn[href$="report.pdf"]')
    path = dl.value.path(); head = open(path, 'rb').read(8)
    check('Export Report downloads a PDF', head.startswith(b'%PDF-'), head)
    aid = pg.evaluate("App.S.audit.id")

    # share with client -> outbox email
    pg.click('[data-step=share]'); poll(pg, "!!document.querySelector('#sto')", 5)
    share_path = pg.evaluate("document.querySelector('.modal a[target=_blank]').getAttribute('href')")
    pg.fill('#sto', 'owner-ui-check@example.com'); pg.click('.modal .btn.pri')
    check('share modal emails the report (outbox)', poll(pg, "[...document.querySelectorAll('.toast')].some(t => t.textContent.includes('owner-ui-check@example.com'))", 20))
    check('delivery card shows the email as sent', poll(pg, "[...document.querySelectorAll('.deliv .dv')].some(d => d.textContent.includes('Email') && d.textContent.includes('sent'))", 10))

    # public share link (no cookie)
    pub = br.new_context(); pp = pub.new_page()
    r = pp.goto(B + share_path)
    check('public share link renders the report without login', r.status == 200 and 'prioritised improvements' in pp.content())
    r2 = pp.goto(B + share_path[:-3] + 'abc'); check('tampered share link is 404', r2.status == 404, r2.status)
    r3 = pp.goto(B + '/api/audits'); check('API without cookie is 401', r3.status == 401, r3.status)
    pub.close()

    # --- run a real audit through the New Audit page ---
    pg.goto(B + '/#new'); poll(pg, "!!document.querySelector('#nf')", 10)
    check('new audit page offers the demo sites', pg.evaluate("document.querySelectorAll('[data-demo]').length") == 3)
    pg.fill('#nurl', 'http://10.1.2.3/'); pg.click('#nf .btn.pri')
    check('private address rejected with a message', poll(pg, "[...document.querySelectorAll('.toast.err')].some(t => /private/i.test(t.textContent))", 10))
    errors[:] = [e for e in errors if '400' not in e]
    pg.click('[data-demo]:nth-child(1)'); pg.uncheck('#nemail'); pg.click('#nf .btn.pri')
    check('run audit -> live progress view', poll(pg, "location.hash.startsWith('#audit/') && (!!document.querySelector('.stagelist') || !!document.querySelector('.ring b'))", 20))
    saw_progress = poll(pg, "(()=>{const b=document.querySelector('.progress');return b ? +b.getAttribute('aria-valuenow') > 0 || !!document.querySelector('.stagelist li.done') : !!document.querySelector('.ring b')})()", 60)
    check('progress bar advances via SSE', saw_progress)
    check('audit completes in the UI', poll(pg, "!!document.querySelector('.ring b')", 240, 1))
    new_id = pg.evaluate("App.S.audit.id")
    check('new audit has 10 tiles and >= 10 improvements', pg.evaluate("document.querySelectorAll('.tile').length === 10 && document.querySelectorAll('#tabbody .imp').length >= 10"))
    check('new audit appears in Recent Audits', pg.evaluate(f"!!document.querySelector('#recent a[href=\"#audit/{new_id}\"]')"))

    # track improvements -> compare with the earlier audit of the same site
    pg.click('[data-step=track]'); poll(pg, "!!document.querySelector('.modal #ra')", 5)
    has_cmp = pg.evaluate("!!document.querySelector('.modal #cmp')")
    check('track modal offers comparison with the earlier audit', has_cmp)
    if has_cmp:
        pg.click('.modal #cmp')
        check('compare page: 10 categories before/after', poll(pg, "document.querySelectorAll('table.cmp tbody tr').length === 10", 20))
        pg.screenshot(path=f'{OUT}/ui_compare.png')
    else:
        pg.click('.modal [data-close]')

    # --- history ---
    pg.goto(B + '/#history'); poll(pg, "document.querySelectorAll('#ht tbody tr').length > 0", 10)
    total = pg.evaluate("document.querySelectorAll('#ht tbody tr').length"); check('history lists every audit', total >= 4, total)
    pg.fill('#hq', ':8271'); check('history search filters', poll(pg, "document.querySelectorAll('#ht tbody tr').length === 1", 10))
    pg.fill('#hq', ''); pg.select_option('#hs', 'failed'); check('status filter (failed -> none)', poll(pg, "!!document.querySelector('#ht .empty')", 10))
    pg.select_option('#hs', ''); poll(pg, f"document.querySelectorAll('#ht tbody tr').length === {total}", 10)
    pg.click(f'[data-del="{new_id}"]')
    check('delete an audit from history', poll(pg, f"document.querySelectorAll('#ht tbody tr').length === {total - 1}", 10))
    pg.click('#ht tbody tr:first-child td:nth-child(3)'); check('clicking a row opens the audit', poll(pg, "location.hash.startsWith('#audit/') && !!document.querySelector('.ring b')", 20))

    # --- reports ---
    pg.goto(B + '/#reports'); ok = poll(pg, "document.querySelectorAll('#rr tbody tr').length >= 3 && document.querySelectorAll('#rd tbody tr').length >= 1", 10)
    check('reports page lists reports and deliveries', ok)
    eml = pg.evaluate("(document.querySelector('#rd a[href$=\".eml\"]')||{}).href || ''")
    check('outbox .eml link present', eml.endswith('.eml'))
    if eml:
        body = pg.evaluate(f"fetch('{eml}').then(r => r.text())")
        check('.eml has the PDF attached', 'application/pdf' in body and 'Subject:' in body)

    # --- templates ---
    pg.goto(B + '/#templates'); check('templates page shows business types + panel prompt', poll(pg, "document.querySelectorAll('table tbody tr').length >= 5 && document.querySelector('#sysp').textContent.includes('SENIOR UX')", 15))
    pg.fill('#es', 'Audit for {{host}}: {{score}}/10'); pg.click('#ef .btn.pri')
    check('email template saves', poll(pg, "[...document.querySelectorAll('.toast')].some(t => t.textContent.includes('Email template saved'))", 10))

    # --- settings ---
    pg.goto(B + '/#settings'); poll(pg, "!!document.querySelector('#sf [name=agency_name]')", 10)
    pg.click('#sf > .actions .btn.pri')
    check('settings: saving the defaults succeeds', poll(pg, "[...document.querySelectorAll('.toast')].some(t => t.textContent === 'Settings saved')", 10))
    pg.fill('[name=agency_name]', 'Pixel & Co'); pg.click('#sf > .actions .btn.pri'); time.sleep(0.5)
    pg.goto(B + '/#history'); pg.goto(B + '/#settings'); poll(pg, "!!document.querySelector('#sf [name=agency_name]')", 10)
    check('settings persist', pg.input_value('[name=agency_name]') == 'Pixel & Co')
    pg.fill('[name=from_email]', 'not-an-email'); pg.evaluate("document.querySelector('[name=from_email]').type='text'"); pg.click('#sf > .actions .btn.pri')
    check('invalid from email rejected with a message', poll(pg, "[...document.querySelectorAll('.toast.err')].some(t => /valid/i.test(t.textContent))", 10))
    errors[:] = [e for e in errors if '400' not in e]
    pg.goto(B + '/#history'); pg.goto(B + '/#settings'); poll(pg, "!!document.querySelector('#sf [name=agency_name]')", 10)
    pg.click('[data-test=notion]')
    check('Notion test without config explains what is missing', poll(pg, "[...document.querySelectorAll('.toast.err')].some(t => /notion/i.test(t.textContent))", 15))
    pg.fill('#supin', '@spam-me-not.example'); pg.click('#supadd')
    check('do-not-contact: add domain', poll(pg, "document.querySelector('#suplist').textContent.includes('@spam-me-not.example')", 10))
    pg.click('[data-unsup="@spam-me-not.example"]')
    check('do-not-contact: remove', poll(pg, "!document.querySelector('#suplist').textContent.includes('@spam-me-not.example')", 10))
    errors[:] = [e for e in errors if '400' not in e and '409' not in e]

    # --- mobile ---
    m = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2)
    mp = m.new_page(); mp.set_default_timeout(120000)
    mp.on('pageerror', lambda e: errors.append('mobile pageerror: ' + str(e)))
    mp.goto(B + '/login'); mp.fill('#pw', PW); mp.click('button.btn.pri'); poll(mp, "!!document.querySelector('.ring b')", 30)
    sw = mp.evaluate("document.documentElement.scrollWidth"); check('mobile: no horizontal overflow', sw <= 391, sw)
    mp.screenshot(path=f'{OUT}/ui_mobile.png')
    mp.click('[data-burger]'); check('mobile: burger opens the sidebar', poll(mp, "document.querySelector('#side').classList.contains('open')", 5))
    mp.click('#nav a[href="#history"]'); poll(mp, "document.querySelectorAll('#ht tbody tr').length > 0", 10)
    sw = mp.evaluate("document.documentElement.scrollWidth"); check('mobile: history fits', sw <= 391, sw)
    m.close()

    check('no JS errors', not errors, '; '.join(errors[:5]))
    br.close()

ok = sum(1 for r in results if r[1]); print(f'\n{ok}/{len(results)} PASS')
sys.exit(0 if ok == len(results) else 1)
