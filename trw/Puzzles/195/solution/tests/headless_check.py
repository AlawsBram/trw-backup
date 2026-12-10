"""Headless Chromium check: loads index.html from file://, drives every feature, saves screenshots.
Run: PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/headless_check.py"""
import asyncio, os, json, sys
from playwright.async_api import async_playwright
SOL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = '--shots' in sys.argv

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu', '--enable-unsafe-swiftshader', '--use-angle=swiftshader'])
        errs = []
        async def page(w, h, mobile=False):
            ctx = await b.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=mobile, device_scale_factor=1)
            pg = await ctx.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: m.type in ('error', 'warning') and 'GL Driver Message' not in m.text and errs.append('console: ' + m.text))
            await pg.goto('file://' + SOL + '/index.html')
            await pg.wait_for_function("window.APP && APP.stats().frames > 3", timeout=90000)
            return pg
        async def shot(pg, name):
            await pg.wait_for_timeout(1500)
            await pg.screenshot(path=SOL + '/' + name)
        ev = lambda pg, js: pg.evaluate(js)
        pg = await page(1440, 1000)
        print('stats', await ev(pg, "JSON.stringify(APP.stats())"))
        await shot(pg, 'screenshot-home.png')
        # click a room on the canvas: project the living-room centre and click it
        xy = await ev(pg, """(() => { const v = new THREE.Vector3(7.5, 0.05, 4.4).project(APP.persp); const r = APP.renderer.domElement.getBoundingClientRect();
            return [r.left + (v.x + 1) / 2 * r.width, r.top + (1 - v.y) / 2 * r.height]; })()""")
        await pg.mouse.click(xy[0], xy[1])
        await pg.wait_for_timeout(300)
        print('canvas click ->', await ev(pg, "APP.S.selected"), '| card:', await ev(pg, "document.getElementById('cName').textContent + ' / ' + document.getElementById('cDims').textContent + ' / ' + document.getElementById('cArea').textContent"))
        await shot(pg, 'screenshot-living.png')
        for label in ['Kitchen', 'Living Room', 'Bedroom', 'Bathroom', 'Garden']:
            await ev(pg, f"[...document.querySelectorAll('#quick button')].find(b => b.textContent === '{label}').click()")
            await pg.wait_for_timeout(1300)
            st = await ev(pg, "JSON.stringify({sel: APP.S.selected, level: APP.S.level, upper: APP.H.levels[1].visible, card: document.getElementById('cName').textContent, area: document.getElementById('cArea').textContent, tgt: APP.controls.target.toArray().map(v => +v.toFixed(2)), on: document.querySelector('#quick .on')?.textContent})")
            print(label, st)
            if label == 'Bedroom': await shot(pg, 'screenshot-bedroom.png')
            if label == 'Kitchen': await shot(pg, 'screenshot-kitchen.png')
        await ev(pg, "document.getElementById('resetBtn').click()")
        await pg.wait_for_timeout(1400)
        print('reset', await ev(pg, "JSON.stringify({sel: APP.S.selected, card: document.getElementById('card').hidden, tgt: APP.controls.target.toArray().map(v => +v.toFixed(2))})"))
        # zoom + rotate buttons
        d0 = await ev(pg, "APP.persp.position.distanceTo(APP.controls.target)")
        await ev(pg, "document.getElementById('zoomIn').click()"); await pg.wait_for_timeout(600)
        d1 = await ev(pg, "APP.persp.position.distanceTo(APP.controls.target)")
        await pg.mouse.move(700, 450); await pg.mouse.wheel(0, 600); await pg.wait_for_timeout(600)
        d2 = await ev(pg, "APP.persp.position.distanceTo(APP.controls.target)")
        a0 = await ev(pg, "Math.atan2(APP.persp.position.x - APP.controls.target.x, APP.persp.position.z - APP.controls.target.z)")
        await pg.mouse.move(600, 500); await pg.mouse.down(); await pg.mouse.move(800, 500, steps=8); await pg.mouse.up(); await pg.wait_for_timeout(500)
        a1 = await ev(pg, "Math.atan2(APP.persp.position.x - APP.controls.target.x, APP.persp.position.z - APP.controls.target.z)")
        print('zoom btn %.1f -> %.1f, wheel -> %.1f | drag rotate %.2f -> %.2f rad' % (d0, d1, d2, a0, a1))
        # whole house + roof, night, first floor, low walls
        await ev(pg, "document.querySelector('#levels [data-level=\"2\"]').click()"); await pg.wait_for_timeout(1000)
        print('whole house roof visible', await ev(pg, "APP.H.roof.visible"))
        await shot(pg, 'screenshot-exterior.png')
        await ev(pg, "document.querySelector('#lightSeg [data-t=\"22\"]').click()"); await pg.wait_for_timeout(1100)
        await ev(pg, "document.querySelector('#levels [data-level=\"1\"]').click()")
        print('night', await ev(pg, "JSON.stringify({t: APP.S.time, lamps: APP.S.lamps, roof: APP.H.roof.visible, litRooms: APP.H.lights.filter(l => l.intensity > 0).map(l => l.userData.room)})"))
        await shot(pg, 'screenshot-night.png')
        await ev(pg, "document.querySelector('#lightSeg [data-t=\"18.6\"]').click()"); await pg.wait_for_timeout(1100)
        await ev(pg, "document.querySelector('#levels [data-level=\"0\"]').click()")
        await ev(pg, "document.getElementById('lowWallsChk').click()")
        await shot(pg, 'screenshot-dusk-lowwalls.png')
        await ev(pg, "document.getElementById('lowWallsChk').click()")
        await ev(pg, "document.querySelector('#lightSeg [data-t=\"13\"]').click()"); await pg.wait_for_timeout(1000)
        # floor plan mode
        await ev(pg, "document.querySelector('#modeSeg [data-mode=\"plan\"]').click()")
        await shot(pg, 'screenshot-plan.png')
        xy = await ev(pg, """(() => { const v = new THREE.Vector3(2.5, 0.05, 5.8).project(APP.ortho); const r = APP.renderer.domElement.getBoundingClientRect();
            return [r.left + (v.x + 1) / 2 * r.width, r.top + (1 - v.y) / 2 * r.height]; })()""")
        await pg.mouse.click(xy[0], xy[1]); await pg.wait_for_timeout(1000)
        print('plan click ->', await ev(pg, "APP.S.selected"), 'zoom', await ev(pg, "APP.S.planCam.zoom.toFixed(2)"))
        await shot(pg, 'screenshot-plan-kitchen.png')
        await ev(pg, "document.querySelector('#levels [data-level=\"1\"]').click()"); await ev(pg, "APP.reset()"); await pg.wait_for_timeout(300)
        await ev(pg, "document.querySelector('#levels [data-level=\"1\"]').click()")
        await shot(pg, 'screenshot-plan-first.png')
        await ev(pg, "document.querySelector('#modeSeg [data-mode=\"3d\"]').click()")
        # deep link + prev/next + schedule row
        await ev(pg, "document.querySelector('#sched tr[data-room=\"study\"]').click()"); await pg.wait_for_timeout(300)
        await ev(pg, "document.getElementById('cNext').click()"); await pg.wait_for_timeout(200)
        print('schedule->study, next ->', await ev(pg, "APP.S.selected"), location := await ev(pg, "location.hash"))
        print('stats', await ev(pg, "JSON.stringify(APP.stats())"))
        # mobile
        m = await page(390, 844, True)
        await shot(m, 'screenshot-mobile.png')
        await ev(m, "[...document.querySelectorAll('#quick button')].find(b => b.textContent === 'Kitchen').click()")
        await shot(m, 'screenshot-mobile-kitchen.png')
        print('mobile card visible', await ev(m, "!document.getElementById('card').hidden"), 'canvas', await ev(m, "[APP.renderer.domElement.clientWidth, APP.renderer.domElement.clientHeight]"))
        print('ERRORS', len(errs), errs[:8])
        await b.close()
asyncio.run(main())
