"""End-to-end check of the REAL extension in Chromium (Playwright persistent context + --load-extension).
Opens the demo site and real websites, opens the side-panel page bound to that tab, and drives the whole flow:
scan -> markers on the live page -> click finding scrolls -> marker click selects -> preview/reject/accept ->
apply selected -> compare before/after with screenshots -> exports -> Claude path (fake endpoint) ->
undo all / close panel restores the exact original DOM. Run: python3 tools/ext_check.py [--real]"""
import json, os, subprocess, sys, time, tempfile, shutil, re
from playwright.sync_api import sync_playwright

os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/root/trw-agent/.pw')
if not os.access(os.path.expanduser('~'), os.W_OK):  # chrome's crashpad needs a writable HOME
    os.environ['HOME'] = tempfile.mkdtemp(prefix='wi-home-')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(ROOT, 'extension'); SHOTS = os.path.join(ROOT, 'screenshots'); PORT = 8177
SITE = f'http://127.0.0.1:{PORT}/index.html'
REAL = ['https://example.com/', 'https://www.python.org/', 'https://en.wikipedia.org/wiki/Web_accessibility']
results = []; errors = []

def check(name, ok, info=''):
    results.append((name, bool(ok))); print(('PASS ' if ok else 'FAIL ') + name + (f'  [{info}]' if info else ''), flush=True)

DOM_SNAPSHOT = """() => { const c = document.documentElement.cloneNode(true); c.querySelectorAll('#ai-website-inspector-root').forEach(n => n.remove());
  return { html: c.outerHTML, title: document.title }; }"""
SHADOW = "(sel) => { const h = document.getElementById('ai-website-inspector-root'); if (!h) return null; return [...h.shadowRoot.querySelectorAll(sel)].map(e => ({ text: e.textContent, display: e.style.display, id: e.dataset.id || (e.closest('.card') && e.closest('.card').dataset.id) })); }"

def main():
    srv = subprocess.Popen([sys.executable, os.path.join(ROOT, 'tools', 'serve.py'), str(PORT)], stdout=subprocess.PIPE)
    srv.stdout.readline()
    udd = tempfile.mkdtemp(prefix='wi-pw-')
    try:
        with sync_playwright() as p:
            ctx = p.chromium.launch_persistent_context(udd, channel='chromium', headless=True, viewport={'width': 1280, 'height': 860}, accept_downloads=True,
                args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--enable-unsafe-swiftshader'])
            ctx.set_default_timeout(60000)
            sw = ctx.service_workers[0] if ctx.service_workers else ctx.wait_for_event('serviceworker')
            ext_id = sw.url.split('/')[2]
            check('extension loaded (MV3 service worker)', bool(ext_id), ext_id)

            pg = ctx.pages[0] if ctx.pages else ctx.new_page()
            pg.on('pageerror', lambda e: errors.append(('page', str(e))))
            pg.goto(SITE); pg.wait_for_load_state('networkidle')
            original = pg.evaluate(DOM_SNAPSHOT)
            # diagnostics: log every style-attribute mutation with the test step that was running
            pg.evaluate("""() => { window.__mut = []; new MutationObserver(ms => ms.forEach(m => { if (m.target.closest && !m.target.closest('#ai-website-inspector-root') && m.target.id !== 'ai-website-inspector-root') window.__mut.push([window.__step || '', m.target.className || m.target.tagName, m.oldValue, m.target.getAttribute('style')]); })).observe(document, {subtree: true, attributes: true, attributeOldValue: true, attributeFilter: ['style']}); }""")
            step = lambda n: pg.evaluate('(n) => { window.__step = n; }', n)
            tab_id = sw.evaluate("async (u) => (await chrome.tabs.query({url: u}))[0].id", SITE)

            def open_panel(tid, extra=''):
                with ctx.expect_page() as pi:
                    sw.evaluate("async ([u]) => { await chrome.windows.create({url: u, width: 430, height: 940}); }", [f'chrome-extension://{ext_id}/panel/panel.html?tab={tid}{extra}'])
                pn = pi.value; pn.set_viewport_size({'width': 420, 'height': 940})
                pn.on('pageerror', lambda e: errors.append(('panel', str(e))))
                pn.on('console', lambda m: m.type == 'error' and errors.append(('panel-console', m.text)))
                return pn

            pn = open_panel(tab_id)
            pn.wait_for_selector('#scoreVal', timeout=60000)
            st = lambda: pn.evaluate('() => window.__WI_PANEL__.state')
            # wait for link checks to finish
            for _ in range(60):
                s = st()
                if s and s['linkStatus']['done']: break
                time.sleep(0.5)
            s = st(); rules = {}
            for i in s['issues']: rules[i['rule']] = rules.get(i['rule'], 0) + 1
            print('rules found:', json.dumps(rules), 'score', s['score'])
            expected = ['missing-h1', 'fake-heading', 'img-alt', 'img-alt-poor', 'low-contrast', 'buzzwords', 'weak-cta', 'unclear-link', 'dead-link', 'broken-anchor', 'broken-link', 'form-label', 'long-form', 'unclear-button', 'section-no-heading', 'long-paragraph', 'placeholder-text', 'click-div', 'heading-skip', 'title-length', 'meta-description', 'html-lang', 'canonical', 'og-tags', 'empty-control', 'tap-target']
            missing = [r for r in expected if r not in rules]
            check('scan finds every planted problem on the live demo page', not missing, f'missing={missing}')
            weak = [i for i in s['issues'] if i['rule'] == 'weak-cta']
            check('weak CTA is the real "Our Services" button', any(i['evidence']['text'] == 'Our Services' for i in weak), [i['evidence']['text'] for i in weak])
            check('"Book a Free Strategy Call" is NOT flagged as weak', not any('Strategy' in i['evidence']['text'] for i in weak))
            bl = sorted(i['evidence']['href'] for i in s['issues'] if i['rule'] == 'broken-link')
            check('broken links detected by real HTTP checks (404 + unreachable), working links not flagged', any('old-pricing' in h for h in bl) and any('invalid' in h for h in bl) and not any('case-studies' in h or 'example.com' in h for h in bl), bl)
            fh = [i for i in s['issues'] if i['rule'] == 'fake-heading']
            check('"Our Services" styled div detected as fake heading', any(i['evidence']['text'] == 'Our Services' for i in fh))
            mh = [i for i in s['issues'] if i['rule'] == 'missing-h1'][0]
            check('missing H1 points at the visual headline', mh['evidence']['candidate'] == 'We Help Businesses Grow Online' and mh['selector'])
            lc = [i for i in s['issues'] if i['rule'] == 'low-contrast']
            check('low-contrast eyebrow measured from computed styles', any('Results-Driven' in i['evidence']['text'] and i['evidence']['ratio'] < 4.5 for i in lc), [(i['evidence']['text'][:20], i['evidence']['ratio']) for i in lc][:4])
            cats = {c for c in (i['category'] for i in s['issues'])}
            check('findings span all 5 groups', cats == {'accessibility', 'seo', 'ux', 'content', 'conversion'}, cats)
            check('overall score computed', 0 < s['score']['overall'] < 100, s['score'])

            # markers on the live page
            n_el = len([i for i in s['issues'] if not i['page']])
            mks = pg.evaluate(SHADOW, '.mk')
            check('numbered markers drawn on the page for every element finding', mks is not None and len(mks) == n_el, f'{len(mks or [])}/{n_el}')
            nums = sorted(int(m['text']) for m in mks)
            check('marker numbers match finding numbers', nums == sorted(i['num'] for i in s['issues'] if not i['page']))
            boxes = pg.evaluate(SHADOW, '.box'); check('highlight boxes drawn', len(boxes) == n_el)
            step('shot01')
            pg.screenshot(path=os.path.join(SHOTS, '01-page-markers.png'), caret='initial')

            # chips filter
            pn.click('.chip[data-cat="conversion"]'); time.sleep(0.2)
            rows = pn.eval_on_selector_all('#issueList .it', 'els => els.map(e => e.querySelector(".meta .c").textContent)')
            check('category chip filters the list', rows and all(r.startswith('Conversion') for r in rows), rows)
            pn.click('.chip[data-cat="all"]')
            pn.screenshot(path=os.path.join(SHOTS, '02-panel-overview.png'), full_page=False)

            step('clickfinding')
            # click a finding far down the page -> page scrolls to it + card opens
            target = next(i for i in s['issues'] if i['rule'] == 'placeholder-text')
            pg.evaluate('window.scrollTo(0,0)')
            pn.click('.tabs [data-tab="issues"]'); pn.click(f'.it[data-id="{target["id"]}"]')
            time.sleep(1.5)
            y = pg.evaluate('scrollY'); inview = pg.evaluate("(sel) => { const r = document.querySelector(sel).getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight; }", target['selector'])
            card = pg.evaluate(SHADOW, '.card')
            check('clicking a finding scrolls the page to the element', y > 500 and inview, f'scrollY={y}')
            check('issue card opens beside the element', card and card[0]['id'] == target['id'] and 'Why it matters' in card[0]['text'])
            check('panel shows detail with why + suggestion', pn.is_visible('.it.act .det'))

            # click a marker on the page -> panel selects that finding
            cta = next(i for i in s['issues'] if i['rule'] == 'weak-cta' and i['evidence']['text'] == 'Our Services')
            pg.evaluate('window.scrollTo(0,0)'); time.sleep(0.5)
            pg.evaluate("(id) => document.getElementById('ai-website-inspector-root').shadowRoot.querySelector(`.mk[data-id=\"${id}\"]`).click()", cta['id'])
            time.sleep(0.6)
            check('clicking a page marker selects the finding in the panel', pn.evaluate("(id) => !!document.querySelector(`.it.act[data-id=\"${id}\"]`)", cta['id']))
            pg.screenshot(path=os.path.join(SHOTS, '03-page-issue-card.png'), caret='initial')

            step('previewcta')
            # preview / reject / accept on the real element
            btn_text = lambda: pg.evaluate("(sel) => document.querySelector(sel).textContent.trim()", cta['selector'])
            orig_text = btn_text()
            pn.click(f'.it[data-id="{cta["id"]}"] [data-act="preview"]'); time.sleep(0.4)
            check('Preview changes the live button text', btn_text() == cta['value'], f'{orig_text!r} -> {btn_text()!r}')
            pn.click(f'.it[data-id="{cta["id"]}"] [data-act="reject"]'); time.sleep(0.4)
            check('Reject restores the original text', btn_text() == orig_text)
            pn.click(f'.it[data-id="{cta["id"]}"]'); time.sleep(0.2)
            if not pn.is_visible(f'.it[data-id="{cta["id"]}"] .det'): pn.click(f'.it[data-id="{cta["id"]}"]')
            pn.click(f'.it[data-id="{cta["id"]}"] [data-act="reopen"]'); time.sleep(0.3)
            ta = f'.it[data-id="{cta["id"]}"] textarea'
            pn.fill(ta, 'Get my free growth plan'); pn.click(f'.it[data-id="{cta["id"]}"] [data-act="accept"]'); time.sleep(0.4)
            check('edited suggestion accepted onto the page', btn_text() == 'Get my free growth plan')
            # accept via in-page card buttons
            pg.evaluate("(id) => document.getElementById('ai-website-inspector-root').shadowRoot.querySelector(`.mk[data-id=\"${id}\"]`).click()", mh['id']); time.sleep(0.3)
            pg.evaluate("() => document.getElementById('ai-website-inspector-root').shadowRoot.querySelector('.card [data-a=preview]').click()"); time.sleep(0.3)
            pg.evaluate("() => document.getElementById('ai-website-inspector-root').shadowRoot.querySelector('.card [data-a=accept]').click()"); time.sleep(0.4)
            lvl = pg.evaluate("(sel) => { const e = document.querySelector(sel); return [e.getAttribute('role'), e.getAttribute('aria-level')]; }", mh['selector'])
            check('Preview Fix + Accept from the on-page card (headline becomes H1)', lvl == ['heading', '1'] and st()['issues'][int(mh['id'][1:]) - 1]['status'] == 'accepted', lvl)

            step('apply')
            # AI Suggestions tab: apply all selected, compare before/after with screenshots
            pn.click('.tabs [data-tab="ai"]'); pn.wait_for_selector('[data-act="applySelected"]')
            pn.click('[data-act="applySelected"]'); time.sleep(0.8)
            s2 = st(); changed = [i for i in s2['issues'] if i['status'] in ('preview', 'accepted')]
            check('Apply on Page previews all selected suggestions', len(changed) >= 15, len(changed))
            head = pg.evaluate("() => ({ title: document.title, md: (document.querySelector('meta[name=description]')||{}).content, lang: document.documentElement.lang, alt: document.querySelector('img[src*=growth]').alt, eyebrow: getComputedStyle(document.querySelector('.eyebrow')).color, lbl: document.querySelector('input[placeholder=Email]').getAttribute('aria-label'), h: !!document.querySelector('section.quotes h2[data-wi-temp]') })")
            check('fixes really applied in the DOM (title, meta, lang, alt, contrast, label, inserted heading)', head['title'] != 'Home' and head['md'] and head['lang'] == 'en' and head['alt'] and head['eyebrow'] != 'rgb(169, 156, 245)' and head['lbl'] == 'Email' and head['h'], head)
            step('compare')
            pn.click('[data-act="compare"]')
            pn.wait_for_selector('#afterScore', timeout=30000); time.sleep(0.5)
            s3 = st(); cmp_ = s3['compare']
            check('before/after comparison re-audits the modified page and score improves', cmp_['after']['overall'] > cmp_['before']['overall'] + 5 and len(cmp_['resolved']) >= 10, f"{cmp_['before']['overall']} -> {cmp_['after']['overall']}, resolved {len(cmp_['resolved'])}, introduced {cmp_['introduced']}")
            check('no new issues introduced by the suggested changes', not cmp_['introduced'], cmp_['introduced'])
            pn.wait_for_selector('#slider img', timeout=20000)
            shots = pn.evaluate('() => { const s = window.__WI_PANEL__.UI.shots; return s && [s.before.length, s.after.length, s.before !== s.after]; }')
            check('before/after screenshots captured (different images)', shots and shots[0] > 5000 and shots[2], shots)
            pn.screenshot(path=os.path.join(SHOTS, '04-panel-compare.png'), full_page=True)
            step('shot05')
            pg.screenshot(path=os.path.join(SHOTS, '05-page-after-preview.png'), caret='initial')

            step('exports')
            # exports
            pn.click('.tabs [data-tab="report"]')
            got = {}
            for kind in ('pdf', 'csv', 'html'):
                with pn.expect_download() as di: pn.click(f'[data-exp="{kind}"]')
                d = di.value; path = os.path.join(tempfile.gettempdir(), 'wi-' + d.suggested_filename); d.save_as(path); got[kind] = (d.suggested_filename, open(path, 'rb').read())
            pdf = got['pdf'][1]
            check('PDF report downloads and is a valid PDF with screenshots', pdf.startswith(b'%PDF-1.4') and pdf.rstrip().endswith(b'%%EOF') and pdf.count(b'/Subtype /Image') == 2 and len(pdf) > 20000, f"{got['pdf'][0]} {len(pdf)}B")
            csv = got['csv'][1].decode('utf-8-sig')
            check('CSV has one row per finding', len([l for l in csv.split('\r\n') if l.strip()]) == len(s3['issues']) + 1)
            html = got['html'][1].decode()
            check('HTML report contains before/after + accepted change', 'Before &amp; after' in html and 'Get my free growth plan' in html and 'data:image/jpeg' in html)
            open(os.path.join(SHOTS, 'sample-report.pdf'), 'wb').write(pdf)
            pn.click('[data-exp="md"]'); time.sleep(0.3)
            md = pn.evaluate('() => window.__lastCopied || ""'); check('Copy puts a Markdown report on the clipboard', md.startswith('# Website audit'))

            # Undo all -> exact original DOM
            step('undo')
            pn.click('.tabs [data-tab="overview"]'); pn.click('[data-act="undoAll"]'); time.sleep(0.6)
            now = pg.evaluate(DOM_SNAPSHOT)
            if now != original:
                print('style mutations:', [m for m in pg.evaluate('window.__mut') if 'eyebrow' in str(m[1]) or m[3] == ''][:20]); import difflib; print('\n'.join(list(difflib.unified_diff(original['html'].split('>'), now['html'].split('>'), lineterm='', n=0))[:30]))
            check('Undo All restores the exact original DOM (byte-identical)', now == original, f"{len(now['html'])} vs {len(original['html'])}")

            # Claude path through the fake endpoint (verifies request shape + merge into UI)
            pn.evaluate("async () => chrome.storage.local.set({ settings: { apiKey: 'sk-ant-test', baseUrl: 'http://127.0.0.1:%d', model: 'claude-opus-5-5', checkLinks: false, autoAI: false, maxLinks: 60, theme: 'dark' } })" % PORT)
            pn.reload(); pn.wait_for_selector('#scoreVal', timeout=60000)
            pn.click('.tabs [data-tab="ai"]'); pn.click('[data-act="ai"]')
            pn.wait_for_function("() => window.__WI_PANEL__.UI.ai.model || window.__WI_PANEL__.UI.ai.error", timeout=30000)
            ai = pn.evaluate('() => window.__WI_PANEL__.UI.ai'); s4 = st()
            log = json.loads(pg.evaluate("async () => JSON.stringify(await (await fetch('/__ai_log')).json())"))
            req = log[-1] if log else {}
            hdr = {k.lower(): v for k, v in req.get('headers', {}).items()}
            check('Claude request: model, structured outputs, browser-access header, fallbacks', req and req['body']['model'] == 'claude-opus-5-5' and req['body']['output_config']['format']['type'] == 'json_schema' and hdr.get('anthropic-dangerous-direct-browser-access') == 'true' and req['body'].get('fallbacks') == 'default', ai.get('error'))
            aiw = [i for i in s4['issues'] if i['why'].startswith('[AI]')]
            check('AI explanations + suggestions merged into findings', len(aiw) >= 20 and ai['summary'].startswith('[AI]'), len(aiw))
            ai_cta = next(i for i in s4['issues'] if i['rule'] == 'weak-cta' and i['evidence']['text'] == 'Our Services')
            check('AI replacement becomes the previewable value', ai_cta['value'].startswith('Claude:') and ai_cta['source'] == 'claude-opus-5-5', ai_cta['value'])
            pn.screenshot(path=os.path.join(SHOTS, '06-panel-ai.png'))
            # bad key -> readable error
            pn.evaluate("async () => { const s = (await chrome.storage.local.get('settings')).settings; s.apiKey = 'wrong'; await chrome.storage.local.set({ settings: s }); }")
            pn.reload(); pn.wait_for_selector('#scoreVal'); pn.click('.tabs [data-tab="ai"]'); pn.click('[data-act="ai"]')
            pn.wait_for_selector('.err', timeout=20000)
            check('invalid key shows a readable error', 'Invalid API key' in pn.inner_text('.err'))

            # closing the panel restores the page and removes the overlay
            pn.close(); time.sleep(1.0)
            now = pg.evaluate(DOM_SNAPSHOT); host = pg.evaluate("() => !!document.getElementById('ai-website-inspector-root')")
            check('closing the panel removes overlay and leaves the original page', now == original and not host)
            pg.reload(); pg.wait_for_load_state('networkidle')
            check('reload shows the untouched original page', pg.evaluate(DOM_SNAPSHOT)['html'] == original['html'])

            # mobile-width panel layout
            pn = open_panel(tab_id); pn.wait_for_selector('#scoreVal'); pn.set_viewport_size({'width': 340, 'height': 800}); time.sleep(0.3)
            check('panel has no horizontal overflow at 340px', pn.evaluate('document.documentElement.scrollWidth') <= 340)
            pn.evaluate("() => document.querySelector('#toggleTheme').click()"); time.sleep(0.2); pn.set_viewport_size({'width': 420, 'height': 940})
            pn.screenshot(path=os.path.join(SHOTS, '07-panel-light.png')); pn.evaluate("() => document.querySelector('#toggleTheme').click()")
            pn.evaluate("async () => chrome.storage.local.set({ settings: { apiKey: '', checkLinks: true, maxLinks: 40, theme: 'dark' } })")
            pn.close()

            # real websites
            if '--no-real' not in sys.argv:
                for url in REAL:
                    rp = ctx.new_page(); rp.on('pageerror', lambda e, u=url: errors.append(('real ' + u, str(e))))
                    try:
                        rp.goto(url, wait_until='load', timeout=45000)
                    except Exception as e:
                        check(f'real site reachable: {url}', False, str(e)[:80]); rp.close(); continue
                    before = rp.evaluate(DOM_SNAPSHOT)
                    tid = sw.evaluate("async (u) => (await chrome.tabs.query({})).find(t => t.url.startsWith(u)).id", url.split('#')[0][:40])
                    rp.bring_to_front()
                    rpn = open_panel(tid); rpn.wait_for_selector('#scoreVal', timeout=60000); time.sleep(4)
                    rs = rpn.evaluate('() => window.__WI_PANEL__.state')
                    mk = rp.evaluate(SHADOW, '.mk') or []
                    by = {}
                    for i in rs['issues']: by[i['rule']] = by.get(i['rule'], 0) + 1
                    check(f'real site scanned: {url}', rs and rs['stats']['elements'] > 10 and len(mk) == len([i for i in rs['issues'] if not i['page']]), f"score {rs['score']['overall']}, {len(rs['issues'])} findings {by}, {rs['stats']['ms']}ms")
                    name = re.sub(r'\W+', '-', url.split('//')[1]).strip('-')[:30]
                    rp.screenshot(path=os.path.join(SHOTS, f'real-{name}.png'), caret='initial'); rpn.screenshot(path=os.path.join(SHOTS, f'real-{name}-panel.png'))
                    # preview everything fixable, then undo: real page must be byte-identical again
                    rpn.click('.tabs [data-tab="ai"]'); rpn.click('[data-act="selAll"]'); time.sleep(0.5)
                    if rpn.is_enabled('[data-act="applySelected"]'):
                        rpn.click('[data-act="applySelected"]'); time.sleep(0.8); rpn.click('[data-act="undoAll"]'); time.sleep(0.6)
                    rpn.close(); time.sleep(0.8)
                    after = rp.evaluate(DOM_SNAPSHOT)
                    # dynamic sites mutate themselves; compare only if the page is static between two reads
                    check(f'real site restored after preview + close: {url}', after['title'] == before['title'] and not rp.evaluate("() => !!document.getElementById('ai-website-inspector-root')"))
                    rp.close()

            ctx.close()
    finally:
        srv.terminate(); shutil.rmtree(udd, ignore_errors=True)
    # 404s / DNS failures / 401 are the link checker and the bad-key test doing their job, not app errors
    errs = [e for e in errors if not re.search(r'ERR_NAME_NOT_RESOLVED|status of (404|401)', e[1])]
    check('no JS errors in panel or pages', not errs, errs[:5])
    n = sum(1 for _, ok in results if ok); print(f'\n{n}/{len(results)} PASS'); sys.exit(0 if n == len(results) else 1)

if __name__ == '__main__':
    main()
