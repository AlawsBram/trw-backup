"""Headless Chromium check for the Halden scroll journey (file://, no server).
Run:  PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tools/ui_check.py [--shots]
--shots writes JPEGs to screenshots/. Software rendering is slow, so waits are generous;
the camera follow is wall-clock based so it converges regardless of frame rate."""
import asyncio, json, os, re, sys
from playwright.async_api import async_playwright

SOL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file://' + SOL + '/index.html'
SHOTS = '--shots' in sys.argv
results = []

def check(name, ok, info=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + str(info)) if info != '' else ''))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu'])
        errors = []

        async def open_page(w, h, mobile=False, reduced=False, query=''):
            ctx = await b.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=mobile,
                                      reduced_motion='reduce' if reduced else 'no-preference')
            pg = await ctx.new_page(); pg.set_default_timeout(120000)
            pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
            pg.on('console', lambda m: m.type == 'error' and errors.append('console: ' + m.text))
            await pg.goto(URL + query)
            for _ in range(100):
                if await pg.evaluate("!!(window.APP && APP.st.frames > 2)"): break
                await pg.wait_for_timeout(200)
            return pg

        ev = lambda pg, js: pg.evaluate(js)
        stats = lambda pg: pg.evaluate("JSON.stringify(APP.stats())").then(json.loads) if False else None

        async def S(pg):
            return json.loads(await ev(pg, "JSON.stringify(APP.stats())"))

        async def settle(pg, ms=6000):
            # wait until the camera has caught up with the scroll target
            for _ in range(ms // 250):
                if await ev(pg, "Math.abs(APP.st.p - APP.st.pTarget) < 0.002"): break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(300)

        async def shot(pg, name):
            if SHOTS:
                os.makedirs(SOL + '/screenshots', exist_ok=True)
                await pg.screenshot(path=f'{SOL}/screenshots/{name}.jpg', type='jpeg', quality=78)

        # ------------------------------------------------------------ desktop
        pg = await open_page(1440, 900)
        s = await S(pg)
        check('boot: world built and rendering', s['frames'] > 2 and s['items'] > 500, {k: s[k] for k in ('frames', 'items', 'buildMs', 'spriteMpx')})
        check('boot: canvas faded in (body.ready)', await ev(pg, "document.body.classList.contains('ready')"))
        check('hero: full-screen first section', await ev(pg, "document.getElementById('hero').querySelector('.stage').getBoundingClientRect().height === innerHeight"))
        check('hero: title visible on load', await ev(pg, "getComputedStyle(document.querySelector('#hero h1')).opacity === '1'"))
        check('hero: headline split into masked words', await ev(pg, "document.querySelectorAll('#hero h1 .m .w').length === 4 && document.querySelector('#hero h1').getAttribute('aria-label') === 'Beyond the last ridge'"))
        check('hero: no loading spinner in DOM', await ev(pg, "!document.querySelector('.spinner,.loader,[class*=spin]')"))
        check('rail has 7 chapter buttons', await ev(pg, "document.querySelectorAll('#rail button').length === 7"))
        await shot(pg, 'desktop-0-hero')

        # walk the whole journey by scrolling
        zs, tods, names = [], [], ['hero', 'mist', 'forest', 'lake', 'pass', 'valley', 'arrive']
        for i, n in enumerate(names):
            await ev(pg, f"window.scrollTo(0, APP.st.anchors[{i}])")
            if i:
                await pg.wait_for_timeout(120)
                lag = await ev(pg, "APP.st.pTarget - APP.st.p")
                if i == 1: check('camera glides behind the scroll (eased follow, not a jump)', lag > 0.05, round(lag, 3))
            await settle(pg)
            s = await S(pg)
            zs.append(s['cam']['z']); tods.append(s['cam']['tod'])
            st = json.loads(await ev(pg, f"""JSON.stringify({{hud: document.getElementById('hudNum').textContent, rail: [...document.querySelectorAll('#rail button')].findIndex(b => b.classList.contains('on')),
                kicker: getComputedStyle(document.querySelector('#{n} .kicker')).opacity, active: document.getElementById('{n}').classList.contains('active'),
                body: document.body.dataset.chapter}})"""))
            check(f'chapter {i} {n}: HUD + rail + copy shown', st['hud'] == '0%d' % i and st['rail'] == i and float(st['kicker']) > 0.98 and st['body'] == n, dict(st, cam=s['cam'], drawn=s['drawn']))
            if i:
                prev = names[i - 1]
                gone = await ev(pg, f"getComputedStyle(document.querySelector('#{prev} .kicker')).opacity")
                check(f'chapter {i}: previous chapter text has left the viewport', float(gone) < 0.02, gone)
            await shot(pg, f'desktop-{i}-{n}')
        check('camera travels deeper every chapter', all(b > a for a, b in zip(zs, zs[1:])), zs)
        check('time of day: dawn -> night', all(b > a for a, b in zip(tods, tods[1:])) and tods[0] < 0.15 and tods[-1] > 0.9, tods)

        # text mid-animation: entering state has transform + partial opacity
        await ev(pg, "(() => { const m = APP.st.metrics[2]; window.scrollTo(0, m.top - innerHeight * 0.2); })()")
        await pg.wait_for_timeout(400)
        mid = json.loads(await ev(pg, "JSON.stringify((() => { const e = document.querySelector('#forest [data-a=\"2\"]'); return {o: +e.style.opacity, t: e.style.transform}; })())"))
        m = re.search(r'translate3d\(0px, ([\d.-]+)px', mid['t'])
        check('text animates in: partial opacity while rising (fade + position + scale)', 0 < mid['o'] < 1 and m and float(m.group(1)) > 0 and 'scale(' in mid['t'], mid)
        await ev(pg, "(() => { const m = APP.st.metrics[2]; window.scrollTo(0, m.top + m.height - innerHeight * 0.55); })()")
        await pg.wait_for_timeout(400)
        out = json.loads(await ev(pg, "JSON.stringify((() => { const e = document.querySelector('#forest [data-a=\"2\"]'); return {o: +e.style.opacity, t: e.style.transform}; })())"))
        m = re.search(r'translate3d\(0px, ([\d.-]+)px', out['t'])
        check('text animates out: fades while drifting up', out['o'] < 1 and m and float(m.group(1)) < 0, out)

        # lake: lateral dolly, near objects move faster than far ones
        await ev(pg, "window.scrollTo(0, APP.st.anchors[2] + (APP.st.anchors[3]-APP.st.anchors[2]) * 0.7)"); await settle(pg)
        a = (await S(pg))['cam']
        await ev(pg, "window.scrollTo(0, APP.st.anchors[3] + (APP.st.anchors[4]-APP.st.anchors[3]) * 0.3)"); await settle(pg)
        b2 = (await S(pg))['cam']
        par = json.loads(await ev(pg, f"""JSON.stringify((() => {{ const v = {{w: APP.st.W, h: APP.st.H, f: APP.st.f}}, A = Object.assign(JOURNEY.cameraAt(0), {json.dumps(a)}, {{hz: .6}}), B = Object.assign(JOURNEY.cameraAt(0), {json.dumps(b2)}, {{hz: .6}});
            const d = z => Math.abs(JOURNEY.project(0, 0, z, B, v).x - JOURNEY.project(0, 0, z, A, v).x); return {{reeds: Math.round(d(475)), mountains: Math.round(d(700)), range: Math.round(d(1950))}}; }})())"""))
        check('lake dolly: foreground and background move at different speeds', b2['x'] - a['x'] > 20 and par['reeds'] > 5 * par['mountains'] > 0 and par['mountains'] > par['range'], dict(par, x0=a['x'], x1=b2['x']))

        # ambient animation: frames change with no scrolling
        await ev(pg, "window.scrollTo(0, APP.st.anchors[3])"); await settle(pg)
        c1 = await ev(pg, "document.getElementById('world').toDataURL('image/jpeg', .5).length + ':' + APP.st.t")
        await pg.wait_for_timeout(1500)
        c2 = await ev(pg, "document.getElementById('world').toDataURL('image/jpeg', .5).length + ':' + APP.st.t")
        check('ambient motion while idle (water, birds, mist, motes)', c1 != c2, (c1, c2))
        check('world has birds, mist sheets, water glints and lights', await ev(pg, "(() => { const w = APP.world(); return w.flocks.length >= 3 && w.items.filter(i => i.type === 'mist').length >= 8 && w.glints.length > 100 && w.lights.length > 10; })()"))

        # rail navigation + header CTA
        await ev(pg, "document.querySelectorAll('#rail button')[4].click()")
        for _ in range(40):
            if await ev(pg, "Math.abs(scrollY - APP.st.anchors[4]) < 3"): break
            await pg.wait_for_timeout(250)
        await settle(pg)
        check('rail click flies to that chapter', await ev(pg, "document.getElementById('hudNum').textContent === '04'"))
        await ev(pg, "document.getElementById('hdrCta').click()")
        for _ in range(40):
            if await ev(pg, "Math.abs(scrollY - APP.st.anchors[6]) < 3"): break
            await pg.wait_for_timeout(250)
        await settle(pg)
        check('header CTA ends the journey at the booking form', await ev(pg, "document.getElementById('hudNum').textContent === '06' && getComputedStyle(document.getElementById('book')).opacity === '1'"))
        s = await S(pg)
        check('final scene is night with lit lodge', s['cam']['tod'] > 0.9 and await ev(pg, "JOURNEY.palette(APP.st.cam.tod).lamps > .95"), s['cam'])

        # booking form
        await ev(pg, "document.getElementById('book').name.value=''")
        await ev(pg, "document.querySelector('#book button[type=submit]').click()")
        n_err = await ev(pg, "[...document.querySelectorAll('#book em')].filter(e => e.textContent).length")
        check('form: empty submit shows inline errors', n_err >= 2 and await ev(pg, "document.activeElement.name === 'name'"), n_err)
        await pg.fill('#book input[name=name]', 'Alex Morgan'); await pg.fill('#book input[name=email]', 'alex@example.com')
        await pg.select_option('#book select[name=route]', 'forest'); await pg.fill('#book input[name=guests]', '3')
        await ev(pg, "document.querySelector('#book button[type=submit]').click()")
        await pg.wait_for_timeout(300)
        done = await ev(pg, "document.getElementById('doneText').textContent")
        check('form: valid booking -> reference + summary', await ev(pg, "!document.getElementById('done').hidden && document.getElementById('book').hidden") and re.search(r'HV-[A-Z2-9]{3}-[A-Z2-9]{3}', done) and 'Old Forest Loop' in done and '3 walkers' in done, done)
        check('form: booking stored locally', await ev(pg, "JSON.parse(localStorage.getItem('halden.bookings')||'[]').length >= 1"))
        await shot(pg, 'desktop-7-booked')
        s = await S(pg)
        print('perf', {k: s[k] for k in ('medianDrawMs', 'p95DrawMs', 'quality', 'scale', 'downgrades', 'spriteMpx', 'buildMs')})
        check('draw cost reported (software renderer)', s['medianDrawMs'] is not None)
        await ev(pg, "document.getElementById('again').click()")
        for _ in range(40):
            if await ev(pg, "scrollY < 5"): break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(1700)
        check('"Walk it again" returns to the start and resets the form', await ev(pg, "scrollY < 5 && !document.getElementById('book').hidden"))
        await pg.context.close()

        # ------------------------------------------------------------ mobile
        pg = await open_page(390, 844, mobile=True)
        check('mobile: no horizontal overflow', await ev(pg, "document.documentElement.scrollWidth === 390"), await ev(pg, "document.documentElement.scrollWidth"))
        check('mobile: quality tier 2 (dpr cap 1.5, fewer motes)', await ev(pg, "APP.Q.level === 2 && APP.Q.dpr <= 1.5"))
        check('mobile: hero title fits', await ev(pg, "(() => { const r = document.querySelector('#hero h1').getBoundingClientRect(); return r.left >= 0 && r.right <= 390; })()"))
        await shot(pg, 'mobile-0-hero')
        for i, n in [(2, 'forest'), (3, 'lake'), (4, 'pass'), (6, 'arrive')]:
            await ev(pg, f"window.scrollTo(0, APP.st.anchors[{i}])"); await settle(pg)
            fits = await ev(pg, f"(() => {{ const r = document.querySelector('#{n} .copy').getBoundingClientRect(); return r.left >= 0 && r.right <= 390 && r.top >= 0 && r.bottom <= innerHeight; }})()")
            check(f'mobile chapter {i}: copy fully on screen', fits and await ev(pg, f"document.getElementById('hudNum').textContent === '0{i}'"))
            await shot(pg, f'mobile-{i}-{n}')
        check('mobile: form inputs >= 16px (no iOS zoom)', await ev(pg, "[...document.querySelectorAll('#book input,#book select')].every(e => parseFloat(getComputedStyle(e).fontSize) >= 16)"))
        check('mobile: submit button tappable (>=44px)', await ev(pg, "document.querySelector('#book .btn').getBoundingClientRect().height >= 44"))
        await pg.context.close()

        # ------------------------------------------------------------ reduced motion
        pg = await open_page(1280, 800, reduced=True)
        await ev(pg, "window.scrollTo(0, APP.st.anchors[2])"); await pg.wait_for_timeout(600)
        r = json.loads(await ev(pg, "JSON.stringify({reduced: APP.reduced, t: APP.st.t, lag: Math.abs(APP.st.p - APP.st.pTarget), tr: document.querySelector('#forest [data-a=\"2\"]').style.transform})"))
        check('reduced motion: no ambient animation, camera snaps, text only fades', r['reduced'] and r['t'] == 0 and r['lag'] < 1e-6 and 'translate3d(0px, 0px, 0px) scale(1)' in r['tr'], r)
        await pg.context.close()

        bad = [e for e in errors if 'favicon' not in e]
        check('0 JS errors across all pages', not bad, bad[:5])
        await b.close()
    passed = sum(1 for _, ok in results if ok)
    print(f'\n{passed}/{len(results)} checks passed')
    sys.exit(0 if passed == len(results) else 1)

asyncio.run(main())
