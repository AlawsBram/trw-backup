"""Headless Chromium check: loads index.html from file://, drives every feature, saves screenshots with --shots.
Run: PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/headless_check.py --shots"""
import asyncio, os, sys, json
from playwright.async_api import async_playwright
SOL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = '--shots' in sys.argv

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu', '--enable-unsafe-swiftshader', '--use-angle=swiftshader'])
        errs = []
        async def page(w, h, mobile=False):
            ctx = await b.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=mobile)
            pg = await ctx.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: m.type in ('error', 'warning') and 'GL Driver' not in m.text and 'GPU stall' not in m.text and errs.append('console: ' + m.text))
            await pg.goto('file://' + SOL + '/index.html')
            await pg.wait_for_function("window.APP && APP.stats().renders > 3", timeout=120000)
            return pg
        ev = lambda pg, js: pg.evaluate(js)
        async def shot(pg, name, wait=2500):
            await pg.wait_for_timeout(wait)
            if SHOTS: await pg.screenshot(path=SOL + '/' + name)
        view = lambda pg: ev(pg, "JSON.stringify((v => ({az:+v.az.toFixed(2), polar:+v.polar.toFixed(2), dist:+v.dist.toFixed(2)}))(APP.currentView()))")
        pg = await page(1440, 900)
        await pg.wait_for_timeout(4000)
        print('stats', await ev(pg, "JSON.stringify(APP.stats())"))
        await shot(pg, 'screenshot-home.png', 500)
        for v in ['front', 'side', 'back']:
            await ev(pg, f"document.querySelector('#views [data-view={v}]').click()")
            await pg.wait_for_timeout(3000)
            print(v, await view(pg), 'on=', await ev(pg, "document.querySelector('#views .on')?.dataset.view"))
            if v == 'back': await shot(pg, 'screenshot-back.png', 300)
        # drag rotate
        a0 = json.loads(await view(pg))['az']
        await pg.mouse.move(700, 450); await pg.mouse.down(); await pg.mouse.move(500, 430, steps=6); await pg.mouse.up()
        await pg.wait_for_timeout(1500)
        print('drag az', a0, '->', json.loads(await view(pg))['az'])
        d0 = json.loads(await view(pg))['dist']
        await pg.mouse.wheel(0, -500); await pg.wait_for_timeout(1500)
        print('wheel dist', d0, '->', json.loads(await view(pg))['dist'])
        # auto-rotate after idle
        a1 = json.loads(await view(pg))['az']; await pg.wait_for_timeout(9000)
        print('idle autorotate', a1, '->', json.loads(await view(pg))['az'], 'autoRotate', await ev(pg, "APP.controls.autoRotate"))
        # config
        await ev(pg, "document.querySelector('#colours [data-id=ink]').click()")
        await ev(pg, "document.querySelector('#materials [data-id=leather]').click()")
        await ev(pg, "document.querySelector('#legs [data-id=brass]').click()")
        await pg.wait_for_timeout(3500)  # colour/price tweens are wall-clock; SwiftShader runs ~3 fps
        print('config', await ev(pg, "JSON.stringify({hash: location.hash, mat: APP.sofa.upholstery[0].material === APP.mats.leather, col: '#'+APP.sofa.upholstery[0].material.color.getHexString(), leg: APP.mats.legs.metalness, price: document.getElementById('price').textContent})"))
        await ev(pg, "APP.goView('hero')"); await shot(pg, 'screenshot-leather.png', 3000)
        await ev(pg, "document.querySelector('#colours [data-id=olive]').click(); document.querySelector('#materials [data-id=fabric]').click(); document.querySelector('#legs [data-id=walnut]').click()")
        await ev(pg, "APP.goView('detail')"); await shot(pg, 'screenshot-detail.png', 3500)
        # explode
        await ev(pg, "document.getElementById('explodeBtn').click()")
        await pg.wait_for_timeout(5000)
        print('explode', await ev(pg, "JSON.stringify({t: APP.S.explode, seatY: +APP.sofa.parts.seat.position.y.toFixed(2), labels: document.querySelectorAll('.plabel.show').length, btn: document.getElementById('explodeBtn').textContent})"))
        await shot(pg, 'screenshot-exploded.png', 300)
        await ev(pg, "document.getElementById('explodeBtn').click()"); await pg.wait_for_timeout(5000)
        print('assemble', await ev(pg, "JSON.stringify({t: APP.S.explode, seatY: APP.sofa.parts.seat.position.y})"))
        await ev(pg, "document.getElementById('dimBtn').click()"); await ev(pg, "APP.goView('hero')")
        await shot(pg, 'screenshot-dimensions.png', 3500)
        print('dims labels', await ev(pg, "document.querySelectorAll('.dlabel.show').length"))
        await ev(pg, "document.getElementById('dimBtn').click()")
        # cart
        await ev(pg, "document.getElementById('qPlus').click(); document.getElementById('addBtn').click()")
        await ev(pg, "document.getElementById('cartBtn').click()")
        await pg.wait_for_timeout(800)
        print('cart', await ev(pg, "JSON.stringify({count: document.getElementById('cartCount').textContent, sub: document.getElementById('subtotal').textContent, lines: document.querySelectorAll('.line').length})"))
        await shot(pg, 'screenshot-cart.png', 300)
        print('stats', await ev(pg, "JSON.stringify(APP.stats())"))
        # mobile
        m = await page(390, 844, True)
        await m.wait_for_timeout(4000)
        print('mobile', await ev(m, "JSON.stringify({w: APP.renderer.domElement.clientWidth, h: APP.renderer.domElement.clientHeight, thumbs: getComputedStyle(document.getElementById('thumbs')).display, scrollW: document.documentElement.scrollWidth})"), await view(m))
        await shot(m, 'screenshot-mobile.png', 300)
        await ev(m, "window.scrollTo(0, 560)"); await shot(m, 'screenshot-mobile-config.png', 800)
        print('ERRORS', len(errs)); [print(' ', e) for e in errs[:10]]
        await b.close()
asyncio.run(main())
