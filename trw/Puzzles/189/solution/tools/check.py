"""Headless check of the hero: swaps via setInterval, colours, pause/hover/dots, reduced motion, URL config, mobile."""
import os, sys, json, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file://' + os.path.join(ROOT, 'index.html')
SHOTS = os.path.join(ROOT, 'screenshots')
results, errors = [], []

def ok(name, cond, extra=''):
    results.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra else ''))

SPY = """
window.__intervals = [];
const _si = window.setInterval;
window.setInterval = function(fn, ms) { window.__intervals.push(ms); return _si.apply(this, arguments); };
"""
STATE = """() => { const w = document.querySelector('#rotator .word.is-current'); const rot = document.getElementById('rotator');
  const vis = document.querySelector('.headline .visual');
  const r = document.createRange(); r.selectNodeContents(document.querySelector('.headline .stop'));
  const pr = r.getBoundingClientRect(), wr = w.getBoundingClientRect();
  const r2 = document.createRange(); r2.selectNodeContents(w); const tr = r2.getBoundingClientRect();
  return { word: w.textContent, color: getComputedStyle(w).color, fill: getComputedStyle(w).webkitTextFillColor,
           bg: getComputedStyle(w).backgroundImage, textColor: getComputedStyle(vis).color,
           rotW: rot.getBoundingClientRect().width, wordW: wr.width, wordTop: tr.top, wordBottom: tr.bottom,
           prefTop: pr.top, prefBottom: pr.bottom, prefLeft: pr.left, prefRight: pr.right, wordLeft: wr.left,
           leaving: rot.querySelectorAll('.is-leaving').length, sr: document.getElementById('sr-sentence').textContent,
           running: window.heroRotator.running, reasons: window.heroRotator.reasons, cta: document.getElementById('cta-word').textContent,
           card: document.getElementById('demo-title').textContent,
           scrollW: document.documentElement.scrollWidth, vw: innerWidth, rightEdge: Math.max(wr.right, rot.getBoundingClientRect().right) } }"""

def collect(pg, seconds):
    seen = []
    end = time.time() + seconds
    while time.time() < end:
        w = pg.evaluate("document.querySelector('#rotator .word.is-current').textContent")
        if not seen or seen[-1] != w: seen.append(w)
        pg.wait_for_timeout(150)
    return seen

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu'])
    ctx = br.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
    ctx.add_init_script(SPY)
    pg = ctx.new_page(); pg.set_default_timeout(120000)
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    pg.goto(URL + '?interval=1200'); pg.wait_for_timeout(800)
    s = pg.evaluate(STATE)
    ok('initial word is "emails"', s['word'] == 'emails', s['word'])
    ok('changing word coloured differently from the sentence', s['color'] != s['textColor'] and 'gradient' in s['bg'], (s['color'], s['textColor']))
    ok('word and full stop share one baseline (sentence never re-wraps)', abs(s['wordBottom'] - s['prefBottom']) < 3,
       (round(s['wordTop']), round(s['prefTop']), round(s['wordBottom']), round(s['prefBottom'])))
    ok('full stop hugs the word', -2 < s['prefLeft'] - s['wordLeft'] - s['wordW'] < 14, round(s['prefLeft'] - s['wordLeft'] - s['wordW']))
    ok('screen-reader sentence lists every word', s['sr'] == 'Let AI handle your emails, bookings, invoices, follow-ups and support tickets.', s['sr'])
    seen = collect(pg, 7.5)
    ok('swaps through all 5 words and wraps', seen[:6] == ['emails', 'bookings', 'invoices', 'follow-ups', 'support tickets', 'emails'], seen)
    iv = pg.evaluate('window.__intervals')
    ok('driven by setInterval(…, 1200)', 1200 in iv, iv)
    pg.evaluate("window.heroRotator.pause('measure')")
    for _ in range(20):          # width tweens over .55s; under SwiftShader load frames lag, so poll until settled
        pg.wait_for_timeout(250); s = pg.evaluate(STATE)
        if abs(s['rotW'] - s['wordW']) <= 2: break
    pg.evaluate("window.heroRotator.resume('measure')")
    ok('full stop still hugs the word after swaps', -2 < s['prefLeft'] - s['wordLeft'] - s['wordW'] < 14 and abs(s['wordBottom'] - s['prefBottom']) < 3)
    ok('rotator width fits the current word', abs(s['rotW'] - s['wordW']) <= 2, (s['rotW'], s['wordW'], s['word']))
    ok('CTA + demo card follow the word', s['cta'] == s['word'], (s['cta'], s['card']))
    ok('old words are removed after leaving', s['leaving'] == 0, s['leaving'])

    pg.evaluate("document.getElementById('pause').click()")
    w0 = pg.evaluate(STATE)['word']; pg.wait_for_timeout(2600); s = pg.evaluate(STATE)
    ok('pause button stops swapping', s['word'] == w0 and not s['running'] and s['reasons'] == ['user'], (w0, s['word']))
    ok('pause button is aria-pressed', pg.get_attribute('#pause', 'aria-pressed') == 'true')
    pg.evaluate("document.querySelectorAll('#dots button')[2].click()"); pg.wait_for_timeout(300)
    ok('dot jumps to a word (and keeps user pause)', pg.evaluate(STATE)['word'] == 'invoices' and not pg.evaluate(STATE)['running'])
    pg.evaluate("document.getElementById('pause').click()"); pg.wait_for_timeout(200)
    ok('play resumes', pg.evaluate(STATE)['running'])
    pg.hover('.headline'); pg.wait_for_timeout(200)
    w0 = pg.evaluate(STATE)['word']; pg.wait_for_timeout(2600)
    ok('hovering the headline pauses', pg.evaluate(STATE)['word'] == w0 and 'hover' in pg.evaluate(STATE)['reasons'])
    pg.mouse.move(5, 880); pg.wait_for_timeout(200)
    ok('leaving the headline resumes', pg.evaluate(STATE)['running'])

    # screenshots of each word at the normal interval
    pg.goto(URL); pg.wait_for_timeout(700)
    pg.evaluate("window.heroRotator.pause('shot')")
    fits = []
    for w in (1440, 1180, 960, 760):
        pg.set_viewport_size({'width': w, 'height': 900}); pg.wait_for_timeout(200)
        for i in range(5):
            pg.evaluate(f"window.heroRotator.goTo({i})"); pg.wait_for_timeout(750)
            fits.append(pg.evaluate("(() => { const st = document.querySelector('.headline .stop').getBoundingClientRect(); const c = document.querySelector('.copy').getBoundingClientRect(); return [innerWidth, Math.round(st.right - c.right)]; })()"))
    pg.set_viewport_size({'width': 1440, 'height': 900}); pg.wait_for_timeout(300)
    bad = [f for f in fits if f[1] > 0]
    ok('every word + full stop fits its column at 1440/1180/960/760px', not bad, bad or max(f[1] for f in fits))
    boxes = set()
    for i in range(5):
        pg.evaluate(f"window.heroRotator.goTo({i})"); pg.wait_for_timeout(700)
        boxes.add(pg.evaluate("JSON.stringify((({x,y,width,height}) => [Math.round(x), Math.round(y), Math.round(width), Math.round(height)])(document.querySelector('.demo').getBoundingClientRect()))"))
    ok('demo card does not move/resize between words (no layout shift)', len(boxes) == 1, boxes)
    names = ['emails', 'bookings', 'invoices', 'follow-ups', 'support-tickets']
    for i, n in enumerate(names):
        pg.evaluate(f"window.heroRotator.goTo({i})"); pg.wait_for_timeout(1300)
        pg.screenshot(path=os.path.join(SHOTS, f'desktop-{i+1}-{n}.png'))
    pg.evaluate("window.heroRotator.goTo(0)"); pg.wait_for_timeout(1000)
    pg.evaluate("window.heroRotator.goTo(1)"); pg.wait_for_timeout(170)
    pg.screenshot(path=os.path.join(SHOTS, 'mid-swap.png'), clip={'x': 0, 'y': 150, 'width': 860, 'height': 330})

    pg.goto(URL + '?words=leads,reviews,quotes&interval=1500'); pg.wait_for_timeout(500)
    seen = collect(pg, 5.2)
    ok('?words= custom list (3 words) rotates', seen[:4] == ['leads', 'reviews', 'quotes', 'leads'], seen)
    ok('custom note shown', 'Custom words' in pg.inner_text('#cfg-note'))
    pg.goto(URL + '?words=just,two'); pg.wait_for_timeout(400)
    ok('invalid ?words= falls back to defaults with a note', pg.evaluate(STATE)['word'] == 'emails' and '3–5' in pg.inner_text('#cfg-note'), pg.inner_text('#cfg-note'))
    ctx.close()

    # reduced motion
    ctx = br.new_context(viewport={'width': 1280, 'height': 800}, reduced_motion='reduce')
    pg = ctx.new_page(); pg.set_default_timeout(120000)
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.goto(URL + '?interval=1200'); pg.wait_for_timeout(300)
    seen = collect(pg, 3.0)
    s = pg.evaluate(STATE)
    ok('reduced motion: still swaps, instantly (no leaving copy)', len(seen) >= 3 and s['leaving'] == 0, seen)
    ctx.close()

    # mobile
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.set_default_timeout(120000)
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.goto(URL); pg.wait_for_timeout(500)
    pg.evaluate("window.heroRotator.pause('shot')")
    worst = 0
    for i in range(5):
        pg.evaluate(f"window.heroRotator.goTo({i})"); pg.wait_for_timeout(900)
        s = pg.evaluate(STATE); worst = max(worst, s['scrollW'], s['rightEdge'])
        if i == 4: pg.screenshot(path=os.path.join(SHOTS, 'mobile-support-tickets.png'))
        if i == 0: pg.screenshot(path=os.path.join(SHOTS, 'mobile-emails.png'), full_page=True)
    ok('mobile 390px: no overflow for any word', worst <= 390, worst)
    ctx.close(); br.close()

ok('no JS errors', not errors, errors)
n = sum(1 for _, c in results if c)
print(f'{n}/{len(results)} PASS')
sys.exit(0 if n == len(results) else 1)
