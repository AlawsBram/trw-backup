"""Headless end-to-end check. Usage: python3 tools/headless_check.py [base_url] [shots_dir]"""
import sys, os, json, time
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8187/'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), '..', 'screenshots')
T = '2026-12-11'
results, errors = [], []
def check(name, ok, info=''):
    results.append((name, bool(ok))); print(('PASS ' if ok else 'FAIL ') + name + (' -- ' + str(info) if info else ''))

with sync_playwright() as p:
    b = p.chromium.launch(args=['--disable-gpu'])
    ctx = b.new_context(viewport={'width': 1280, 'height': 900})
    pg = ctx.new_page(); pg.set_default_timeout(120000)
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.on('console', lambda m: m.type == 'error' and 'ERR_CONNECTION_REFUSED' not in m.text and errors.append(m.text))
    import urllib.request
    def api(path, body):
        req = urllib.request.Request(BASE + path.lstrip('/'), data=json.dumps(body).encode(), headers={'content-type': 'application/json'}, method='POST')
        return json.loads(urllib.request.urlopen(req).read())
    api('/api/demo/reset', {'today': T, 'scenario': 'demo'})
    pg.goto(BASE + '?today=' + T)
    pg.wait_for_function('window.__cq && __cq.S.loaded')
    v = pg.evaluate('__cq.S.view')
    rows = json.loads(urllib.request.urlopen(BASE + 'api/queue?today=' + T).read())['rows']
    check('badge = due count from query', pg.inner_text('#navBadge') == str(len(rows)) == str(v['total']), (pg.inner_text('#navBadge'), len(rows)))
    check('title has count', pg.title().startswith('(%d)' % len(rows)), pg.title())
    labels = pg.eval_on_selector_all('.group .gl', 'e => e.map(x => x.textContent)')
    check('grouped Day 1/3/5/7 in order', labels == ['Day 1', 'Day 3', 'Day 5', 'Day 7'], labels)
    # overdue first in every group, and overdue rows are marked
    ok = pg.evaluate('''() => [...document.querySelectorAll('.group')].every(g => {
        const r = [...g.querySelectorAll('.row')].map(x => x.classList.contains('overdue'));
        const first = r.indexOf(false); return first === -1 || r.slice(first).every(x => !x); })''')
    check('overdue rows sorted first in each group', ok)
    over = pg.evaluate('''() => { const r = document.querySelector('.row.overdue'); const cs = getComputedStyle(r);
        return { bg: cs.backgroundColor, border: cs.borderLeftColor, tag: r.querySelector('.tag-over').textContent }; }''')
    check('overdue row visually marked', over['border'] == 'rgb(220, 38, 38)' and 'overdue' in over['tag'], over)
    today_rows = pg.evaluate('''() => [...document.querySelectorAll('.row:not(.overdue) .due small')].map(x => x.textContent)''')
    check('due-today rows are not overdue', len(today_rows) > 0 and all(t == 'Fri 11 Dec' for t in today_rows), set(today_rows))
    pg.screenshot(path=os.path.join(SHOTS, '01-queue.png'))

    # filter without reload
    pg.evaluate('window.__marker = 42')
    pg.click('.tab[data-day="3"]')
    labels = pg.eval_on_selector_all('.group .gl', 'e => e.map(x => x.textContent)')
    check('filter to Day 3 shows only Day 3', labels == ['Day 3'], labels)
    check('filter did not reload page', pg.evaluate('window.__marker') == 42 and pg.url.endswith('#day=3'), pg.url)
    check('filtered count = Day 3 count', pg.locator('.row').count() == v['counts']['3'])
    pg.screenshot(path=os.path.join(SHOTS, '02-filter-day3.png'))
    pg.go_back(); time.sleep(.3)
    check('back button returns to All', pg.eval_on_selector_all('.group .gl', 'e => e.length') == 4)

    # work a lead: badge drops immediately
    first = pg.get_attribute('.row', 'data-id')
    pg.click('.row[data-id="%s"] .log' % first)
    check('outcome menu opens', pg.is_visible('#outcomePop'))
    pg.screenshot(path=os.path.join(SHOTS, '03-log-call.png'))
    n0 = int(pg.inner_text('#navBadge'))
    pg.click('#outcomePop [data-outcome="no_answer"]')
    n1 = int(pg.inner_text('#navBadge'))   # read synchronously after click, before server reply
    check('badge drops the moment a lead is worked', n1 == n0 - 1, (n0, n1))
    pg.wait_for_function('!__cq.S.leaving.size')
    time.sleep(.4)
    check('row gone from list', pg.locator('.row[data-id="%s"]' % first).count() == 0)
    rows2 = json.loads(urllib.request.urlopen(BASE + 'api/queue?today=' + T).read())['rows']
    check('server agrees', len(rows2) == n0 - 1 and not any(r['id'] == first for r in rows2))
    check('toast with undo', pg.locator('.toast .undo').count() >= 1)
    pg.screenshot(path=os.path.join(SHOTS, '04-worked-toast.png'))
    pg.click('.toast .undo'); pg.wait_for_function('document.querySelector("#navBadge").textContent == "%d"' % n0)
    check('undo restores lead + badge', pg.locator('.row[data-id="%s"]' % first).count() == 1)

    # keyboard: j then 2 (voicemail)
    pg.click('.row[data-id="%s"] .name' % first)
    pg.keyboard.press('j'); sel = pg.evaluate('__cq.S.selected')
    pg.keyboard.press('2'); pg.wait_for_function('!__cq.S.leaving.size'); time.sleep(.4)
    check('keyboard j + 2 works the next lead', sel != first and pg.locator('.row[data-id="%s"]' % sel).count() == 0 and pg.inner_text('#navBadge') == str(n0 - 1))

    # another rep works a lead -> live update via SSE
    other = pg.evaluate('__cq.S.view.groups[3].leads[0].id')
    api('/api/leads/%s/work' % other, {'outcome': 'meeting', 'today': T, 'client': 'someone-else'})
    pg.wait_for_function('document.querySelector("#navBadge").textContent == "%d"' % (n0 - 2), timeout=10000)
    check('other rep\'s call drops out live (SSE)', pg.locator('.row[data-id="%s"]' % other).count() == 0)

    # filter group empty state: work all Day 7 leads
    pg.click('.tab[data-day="7"]')
    def drain(key, limit):
        for i in range(limit):
            rid = pg.evaluate("() => { const r = document.querySelector('.row:not(.leaving)'); return r && r.dataset.id; }")
            if not rid: return i
            pg.evaluate('id => { __cq.S.selected = id; }', rid)
            pg.keyboard.press(key)
            pg.wait_for_function('id => !__cq.S.leaving.size && !document.querySelector(`.row[data-id="${id}"]`)', arg=rid)
        return limit
    pg.keyboard.press('Escape')
    drain('5', 200)
    time.sleep(.5)
    check('empty filtered group reads as clear', 'Day 7 is clear' in pg.inner_text('#queue'), pg.inner_text('#queue')[:80])
    pg.screenshot(path=os.path.join(SHOTS, '05-group-clear.png'))

    # caught up: work everything
    pg.click('.tab[data-day="all"]')
    worked = drain('1', 400)
    check('drained the whole queue by keyboard', worked > 50, worked)
    pg.wait_for_selector('.caught h2'); time.sleep(.8)
    txt = pg.inner_text('#queue')
    check('zero leads -> caught up screen', "caught up" in txt and 'Next up' in txt, txt[:160])
    check('badge shows 0 (green)', pg.inner_text('#navBadge') == '0' and 'zero' in pg.get_attribute('#navBadge', 'class'))
    check('worked-today counter', int(pg.inner_text('#sWorked')) >= n0 - 2, pg.inner_text('#sWorked'))
    pg.screenshot(path=os.path.join(SHOTS, '06-caught-up.png'))

    # empty DB entirely
    api('/api/demo/reset', {'today': T, 'scenario': 'empty'}); time.sleep(1.2)
    txt = pg.inner_text('#queue')
    check('no leads at all still reads caught up', "caught up" in txt and 'No further calls' in txt, txt[:120])

    # simulated next day: yesterday's on-time leads become overdue
    api('/api/demo/reset', {'today': T, 'scenario': 'demo'}); time.sleep(1.2)
    pg.goto(BASE + '?today=2026-12-12'); pg.wait_for_function('__cq.S.loaded')
    v2 = pg.evaluate('__cq.S.view')
    check('next day: previous due-today leads now overdue', v2['overdue'] >= v['total'], (v2['overdue'], v['total']))

    # mobile
    m = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    mp = m.new_page(); mp.set_default_timeout(120000); mp.on('pageerror', lambda e: errors.append(str(e)))
    mp.goto(BASE + '?today=' + T); mp.wait_for_function('__cq.S.loaded'); time.sleep(.3)
    sw = mp.evaluate('document.documentElement.scrollWidth')
    check('mobile no horizontal overflow', sw <= 390, sw)
    mp.screenshot(path=os.path.join(SHOTS, '07-mobile.png'))
    b.close()

check('no JS errors', not errors, errors[:5])
print('%d/%d PASS' % (sum(1 for _, o in results if o), len(results)))
