"""Headless UI check for the AI Commit Message Generator (Playwright, Chromium).
usage: ui_check.py <server-with-key> <server-without-key> <fake-openai-base> <screenshot-dir>
"""
import json, os, sys, time, urllib.request
from playwright.sync_api import sync_playwright

A, B, FAKE, SHOTS = sys.argv[1:5]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(SHOTS, exist_ok=True)
results = []

def check(name, cond, detail=''):
    results.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '  -> ' + str(detail)[:300]), flush=True)

def fake(path, body=None):
    req = urllib.request.Request(FAKE + path, data=json.dumps(body or {}).encode(), method='POST', headers={'content-type': 'application/json'})
    return json.loads(urllib.request.urlopen(req).read() or b'null')

def until(pg, js, timeout=20):
    t = time.time()
    while time.time() - t < timeout:
        try:
            if pg.evaluate(js): return True
        except Exception:
            pass
        time.sleep(0.1)
    return False

def page_errors(pg):
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    # deliberate 4xx answers show up as console 'Failed to load resource' - only count real script errors
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    return errs

def generate(pg, wait_result=True):
    n = pg.evaluate("document.querySelectorAll('.hcard').length")
    pg.click('#generate')
    if wait_result:
        ok = until(pg, "!document.querySelector('#resultBody').hidden && document.querySelectorAll('.hcard').length > %d && !document.querySelector('#generate').disabled" % n)
        return ok
    return True

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 1536, 'height': 1024}, permissions=['clipboard-read', 'clipboard-write'], accept_downloads=True)
    pg = ctx.new_page(); pg.set_default_timeout(60000)
    errs = page_errors(pg)
    fake('/__reset')
    pg.goto(A + '/'); pg.wait_for_selector('body[data-ready]')
    check('loads with title + empty state', 'AI Commit Message Generator' in pg.title() and pg.is_visible('#emptyState'))
    check('history empty hint', 'saved here' in pg.inner_text('#history'))
    check('model label shows OpenAI model (server key)', pg.inner_text('#modelLabel') == 'GPT-4.1 mini', pg.inner_text('#modelLabel'))

    # validation before anything is pasted
    pg.click('#generate')
    check('empty diff -> inline error', 'Paste a Git diff' in pg.inner_text('#diffError'))
    pg.fill('#diff', 'this is not a diff\njust words')
    pg.click('#generate')
    check('non-diff text -> explained error', 'does not look like a Git diff' in pg.inner_text('#diffError'))

    # samples + live analysis
    pg.click('#samplesBtn'); pg.click('[data-sample=profile]')
    until(pg, "document.querySelector('#diffMeta').textContent.includes('+12')")
    check('sample loads + stats meta', '1 file' in pg.inner_text('#diffMeta') and '-3' in pg.inner_text('#diffMeta'), pg.inner_text('#diffMeta'))
    check('diff highlighted (+/- lines coloured)', pg.evaluate("document.querySelectorAll('#diffEditor .hl .add').length") == 12 and pg.evaluate("document.querySelectorAll('#diffEditor .hl .del').length") == 3)
    check('gutter line numbers', pg.evaluate("document.querySelector('#diffEditor .gutter').textContent.trim().split('\\n').length") >= 27)
    check('detected type dot on feat chip', pg.is_visible('.chip[data-type=feat] .det'))
    check('type hint explains detection', 'looks like feat' in pg.inner_text('#typeHint'))
    pg.click('.chip[data-type=fix]')
    check('choosing fix warns it differs from the diff', 'You picked fix' in pg.inner_text('#typeHint'))
    pg.keyboard.press('ArrowLeft')
    check('arrow keys move the type selection', pg.get_attribute('.chip[data-type=feat]', 'aria-checked') == 'true')
    pg.click('.chip.more')
    check('+4 more reveals perf/build/ci/revert', pg.is_visible('.chip[data-type=revert]'))
    pg.click('.chip[data-more=less]')
    pg.click('#typeHelp')
    check('type help lists every type', pg.inner_text('#typeHelpBox').count('\n') >= 10)
    pg.click('#typeHelp')
    pg.fill('#context', 'Show the @handle under the display name (design review). Refs UI-42')
    check('context counter', pg.inner_text('#ctxCount').startswith('67/500') or pg.inner_text('#ctxCount').endswith('/500') and pg.inner_text('#ctxCount') != '0/500', pg.inner_text('#ctxCount'))

    # generate via the server (fake OpenAI)
    pg.click('#generate')
    saw_progress = until(pg, "document.querySelectorAll('#progress li').length >= 1 || !document.querySelector('#resultBody').hidden", 10)
    ok = until(pg, "!document.querySelector('#resultBody').hidden && !document.querySelector('#generate').disabled")
    check('generate -> progress -> result', saw_progress and ok)
    hdr = pg.input_value('#header')
    check('header is feat(user-profile): ...', hdr.startswith('feat(user-profile): '), hdr)
    check('header counter', pg.inner_text('#headerCount') == '%d/72' % len(hdr))
    check('no header lint on generated message', pg.inner_text('#headerLint') == '')
    check('explanation filled', len(pg.inner_text('#explanation')) > 60)
    check('why badge = feat', pg.inner_text('#whyBadge') == 'feat' and len(pg.inner_text('#whyText')) > 20)
    check('stats 1 / 12 / 3', [pg.inner_text(s) for s in ('#stFiles', '#stAdd', '#stDel')] == ['1', '12', '3'])
    check('diff check panel says grounded', 'Every file and identifier' in pg.inner_text('#reviewList'))
    check('source pill shows model', 'gpt-4.1-mini' in pg.inner_text('#sourcePill'))
    md = pg.input_value('#desc')
    check('markdown description sections', md.startswith('### Summary') and '### Changes' in md and '### Testing' in md and 'Refs: UI-42' in md, md[:200])
    check('markdown highlighted', pg.evaluate("document.querySelectorAll('#descEditor .hl .h').length") >= 4)
    check('history card added + active', pg.evaluate("document.querySelectorAll('.hcard.active').length") == 1 and hdr in pg.inner_text('.hcard.active'))
    pg.screenshot(path=os.path.join(SHOTS, 'desktop.png'))

    # tabs
    pg.click('#tab-plain')
    plain = pg.input_value('#desc')
    check('plain text: no markdown, <=72 cols', '###' not in plain and '`' not in plain and max(len(l) for l in plain.split('\n')) <= 72 and 'Changes:' in plain, plain[:200])
    pg.click('#tab-git')
    gitv = pg.input_value('#desc')
    check('git tab = header + blank + body, read-only', gitv.startswith(hdr + '\n\n') and pg.evaluate("document.querySelector('#desc').readOnly"))
    pg.focus('#tab-git'); pg.keyboard.press('ArrowLeft')
    check('tab arrow keys', pg.get_attribute('#tab-plain', 'aria-selected') == 'true')
    pg.click('#tab-md')

    # copy
    pg.click('#copyHeader')
    check('copy header -> clipboard', pg.evaluate('navigator.clipboard.readText()') == hdr)
    pg.click('#copyAll')
    clip = pg.evaluate('navigator.clipboard.readText()')
    check('Copy All = full commit text', clip.startswith(hdr + '\n\n') and clip.endswith('\n') and 'Refs: UI-42' in clip)
    pg.click('#copyDesc')
    check('copy description (markdown tab)', pg.evaluate('navigator.clipboard.readText()').startswith('### Summary'))

    # editing
    pg.fill('#header', 'feat(user-profile): Added the username.')
    lint = pg.inner_text('#headerLint')
    check('live lint: imperative + period', 'imperative' in lint and 'period' in lint, lint)
    pg.fill('#header', 'feat(user-profile): show @handle under the display name')
    check('lint clears', pg.inner_text('#headerLint') == '')
    pg.click('#desc'); pg.keyboard.press('Control+End'); pg.keyboard.type('\n- Hand-written note from the reviewer')
    pg.click('#tab-plain')
    check('markdown edit flows into plain text', 'Hand-written note' in pg.input_value('#desc'))
    pg.click('#desc'); pg.keyboard.press('Control+End'); pg.keyboard.type('\nPlain-only line')
    check('plain edit -> Rebuild button', pg.is_visible('#resync'))
    pg.click('#tab-md')
    until(pg, "document.querySelector('.hcard.active .msg').textContent.includes('@handle')", 5)
    check('edits saved to history card', '@handle' in pg.inner_text('.hcard.active') and 'edited' in pg.inner_text('.hcard.active'))
    pg.reload(); pg.wait_for_selector('body[data-ready]')
    check('edits persist after reload (localStorage)', pg.input_value('#header') == 'feat(user-profile): show @handle under the display name' and 'Hand-written note' in pg.input_value('#desc'))
    pg.click('#tab-plain')
    check('custom plain text persisted', 'Plain-only line' in pg.input_value('#desc'))
    pg.click('#resync')
    check('rebuild from markdown', 'Plain-only line' not in pg.input_value('#desc') and not pg.is_visible('#resync'))
    pg.click('#tab-md')
    pg.click('#revert')
    check('revert to generated', pg.input_value('#header') == hdr)
    pg.click('#toast button')
    check('undo revert', '@handle' in pg.input_value('#header'))

    # export
    pg.click('#exportBtn')
    with pg.expect_download() as d: pg.click('[data-export=txt]')
    txt = open(d.value.path()).read()
    check('export .txt commit message file', txt.startswith('feat(user-profile): show @handle') and txt.endswith('\n') and d.value.suggested_filename.startswith('COMMIT_EDITMSG'))
    pg.click('#exportBtn')
    with pg.expect_download() as d: pg.click('[data-export=json]')
    js = json.load(open(d.value.path()))
    check('export .json', js['header'].startswith('feat(user-profile)') and js['stats']['files'] == 1 and js['explanation'])
    pg.click('#exportBtn')
    with pg.expect_download() as d: pg.click('[data-export=md]')
    check('export .md', open(d.value.path()).read().startswith('# feat(user-profile)'))
    pg.click('#exportBtn'); pg.click('[data-export=git]')
    g = pg.evaluate('navigator.clipboard.readText()')
    check('git commit -F heredoc command', g.startswith("git commit -F - <<'COMMIT_MSG_EOF'\nfeat(user-profile)") and g.rstrip().endswith('COMMIT_MSG_EOF'))

    # second generation: auto type, keyboard shortcut, repair round
    fake('/__fault', {'mode': 'ungrounded', 'count': 1})
    pg.click('#samplesBtn'); pg.click('[data-sample=auth]')
    pg.click('.chip[data-type=auto]')
    pg.fill('#context', '')
    pg.focus('#context'); pg.keyboard.press('Control+Enter')
    ok = until(pg, "document.querySelectorAll('.hcard').length === 2 && !document.querySelector('#generate').disabled")
    check('Ctrl+Enter generates (auto -> fix)', ok and pg.input_value('#header').startswith('fix(auth)'), pg.input_value('#header'))
    check('repair round shown (pill + diff check)', 'repaired' in pg.inner_text('#sourcePill') and 'regenerated once' in pg.inner_text('#reviewList'))
    check('repaired output has no invented file/claims', 'OldWidget' not in pg.input_value('#desc') and 'tests pass' not in pg.input_value('#desc'))
    check('testing section lists the test file from the diff', 'session.test.ts' in pg.input_value('#desc'))

    # error path keeps the previous result
    fake('/__fault', {'mode': 'http_401', 'count': 1})
    pg.click('#samplesBtn'); pg.click('[data-sample=readme]')
    pg.click('#generate')
    until(pg, "document.querySelector('#genNote').classList.contains('err')")
    check('OpenAI 401 -> clear error', 'rejected the API key' in pg.inner_text('#genNote'), pg.inner_text('#genNote'))
    until(pg, "!document.querySelector('#resultBody').hidden", 6)
    check('previous result restored after error', pg.input_value('#header').startswith('fix(auth)'))

    # load from file
    path = os.path.join(SHOTS, '..', 'tests', 'fixtures', 'mixed.diff')
    pg.set_input_files('#fileInput', os.path.abspath(path))
    until(pg, "document.querySelector('#diffMeta').textContent.includes('5 files')")
    check('load .diff from file', '5 files' in pg.inner_text('#diffMeta'))
    generate(pg)
    check('mixed diff -> breaking change surfaced', '!' in pg.input_value('#header').split(':')[0] or 'Breaking' in pg.inner_text('#whyNote') or 'breaking' in pg.inner_text('#reviewList').lower(), pg.input_value('#header'))

    # history: search, open older, delete+undo, clear+undo
    pg.fill('#historySearch', 'auth')
    check('history search filters', pg.evaluate("document.querySelectorAll('.hcard').length") == 1)
    pg.fill('#historySearch', 'zzzz')
    check('history search empty state', 'No commits match' in pg.inner_text('#history'))
    pg.fill('#historySearch', '')
    pg.click('.hcard:last-child')
    check('opening an older card restores diff, type, result', pg.input_value('#header').startswith('feat(user-profile)') and 'UserProfile.tsx' in pg.input_value('#diff') and pg.get_attribute('.chip[data-type=feat]', 'aria-checked') == 'true')
    pg.hover('.hcard:first-child'); pg.click('.hcard:first-child .del')
    check('delete card', pg.evaluate("document.querySelectorAll('.hcard').length") == 2)
    pg.click('#toast button')
    check('undo delete', pg.evaluate("document.querySelectorAll('.hcard').length") == 3)
    pg.click('#clearHistory')
    check('clear history', pg.evaluate("document.querySelectorAll('.hcard').length") == 0)
    pg.click('#toast button')
    check('undo clear', pg.evaluate("document.querySelectorAll('.hcard').length") == 3)
    pg.screenshot(path=os.path.join(SHOTS, 'history.png'))
    hist = pg.evaluate("JSON.parse(localStorage.getItem('cmgen.history.v1')).length")
    check('history stored in localStorage', hist == 3)
    check('no JS errors (server with key)', not errs, errs)

    # mobile
    m = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    mp = m.new_page(); mp.set_default_timeout(60000)
    merrs = page_errors(mp)
    mp.goto(A + '/'); mp.wait_for_selector('body[data-ready]')
    mp.click('#samplesBtn'); mp.click('[data-sample=deps]')
    mp.click('#generate')
    until(mp, "!document.querySelector('#resultBody').hidden && !document.querySelector('#generate').disabled")
    check('mobile: generates chore(deps)', mp.input_value('#header').startswith('chore(deps)'), mp.input_value('#header'))
    check('mobile: no horizontal overflow', mp.evaluate('document.documentElement.scrollWidth') <= 390, mp.evaluate('document.documentElement.scrollWidth'))
    mp.screenshot(path=os.path.join(SHOTS, 'mobile.png'), full_page=True)
    check('mobile: no JS errors', not merrs, merrs)
    m.close()

    # server without a key: offline default, user key through Settings
    c2 = br.new_context(viewport={'width': 1280, 'height': 900})
    p2 = c2.new_page(); p2.set_default_timeout(60000)
    e2 = page_errors(p2)
    p2.goto(B + '/'); p2.wait_for_selector('body[data-ready]')
    check('no-key server defaults to offline analyst', 'Offline' in p2.inner_text('#modelLabel'))
    p2.click('#samplesBtn'); p2.click('[data-sample=style]')
    generate(p2)
    check('offline analyst -> style(cart)', p2.input_value('#header').startswith('style(cart)') and 'Offline' in p2.inner_text('#sourcePill') and 'no AI' in p2.inner_text('#explanation'))
    p2.click('#settingsBtn'); p2.select_option('#model', 'gpt-4.1-mini'); p2.fill('#apiKey', ''); p2.click('#saveSettings')
    p2.click('#generate')
    check('OpenAI model without key -> settings opens', p2.is_visible('#settings') and 'No OpenAI key' in p2.inner_text('#genNote'))
    p2.fill('#apiKey', 'nope'); p2.click('#saveSettings')
    check('invalid key rejected', p2.is_visible('#settings'))
    p2.fill('#apiKey', 'sk-user-key-abcdef123456'); p2.click('#saveSettings')
    fake('/__reset')
    p2.click('.chip[data-type=refactor]')
    generate(p2)
    calls = json.loads(urllib.request.urlopen(FAKE + '/__calls').read())
    check('user key forwarded via header (sessionStorage)', calls and calls[-1]['auth'] == 'Bearer sk-us' and p2.input_value('#header').startswith('refactor'), calls[-1]['auth'] if calls else calls)
    check('chosen type differs -> explained', 'style' in p2.inner_text('#whyNote'), p2.inner_text('#whyNote'))
    check('key not in localStorage', 'sk-user' not in p2.evaluate('JSON.stringify(localStorage)'))
    check('no JS errors (no-key server)', not e2, e2)
    c2.close()

    # file:// mode
    c3 = br.new_context(viewport={'width': 1280, 'height': 900})
    p3 = c3.new_page(); p3.set_default_timeout(60000)
    e3 = page_errors(p3)
    p3.goto('file://' + os.path.join(ROOT, 'public', 'index.html')); p3.wait_for_selector('body[data-ready]')
    check('file:// mode -> offline only', 'file://' in p3.inner_text('#modelLabel'))
    p3.click('#samplesBtn'); p3.click('[data-sample=ci]')
    generate(p3)
    check('file:// generates ci(test)', p3.input_value('#header').startswith('ci(test)'), p3.input_value('#header'))
    check('file:// no JS errors', not e3, e3)
    c3.close()
    br.close()

passed = sum(1 for _, ok in results if ok)
print('\n%d/%d PASS' % (passed, len(results)))
sys.exit(0 if passed == len(results) else 1)
