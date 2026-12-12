"""Headless UI check for the AI UI Generator (real Chromium, real sandboxed preview).
usage: ui_check.py <server-with-key> <server-without-key> <fake-openai-base> <screenshot-dir>"""
import sys, time, json, os, zipfile, io, pathlib, urllib.request
from playwright.sync_api import sync_playwright

A, B, FAKE, SHOTS = sys.argv[1:5]
os.makedirs(SHOTS, exist_ok=True)
results = []
def check(name, ok, info=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + (' - ' + str(info) if info and not ok else ''), flush=True)
def fake(path, body=None):
    req = urllib.request.Request(FAKE + path, data=json.dumps(body or {}).encode(), method='POST', headers={'content-type': 'application/json'})
    return json.loads(urllib.request.urlopen(req).read() or b'null')

ERRS = []
def watch(pg, tag):
    pg.on('pageerror', lambda e: ERRS.append(tag + ' pageerror ' + str(e)))
    def con(m):
        loc = (m.location or {}).get('url', '') if hasattr(m, 'location') else ''
        if 'preview' in loc or '/vendor/' in loc or 'preview:///' in m.text: return  # generated code inside the sandboxed preview
        if m.type == 'error':
            t = m.text
            if 'status of 4' in t or 'status of 5' in t or 'Refused to connect' in t or 'ERR_FILE_NOT_FOUND' in t: return
            ERRS.append(tag + ' console ' + t)
    pg.on('console', con)

def status(pg): return pg.evaluate("document.querySelector('#status em').textContent")
def wait_preview(pg, timeout=90):
    t0 = time.time()
    time.sleep(0.4)
    while time.time() - t0 < timeout:
        s = status(pg); busy = pg.evaluate("!document.querySelector('#pvLoading').hidden")
        if not busy and ('Ready' in s or 'error' in s.lower()): return s
        time.sleep(0.4)
    return 'TIMEOUT ' + status(pg)
def wait_gen(pg, timeout=90):
    t0 = time.time()
    time.sleep(0.5)
    while time.time() - t0 < timeout and pg.evaluate("!document.querySelector('#busy').hidden"): time.sleep(0.3)
    return wait_preview(pg)
def pframe(pg):
    h = pg.query_selector('#frameWrap iframe')
    return h.content_frame() if h else None
def ptext(pg):
    f = pframe(pg)
    try: return f.evaluate("document.body ? document.body.innerText : ''") if f else ''
    except Exception as e: return 'ERR ' + str(e)
def click(pg, sel): pg.evaluate("(s) => document.querySelector(s).click()", sel)
def set_editor(pg, text):
    pg.evaluate("""(t) => { const c = document.querySelector('#code'); c.value = t; c.dispatchEvent(new Event('input', {bubbles: true})); }""", text)
def editor(pg): return pg.evaluate("document.querySelector('#code').value")
def toasts(pg): return pg.evaluate("[...document.querySelectorAll('.toast')].map(t => t.textContent).join(' | ')")
def gen(pg, desc, fw, style, tw=None, anim=None, resp=None, model=None):
    pg.evaluate("""([d, fw, st, tw, an, rs, model]) => {
      const ta = document.querySelector('#desc'); ta.value = d; ta.dispatchEvent(new Event('input', {bubbles: true}));
      document.querySelector('[data-fw="' + fw + '"]').click(); document.querySelector('[data-style="' + st + '"]').click();
      const set = (id, v) => { const el = document.querySelector(id); if (v !== null && !el.disabled && el.checked !== v) el.click(); };
      set('#optTailwind', tw); set('#optAnim', an); set('#optResp', rs);
      if (model) { const s = document.querySelector('#model'); s.value = model; s.dispatchEvent(new Event('change')); }
      document.querySelector('#genBtn').click(); }""", [desc, fw, style, tw, anim, resp, model])
    return wait_gen(pg)

LANDING = 'A modern SaaS landing page for a project management tool. Hero section with headline, description, CTA buttons, features grid, and a simple navbar.'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--enable-unsafe-swiftshader'])
    ctx = br.new_context(viewport={'width': 1536, 'height': 1024}, accept_downloads=True, permissions=['clipboard-read', 'clipboard-write'])
    ctx.set_default_timeout(120000)
    pg = ctx.new_page(); watch(pg, 'A')
    fake('/__reset')
    pg.goto(A + '/')
    s = wait_preview(pg)
    check('first visit: 5 seeded examples in history', pg.evaluate("document.querySelectorAll('#histList .hcard').length") == 5)
    check('first visit: first example loaded + rendered in the sandboxed preview', s == 'Ready' and 'ProManage' in ptext(pg), s)
    check('preview iframe is sandboxed (allow-scripts allow-forms, no same-origin)', pg.evaluate("document.querySelector('#frameWrap iframe').getAttribute('sandbox')") == 'allow-scripts allow-forms')
    for _ in range(90):
        if pg.evaluate("document.querySelectorAll('#histList .thumb img').length") >= 5: break
        time.sleep(1)
    check('seeded examples get thumbnails from a hidden preview renderer', pg.evaluate("document.querySelectorAll('#histList .thumb img').length") == 5)
    pg.screenshot(path=SHOTS + '/01-dashboard.png')

    # --- OpenAI generation (fake) React + Tailwind
    s = gen(pg, LANDING, 'react', 'saas', True, True, True, 'gpt-4o')
    calls = fake('/__calls')
    check('generate via OpenAI (server key): 1 strict json_schema call, framework/style/options in prompt', len(calls) == 1 and calls[0]['parsed']['framework'] == 'react' and calls[0]['parsed']['options']['responsive'], calls[:1])
    check('stages streamed (prompt / generate / review)', pg.evaluate("document.querySelectorAll('#stages li').length") >= 3)
    files = pg.evaluate("[...document.querySelectorAll('#fileBar .file')].map(b => b.textContent)")
    check('code editor shows LandingPage.tsx with syntax highlight + line numbers', any('LandingPage.tsx' in f for f in files) and pg.evaluate("document.querySelectorAll('#hl span.k').length") > 5 and pg.evaluate("document.querySelectorAll('#gutter div').length") > 100, files)
    check('live preview rendered the React component (h1 + features)', s == 'Ready' and 'The smarter way' in ptext(pg) and 'Team Collaboration' in ptext(pg), s)
    tw_ok = pframe(pg).evaluate("getComputedStyle(document.querySelector('a[href=\"/signup\"]')).backgroundColor")
    check('Tailwind v4 utilities + @theme brand colour applied in preview', tw_ok in ('rgb(79, 57, 246)', 'oklch(0.511 0.262 276.966)') or '79, 57, 246' in tw_ok, tw_ok)
    click(pg, '#tab-config')
    check('Tailwind Config tab shows index.css with @theme tokens', 'index.css' in pg.evaluate("document.querySelector('#fileBar').textContent") and '@theme' in editor(pg))
    click(pg, '#tab-code')
    check('review pill shows "Not approved" after generation', 'Not approved' in pg.evaluate("document.querySelector('#reviewPill').textContent"))
    check('history: new entry first + active', pg.evaluate("document.querySelector('#histList .hcard').classList.contains('active')"))
    time.sleep(1.5)
    check('history thumbnail captured from the preview wireframe', pg.evaluate("!!document.querySelector('#histList .hcard.active .thumb img')"))
    pg.screenshot(path=SHOTS + '/02-generated-react.png')

    # --- live edit -> preview
    code = editor(pg)
    set_editor(pg, code.replace('The smarter way', 'Ship projects faster'))
    s = wait_preview(pg)
    check('editing code re-renders the preview', 'Ship projects faster' in ptext(pg), s)
    check('edited file marked in file bar', pg.evaluate("!!document.querySelector('#fileBar .file .dot')"))
    # syntax error
    bad = editor(pg).replace('</header>', '</header>\n      <div><span>oops</div>', 1)
    set_editor(pg, bad)
    s = wait_preview(pg)
    check('syntax error: preview reports a compile error', 'error' in s.lower(), s)
    time.sleep(1.2)
    check('syntax error: gutter marks the error line', pg.evaluate("document.querySelectorAll('#gutter div.err').length") >= 1)
    click(pg, '#tab-notes')
    notes = pg.evaluate("document.querySelector('#notes').innerText")
    check('Notes: review lists the error with file:line', 'LandingPage.tsx:' in notes and ('Syntax error' in notes or 'compile error' in notes), notes[:300])
    pg.evaluate("document.querySelector('#notes [data-goto]').click()")
    check('clicking a finding jumps to the code line', pg.evaluate("document.querySelector('#code').selectionEnd > document.querySelector('#code').selectionStart"))
    set_editor(pg, code)
    s = wait_preview(pg)
    check('fixing the code recovers the preview', s == 'Ready', s)
    # runtime error + sandbox isolation
    rt = code.replace('export default function LandingPage() {', 'export default function LandingPage() {\n  try { localStorage.getItem("x"); } catch (e) { console.warn("storage blocked: " + e.name); }\n  fetch("https://example.com/steal").catch(() => console.warn("network blocked"));')
    set_editor(pg, rt)
    s = wait_preview(pg); time.sleep(1.5)
    click(pg, '#tab-notes')
    notes = pg.evaluate("document.querySelector('#notes').innerText")
    check('sandbox: generated code cannot read dashboard storage', 'storage blocked' in notes, notes[:400])
    check('sandbox: network requests from generated code are blocked by CSP', 'network blocked' in notes, notes[:400])
    rt2 = code.replace('return (', 'const missing: any = undefined;\n  if (missing.boom) return null;\n  return (', 1)
    click(pg, '#tab-code'); set_editor(pg, rt2)
    s = wait_preview(pg)
    check('runtime error inside the component is reported', 'error' in s.lower(), s)
    set_editor(pg, code); wait_preview(pg)
    # links don't navigate
    pframe(pg).evaluate("document.querySelector('a[href=\"/login\"]').click()")
    time.sleep(0.6)
    check('preview links do not navigate (reported instead)', 'navigation to "/login" is disabled' in toasts(pg) and pframe(pg).url.endswith('preview.html'))

    # --- export gate
    with pg.expect_download() as dl:
        click(pg, '#downloadBtn')
        time.sleep(0.4)
        check('Download opens the review gate when not approved', pg.evaluate("!document.querySelector('#exportModal').hidden") and 'Live preview' in pg.evaluate("document.querySelector('#exportChecks').innerText"))
        pg.screenshot(path=SHOTS + '/03-review-gate.png')
        click(pg, '#exportZipBtn')
    d = dl.value; zp = d.path(); z = zipfile.ZipFile(zp)
    names = z.namelist()
    check('Approve & download: valid .zip with all files + README', d.suggested_filename.endswith('-react.zip') and 'LandingPage.tsx' in names and 'index.css' in names and 'README.md' in names and 'Ship projects faster' not in z.read('LandingPage.tsx').decode(), names)
    check('approval recorded (pill + history)', 'Approved' in pg.evaluate("document.querySelector('#reviewPill').textContent"))
    with pg.expect_download() as dl2: click(pg, '#downloadBtn')
    check('approved version downloads directly (no gate)', dl2.value.suggested_filename.endswith('.zip') and pg.evaluate("document.querySelector('#exportModal').hidden"))
    click(pg, '#copyBtn'); time.sleep(0.5)
    clip = pg.evaluate("navigator.clipboard.readText()")
    check('Copy Code copies the current file', clip.startswith('import') and 'export default function LandingPage' in clip)
    set_editor(pg, code + '\n'); time.sleep(0.3)
    check('editing after approval withdraws it', 'Not approved' in pg.evaluate("document.querySelector('#reviewPill').textContent"))
    with pg.expect_download() as dl3:
        click(pg, '#downloadBtn'); time.sleep(0.3); click(pg, '#exportFileBtn')
    check('gate: "Download current file" saves just that file', dl3.value.suggested_filename == 'LandingPage.tsx')
    wait_preview(pg)

    # --- Next.js + CSS Modules (Tailwind off), modern
    s = gen(pg, 'A pricing page for an AI assistant startup with a monthly/yearly toggle, three plans and an FAQ.', 'next', 'modern', False, True, True, 'gpt-4.1')
    files = pg.evaluate("[...document.querySelectorAll('#fileBar .file')].map(b => b.textContent)")
    check('Next.js + CSS Modules: app/page.tsx + page.module.css', any('app/page.tsx' in f for f in files) and any('page.module.css' in f for f in files), files)
    f = pframe(pg)
    bg = f.evaluate("getComputedStyle(document.querySelector('.page')).backgroundColor") if f else ''
    check('CSS Module styles applied in preview (modern dark page)', s == 'Ready' and bg == 'rgb(9, 9, 11)', (s, bg))
    before = f.evaluate("[...document.querySelectorAll('.priceValue')].map(e => e.textContent).join(',')")
    f.evaluate("document.querySelector('[role=switch]').click()"); time.sleep(0.4)
    after = f.evaluate("[...document.querySelectorAll('.priceValue')].map(e => e.textContent).join(',')")
    check('React state works in preview (billing toggle monthly -> yearly)', before == '$0,$19,$49' and after == '$0,$15,$39', (before, after))
    click(pg, '#tab-config'); time.sleep(0.3)
    check('Config tab explains Tailwind is off', not pg.evaluate("document.querySelector('#emptyEd').hidden") and 'not used' in pg.evaluate("document.querySelector('#emptyEd').innerText"))
    click(pg, '#tab-code')
    pg.screenshot(path=SHOTS + '/04-next-css-modules.png')

    # --- HTML/CSS glass + mobile device + menu
    s = gen(pg, LANDING, 'html', 'glass', None, True, True, 'gpt-4o')
    check('HTML/CSS: index.html + styles.css + script.js rendered', s == 'Ready' and 'ProManage' in ptext(pg) and 'script.js' in pg.evaluate("document.querySelector('#fileBar').textContent"), s)
    click(pg, '[data-dev="mobile"]'); time.sleep(0.6)
    check('device: mobile (390px) frame', '390px' in pg.evaluate("document.querySelector('#pvInfo').textContent") and pg.evaluate("document.querySelector('#frameWrap').style.width") == '390px')
    f = pframe(pg)
    vis0 = f.evaluate("!document.getElementById('mobile-menu').hidden")
    f.evaluate("document.querySelector('[data-action=toggle-menu]').click()"); time.sleep(0.3)
    vis1 = f.evaluate("!document.getElementById('mobile-menu').hidden && getComputedStyle(document.getElementById('mobile-menu')).display !== 'none'")
    check('HTML script.js works: mobile menu opens at 390px', not vis0 and vis1, (vis0, vis1))
    pg.screenshot(path=SHOTS + '/05-html-glass-mobile.png')
    click(pg, '[data-dev="tablet"]'); time.sleep(0.4)
    check('device: tablet (768px)', pg.evaluate("document.querySelector('#frameWrap').style.width") == '768px')
    click(pg, '[data-dev="desktop"]'); time.sleep(0.3)

    # --- Tailwind CSS framework, minimal, offline engineer
    s = gen(pg, 'A pricing page for a project management SaaS with three plans and an FAQ.', 'tailwind', 'minimal', None, False, False, 'offline')
    f = pframe(pg)
    check('Tailwind CSS (HTML) with offline engineer rendered', s == 'Ready' and 'Simple pricing' in ptext(pg), s)
    f.evaluate("document.querySelector('[data-action=toggle-billing]').click()"); time.sleep(0.3)
    check('Tailwind HTML: billing toggle via script.js', '$15' in ptext(pg))
    disp = f.evaluate("getComputedStyle(document.querySelector('header nav > div')).display")
    check('responsive off -> desktop nav always visible', disp == 'flex', disp)

    # --- refine (OpenAI) keeps edits
    gen(pg, LANDING, 'react', 'saas', True, True, True, 'gpt-4o')
    code = editor(pg)
    set_editor(pg, code.replace('Get Started Free', 'Try it today')); wait_preview(pg)
    fake('/__reset')
    pg.fill('#refine', 'add a launch banner'); click(pg, '#refineBtn')
    s = wait_gen(pg)
    calls = fake('/__calls')
    check('refine: sends edited files + change to OpenAI', len(calls) == 1 and 'Try it today' in calls[0]['user'] and calls[0]['parsed']['refine'] == 'add a launch banner', calls[:1])
    check('refine: result keeps manual edit and shows in preview', 'Refined: add a launch banner' in ptext(pg) and 'Try it today' in ptext(pg), ptext(pg)[:200])
    # repair round
    fake('/__fault', {'mode': 'bad_code', 'count': 1})
    gen(pg, LANDING, 'react', 'dashboard', True, True, True, 'gpt-4o')
    st_text = pg.evaluate("document.querySelector('#stages').innerText")
    check('code review triggers ONE repair round (stage visible) and the repaired code renders', 'Asking the engineer to fix' in st_text and status(pg) == 'Ready', st_text)
    # outage
    n_before = pg.evaluate("document.querySelectorAll('#fileBar .file').length"); code_before = editor(pg)
    fake('/__fault', {'mode': 'http_500', 'count': 9})
    pg.evaluate("document.querySelector('#genBtn').click()"); wait_gen(pg)
    check('OpenAI outage: clear error toast, previous code kept', 'having problems' in toasts(pg) and editor(pg) == code_before, toasts(pg))
    fake('/__reset')

    # --- history management
    title = pg.evaluate("document.querySelector('#histList .hcard b').textContent")
    pg.reload(); s = wait_preview(pg)
    check('reload restores the current generation + preview', pg.evaluate("document.querySelector('#histList .hcard').classList.contains('active')") and s == 'Ready')
    cnt = pg.evaluate("document.querySelector('#histCount').textContent")
    pg.hover('#histList .hcard'); click(pg, '#histList .hcard [data-act=rename]')
    pg.fill('#renameInput', 'Renamed UI'); click(pg, '#renameSave')
    check('rename', pg.evaluate("document.querySelector('#histList .hcard b').textContent") == 'Renamed UI')
    click(pg, '#histList .hcard [data-act=dup]')
    check('duplicate', pg.evaluate("[...document.querySelectorAll('#histList .hcard b')].some(b => b.textContent === 'Renamed UI (copy)')"))
    n = int(pg.evaluate("document.querySelector('#histCount').textContent").split()[0])
    click(pg, '#histList .hcard:nth-child(2) [data-act=del]')
    n2 = int(pg.evaluate("document.querySelector('#histCount').textContent").split()[0])
    pg.evaluate("[...document.querySelectorAll('.toast button')].pop().click()")
    n3 = int(pg.evaluate("document.querySelector('#histCount').textContent").split()[0])
    check('delete + undo', n2 == n - 1 and n3 == n, (n, n2, n3))
    click(pg, '#viewAllBtn'); time.sleep(0.3)
    pg.fill('#histSearch', 'pricing'); time.sleep(0.3)
    a = pg.evaluate("document.querySelectorAll('#allGrid .hcard').length")
    pg.fill('#histSearch', ''); pg.select_option('#histFw', 'html'); time.sleep(0.3)
    b = pg.evaluate("[...document.querySelectorAll('#allGrid .pill')].every(p => p.textContent === 'HTML/CSS') && document.querySelectorAll('#allGrid .hcard').length")
    check('View all: search + framework filter', a >= 2 and b >= 1, (a, b))
    pg.select_option('#histFw', ''); time.sleep(0.2)
    pg.screenshot(path=SHOTS + '/06-all-generations.png')
    with pg.expect_download() as dlh: click(pg, '#exportHist')
    hp = dlh.value.path(); hist = json.load(open(hp))
    check('export history JSON', len(hist['history']) == n)
    click(pg, '#clearHist'); time.sleep(0.2)
    cleared = pg.evaluate("document.querySelectorAll('#allGrid .hcard').length")
    pg.set_input_files('#importHist', hp); time.sleep(0.6)
    check('clear all, then import restores', cleared == 0 and pg.evaluate("document.querySelectorAll('#allGrid .hcard').length") == n)
    click(pg, '#allModal [data-close]')
    pg.evaluate("document.querySelector('#allGrid .hcard')") 
    click(pg, '#histList .hcard:nth-child(3)'); s = wait_preview(pg)
    check('opening a history card loads its code + preview', s == 'Ready')
    click(pg, '#newBtn'); time.sleep(0.4)
    check('New Generation clears the workspace', pg.evaluate("document.querySelector('#desc').value === '' && !document.querySelector('#emptyEd').hidden && !document.querySelector('#pvEmpty').hidden"))
    v = pg.evaluate("(() => { document.querySelector('#genBtn').click(); return document.querySelector('#descErr').textContent; })()")
    check('validation: empty description shows an inline error', 'at least' in v, v)

    # --- mobile layout
    mp = ctx.new_page(); watch(mp, 'M'); mp.set_viewport_size({'width': 390, 'height': 844})
    mp.goto(A + '/'); wait_preview(mp)
    ow = mp.evaluate("document.documentElement.scrollWidth")
    check('mobile 390px: no horizontal overflow', ow <= 390, ow)
    mp.screenshot(path=SHOTS + '/07-mobile.png', full_page=False)
    mp.close()

    # --- server without key: settings key
    pb = ctx.new_page(); watch(pb, 'B')
    pb.goto(B + '/'); wait_preview(pb)
    check('no server key: model defaults to offline, OpenAI models marked', pb.evaluate("document.querySelector('#model').value") == 'offline' and 'needs API key' in pb.evaluate("document.querySelector('#model').innerText"))
    click(pb, '#settingsBtn'); pb.fill('#userKey', 'sk-user-test-1234567890'); click(pb, '#saveKey')
    fake('/__reset')
    s = gen(pb, LANDING, 'react', 'saas', True, True, True, 'gpt-4o')
    calls = fake('/__calls')
    check('user key from Settings is forwarded per request', len(calls) == 1 and calls[0]['auth'] == 'Bearer sk-us' and s == 'Ready', calls[:1])
    pb.close()

    # --- file:// mode
    pf = ctx.new_page(); watch(pf, 'F')
    pf.goto(pathlib.Path('public/index.html').resolve().as_uri()); wait_preview(pf)
    s = gen(pf, 'An analytics dashboard for an online store with KPIs, a revenue chart and recent orders.', 'react', 'dashboard', True, True, True, None)
    check('file:// mode: offline engineer + sandboxed preview work without a server', s == 'Ready' and 'Overview' in ptext(pf), s)
    pf.screenshot(path=SHOTS + '/08-file-mode-dashboard.png')
    pf.close()

    errs = [e for e in ERRS if 'favicon' not in e]
    check('0 JS errors in the dashboard', not errs, errs[:6])
    br.close()

ok = sum(1 for _, r in results if r)
print('\n%d/%d checks passed' % (ok, len(results)))
sys.exit(0 if ok == len(results) else 1)
