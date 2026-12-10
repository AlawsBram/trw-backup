"""Headless Chromium check: loads index.html from file://, drives every view and feature, saves screenshots.
Run: PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/headless_check.py"""
import asyncio, os, json
from playwright.async_api import async_playwright
SOL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu', '--enable-unsafe-swiftshader'])
        ctx = await b.new_context(viewport={'width': 1536, 'height': 1180}, accept_downloads=True)
        pg = await ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: m.type == 'error' and errs.append('console: ' + m.text))
        pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
        await pg.goto('file://' + SOL + '/index.html')
        await pg.wait_for_function("PPApp.st.results.desktop", timeout=60000)
        await pg.wait_for_timeout(500)
        r = await pg.evaluate("(() => { const r = PPApp.st.results.desktop; return {pct: r.percent, n: r.regions.length, counts: r.counts, ms: r.timing.total, titles: r.regions.map(q => q.title)} })()")
        print('desktop', json.dumps(r))
        print('list rows', await pg.evaluate("document.querySelectorAll('#changes .chg').length"), '| explain:', (await pg.evaluate("document.getElementById('explain').textContent"))[:160])
        await pg.screenshot(path=SOL + '/screenshot-side.png')
        # click a region box on the after pane -> inspector opens
        pos = await pg.evaluate("""(() => { const reg = PPApp.st.results.desktop.regions.find(q => q.type === 'colour'); const z = PPApp.st.z;
           const cv = document.querySelector('.pane.after .cv').getBoundingClientRect(); return [cv.left + (reg.x + reg.w/2) * z.s + z.tx, cv.top + (reg.y + reg.h/2) * z.s + z.ty, reg.id]; })()""")
        await pg.evaluate("document.querySelector('.pane.after .cv').scrollIntoView({block:'center'})")
        pos = await pg.evaluate("""(() => { const reg = PPApp.st.results.desktop.regions.find(q => q.type === 'text'); const z = PPApp.st.z;
           const cv = document.querySelector('.pane.after .cv').getBoundingClientRect(); return [cv.left + (reg.x + reg.w/2) * z.s + z.tx, cv.top + (reg.y + reg.h/2) * z.s + z.ty, reg.id]; })()""")
        await pg.mouse.click(pos[0], pos[1])
        await pg.wait_for_timeout(400)
        print('inspector open', await pg.evaluate("document.getElementById('insp').open"), await pg.evaluate("document.getElementById('iTitle').textContent"), 'expected', pos[2])
        await pg.evaluate("document.getElementById('iApprove').click()")
        await pg.evaluate("document.getElementById('iNote').value='Expected copy change'; document.getElementById('iNote').dispatchEvent(new Event('input'))")
        await pg.screenshot(path=SOL + '/screenshot-inspector.png')
        await pg.evaluate("document.getElementById('iNext').click()")
        await pg.evaluate("document.getElementById('iReject').click()")
        await pg.evaluate("document.getElementById('iClose').click()")
        print('decisions', await pg.evaluate("JSON.stringify(PPApp.st.decisions.desktop)"), '| summary', await pg.evaluate("document.getElementById('decInfo').textContent"))
        # pan by dragging + zoom buttons
        z0 = await pg.evaluate("JSON.stringify(PPApp.st.z)")
        box = await pg.evaluate("(() => { const r = document.querySelector('.pane.before .cv').getBoundingClientRect(); return [r.left + 60, r.top + 60]; })()")
        await pg.mouse.move(*box); await pg.mouse.down(); await pg.mouse.move(box[0] + 80, box[1] + 50, steps=5); await pg.mouse.up()
        await pg.evaluate("document.getElementById('zIn').click()")
        print('zoom/pan', z0, '->', await pg.evaluate("JSON.stringify(PPApp.st.z)"), await pg.evaluate("document.getElementById('zLabel').textContent"))
        await pg.evaluate("document.getElementById('zFit').click()")
        # views
        for v in ['slider', 'diff', 'overlay']:
            await pg.evaluate(f"document.querySelector('[data-view={v}]').click()")
            await pg.wait_for_timeout(300)
            if v == 'slider':
                hb = await pg.evaluate("(() => { const r = document.querySelector('.pane.slider .cv').getBoundingClientRect(); return [r.left + r.width/2, r.top + r.height/2, r.width, r.left]; })()")
                await pg.mouse.move(hb[0], hb[1]); await pg.mouse.down(); await pg.mouse.move(hb[3] + hb[2] * 0.3, hb[1], steps=6); await pg.mouse.up()
                print('slider split', round(await pg.evaluate("PPApp.st.split"), 2))
            if v == 'overlay':
                await pg.evaluate("const o=document.getElementById('ovOpacity'); o.value=70; o.dispatchEvent(new Event('input'))")
                print('overlay opacity', await pg.evaluate("PPApp.st.overlay.opacity"))
            await pg.screenshot(path=SOL + f'/screenshot-{v}.png')
        await pg.evaluate("document.querySelector('[data-view=diff]').click()")
        # sensitivity: 100 should reveal the imperceptible body-text noise, 0 should drop most
        async def sens(v):
            await pg.evaluate(f"const s=document.getElementById('sSens'); s.value={v}; s.dispatchEvent(new Event('input'))")
            await pg.wait_for_timeout(2600)
            return await pg.evaluate("[PPApp.st.results.desktop.percent, PPApp.st.results.desktop.regions.length]")
        print('sensitivity 100 ->', await sens(100), '| 20 ->', await sens(20), '| 70 ->', await sens(70))
        # responsive: tablet + mobile
        for d in ['tablet', 'mobile']:
            await pg.evaluate(f"document.querySelector('[data-dev={d}]').click()")
            await pg.wait_for_function(f"PPApp.st.results.{d}", timeout=30000)
            await pg.wait_for_timeout(400)
            print(d, await pg.evaluate(f"JSON.stringify([PPApp.st.results.{d}.percent, PPApp.st.results.{d}.counts])"))
        await pg.screenshot(path=SOL + '/screenshot-mobile-diff.png')
        await pg.evaluate("document.querySelector('[data-dev=desktop]').click()")
        await pg.evaluate("document.querySelector('[data-view=side]').click()")
        await pg.wait_for_timeout(500)
        # export report
        async with pg.expect_download() as dl:
            await pg.evaluate("document.getElementById('btnReport').click()")
        d = await dl.value
        path = SOL + '/sample-report.html'
        await d.save_as(path)
        html = open(path).read()
        print('report', d.suggested_filename, len(html) // 1024, 'KB', 'imgs', html.count('<img'), 'approved' in html, 'Expected copy change' in html)
        async with pg.expect_download() as dl:
            await pg.evaluate("document.getElementById('btnJson').click()")
        print('json', (await dl.value).suggested_filename)
        # history: save, then open the history tab and reopen it
        await pg.evaluate("document.getElementById('btnSave').click()")
        await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelector('[data-src=history]').click()")
        await pg.wait_for_timeout(800)
        print('history rows', await pg.evaluate("document.querySelectorAll('#histList .hrow').length"), await pg.evaluate("document.getElementById('histInfo').textContent"))
        await pg.screenshot(path=SOL + '/screenshot-history.png')
        await pg.evaluate("document.querySelector('#histList .hrow button').click()")
        await pg.wait_for_timeout(4000)
        print('reopened', await pg.evaluate("[PPApp.st.pageName, !!PPApp.st.results.desktop, JSON.stringify(PPApp.st.decisions.desktop)]"))
        # mobile layout
        await pg.set_viewport_size({'width': 420, 'height': 900})
        await pg.evaluate("document.querySelector('[data-src=shots]').click()")
        await pg.wait_for_timeout(600)
        await pg.screenshot(path=SOL + '/screenshot-phone.png')
        print('JS errors:', errs if errs else 0)
        await b.close()
asyncio.run(main())
