#!/usr/bin/env python3
"""Headless end-to-end UI check: real visitor on the sample site (recorder overhead + privacy), then the dashboard replay.
   python3 tools/ui_check.py [base_url]     (server must be running; demo sessions are loaded via the API)"""
import os, sys, time, json, urllib.request
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/root/trw-agent/.pw')
from playwright.sync_api import sync_playwright

BASE = next((a for a in sys.argv[1:] if a.startswith('http')), 'http://localhost:8178')
SHOTS = os.path.join(os.path.dirname(__file__), '..', 'screenshots'); os.makedirs(SHOTS, exist_ok=True)
results = []; errors = []
def check(name, ok, detail=''):
    results.append((name, bool(ok))); print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail else ''), flush=True)
def api(p, body=None, method=None):
    req = urllib.request.Request(BASE + p, data=None if body is None else json.dumps(body).encode(), method=method or ('POST' if body is not None else 'GET'), headers={'content-type': 'application/json'})
    with urllib.request.urlopen(req) as r: return json.loads(r.read())
def watch(pg, tag):
    pg.on('pageerror', lambda e: errors.append(f'{tag} pageerror: {e}'))
    pg.on('console', lambda m: m.type == 'error' and errors.append(f'{tag} console: {m.text}'))

with sync_playwright() as p:
    b = p.chromium.launch(args=['--disable-gpu'])
    # ---------- 1. a real visitor ----------
    ctx = b.new_context(viewport={'width': 1366, 'height': 800}, locale='en-GB'); pg = ctx.new_page(); pg.set_default_timeout(120000); watch(pg, 'site')
    pg.goto(BASE + '/site/index.html'); time.sleep(1); t_start = time.time()
    for i in range(30): pg.mouse.move(200 + i * 20, 200 + (i % 7) * 30); time.sleep(0.02)
    for _ in range(12): pg.mouse.wheel(0, 150); time.sleep(0.05)
    for _ in range(8): pg.mouse.wheel(0, -150); time.sleep(0.05)
    pg.mouse.click(600, 400); time.sleep(0.8)
    st1 = pg.evaluate('window.__rl.stats')
    pg.click('nav.main a[href="signup.html"]'); pg.wait_for_load_state('load'); time.sleep(0.8)
    pg.click('#full_name'); pg.keyboard.type('Grace Hopper', delay=20)
    pg.click('#password'); pg.keyboard.type('topsecret-pass-99', delay=20)
    pg.click('#card_number'); pg.keyboard.type('5555 4444 3333 1111', delay=20); time.sleep(0.8)
    st2 = pg.evaluate('window.__rl.stats'); sid = pg.evaluate('window.__rl.sid')
    stats = {k: st1[k] + st2[k] for k in ('events', 'busyMs', 'posts')}; stats['maxMs'] = max(st1['maxMs'], st2['maxMs'])
    ms = sorted(st1['ms'] + st2['ms']); p50 = ms[len(ms) // 2]; p95 = ms[int(len(ms) * 0.95)]
    # percentiles, not max/total: this VM runs unrelated CPU-heavy jobs that deschedule the page at random
    check('recorder lightweight: handler p50 < 0.2ms, p95 < 1ms', p50 < 0.2 and p95 < 1, f"{len(ms)} handler runs, p50 {p50:.2f}ms p95 {p95:.2f}ms, total {stats['busyMs']:.1f}ms in {time.time() - t_start:.1f}s, max {stats['maxMs']:.1f}ms, {stats['posts']} posts")
    rec_size = len(urllib.request.urlopen(BASE + '/rec.js').read())
    check('recorder script < 16 KB unminified', rec_size < 16384, f'{rec_size} bytes')
    pg.goto('about:blank'); time.sleep(1.2); ctx.close()
    s = api('/api/sessions/' + sid); raw = json.dumps(s['events'])
    check('visitor session stored with nav/mv/scr/clk/inp events', all(k in {e['k'] for e in s['events']} for k in ['nav', 'mv', 'scr', 'clk', 'inp']), f"{len(s['events'])} events")
    check('no typed values stored (name/password/card)', not any(x in raw for x in ['Grace', 'Hopper', 'topsecret', '5555', '1111']))
    check('password + card recorded as sensitive only', all(e.get('f') == 'sensitive' and 'v' not in e for e in s['events'] if e['k'] == 'inp' and e['s'] in ('#password', '#card_number')))
    api('/api/sessions/' + sid, method='DELETE')

    # ---------- 2. dashboard ----------
    api('/api/demo', {}); demo = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'data', 'demo-sessions.json')))
    ctx = b.new_context(viewport={'width': 1536, 'height': 1024}, accept_downloads=True); pg = ctx.new_page(); pg.set_default_timeout(120000); watch(pg, 'app')
    pg.goto(BASE + '/app/#/dashboard'); pg.wait_for_selector('.kpi'); time.sleep(1)
    check('dashboard KPIs + recent sessions + problems', pg.locator('.kpi').count() == 6 and pg.locator('tr[data-id]').count() >= 8 and pg.locator('tr[data-q]').count() > 0)
    pg.screenshot(path=f'{SHOTS}/dashboard.png')

    # ---------- 3. replay ----------
    items = api('/api/sessions?size=100')['items']; ids = [x['id'] for x in items]
    # a recorded journey with rage clicks AND multi-page navigation (store contract tests may leave synthetic sessions in a shared DB)
    rage_id = next(x['id'] for x in items if x.get('n_pages', 0) >= 2 and api('/api/sessions/' + x['id'])['analysis']['rage'])
    pg.goto(BASE + '/app/#/sessions/' + rage_id); pg.wait_for_selector('#pp'); time.sleep(3)
    check('session list shows all sessions, paginated', pg.locator('#s-count').inner_text() == str(len(ids)) and pg.locator('.sitem').count() == min(8, len(ids)) and pg.locator('#pager button').count() >= 3)
    check('header shows duration + event count', 'Duration' in pg.locator('.ph-right').inner_text() and 'Events' in pg.locator('.ph-right').inner_text())
    check('replay iframe loads recorded page', '/site/' in pg.evaluate("document.querySelector('#player iframe').contentWindow.location.pathname"))
    pg.evaluate("""() => { window.__fx = {rage:0, ripple:0, tags:[]}; new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(n => { if (!n.classList) return;
        if (n.classList.contains('ripple')) { window.__fx.ripple++; if (n.classList.contains('rage')) window.__fx.rage++; }
        if (n.classList.contains('tag')) window.__fx.tags.push(n.textContent); }))).observe(document.querySelector('#player'), {subtree:true, childList:true}); }""")
    pg.select_option('#speed', '4'); pg.evaluate("document.querySelector('#pp').click()"); time.sleep(0.5)
    cur, scrolls, times, paths = set(), set(), [], set()
    for _ in range(40):
        st = pg.evaluate("""() => { const P = window.__app.S.player, c = document.querySelector('#player .cursor'), f = document.querySelector('#player iframe');
            let y = 0, path = ''; try { y = f.contentWindow.scrollY; path = f.contentWindow.location.pathname; } catch (e) {}
            return { t: P.t, playing: P.playing, cur: c.hidden ? null : c.style.transform, y, path }; }""")
        if st['cur']: cur.add(st['cur'])
        scrolls.add(round(st['y'])); times.append(st['t']); paths.add(st['path'])
        if not st['playing'] and st['t'] > 1000: break
        time.sleep(0.5)
    fx = pg.evaluate('window.__fx')
    check('visible cursor moves during playback', len(cur) >= 5, f'{len(cur)} positions')
    check('scrolling recreated in the replayed page', len(scrolls) >= 3, f'{sorted(scrolls)[:6]}')
    check('time advances monotonically at 4x', times[-1] > times[0] and all(b2 >= a for a, b2 in zip(times, times[1:])), f'{times[0]:.0f}->{times[-1]:.0f}ms')
    check('page navigation replayed (Home -> Pricing)', len(paths) >= 2, str(paths))
    check('clicks recreated: click ripples drawn', fx['ripple'] >= 3, f"{fx['ripple']} ripples")
    check('rage clicks highlighted during replay', fx['rage'] >= 3 and any('Rage click' in t for t in fx['tags']), f"{fx['rage']} red ripples, tags={fx['tags'][:4]}")
    pg.screenshot(path=f'{SHOTS}/replay.png')
    # pause / restart / speed / seek
    pg.evaluate("window.__app.S.player.seek(5000, {play: true})"); time.sleep(1.5)
    pg.evaluate("document.querySelector('#pp').click()"); t1 = pg.evaluate('window.__app.S.player.t'); time.sleep(1.2); t2 = pg.evaluate('window.__app.S.player.t')
    check('pause stops the clock', t1 == t2 and not pg.evaluate('window.__app.S.player.playing'), f'{t1:.0f} == {t2:.0f}')
    pg.select_option('#speed', '1'); pg.evaluate("document.querySelector('#restart').click()"); time.sleep(2.5)
    t3 = pg.evaluate('window.__app.S.player.t'); check('restart replays from the start', t3 < 4000 and pg.evaluate('window.__app.S.player.playing'), f't={t3:.0f}')
    pg.select_option('#speed', '1'); a = pg.evaluate('window.__app.S.player.t'); time.sleep(2); b1 = pg.evaluate('window.__app.S.player.t')
    pg.select_option('#speed', '8'); pg.evaluate("document.querySelector('#skip').click()"); a2 = pg.evaluate('window.__app.S.player.t'); time.sleep(2); b2 = pg.evaluate('window.__app.S.player.t')
    check('playback speed changes the rate', (b2 - a2) > 2.5 * (b1 - a), f'1x {b1 - a:.0f}ms vs 8x {b2 - a2:.0f}ms per 2s wall')
    pg.evaluate("document.querySelector('#pp').click()")
    check('time label shows position / duration', '/' in pg.locator('#time').inner_text())
    check('event stream lists rage click', pg.locator('.ev.rage').count() >= 1)
    pg.evaluate("document.querySelector('#ev-filter [data-f=issue]').click()"); time.sleep(0.3)
    issues = pg.locator('.ev').count(); pg.evaluate("document.querySelector('#ev-filter [data-f=all]').click()")
    check('stream filter: issues only', 0 < issues < pg.locator('.ev').count(), f'{issues} issue rows')
    pg.evaluate("document.querySelectorAll('.ev')[3].click()"); time.sleep(2)
    want = float(pg.evaluate("document.querySelectorAll('.ev')[3].dataset.t"))
    check('clicking a stream row seeks the replay', abs(pg.evaluate('window.__app.S.player.t') - max(0, want - 600)) < 50)
    check('AI summary + observations + suggestions', len(pg.locator('#sum-text').inner_text()) > 60 and pg.locator('.summary li.o').count() > 0 and pg.locator('.summary li.s').count() > 0)
    check('behaviour insights show rage count', pg.locator('#insights .row').first.inner_text().split()[-1] != '0')
    check('event timeline histogram + stats', pg.locator('#hist > div').count() == 48 and pg.locator('.kstats b').first.inner_text() != '0')
    with pg.expect_download() as dl: pg.evaluate("document.querySelector('#report').click()")
    path = dl.value.path(); md = open(path).read()
    check('Generate Report downloads markdown', '## Suggestions' in md and '## Journey' in md, dl.value.suggested_filename)
    # select a previous session
    other = pg.locator('.sitem:not(.on)').first; oid = other.get_attribute('data-id'); other.click(); time.sleep(3)
    check('select + replay another session', ('#' + oid[:6]) in pg.locator('#player-card h2').inner_text() and pg.evaluate('window.__app.S.data.session.id') == oid)
    # dead clicks (outside rage bursts) are tagged during replay
    dead_id = next(i for i in ids if any(not d['inRage'] for d in api('/api/sessions/' + i)['analysis']['dead']))
    d0 = next(d for d in api('/api/sessions/' + dead_id)['analysis']['dead'] if not d['inRage'])
    pg.goto(BASE + '/app/#/sessions/' + dead_id); time.sleep(4)
    pg.evaluate("() => { window.__tags = []; new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(n => n.classList && n.classList.contains('tag') && window.__tags.push(n.textContent)))).observe(document.querySelector('#player'), {subtree:true, childList:true}); }")
    pg.evaluate("window.__app.S.player.seek(%d, {play: true})" % max(0, d0['t'] - 1500)); time.sleep(5)
    tags = pg.evaluate('window.__tags'); pg.evaluate("window.__app.S.player.setPlaying(false)")
    check('dead click tagged during replay + listed in stream', any('Dead click' in t for t in tags) and pg.locator('.ev.dead').count() > 0, f"{tags[:3]} / {d0['l']}")
    # filters
    pg.evaluate("document.querySelector('#filters-btn').click()"); pg.select_option('#f-flag', 'rage'); time.sleep(1.5)
    n_rage = api('/api/sessions?flag=rage')['total']
    check('filter: has rage clicks', pg.locator('.sitem').count() == n_rage and pg.locator('#s-count').inner_text() == str(n_rage), f'{n_rage}')
    pg.select_option('#f-flag', ''); time.sleep(1)
    pg.fill('#s-q', ids[0][:6]); time.sleep(1.2)
    check('search sessions by id', pg.locator('.sitem').count() == 1)
    pg.fill('#s-q', ''); time.sleep(1)

    # ---------- 4. heatmaps / analytics / settings ----------
    pg.goto(BASE + '/app/#/heatmaps'); pg.wait_for_selector('#hm-canvas'); time.sleep(4)
    px = pg.evaluate("(() => { const c = document.querySelector('#hm-canvas'); const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i]) n++; return n; })()")
    check('click heatmap rendered over the page', px > 1000, f'{px} px')
    pg.screenshot(path=f'{SHOTS}/heatmap.png')
    pg.evaluate("document.querySelector('#hm-mode [data-m=scroll]').click()"); time.sleep(4)
    check('scroll-reach heatmap bands', pg.locator('.hm-band').count() >= 1 and pg.locator('#hm-sections tr').count() >= 3)
    pg.goto(BASE + '/app/#/analytics'); pg.wait_for_selector('.kpi'); time.sleep(1)
    check('analytics: where visitors stop scrolling per section', 'Stopped here' in pg.locator('main').inner_text() and pg.locator('.badge.rage').count() > 0)
    pg.screenshot(path=f'{SHOTS}/analytics.png', full_page=True)
    pg.goto(BASE + '/app/#/settings'); pg.wait_for_selector('#st-save'); time.sleep(0.5)
    pg.fill('#st-sample', '75'); pg.evaluate("document.querySelector('#st-save').click()"); time.sleep(1)
    check('settings saved via UI', api('/api/settings')['sampleRate'] == 75); api('/api/settings', {'sampleRate': 100}, 'PUT')
    pg.evaluate("document.querySelector('#theme-btn').click()")
    check('light theme toggle', pg.evaluate('document.documentElement.dataset.theme') == 'light'); pg.evaluate("document.querySelector('#theme-btn').click()")
    ctx.close()

    # ---------- 5. mobile ----------
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); pg = ctx.new_page(); pg.set_default_timeout(120000); watch(pg, 'mobile')
    pg.goto(BASE + '/app/#/sessions/' + rage_id); pg.wait_for_selector('#pp'); time.sleep(3)
    sw = pg.evaluate('document.documentElement.scrollWidth')
    check('mobile layout has no horizontal overflow', sw <= 390, f'scrollWidth {sw}')
    pg.screenshot(path=f'{SHOTS}/mobile.png'); ctx.close()
    b.close()

errs = [e for e in errors if 'favicon' not in e]
check('0 JS errors', not errs, '; '.join(errs[:5]))
print(f"\n{sum(ok for _, ok in results)}/{len(results)} PASS")
sys.exit(0 if all(ok for _, ok in results) else 1)
