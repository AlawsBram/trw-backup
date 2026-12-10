import asyncio, sys
from playwright.async_api import async_playwright
SOL = '/root/trw/Puzzles/198/solution'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu','--enable-unsafe-swiftshader'])
        pg = await b.new_page(viewport={'width':1536,'height':1100})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: m.type == 'error' and errs.append('console: ' + m.text))
        await pg.goto('file://' + SOL + '/index.html')
        await pg.wait_for_timeout(2500)
        print('before', await pg.evaluate("[RW.cur.ev.km.toFixed(1), RW.cur.ev.lateStops]"))
        await pg.screenshot(path=SOL + '/screenshot-original.png')
        await pg.evaluate("document.getElementById('btnOpt').click()")
        await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnCmp').click()")
        await pg.wait_for_timeout(2500)
        print('after', await pg.evaluate("[RW.cur.ev.km.toFixed(1), RW.cur.ev.lateStops, RW.cur.ev.reloads, document.getElementById('sSaved').textContent, document.getElementById('sPct').textContent]"))
        await pg.screenshot(path=SOL + '/screenshot-optimised.png', full_page=True)
        # lock + drag simulation
        r = await pg.evaluate("""() => { const id = RW.state.route[0]; RW.moveStop(id, 5); return [RW.state.route.indexOf(id), RW.state.stops.find(s=>s.id===id).locked]; }""")
        await pg.wait_for_timeout(2500)
        print('drag', r, await pg.evaluate("[RW.cur.ev.km.toFixed(1), RW.cur.ev.lateStops]"))
        # capacity low
        await pg.evaluate("document.getElementById('cap').value=8; document.getElementById('cap').dispatchEvent(new Event('change'))")
        await pg.evaluate("document.getElementById('btnOpt').click()")
        await pg.wait_for_timeout(2500)
        print('cap8', await pg.evaluate("[RW.cur.ev.maxLoad, RW.cur.ev.reloads, RW.cur.ev.km.toFixed(1)]"))
        await pg.evaluate("document.getElementById('btnPlay').click()")
        await pg.wait_for_timeout(3000)
        await pg.screenshot(path=SOL + '/screenshot-capacity-van.png')
        await pg.evaluate("document.querySelector('[data-tab=tLog]').click()")
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=SOL + '/screenshot-optimiser-log.png', clip={'x':0,'y':0,'width':1536,'height':700})
        await pg.set_viewport_size({'width':420,'height':900})
        await pg.wait_for_timeout(800)
        await pg.screenshot(path=SOL + '/screenshot-mobile.png')
        print('errors', errs)
        await b.close()
asyncio.run(main())
