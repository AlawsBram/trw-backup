import asyncio, os, sys, json
from playwright.async_api import async_playwright
SOL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', '--allow-file-access-from-files'])
        ctx = await b.new_context(viewport={'width': 1536, 'height': 1024})
        pg = await ctx.new_page(); pg.set_default_timeout(240000)
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: m.type == 'error' and errs.append('console: ' + m.text))
        await pg.goto((sys.argv[2] if len(sys.argv) > 2 else 'file://' + SOL + '/index.html') + (sys.argv[1] if len(sys.argv) > 1 else '?nococo'))
        await pg.wait_for_function("document.body.dataset.ready", timeout=240000)
        await pg.wait_for_timeout(1000)
        r = await pg.evaluate("""() => { const c = SV.cur; const L = SVScenes.layout('shelf3-fri');
          const res = L.items.map(it => { let b=0, l=''; for (const d of c.detections) { const v = SVEngine.iou(d.box,[it.x,it.y,it.w,it.h]); if (v>b) {b=v;l=d.label} } return [it.label, l, +b.toFixed(2)] });
          return {n: c.detections.length, det: c.detector, counts: SVEngine.countByLabel(c.detections), bad: res.filter(r => r[2] < 0.6 || r[0] !== r[1]), extra: c.detections.filter(d => !L.items.some(it => SVEngine.iou(d.box,[it.x,it.y,it.w,it.h])>0.5)).map(d=>[d.label,d.score,d.box,d.source]), review: c.detections.filter(d=>d.review).map(d=>[d.label,d.score])} }""")
        print(json.dumps(r, indent=1))
        await pg.screenshot(path='/tmp/p191/shot-scan.png')
        print('errors', errs)
        await b.close()
asyncio.run(main())
