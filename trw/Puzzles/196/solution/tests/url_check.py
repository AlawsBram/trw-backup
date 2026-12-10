"""Bonus check: URL capture + snapshot-over-time through capture_server.py (start it first on :8765).
Run: PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 tests/url_check.py"""
import asyncio, os
from playwright.async_api import async_playwright
SOL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-gpu'])
        pg = await b.new_page(viewport={'width': 1536, 'height': 1100})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/index.html?nodemo')
        await pg.wait_for_timeout(800)
        await pg.evaluate("document.querySelector('[data-src=url]').click()")
        await pg.wait_for_timeout(800)
        print('server', await pg.evaluate("document.getElementById('srvText').textContent")[:60] if False else await pg.evaluate("PPApp.st.server"), await pg.evaluate("document.getElementById('urlBefore').value"))
        await pg.evaluate("document.getElementById('btnCapture').click()")
        await pg.wait_for_function("PPApp.st.results.desktop", timeout=120000)
        await pg.wait_for_timeout(500)
        print('captured', await pg.evaluate("JSON.stringify(Object.keys(PPApp.st.sets).map(d => [d, PPApp.st.sets[d].before && PPApp.st.sets[d].before.w, PPApp.st.sets[d].after && PPApp.st.sets[d].after.h]))"),
              'desktop', await pg.evaluate("[PPApp.st.results.desktop.percent, PPApp.st.results.desktop.regions.length]"))
        await pg.screenshot(path=SOL + '/screenshot-url.png')
        # snapshots over time: baseline, then a second snapshot -> compared + saved to history
        for i in range(2):
            await pg.evaluate("document.getElementById('btnSnapshot').click()")
            await pg.wait_for_function("!document.getElementById('busy').classList.contains('on')", timeout=120000)
            await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelector('[data-src=history]').click()")
        await pg.wait_for_timeout(800)
        print('history rows', await pg.evaluate("document.querySelectorAll('#histList .hrow').length"), 'timeline points', await pg.evaluate("document.querySelectorAll('#timeline circle').length"), 'pct', await pg.evaluate("PPApp.st.results.desktop && PPApp.st.results.desktop.percent"))
        print('JS errors:', errs or 0)
        await b.close()
asyncio.run(main())
