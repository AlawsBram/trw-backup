"""Headless end-to-end check: several separate browser contexts (= different people / devices) on one document.
Usage: start a fresh server (rm -rf data; PORT=8184 node server.js), then
       PLAYWRIGHT_BROWSERS_PATH=... python3 tools/check.py [base_url]
"""
import os, sys, time, re
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8184'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.join(ROOT, 'screenshots'); os.makedirs(SHOTS, exist_ok=True)
results, errors = [], []

def ok(name, cond, extra=''):
    results.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra != '' else ''), flush=True)

def until(pg, js, timeout=10000, arg=None):
    end = time.time() + timeout / 1000
    while time.time() < end:
        try:
            v = pg.evaluate(js, arg) if arg is not None else pg.evaluate(js)
            if v: return v
        except Exception:
            pass
        pg.wait_for_timeout(120)
    return pg.evaluate(js, arg) if arg is not None else pg.evaluate(js)

def shot(pg, name): pg.screenshot(path=os.path.join(SHOTS, name))

def caret_at(pg, needle, offset=0, length=0):
    """put the caret (or a selection) at the first occurrence of `needle` in the textarea"""
    return pg.evaluate("""([n, off, len]) => { const ta = document.getElementById('ed'); const i = ta.value.indexOf(n);
      if (i < 0) return -1; ta.focus(); ta.setSelectionRange(i + off, i + off + len);
      ta.dispatchEvent(new Event('keyup')); return i; }""", [needle, offset, length])

def doc(pg): return pg.evaluate("CS.sync && CS.sync.doc")
def synced(pg): return pg.evaluate("CS.welcomed && CS.sync && CS.sync.state === 'synced'")

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu'])
    ctxs = {}
    def open_as(name, w=1536, h=1024, query=None, mobile=False):
        ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=mobile)
        pg = ctx.new_page(); pg.set_default_timeout(120000)
        pg.on('pageerror', lambda e, w=name: errors.append(w + ': ' + str(e)))
        pg.on('console', lambda m, w=name: m.type == 'error' and 'ERR_CONNECTION_REFUSED' not in m.text and not (w == 'login' and 'status of 409' in m.text) and errors.append(w + ': ' + m.text))
        pg.on('dialog', lambda d: d.accept(d.default_value if d.type == 'prompt' and not getattr(pg, '_prompt', None) else getattr(pg, '_prompt', '')))
        pg.goto(BASE + (query if query is not None else '/?as=' + name.replace(' ', '%20')))
        ctxs[name] = ctx
        return pg

    # ---------------------------------------------------------------- identity
    L = open_as('login', query='/')
    ok('first visit asks for a unique name', until(L, "!document.getElementById('login').hidden"))
    L.fill('#login-name', 'andrei n'); L.click('#login-form button')
    ok('duplicate name (case-insensitive) is refused with a suggestion', until(L, "document.getElementById('login-err').textContent.includes('andrei n 2')"), L.evaluate("document.getElementById('login-err').textContent"))
    L.fill('#login-name', 'Taylor Reed'); L.click('#login-form button')
    ok('new user lands in a fresh document of their own', until(L, "location.pathname.startsWith('/d/') && window.CS && CS.welcomed && CS.role === 'owner'", 15000))
    ctxs['login'].close()

    A = open_as('Andrei N')
    ok('A (owner) connects and loads the document', until(A, "CS.welcomed && CS.sync.doc.includes('Project Phoenix')", 20000))
    docurl = A.url
    S = open_as('Sarah Johnson', query=docurl.replace(BASE, '') + '?as=Sarah%20Johnson')
    ok('S (editor) joins the same document', until(S, "CS.welcomed && CS.role === 'editor'", 20000))
    sa, ss = A.evaluate('CS.sessionId'), S.evaluate('CS.sessionId')
    ok('every tab has its own session ID (shown in the sidebar)', sa != ss and ss in S.evaluate("document.getElementById('me-session').textContent"), (sa, ss))
    ok('online list shows both users with roles', until(A, "document.querySelectorAll('#online-list .on-row').length === 2 && document.getElementById('online-list').textContent.includes('Sarah Johnson')"))
    ok('activity feed records the join', until(A, "[...document.querySelectorAll('#activity .act')].some(e => e.textContent.includes('Sarah Johnson joined'))"))

    # ---------------------------------------------------------------- live cursor + selection
    caret_at(S, 'collaborate more effectively', 17, 11)  # select "effectively"
    ok("S's live cursor appears in A's document with her name", until(A, "[...document.querySelectorAll('#ed-overlay .rc-flag')].some(e => e.textContent === 'Sarah')"))
    ok("S's text selection is highlighted for A", until(A, """(() => { const ov = document.getElementById('ed-overlay'); return [...ov.querySelectorAll('span[style*="background"]')].some(s => s.textContent === 'effectively'); })()"""))
    caret_at(A, '## 2. Goals', 0, 0)
    A.wait_for_timeout(400)
    shot(A, '01_two_users_live_cursor.png')

    # ---------------------------------------------------------------- real-time edits + autosave
    caret_at(A, '- Seamless document editing', 2, 0)
    A.keyboard.type('Instant, ', delay=25)
    ok("A's typing appears for S without a refresh", until(S, "CS.sync.doc.includes('- Instant, Seamless document')"))
    ok('docs identical after edits', until(A, "true") and doc(A) == doc(S))
    ok('autosave: "Saved automatically" + last saved time', until(A, "document.getElementById('save-state').textContent === 'Saved automatically' && /Last saved \\d/.test(document.getElementById('last-saved').textContent)"), A.evaluate("document.getElementById('last-saved').textContent"))

    # ---------------------------------------------------------------- the clue: same sentence at the same moment
    for pg in (A, S): pg.evaluate("CS.conn.setSim({ latency: 800 })")
    caret_at(A, 'designed to help teams', 0, 0); caret_at(S, 'help teams collaborate', 5, 0)
    A.keyboard.type('carefully ', delay=10)
    S.keyboard.type('distributed ', delay=10)
    ok('typing indicator: A sees "Sarah — Editing near line …"', until(A, "!document.getElementById('typing-card').hidden && document.getElementById('typing-list').textContent.includes('Sarah') && /line \\d+/.test(document.getElementById('typing-list').textContent)", 6000))
    shot(A, '02_typing_indicator.png')
    until(A, "CS.sync.state === 'synced'", 12000); until(S, "CS.sync.state === 'synced'", 12000)
    A.wait_for_timeout(1800)
    da, ds = doc(A), doc(S)
    line = next((l for l in da.split('\n') if 'carefully' in l), '')
    ok('concurrent edits in one sentence: both survive, docs converge', da == ds and 'carefully designed' in da and 'distributed teams collaborate' in da, line[:120])
    ok('the overlap is detected and both users are told (merged, not overwritten)', until(A, "[...document.querySelectorAll('.toast.conflict')].some(t => t.textContent.includes('Sarah'))", 5000) and until(S, "[...document.querySelectorAll('.toast.conflict')].length > 0", 5000))
    ok('conflict is logged in the activity feed', until(A, "[...document.querySelectorAll('#activity .act.k-conflict')].length > 0"))
    shot(S, '03_conflict_merged.png')
    for pg in (A, S): pg.evaluate("CS.conn.setSim({ latency: 0 })")

    # ---------------------------------------------------------------- comments
    caret_at(S, 'version history.', 0, 16)
    S.click('#toolbar [data-act=comment]')
    S.fill('#nc-body', 'Can we link this to the timeline spec?'); S.press('#nc-body', 'Enter')
    ok('comment attached to selected text reaches A', until(A, "[...document.querySelectorAll('#comments .thread')].some(t => t.textContent.includes('timeline spec') && t.textContent.includes('version history.'))"))
    ok('commented text is highlighted in the document', until(A, "[...document.querySelectorAll('#ed-overlay .cm')].some(s => s.textContent.includes('version history'))"))
    A.evaluate("""() => { const t = [...document.querySelectorAll('#comments .thread')].find(t => t.textContent.includes('timeline spec')); t.querySelector('.reply-in').value = 'Yes, adding it now.'; t.querySelector('[data-act=reply]').click(); }""")
    ok('reply appears in the thread for S', until(S, "[...document.querySelectorAll('#comments .thread')].some(t => t.textContent.includes('Yes, adding it now.'))"))
    A.evaluate("""() => { const t = [...document.querySelectorAll('#comments .thread')].find(t => t.textContent.includes('timeline spec')); t.querySelector('[data-act=resolve]').click(); }""")
    ok('resolve hides the thread and its highlight for everyone', until(S, "![...document.querySelectorAll('#comments .thread')].some(t => t.textContent.includes('timeline spec')) && ![...document.querySelectorAll('#ed-overlay .cm')].some(s => s.textContent.includes('version history'))"))
    S.check('#show-resolved')
    S.evaluate("""() => { const t = [...document.querySelectorAll('#comments .thread')].find(t => t.textContent.includes('timeline spec')); t.querySelector('[data-act=reopen]').click(); }""")
    ok('reopen brings it back (with its reply)', until(A, "[...document.querySelectorAll('#comments .thread:not(.resolved)')].some(t => t.textContent.includes('timeline spec') && t.textContent.includes('adding it now'))"))
    ok('comment anchors follow edits above them', (caret_at(A, '# Project Phoenix', 0, 0) >= 0) and (A.keyboard.type('> Status: draft for review', delay=10) or A.keyboard.press('Shift+Enter') or True) and until(S, "(() => { const c = [...CS.comments.values()].find(c => c.body.includes('timeline spec')); return c && CS.sync.doc.slice(c.start, c.end) === 'version history.'; })()"))
    S.uncheck('#show-resolved')

    # ---------------------------------------------------------------- offline + reconnect
    S.evaluate("CS.conn.setSim({ offline: true })")
    ok('S goes offline: status says so', until(S, "document.getElementById('sync-title').textContent === 'Offline'"))
    ok('A sees S as reconnecting / gone', until(A, "[...CS.presence.values()].filter(p => p.userId !== CS.me.id).every(p => p.status === 'reconnecting') || ![...CS.presence.values()].some(p => p.userId !== CS.me.id)", 8000))
    caret_at(S, '- Comments, mentions', 0, 0)
    S.keyboard.type('- Works offline (typed while disconnected).', delay=15); S.keyboard.press('Shift+Enter')
    ok('offline edits are kept locally ("changes saved on this device")', until(S, "document.getElementById('save-state').textContent.includes('Offline') && CS.sync.pendingCount() > 0 && localStorage.getItem('cs.cache.' + CS.me.id + '.' + CS.docId).includes('typed while disconnected')"))
    shot(S, '04_offline_queue.png')
    caret_at(A, '- Powerful permissions', 0, 0)
    A.keyboard.type('- Typed by Andrei during the outage.', delay=10); A.keyboard.press('Shift+Enter')
    S.evaluate("CS.conn.setSim({ offline: false })")
    ok('S reconnects automatically and syncs', until(S, "CS.welcomed && CS.sync.state === 'synced' && document.getElementById('sync-title').textContent === 'Synced & online'", 15000))
    A.wait_for_timeout(800)
    da, ds = doc(A), doc(S)
    ok('offline + concurrent edits both present after resync, docs identical', da == ds and 'typed while disconnected' in da and 'Typed by Andrei during the outage' in da)

    # offline edit + page refresh before reconnecting: the localStorage cache carries the edit
    S.evaluate("CS.conn.setSim({ offline: true })")
    until(S, "document.getElementById('sync-title').textContent === 'Offline'")
    caret_at(S, '## 4. Non-functional', 0, 0)
    S.keyboard.type('> Survives a refresh while offline.', delay=10); S.keyboard.press('Shift+Enter')
    until(S, "localStorage.getItem('cs.cache.' + CS.me.id + '.' + CS.docId).includes('Survives a refresh')")
    S.reload()
    ok('unsynced offline edit survives a page refresh and is delivered after reload', until(A, "CS.sync.doc.includes('> Survives a refresh while offline.')", 15000) and until(S, "CS.welcomed && CS.sync.state === 'synced'"))
    ok('exactly once (idempotent opIds)', doc(A).count('Survives a refresh while offline.') == 1 and doc(A) == doc(S))

    # ---------------------------------------------------------------- unexpected disconnect
    M = open_as('Maya Patel', query=docurl.replace(BASE, '') + '?as=Maya%20Patel')
    until(M, "CS.welcomed", 20000)
    ok('third user appears', until(A, "document.getElementById('online-list').textContent.includes('Maya Patel')"))
    # the network silently dies: no close frame, no more pings
    # (and stays down, so the reconnect attempts fail until we bring it back)
    M.evaluate("(() => { window._WS = window.WebSocket; window.WebSocket = function () { throw new Error('network down'); }; CS.conn.ws.send = () => {}; })()")
    t0 = time.time()
    ok('silent connection detected: Maya shown as Reconnecting…', until(A, "[...document.querySelectorAll('#online-list .on-row.reconnecting')].some(r => r.textContent.includes('Maya'))", 25000), '%.1fs' % (time.time() - t0))
    ok('then removed from the presence list', until(A, "!document.getElementById('online-list').textContent.includes('Maya Patel')", 15000), '%.1fs' % (time.time() - t0))
    ok('activity: "Maya Patel disconnected unexpectedly"', until(A, "[...document.querySelectorAll('#activity .act')].some(e => e.textContent.includes('Maya Patel disconnected unexpectedly'))"))
    M.evaluate("() => { window.WebSocket = window._WS; }")
    ok("Maya's client reconnects by itself and rejoins", until(A, "document.getElementById('online-list').textContent.includes('Maya Patel')", 30000) and until(M, "CS.welcomed && document.getElementById('sync-title').textContent === 'Synced & online'", 10000))
    ctxs['Maya Patel'].close()

    # ---------------------------------------------------------------- permissions
    V = open_as('Alex Brown', query=docurl.replace(BASE, '') + '?as=Alex%20Brown')
    ok('viewer: read-only editor + banner + no comment box', until(V, "CS.welcomed && CS.role === 'viewer' && document.getElementById('ed').readOnly && !document.getElementById('ro-banner').hidden && document.getElementById('new-comment').hidden", 20000))
    before = doc(A)
    V.click('#ed'); V.keyboard.type('viewer typing'); V.wait_for_timeout(600)
    ok('viewer typing changes nothing anywhere', doc(V) == before and doc(A) == before)
    V.evaluate("CS.conn.send({ t: 'op', opId: 'forged-1', rev: CS.sync.rev, op: [5, 'HACK', CS.sync.doc.length - 5] })")
    ok('a forged op from a viewer is rejected by the server', until(V, "[...document.querySelectorAll('.toast')].some(t => t.textContent.includes('does not allow editing'))") and 'HACK' not in doc(A))
    shot(V, '05_viewer_readonly.png')
    A.click('#share-btn')
    until(A, "!document.getElementById('share').hidden && document.querySelector('#members select')")
    shot(A, '06_share_dialog.png')
    A.select_option("#members select[data-uid='%s']" % V.evaluate('CS.me.id'), 'editor')
    ok('owner promotes the viewer to editor: unlocked live, no reload', until(V, "CS.role === 'editor' && !document.getElementById('ed').readOnly && document.getElementById('ro-banner').hidden"))
    A.keyboard.press('Escape')
    ok('non-owners cannot open sharing (editor sees a notice)', (S.click('#share-btn') or True) and S.evaluate("document.getElementById('share').hidden"))
    ctxs['Alex Brown'].close()

    # ---------------------------------------------------------------- undo
    caret_at(A, '## 2. Goals', 11, 0)
    A.keyboard.type(' (draft)', delay=20)
    until(S, "CS.sync.doc.includes('## 2. Goals (draft)')")
    A.keyboard.press('Control+z')
    ok('undo removes only my last typing, for everyone', until(S, "!CS.sync.doc.includes('(draft)') && CS.sync.doc.includes('## 2. Goals')"))
    A.keyboard.press('Control+Shift+z')
    ok('redo brings it back', until(S, "CS.sync.doc.includes('## 2. Goals (draft)')"))

    # ---------------------------------------------------------------- versions
    S._prompt = 'Before review'
    S.click('#save-version')
    ok('named version saved and shown on everyone\'s timeline', until(A, "CS.versions.some(v => v.label === 'Before review') && [...document.querySelectorAll('#timeline .vdot')].length >= 7"))
    vinfo = A.evaluate("(() => { const v = CS.versions.find(v => v.label === 'Before review'); return { n: v.n, authors: v.authors, stats: v.stats }; })()")
    names = A.evaluate("(ids) => ids.map(id => CS.users[id].name)", list(vinfo['authors'].keys()))
    ok('version records who made the changes', 'Andrei N' in names and 'Sarah Johnson' in names, names)
    # restore v2 (the first edit)
    A.evaluate("(() => { const b = document.querySelector('#timeline .vdot[data-i=\"1\"]'); b.click(); })()")
    until(A, "document.getElementById('ver-detail').textContent.includes('Version 2')")
    A.click('#vd-open')
    until(A, "document.querySelectorAll('#vm-diff .pl').length > 0")
    A.check("input[name=vm-mode][value=current]")
    until(A, "document.getElementById('vm-diff').textContent.includes('What restoring v2')")
    shot(A, '07_version_compare.png')
    A.click('#vm-restore')
    ok('restore: everyone gets the old text', until(S, "!CS.sync.doc.includes('3. Functional') && CS.sync.doc.includes('Powerful permissions')", 10000))
    ok('restore logged + new restore version on the timeline', until(A, "[...document.querySelectorAll('#activity .act')].some(e => e.textContent.includes('restored version 2')) && CS.versions[CS.versions.length - 1].kind === 'restore'"))
    pre = A.evaluate("(() => { const v = CS.versions[CS.versions.length - 2]; return { n: v.n, label: v.label }; })()")
    ok('the pre-restore state is kept as a version (restore is undoable)', pre['label'] in ('Before review', 'Before restoring v2'), pre)
    n_before = pre['n']
    A.evaluate("(n) => { const i = CS.versions.findIndex(v => v.n === n); document.querySelector('#timeline .vdot[data-i=\"' + i + '\"]').click(); }", n_before)
    until(A, "document.getElementById('vd-restore')")
    A.click('#vd-restore')
    ok('restoring the "before" version undoes the restore', until(S, "CS.sync.doc.includes('3. Functional') && CS.sync.doc.includes('Survives a refresh')", 10000))
    A.wait_for_timeout(600)
    ok('docs identical after restores', doc(A) == doc(S))

    # ---------------------------------------------------------------- title + activity + summary
    A.fill('#doc-title', 'Project Phoenix – PRD v2'); A.press('#doc-title', 'Enter')
    ok('title rename syncs', until(S, "document.getElementById('doc-title').value === 'Project Phoenix – PRD v2'"))
    kinds = A.evaluate("[...new Set(CS.activity.map(a => a.kind))]")
    ok('activity feed has edits, comments, joins, leaves and restores', all(k in kinds for k in ['edit', 'comment', 'reply', 'join', 'leave', 'restore', 'resolve', 'reopen']), kinds)
    A.click('.tab[data-tab=summary]')
    ok('document summary shows authorship shares', until(A, "document.querySelectorAll('#tab-summary .legend .chip').length >= 2"), A.evaluate("document.querySelector('#tab-summary .legend') && document.querySelector('#tab-summary .legend').textContent"))
    A.check('#authorship')
    A.wait_for_timeout(300)
    caret_at(A, '## 1. Introduction', 0, 0)
    A.evaluate("document.getElementById('doc-area').scrollTop = 0")
    shot(A, '08_authorship_summary.png')
    A.uncheck('#authorship'); A.click('.tab[data-tab=versions]')

    # hero shot: S selecting + typing, A watching
    caret_at(S, 'collaborate more effectively', 17, 11)
    caret_at(A, 'handle conflicts', 7, 0)
    A.evaluate("(() => { const c = [...CS.comments.values()].find(c => c.quote === 'handle conflicts'); if (c) { CS.activeComment = c.id; } document.getElementById('doc-area').scrollTop = 0; })()")
    S.evaluate("CS.conn.setSim({ latency: 0 })")
    caret_at(S, 'across the entire platform', 0, 0); S.keyboard.type('live ', delay=40)
    caret_at(S, 'collaborate more effectively', 17, 11)
    A.wait_for_timeout(700)
    shot(A, '00_hero.png')

    # ---------------------------------------------------------------- mobile
    P = open_as('James Smith', w=390, h=844, query=docurl.replace(BASE, '') + '?as=James%20Smith', mobile=True)
    until(P, "CS.welcomed", 20000)
    P.wait_for_timeout(600)
    sw = P.evaluate("document.documentElement.scrollWidth")
    ok('mobile: no horizontal overflow', sw <= 390, sw)
    shot(P, '09_mobile.png')
    P.click('#panel-btn'); P.wait_for_timeout(400)
    shot(P, '10_mobile_panel.png')

    ok('no JavaScript errors in any window', not errors, errors[:5])
    br.close()

passed = sum(1 for _, c in results if c)
print('\n%d/%d PASS' % (passed, len(results)))
sys.exit(0 if passed == len(results) else 1)
