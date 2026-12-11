"""Headless Chromium check for Villa Aurelia: loads index.html from file://, scrolls through every section, checks the camera,
copy sync, hotspots, time of day, explore mode, enquiry form, quality toggle, mobile layout and the no-WebGL fallback.
Run:  PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/headless_check.py [--shots] [--stills]
  --shots   save screenshot-*.png next to index.html (compressed copies live in screenshots/)
  --stills  (re)render stills/still-N.jpg used by the fallback experience
SwiftShader renders only a few fps, so waits are generous; the camera follow is wall-clock based."""
import asyncio, os, sys, json
from playwright.async_api import async_playwright
SOL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS, STILLS = '--shots' in sys.argv, '--stills' in sys.argv
IGN = ('GL Driver', 'GPU stall', 'ERR_FILE_NOT_FOUND', 'still-')
NAMES = ['hero', 'development', 'architecture', 'interiors', 'terrace', 'location', 'enquiry']

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu', '--enable-unsafe-swiftshader', '--use-angle=swiftshader'])
        errs = []
        async def page(w, h, mobile=False, q='high'):
            ctx = await b.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=mobile, device_scale_factor=1)
            pg = await ctx.new_page(); pg.set_default_timeout(240000)
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: m.type in ('error', 'warning') and not any(s in m.text for s in IGN) and errs.append('console: ' + m.text))
            await pg.goto('file://' + SOL + '/index.html?quality=' + q)
            await pg.wait_for_function("window.APP && (APP.fallback || APP.st.renders > 2)", timeout=180000)
            return pg
        ev = lambda pg, js: pg.evaluate(js)
        async def shot(pg, name, wait=1500):
            await pg.wait_for_timeout(wait)
            if SHOTS: await pg.screenshot(path=SOL + '/' + name)
        async def go(pg, i, wait=12000):
            await ev(pg, f"window.scrollTo(0, document.querySelectorAll('.chap')[{i}].offsetTop)")
            await pg.wait_for_timeout(wait)
        async def still(pg, i):
            await ev(pg, "document.body.insertAdjacentHTML('beforeend','<style id=hideui>body>*:not(#stage):not(#vignette){visibility:hidden!important}</style>')")
            await pg.wait_for_timeout(1200)
            os.makedirs(SOL + '/stills', exist_ok=True)
            await pg.screenshot(path=f'{SOL}/stills/still-{i}.jpg', type='jpeg', quality=72)
            await ev(pg, "document.getElementById('hideui').remove()")

        pg = await page(1440, 900)
        await pg.wait_for_timeout(5000)
        print('boot', await ev(pg, "JSON.stringify(APP.stats())"))
        for i, n in enumerate(NAMES):
            if i: await go(pg, i)
            s = json.loads(await ev(pg, "JSON.stringify({view: APP.view(), active: (document.querySelector('.chap.active')||{}).id, hs: [...document.querySelectorAll('.hs.show')].map(e=>e.dataset.id), clock: document.getElementById('clockText').textContent + ' ' + document.getElementById('clockLabel').textContent, copyOpacity: getComputedStyle(document.querySelector('.chap.active .copy')||document.body).opacity})"))
            print(f'{n:13s}', s)
            if STILLS: await still(pg, i)
            await shot(pg, f'screenshot-{n}.png', 200)
            if n == 'architecture':
                await ev(pg, "document.querySelector('.hs.show').click()")
                await pg.wait_for_timeout(800)
                print('  hotspot card', await ev(pg, "JSON.stringify({hidden: document.getElementById('hsCard').hidden, title: document.getElementById('hsTitle').textContent, stat: document.getElementById('hsStat').textContent})"))
                await shot(pg, 'screenshot-hotspot.png', 300)
                await ev(pg, "document.getElementById('hsClose').click()")
        # enquiry: invalid then valid
        await ev(pg, "document.querySelector('#enqForm button[type=submit]').click()")
        print('invalid errors', await ev(pg, "[...document.querySelectorAll('#enqForm em')].filter(e=>e.textContent).map(e=>e.textContent).length"))
        await pg.fill('input[name=name]', 'Alex Morgan'); await pg.fill('input[name=email]', 'alex@example.com')
        await ev(pg, "(() => { const d = new Date(); d.setDate(d.getDate() + 5); document.querySelector('input[name=date]').value = d.toISOString().slice(0,10); document.querySelector('input[name=consent]').checked = true; })()")
        await ev(pg, "document.querySelector('#enqForm button[type=submit]').click()")
        await pg.wait_for_timeout(500)
        print('enquiry', await ev(pg, "JSON.stringify({done: !document.getElementById('enqDone').hidden, text: document.getElementById('enqText').textContent.slice(0, 100), saved: JSON.parse(localStorage.getItem('aurelia.enquiries')||'[]').length})"))
        await shot(pg, 'screenshot-enquiry-sent.png', 300)
        # time-of-day override: day at the terrace
        await go(pg, 4, 9000)
        await ev(pg, "APP.setTod('day')"); await pg.wait_for_timeout(6000)
        print('tod day', await ev(pg, "JSON.stringify(APP.view())"))
        await shot(pg, 'screenshot-terrace-day.png', 300)
        await ev(pg, "APP.setTod('auto')")
        # explore mode: drag to orbit, then return to the tour
        await go(pg, 2, 9000)
        await ev(pg, "document.getElementById('exploreBtn').click()")
        await pg.wait_for_timeout(1500)
        v0 = json.loads(await ev(pg, "JSON.stringify(APP.view())"))
        await pg.mouse.move(900, 500); await pg.mouse.down(); await pg.mouse.move(600, 430, steps=10); await pg.mouse.up()
        await pg.mouse.wheel(0, 600)
        await pg.wait_for_timeout(4000)
        v1 = json.loads(await ev(pg, "JSON.stringify(APP.view())"))
        print('explore', v0, '->', v1, 'hotspots', await ev(pg, "document.querySelectorAll('.hs.show').length"), 'body', await ev(pg, "document.body.className"))
        await shot(pg, 'screenshot-explore.png', 300)
        await ev(pg, "document.getElementById('exitExplore').click()")
        await pg.wait_for_timeout(6000)
        print('returned', await ev(pg, "JSON.stringify(APP.view())"))
        await ev(pg, "localStorage.removeItem('aurelia.quality')")
        print('stats', await ev(pg, "JSON.stringify(APP.stats())"))
        await pg.context.close()

        # lite tier
        lt = await page(1280, 800, q='lite')
        await lt.wait_for_timeout(4000)
        print('lite', await ev(lt, "JSON.stringify(APP.stats())"))
        await lt.context.close()

        # mobile portrait
        m = await page(390, 844, True, q='lite')
        await m.wait_for_timeout(5000)
        print('mobile', await ev(m, "JSON.stringify({scrollW: document.documentElement.scrollWidth, q: APP.st.quality, view: APP.view()})"))
        await shot(m, 'screenshot-mobile.png', 300)
        await go(m, 3, 10000)
        await shot(m, 'screenshot-mobile-interiors.png', 300)
        await go(m, 6, 10000)
        print('mobile enquiry scrollW', await ev(m, "document.documentElement.scrollWidth"))
        await shot(m, 'screenshot-mobile-enquiry.png', 300)
        await m.context.close()

        # fallback (no WebGL / weak device)
        f = await page(1280, 800, q='fallback')
        await f.wait_for_timeout(1500)
        await go(f, 2, 2500)
        print('fallback', await ev(f, "JSON.stringify({cls: document.body.className, poster: getComputedStyle(document.getElementById('poster')).display, img: document.querySelector('.pimg.on').style.backgroundImage, features: document.querySelectorAll('.fallback-features').length, active: document.querySelector('.chap.active').id})"))
        await shot(f, 'screenshot-fallback.png', 1500)
        print('ERRORS', len(errs)); [print(' ', e) for e in errs[:12]]
        await b.close()
asyncio.run(main())
