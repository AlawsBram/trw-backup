"""Headless Chromium end-to-end check for StockVision.
Run:  PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/headless_check.py [--shots] [--coco URL]
  default: file:// with ?nococo (shelf detector only, fast under SwiftShader)
  --coco URL: also boot from an http URL (e.g. http://127.0.0.1:8191/index.html) with COCO-SSD enabled
  --shots: write screenshots/*.png
"""
import asyncio, os, sys, json
from playwright.async_api import async_playwright
SOL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = '--shots' in sys.argv
COCO = sys.argv[sys.argv.index('--coco') + 1] if '--coco' in sys.argv else None
OUT = os.path.join(SOL, 'screenshots')
fails = []
def check(name, cond, info=''):
    print(('PASS ' if cond else 'FAIL ') + name + ('  ' + str(info) if info else ''))
    if not cond: fails.append(name)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
        errs = []
        async def page(url, w=1536, h=1024, mobile=False):
            ctx = await b.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=mobile, accept_downloads=True)
            pg = await ctx.new_page(); pg.set_default_timeout(300000)
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: m.type == 'error' and errs.append('console: ' + m.text))
            await pg.goto(url)
            await pg.wait_for_function("document.body.dataset.ready", timeout=300000)
            await pg.wait_for_timeout(600)
            return pg
        ev = lambda pg, js: pg.evaluate(js)
        async def shot(pg, name):
            if SHOTS:
                os.makedirs(OUT, exist_ok=True)
                await pg.screenshot(path=os.path.join(OUT, name))

        pg = await page('file://' + SOL + '/index.html?nococo')
        st = json.loads(await ev(pg, "JSON.stringify({n: SV.cur.detections.length, counts: SVEngine.countByLabel(SV.cur.detections), scans: SV.scans.length, prods: SV.products.length, review: SV.cur.detections.filter(d=>d.review).length})"))
        check('boot: Friday demo detected (28 items)', st['n'] == 28, st)
        check('boot: seeded Monday scan + 9 taught products', st['scans'] == 1 and st['prods'] == 9)
        check('low-confidence detections flagged', st['review'] >= 1, st['review'])
        rows = await ev(pg, "[...document.querySelectorAll('#sumTable tbody tr')].map(r => r.innerText.replace(/\\s+/g,' ').trim())")
        check('summary flags Paint can missing (3 vs 5)', any(r.startswith('Paint can 3 5') for r in rows), rows[:4])
        check('summary flags WD-40 spray excess', any('WD-40' in r and '+2' in r for r in rows))
        kp = await ev(pg, "document.getElementById('cmpKpis').innerText.replace(/\\s+/g,' ')")
        check('mini comparison vs Monday', '+4' in kp and '-2' in kp.replace('−', '-'), kp)
        await shot(pg, '01-new-scan.png')

        # --- corrections: relabel the untaught item, remove, add, move
        gid = await ev(pg, "SV.cur.detections.find(d => /^Item /.test(d.label)).id")
        await ev(pg, f"(() => {{ const i = document.querySelector('#detTable tr[data-id={gid}] input'); i.value = 'Hammer'; i.dispatchEvent(new Event('change')); }})()")
        await pg.wait_for_timeout(300)
        lab = await ev(pg, f"SV.cur.detections.find(d => d.id === '{gid}').label")
        check('relabel via table -> Hammer', lab == 'Hammer')
        check('relabel taught a new product', await ev(pg, "SV.products.some(p => p.name === 'Hammer')"))
        did = await ev(pg, "SV.cur.detections.find(d => d.label === 'Screw box').id")
        await ev(pg, f"document.querySelector('#detTable tr[data-id={did}] .del').click()")
        check('remove false detection', await ev(pg, "SVEngine.countByLabel(SV.cur.detections)['Screw box']") == 3)
        # add a missed item by drawing a box on the canvas (empty wall area right of the gloves box)
        await ev(pg, "document.querySelector('[data-tool=add]').click()")
        box = await ev(pg, "(() => { const r = document.getElementById('stageCanvas').getBoundingClientRect(); const v = SV.view; return {x: r.left + v.ox + 1000*v.s, y: r.top + v.oy + 560*v.s, x2: r.left + v.ox + 1080*v.s, y2: r.top + v.oy + 645*v.s}; })()")
        await pg.mouse.move(box['x'], box['y']); await pg.mouse.down(); await pg.mouse.move(box['x2'], box['y2'], steps=6); await pg.mouse.up()
        await pg.wait_for_timeout(300)
        check('draw box opens label popover', await ev(pg, "!document.getElementById('pop').hidden"))
        await pg.fill('#popLabel', 'Gloves box'); await ev(pg, "document.getElementById('popOk').click()")
        await pg.wait_for_timeout(300)
        added = json.loads(await ev(pg, "JSON.stringify(SV.cur.detections.find(d => d.source === 'manual'))"))
        check('manual add with coordinates', added and added['label'] == 'Gloves box' and abs(added['box'][0] - 1000) < 6, added and added['box'])
        await ev(pg, "document.querySelector('[data-tool=select]').click()")
        # move a box by dragging it
        t = json.loads(await ev(pg, "JSON.stringify((() => { const d = SV.cur.detections.find(d => d.label === 'Toolbox'); const r = document.getElementById('stageCanvas').getBoundingClientRect(); const v = SV.view; return {id: d.id, box: d.box, x: r.left + v.ox + (d.box[0] + d.box[2]/2)*v.s, y: r.top + v.oy + (d.box[1] + d.box[3]/2)*v.s, s: v.s}; })())"))
        await pg.mouse.move(t['x'], t['y']); await pg.mouse.down(); await pg.mouse.move(t['x'] + 20 * t['s'], t['y'] + 10 * t['s'], steps=5); await pg.mouse.up()
        await pg.wait_for_timeout(300)
        nb = await ev(pg, f"SV.cur.detections.find(d => d.id === '{t['id']}').box")
        check('drag moves a box (logged as correction)', abs(nb[0] - t['box'][0] - 20) <= 2 and abs(nb[1] - t['box'][1] - 10) <= 2, (t['box'], nb))
        await ev(pg, "document.getElementById('verifyHigh').click()")
        corr = json.loads(await ev(pg, "JSON.stringify(SV.cur.corrections.map(c => c.type))"))
        check('corrections log has relabel/remove/add/move/verify', all(k in corr for k in ['relabel', 'remove', 'add', 'move', 'verify']), sorted(set(corr)))
        ai = await ev(pg, "document.getElementById('aiText').innerText")
        check('AI analysis text present', 'items across' in ai and 'Compared with the previous scan' in ai, ai[:120])
        await shot(pg, '02-corrections.png')

        # --- finalise + save (two-step when review items remain), history
        await ev(pg, "document.getElementById('finalBtn').click()")
        await pg.wait_for_timeout(200)
        pend = await ev(pg, "SV.cur.detections.filter(d => !d.removed && d.review && !d.verified).length")
        if pend: await ev(pg, "document.getElementById('finalBtn').click()")
        await pg.wait_for_timeout(800)
        sv = json.loads(await ev(pg, "JSON.stringify({n: SV.scans.length, st: SV.scans.find(s => s.id === SV.cur.id).status, corr: SV.scans.find(s => s.id === SV.cur.id).corrections.length, img: SV.scans.find(s => s.id === SV.cur.id).imageDataUrl.length, orig: SV.scans.find(s => s.id === SV.cur.id).original.length})"))
        check('saved: image + original detections + corrections + verified status', sv['n'] == 2 and sv['st'] == 'verified' and sv['corr'] > 5 and sv['img'] > 10000 and sv['orig'] == 28, sv)
        persisted = await ev(pg, "SVStore.all('scans').then(a => a.length)")
        check('persisted in IndexedDB', persisted == 2)
        # exports
        async with pg.expect_download() as dl: await ev(pg, "document.getElementById('csvBtn').click()")
        d = await dl.value; csv = open(await d.path()).read()
        check('CSV export', 'summary,' in csv and 'Hammer' in csv and 'detection,' in csv, d.suggested_filename)
        async with pg.expect_download() as dl: await ev(pg, "document.getElementById('jsonBtn').click()")
        d = await dl.value; js = json.load(open(await d.path()))
        check('JSON export', js['format'] == 'stockvision.scan/1' and len(js['detections']) == 28 and js['status'] == 'verified', (len(js['detections']), js['summary']['flags']))

        await ev(pg, "document.querySelector('[data-view=history]').click()")
        await pg.wait_for_timeout(500)
        check('history lists both scans', await ev(pg, "document.querySelectorAll('.hcard').length") == 2)
        await ev(pg, "document.querySelectorAll('.hsel').forEach(c => { c.checked = true; c.dispatchEvent(new Event('change')); })")
        await shot(pg, '03-history.png')
        await ev(pg, "document.getElementById('histCompare').click()")
        await pg.wait_for_timeout(1500)
        ct = await ev(pg, "document.getElementById('cmpText').innerText")
        tbl = await ev(pg, "[...document.querySelectorAll('#cmpTable tbody tr')].map(r => r.innerText.replace(/\\s+/g,' ').trim())")
        check('compare: diff summary', 'from 26 to 28' in ct and 'Hammer' in ct, ct[:160])
        check('compare: Hammer appeared, Paint can decreased', any(r.startswith('Hammer 0 1') for r in tbl) and any(r.startswith('Paint can 4 3') for r in tbl), tbl)
        await shot(pg, '04-compare.png')

        # --- search filters history
        await pg.fill('#search', 'hammer'); await pg.wait_for_timeout(300)
        check('search filters history by item', await ev(pg, "document.querySelectorAll('.hcard').length") == 1)
        await pg.fill('#search', '')

        # --- locations: edit expected
        await ev(pg, "document.querySelector('[data-view=locations]').click()"); await pg.wait_for_timeout(300)
        check('locations listed', await ev(pg, "document.querySelectorAll('.loc').length") == 3)
        await shot(pg, '05-locations.png')
        await ev(pg, "document.querySelector('[data-view=products]').click()"); await pg.wait_for_timeout(300)
        check('products show taught Hammer', await ev(pg, "[...document.querySelectorAll('.prod b')].some(b => b.textContent.includes('Hammer'))"))
        await shot(pg, '06-products.png')

        # --- live simulated walk
        await ev(pg, "document.querySelector('[data-view=live]').click()")
        await ev(pg, "document.getElementById('liveStart').click()")
        await pg.wait_for_function("SV.live.frames >= 70", timeout=600000, polling=1000)
        await shot(pg, '07-live.png')
        await pg.wait_for_function("SV.live.frames >= 135", timeout=900000, polling=1000)
        await ev(pg, "document.getElementById('liveStop').click()")
        lv = json.loads(await ev(pg, "JSON.stringify({frames: SV.live.frames, counts: SV.live.tracker.counts(), gt: SVScenes.groundTruth('aisle-pan'), cam: SV.live.cam})"))
        tot = sum(lv['counts'].values()); gt = sum(lv['gt'].values())
        check('live: full sweep counts each item once', tot == gt, (tot, gt, lv['frames'], lv['counts']))
        await shot(pg, '08-live-done.png')
        await ev(pg, "document.getElementById('liveSave').click()"); await pg.wait_for_timeout(1500)
        ls = json.loads(await ev(pg, "JSON.stringify({n: SV.cur.detections.length, loc: SV.cur.locationId, w: SV.cur.width})"))
        check('live session opens as a scan (mosaic)', ls['n'] == tot and ls['loc'] == 'loc-aisle2' and ls['w'] > 1200, ls)
        await shot(pg, '09-live-scan.png')
        await pg.close()

        # --- mobile
        pm = await page('file://' + SOL + '/index.html?nococo', 390, 844, True)
        sw = await ev(pm, "document.documentElement.scrollWidth")
        check('mobile: no horizontal overflow', sw <= 392, sw)
        await shot(pm, '10-mobile.png')
        await pm.close()

        if COCO:
            pc = await page(COCO)
            await pc.wait_for_function("SV.cur && SV.cur.detector && SVAI.status !== 'loading'", timeout=600000)
            dd = json.loads(await ev(pc, "JSON.stringify({ai: SVAI.status, det: SV.cur.detector, n: SV.cur.detections.length})"))
            check('COCO-SSD loads and runs (http)', dd['ai'] == 'ready' and dd['det']['coco'], dd)
            await pc.close()

        real = [e for e in errs if 'GL Driver' not in e and 'GPU stall' not in e]
        check('no JS errors', not real, real[:5])
        await b.close()
    print('\nRESULT:', 'ALL PASS' if not fails else 'FAILED: ' + ', '.join(fails))

asyncio.run(main())
