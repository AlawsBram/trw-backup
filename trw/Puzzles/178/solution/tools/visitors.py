#!/usr/bin/env python3
"""Drive real headless Chromium visitors through the Lumio sample site so the embedded recorder captures genuine sessions.
   python3 tools/visitors.py [base_url] [--export data/demo-sessions.json] [--only name,name]
Each persona has its own browser context (fresh sessionStorage => its own anonymous session id), viewport and locale.
Mouse moves are real pointer paths, scrolls are wheel events, typing is keyboard input — nothing is synthesised in the DB."""
import asyncio, json, os, sys, random, urllib.request
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/root/trw-agent/.pw')
from playwright.async_api import async_playwright

BASE = next((a for a in sys.argv[1:] if a.startswith('http')), 'http://localhost:8178')
EXPORT = sys.argv[sys.argv.index('--export') + 1] if '--export' in sys.argv else None
ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None

class V:
    def __init__(self, page, rnd):
        self.p, self.r, self.x, self.y = page, rnd, 400, 300
    async def wait(self, s): await asyncio.sleep(s)
    async def move(self, x, y, steps=None):
        steps = steps or self.r.randint(10, 22)
        await self.p.mouse.move(x, y, steps=steps); self.x, self.y = x, y
        await asyncio.sleep(0.05)
    async def to(self, sel, jitter=6):
        el = self.p.locator(sel).first
        await el.scroll_into_view_if_needed()
        await el.evaluate("e => { const r = e.getBoundingClientRect(); if (r.top < 90 || r.bottom > innerHeight - 20) e.scrollIntoView({block: 'center'}); }")
        await asyncio.sleep(0.3)
        b = await el.bounding_box()
        x = b['x'] + b['width'] / 2 + self.r.uniform(-jitter, jitter); y = b['y'] + b['height'] / 2 + self.r.uniform(-jitter / 2, jitter / 2)
        await self.move(x, y); return x, y
    async def click(self, sel, pause=0.6, nav=False):
        x, y = await self.to(sel)
        if nav:
            async with self.p.expect_navigation(): await self.p.mouse.click(x, y)
            await asyncio.sleep(0.8)
        else:
            await self.p.mouse.click(x, y)
        await asyncio.sleep(pause)
    async def rage(self, sel, n=5):
        x, y = await self.to(sel, jitter=2)
        for _ in range(n):
            await self.p.mouse.click(x + self.r.uniform(-4, 4), y + self.r.uniform(-3, 3)); await asyncio.sleep(self.r.uniform(0.12, 0.28))
        await asyncio.sleep(0.8)
    async def type(self, sel, text, pause=0.4):
        await self.click(sel, 0.2)
        await self.p.keyboard.type(text, delay=self.r.randint(40, 90)); await asyncio.sleep(pause)
    async def scroll(self, total, step=120, delay=0.09):
        n = max(1, abs(total) // step); s = step if total > 0 else -step
        for _ in range(int(n)):
            await self.p.mouse.wheel(0, s); await asyncio.sleep(delay)
            if self.r.random() < 0.3: await self.move(self.x + self.r.uniform(-30, 30), max(80, min(600, self.y + self.r.uniform(-25, 25))), 4)
        await asyncio.sleep(0.5)
    async def wander(self, n=3):
        vw = self.p.viewport_size['width']; vh = self.p.viewport_size['height']
        for _ in range(n): await self.move(self.r.uniform(60, vw - 60), self.r.uniform(90, vh - 60))
    async def scroll_top(self): await self.scroll(-6000, 400, 0.05)

async def coupon_rage(v):
    await v.wander(2); await v.scroll(700); await v.wait(2); await v.scroll(-700, 200)
    await v.click('nav.main a[href="pricing.html"]', nav=True)
    await v.click('#billing button[data-period=yearly]', 1.2)
    await v.type('#coupon', 'SAVE20', 0.8)
    await v.rage('#apply-coupon', 5); await v.wait(1.5); await v.rage('#apply-coupon', 3)
    await v.scroll(500); await v.wait(4); await v.scroll(300); await v.wait(2)

async def converter(v):
    await v.wander(2); await v.wait(1.5)
    await v.click('#start-trial', nav=True)
    await v.type('#full_name', 'Ada Lovelace'); await v.type('#work_email', 'ada@example')
    await v.type('#password', 'correct-horse-battery'); await v.click('label:has(input[value=eng])')
    await v.type('#card_number', '4242 4242 4242 4242'); await v.type('#card_exp', '12/29'); await v.type('#card_cvc', '123')
    await v.scroll(300); await v.click('#terms'); await v.click('#signup-submit', 1.5)
    await v.scroll(-400); await v.wait(1)
    await v.click('#work_email', 0.2); await v.p.keyboard.type('.com', delay=60); await v.wait(0.8)
    await v.scroll(400); await v.click('#signup-submit', 2.5)

async def dead_explorer(v):
    await v.wander(3); await v.click('#tour-badge', 1.2); await v.click('#tour-badge', 1.5)
    await v.scroll(650); await v.click('#tab-auto', 1.5); await v.click('#tab-analyze', 2)
    await v.click('#p-analyze a', nav=True)
    await v.scroll(-3000, 400); await v.wait(1)
    await v.click('#whitepaper', 1); await v.click('#whitepaper', 1.2)
    await v.scroll(600); await v.click('#collab-video', 1.0); await v.wait(1)
    await v.scroll(1500); await v.click('#int-chips button[data-cat=dev]', 1); await v.click('#int-chips button[data-cat=data]', 1.5)
    await v.wait(2)

async def skimmer(v):
    await v.wander(2); await v.scroll(500); await v.wait(3); await v.scroll(360); await v.wait(13)

async def thrasher(v):
    await v.click('nav.main a[href="features.html"]', nav=True)
    for _ in range(3):
        await v.scroll(900, 300, 0.05); await v.wait(0.4); await v.scroll(-800, 300, 0.05); await v.wait(0.4)
    await v.scroll(1200, 300, 0.05); await v.wait(1)
    await v.scroll_top(); await v.click('#see-pricing', nav=True); await v.wait(3)

async def demo_booker(v):
    await v.wander(2); await v.click('button[data-open-demo]', 1)
    await v.type('#demo-form input[name=name]', 'Sam Rivera'); await v.type('#demo-form input[name=email]', 'sam.rivera@example.com')
    await v.p.select_option('#demo-form select[name=team]', '51-200'); await v.wait(0.6)
    await v.click('#demo-form button[type=submit]', 1.5); await v.click('#demo-ok [data-close]', 1)
    await v.scroll(2600, 200, 0.08); await v.click('#faq-trial summary', 1.5); await v.click('#faq-data summary', 2.5)

async def mobile_abandon(v):
    await v.scroll(700, 140, 0.1); await v.click('#tab-auto', 1.2); await v.scroll(-800, 200)
    await v.click('nav.main a[href="pricing.html"]', nav=True)
    await v.scroll(600); await v.click('#choose-team', nav=True)
    await v.type('#full_name', 'Lee Chen'); await v.type('#work_email', 'lee@chen.dev')
    await v.type('#password', 'hunter2hunter2'); await v.scroll(350); await v.click('#card_number', 0.5); await v.wait(9)

async def tablet_browser(v):
    await v.click('nav.main a[href="features.html"]', nav=True)
    await v.scroll(1800, 200); await v.click('#int-chips button[data-cat=chat]', 1.5); await v.click('#int-chips button[data-cat=all]', 1)
    await v.scroll(-2500, 400); await v.click('nav.main a[href="pricing.html"]', nav=True)
    await v.click('#choose-business', nav=True); await v.wait(4)

async def newsletter(v):
    await v.scroll(3600, 240, 0.07); await v.wait(1.5)
    await v.type('footer input[name=nl_email]', 'not-an-email'); await v.click('footer button', 1.2)
    await v.click('footer input[name=nl_email]', 0.2); await v.p.keyboard.press('Control+A'); await v.p.keyboard.type('reader@example.org', delay=50)
    await v.click('footer button', 2)

async def faq_reader(v):
    await v.scroll(1400, 200); await v.click('#q-next', 1.5); await v.click('#q-next', 1.5); await v.click('#q-next', 1.2)
    await v.scroll(900, 200); await v.click('#faq-trial summary', 2); await v.click('#faq-cancel summary', 2.5); await v.click('#faq-data summary', 2)
    await v.click('#cta-bottom', nav=True); await v.wait(3)

async def pricing_pauser(v):
    await v.click('nav.main a[href="pricing.html"]', nav=True)
    await v.scroll(700); await v.wait(17); await v.scroll(-700)
    await v.type('#coupon', 'welcome10'); await v.click('#apply-coupon', 1.2)
    await v.click('#choose-team', nav=True)
    await v.type('#full_name', 'Noor Haddad'); await v.click('#signup-submit', 1.5); await v.scroll(500); await v.wait(5)

async def bouncer(v):
    await v.wander(2); await v.wait(3)

PERSONAS = [  # name, fn, viewport, locale, mobile
    ('coupon_rage', coupon_rage, (1440, 900), 'en-GB', False),
    ('converter', converter, (1280, 800), 'en-US', False),
    ('dead_explorer', dead_explorer, (1366, 768), 'de-DE', False),
    ('skimmer', skimmer, (1536, 864), 'fr-FR', False),
    ('thrasher', thrasher, (1280, 720), 'es-ES', False),
    ('demo_booker', demo_booker, (1440, 900), 'en-CA', False),
    ('mobile_abandon', mobile_abandon, (390, 844), 'en-AU', True),
    ('tablet_browser', tablet_browser, (820, 1180), 'nl-NL', True),
    ('newsletter', newsletter, (1920, 1080), 'it-IT', False),
    ('faq_reader', faq_reader, (1280, 800), 'pt-BR', False),
    ('pricing_pauser', pricing_pauser, (1440, 900), 'en-IN', False),
    ('bouncer', bouncer, (414, 896), 'ja-JP', True),
]

async def run_one(browser, persona, seed):
    name, fn, (w, h), locale, mobile = persona
    ctx = await browser.new_context(viewport={'width': w, 'height': h}, locale=locale, is_mobile=mobile, has_touch=mobile, device_scale_factor=1)
    page = await ctx.new_page(); errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    await page.goto(BASE + '/site/index.html'); await asyncio.sleep(1.0)
    v = V(page, random.Random(seed))
    try: await fn(v)
    except Exception as e: errors.append(f'{name}: {e}')
    sid = await page.evaluate('window.__rl && window.__rl.sid')
    await page.goto('about:blank'); await asyncio.sleep(0.8)   # pagehide -> sendBeacon flush
    await ctx.close()
    return name, sid, errors

async def main():
    sel = [p for p in PERSONAS if not ONLY or p[0] in ONLY]
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(args=['--disable-gpu'])
        res = []
        for i in range(0, len(sel), 4):   # 4 visitors at a time
            res += await asyncio.gather(*[run_one(browser, p, 1000 + i + k) for k, p in enumerate(sel[i:i + 4])])
        await browser.close()
    await asyncio.sleep(1)
    for name, sid, errs in res: print(f'{name:16s} {sid} {"ERR " + "; ".join(errs) if errs else "ok"}')
    if EXPORT:
        out = {'note': 'Recorded by tools/visitors.py from real headless Chromium visitors on the Lumio sample site.', 'sessions': []}
        for name, sid, _ in res:
            if not sid: continue
            d = json.load(urllib.request.urlopen(f'{BASE}/api/sessions/{sid}'))
            s = d['session']
            out['sessions'].append({'persona': name, 'sid': sid, 'meta': {k: s[k] for k in ('device', 'browser', 'os', 'region', 'lang', 'vw', 'vh')}, 'events': d['events']})
        json.dump(out, open(EXPORT, 'w'), separators=(',', ':'))
        print('exported', len(out['sessions']), 'sessions ->', EXPORT, os.path.getsize(EXPORT), 'bytes')
    print(json.dumps([r[0] for r in res if r[2]]))

asyncio.run(main())
