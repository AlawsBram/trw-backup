"""Headless Chromium check: loads index.html from file://, drives every feature, saves screenshots with --shots.
Run: PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/headless_check.py --shots
(SwiftShader renders ~3 fps, so waits are generous; all animations are wall-clock based.)"""
import asyncio, os, sys, json
from playwright.async_api import async_playwright
SOL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = '--shots' in sys.argv
IGN = ('GL Driver', 'GPU stall', 'fallback.jpg', 'ERR_FILE_NOT_FOUND')

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu', '--enable-unsafe-swiftshader', '--use-angle=swiftshader'])
        errs = []
        async def page(w, h, mobile=False, q='high'):
            ctx = await b.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=mobile)
            pg = await ctx.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: m.type in ('error', 'warning') and not any(s in m.text for s in IGN) and errs.append('console: ' + m.text))
            await pg.goto('file://' + SOL + '/index.html?quality=' + q)
            await pg.wait_for_function("window.APP && (APP.fallback || APP.stats().renders > 2)", timeout=120000)
            return pg
        ev = lambda pg, js: pg.evaluate(js)
        async def shot(pg, name, wait=2500):
            await pg.wait_for_timeout(wait)
            if SHOTS: await pg.screenshot(path=SOL + '/' + name)
        view = lambda pg: ev(pg, "JSON.stringify(APP.view())")
        async def chapter(pg, i, wait=9000):
            await ev(pg, f"window.scrollTo(0, document.querySelectorAll('.chap')[{i}].offsetTop)")
            await pg.wait_for_timeout(wait)

        pg = await page(1440, 900)
        await pg.wait_for_timeout(5000)
        print('boot', await ev(pg, "JSON.stringify(APP.stats())"), await view(pg))
        # still frame for the no-WebGL poster
        await ev(pg, "document.body.insertAdjacentHTML('beforeend','<style id=hideui>body>*:not(#stage){visibility:hidden!important}#stage::after{display:none}</style>')")
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=SOL + '/fallback.jpg', type='jpeg', quality=78)
        await ev(pg, "document.getElementById('hideui').remove()")
        await shot(pg, 'screenshot-hero.png', 300)
        idle0 = await ev(pg, "APP.stats().renders"); await pg.wait_for_timeout(3000)
        print('idle renders (render-on-demand):', idle0, '->', await ev(pg, "APP.stats().renders"))

        names = ['hero', 'front', 'side', 'interior', 'rear', 'config']
        for i in range(1, 6):
            await chapter(pg, i)
            print(names[i], await view(pg), 'active=', await ev(pg, "document.querySelector('.chap.active').id"),
                  'hotspots=', await ev(pg, "[...document.querySelectorAll('.hs.show')].length"))
            await shot(pg, f'screenshot-{names[i]}.png', 200)
            if names[i] == 'side':
                await ev(pg, "document.querySelectorAll('.hs')[1].click()")  # brakes hotspot
                await pg.wait_for_timeout(1500)
                print('hotspot card', await ev(pg, "JSON.stringify({hidden: document.getElementById('hsCard').hidden, title: document.getElementById('hsTitle').textContent})"))
                await shot(pg, 'screenshot-hotspot.png', 300)
                await ev(pg, "document.getElementById('hsClose').click()")
        # configurator: paint, calipers, lights, drag rotate
        await ev(pg, "document.querySelector('#configurator .sw[data-id=rosso]').click(); document.querySelector('.chip[data-id=red]').click(); document.querySelector('#lightsSeg [data-v=on]').click()")
        await pg.wait_for_timeout(4000)
        print('config', await ev(pg, "JSON.stringify({hash: location.hash, paint: '#'+APP.M.paint.color.getHexString(), price: document.getElementById('price').textContent, lamp: APP.M.lamp.emissiveIntensity, name: document.getElementById('paintName').textContent})"))
        a0 = json.loads(await view(pg))['az']
        await pg.mouse.move(400, 500); await pg.mouse.down(); await pg.mouse.move(150, 480, steps=8); await pg.mouse.up()
        await pg.wait_for_timeout(3000)
        print('drag az', a0, '->', json.loads(await view(pg))['az'])
        await shot(pg, 'screenshot-config-rosso.png', 500)
        await ev(pg, "document.getElementById('doorBtn').click()"); await pg.wait_for_timeout(5000)
        print('doors', json.loads(await view(pg))['doors'], await ev(pg, "document.getElementById('doorBtn').textContent"))
        await shot(pg, 'screenshot-doors.png', 300)
        await ev(pg, "document.getElementById('doorBtn').click()")
        # day mode
        await ev(pg, "document.querySelector('#modeSeg [data-v=day]').click()")
        await pg.wait_for_timeout(4000)
        print('mode', await ev(pg, "APP.st.mode"), await ev(pg, "APP.scene.fog.color.getHexString()"))
        await ev(pg, "document.querySelector('#configurator .sw[data-id=lunar]').click()")
        await shot(pg, 'screenshot-day.png', 4000)
        await ev(pg, "document.querySelector('#modeSeg [data-v=night]').click(); document.querySelector('#configurator .sw[data-id=obsidian]').click(); document.querySelector('#lightsSeg [data-v=drl]').click()")
        await pg.wait_for_timeout(2500)
        # booking modal
        await ev(pg, "document.querySelector('#configurator [data-open=drive]').click()")
        await pg.wait_for_timeout(600)
        await ev(pg, "document.querySelector('#bookForm button[type=submit]').click()")
        print('invalid errors', await ev(pg, "[...document.querySelectorAll('#bookForm em')].filter(e=>e.textContent).length"))
        await pg.fill('input[name=name]', 'Alex Morgan'); await pg.fill('input[name=email]', 'alex@example.com')
        await pg.select_option('select[name=location]', index=2)
        await ev(pg, "(() => { const d = new Date(); d.setDate(d.getDate() + 3); if (d.getDay() === 0) d.setDate(d.getDate() + 1); document.querySelector('input[name=date]').value = d.toISOString().slice(0,10); })()")
        await ev(pg, "document.querySelector('#bookForm button[type=submit]').click()")
        await pg.wait_for_timeout(500)
        print('booking', await ev(pg, "JSON.stringify({done: !document.getElementById('done').hidden, text: document.getElementById('doneText').textContent.slice(0, 90), saved: JSON.parse(localStorage.getItem('noctis.requests')||'[]').length})"))
        await shot(pg, 'screenshot-booking.png', 300)
        await ev(pg, "document.querySelector('#done [data-close]').click()")
        # film
        await chapter(pg, 0, 4000)
        await ev(pg, "document.getElementById('filmBtn').click()")
        seen = set(); doors = 0
        for k in range(12):
            await pg.wait_for_timeout(2200)
            s = await ev(pg, "JSON.stringify({on: document.body.classList.contains('film-on'), cap: document.getElementById('caption').textContent, doors: APP.st.doors})")
            s = json.loads(s); seen.add(s['cap']); doors = max(doors, s['doors'])
            if k == 4: await shot(pg, 'screenshot-film.png', 0)
            if not s['on']: break
        print('film captions', len(seen - {''}), 'max doors', round(doors, 2), 'still on', s['on'])
        if s['on']:
            await ev(pg, "document.getElementById('skipBtn').click()")
        await pg.wait_for_timeout(1500)
        print('film off', await ev(pg, "document.body.classList.contains('film-on')"))
        # quality toggle -> lite
        await ev(pg, "document.getElementById('qualityBtn').click()")
        await pg.wait_for_timeout(2000)
        print('quality', await ev(pg, "JSON.stringify(APP.stats())"))
        await ev(pg, "localStorage.removeItem('noctis.quality')")
        print('stats', await ev(pg, "JSON.stringify(APP.stats())"))

        # mobile
        m = await page(390, 844, True)
        await m.wait_for_timeout(5000)
        print('mobile', await ev(m, "JSON.stringify({scrollW: document.documentElement.scrollWidth, quality: APP.st.quality})"), await view(m))
        await shot(m, 'screenshot-mobile.png', 300)
        await chapter(m, 5, 9000)
        await shot(m, 'screenshot-mobile-config.png', 300)
        await chapter(m, 3, 9000)
        await shot(m, 'screenshot-mobile-interior.png', 300)

        # no-WebGL fallback
        f = await page(1280, 800, q='fallback')
        await f.wait_for_timeout(800)
        await ev(f, "document.querySelector('.sw[data-id=midnight]').click()")
        print('fallback', await ev(f, "JSON.stringify({cls: document.body.className, poster: getComputedStyle(document.getElementById('poster')).display, price: document.getElementById('price').textContent, hash: location.hash})"))
        await shot(f, 'screenshot-fallback.png', 300)
        print('ERRORS', len(errs)); [print(' ', e) for e in errs[:10]]
        await b.close()
asyncio.run(main())
