"""Headless end-to-end check: two separate browser contexts (= two users/windows) on one workspace.
Usage: start the server (PORT=8188 node server.js), then python3 tools/check.py [base_url]
Also restarts the server itself for the reconnect test if RESTART_CMD is set."""
import os, sys, json, time, subprocess
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8188'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.join(ROOT, 'screenshots')
results, errors = [], []

def ok(name, cond, extra=''):
    results.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name + (('  ' + str(extra)) if extra else ''), flush=True)

def until(pg, js, timeout=8000):
    end = time.time() + timeout / 1000
    while time.time() < end:
        try:
            v = pg.evaluate(js)
            if v: return v
        except Exception:
            pass
        pg.wait_for_timeout(100)
    return pg.evaluate(js)

def note_box(pg, nid):
    return pg.evaluate("id => { const r = document.querySelector('.note[data-id=\"'+id+'\"]').getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; }", nid)

def drag(pg, nid, dx, dy, steps=8, release=True):
    b = note_box(pg, nid)
    x, y = b['x'] + b['w'] / 2, b['y'] + 30
    pg.mouse.move(x, y); pg.mouse.down()
    for i in range(1, steps + 1):
        pg.mouse.move(x + dx * i / steps, y + dy * i / steps); pg.wait_for_timeout(60)
    if release: pg.mouse.up()

def shot(pg, name): pg.screenshot(path=os.path.join(SHOTS, name))

with sync_playwright() as p:
    br = p.chromium.launch(args=['--disable-gpu'])
    ca = br.new_context(viewport={'width': 1536, 'height': 960})
    cb = br.new_context(viewport={'width': 1440, 'height': 900})
    A = ca.new_page(); B = cb.new_page()
    for pg, who in ((A, 'A'), (B, 'B')):
        pg.set_default_timeout(120000)
        pg.on('pageerror', lambda e, w=who: errors.append(w + ': ' + str(e)))
        # the browser logs refused WebSocket connects during the deliberate server outage; those are expected
        pg.on('console', lambda m, w=who: m.type == 'error' and 'ERR_CONNECTION_REFUSED' not in m.text and errors.append(w + ': ' + m.text))

    # 1. new workspace + unique id
    A.goto(BASE + '/')
    until(A, "location.pathname.startsWith('/w/WSP-')")
    url = A.url; wsid = url.rsplit('/', 1)[1]
    ok('opening / creates a workspace with a unique ID in the URL', len(wsid) == 13 and wsid.startswith('WSP-'), wsid)
    ok('A connects', until(A, "document.getElementById('conn-status').textContent === 'Connected'"))
    ok('seed notes render', until(A, "document.querySelectorAll('.note').length === 4"))
    ok('workspace ID shown in the top bar', A.evaluate("document.getElementById('ws-id').textContent") == wsid)

    # 2. second user
    B.goto(url)
    ok('B connects to the same workspace', until(B, "document.getElementById('conn-status').textContent === 'Connected'"))
    ok('both see 2 online', until(A, "document.getElementById('online-count').textContent === '2'") and until(B, "document.getElementById('online-count').textContent === '2'"))
    na, nb = A.evaluate('CB.me.name'), B.evaluate('CB.me.name')
    ok('each user gets a temporary name and avatar', na and nb and A.evaluate("CB.me.clientId") != B.evaluate("CB.me.clientId") and B.evaluate("document.querySelectorAll('#people .avatar svg').length") == 2, (na, nb))

    # 3. live cursor
    vb = A.evaluate("(() => { const r = document.getElementById('viewport').getBoundingClientRect(); return {x:r.x,y:r.y}; })()")
    A.mouse.move(vb['x'] + 700, vb['y'] + 500); A.mouse.move(vb['x'] + 720, vb['y'] + 520)
    cur = until(B, "(() => { const c = document.querySelector('#cursors .cursor'); return c && c.textContent; })()")
    ok("B sees A's live cursor with A's name", cur and na.split(' ')[0] in cur, cur)
    ca_ = A.evaluate("(() => { const p = CB.peers.get(CB.me.clientId); return null; })()")
    aid = A.evaluate('CB.me.clientId')
    until(B, "(() => { const p = CB.peers.get('%s'); return p && p.cursor && Math.abs(p.cursor.x - %s) < 2; })()" % (aid, A.evaluate("(%d - document.getElementById('viewport').getBoundingClientRect().x - Board.cam.x) / Board.cam.z" % (vb['x'] + 720))))
    bpos = B.evaluate("(() => { const p = CB.peers.get('%s'); return p && p.cursor; })()" % aid)
    apos = A.evaluate("(() => { const r = document.getElementById('viewport').getBoundingClientRect(); return {x:(%d - r.x - Board.cam.x)/Board.cam.z, y:(%d - r.y - Board.cam.y)/Board.cam.z}; })()" % (vb['x'] + 720, vb['y'] + 520))
    ok('cursor is synced in board coordinates', bpos and abs(bpos['x'] - apos['x']) < 2 and abs(bpos['y'] - apos['y']) < 2, (bpos, apos))

    # 4. create + live edit with "editing" indicator
    A.focus('#viewport'); A.keyboard.press('n')
    nid = until(A, "Board.editing && Board.editing.id")
    ok('N creates a note and opens the editor (optimistic, instantly visible)', nid and A.evaluate("!!document.querySelector('.note[data-id=\"%s\"] .note-editor:not([hidden])')" % nid))
    A.keyboard.type('Design Tasks\n[x] Wireframes\n[ ] UI Kit', delay=15)
    ok('B sees the new note', until(B, "!!document.querySelector('.note[data-id=\"%s\"]')" % nid))
    lock = until(B, "(() => { const l = document.querySelector('.note[data-id=\"%s\"] .note-lock'); return l && !l.hidden && l.textContent; })()" % nid)
    ok('B sees "<name> editing…" on that note', lock and 'editing' in lock, lock)
    ok("B's online list shows A as Editing", until(B, "[...document.querySelectorAll('#people .person-status')].some(e => e.textContent === 'Editing')"))
    ok('B sees the text live while A types', until(B, "CB.view.notes['%s'].text === 'Design Tasks\\n[x] Wireframes\\n[ ] UI Kit'" % nid))
    shot(B, 'b-sees-a-editing.png')
    # B tries to edit the locked note
    bb = note_box(B, nid)
    B.mouse.dblclick(bb['x'] + bb['w'] / 2, bb['y'] + bb['h'] / 2)
    ok('B cannot edit while A is editing (toast, no editor)', until(B, "[...document.querySelectorAll('.toast')].some(t => /is editing this note/.test(t.textContent))") and not B.evaluate("!!Board.editing"))
    A.keyboard.press('Escape')
    ok('lock clears for B when A stops editing', until(B, "document.querySelector('.note[data-id=\"%s\"] .note-lock').hidden" % nid))
    ok('checklist renders on the other screen', B.evaluate("document.querySelectorAll('.note[data-id=\"%s\"] .cb').length" % nid) == 2)

    # 5. move sync
    x0 = A.evaluate("CB.view.notes['%s'].x" % nid)
    drag(A, nid, 160, 40)
    x1 = until(A, "CB.pending.length === 0 && CB.confirmed.notes['%s'].x" % nid)
    ok('A drags a note; B gets the new position', x1 and x1 != x0 and until(B, "CB.view.notes['%s'].x === %d" % (nid, x1)), (x0, x1))

    # 6. drag conflict: A holds the note, B tries to drag it the other way
    drag(A, nid, 0, 0, steps=1, release=False)
    A.mouse.move(*(lambda b: (b['x'] + b['w'] / 2 + 60, b['y'] + 40))(note_box(A, nid)))
    until(B, "CB.leases['%s'] && CB.leases['%s'].kind === 'drag'" % (nid, nid))
    shot(B, 'b-sees-a-moving.png')
    bx_before = B.evaluate("CB.view.notes['%s'].x" % nid)
    drag(B, nid, -200, 0)
    ok('B is blocked from dragging while A moves it (toast)', until(B, "[...document.querySelectorAll('.toast')].some(t => /moving this note|grabbed this note first/.test(t.textContent))"))
    A.mouse.move(*(lambda b: (b['x'] + b['w'] / 2 + 100, b['y'] + 40))(note_box(A, nid))); A.mouse.up()
    final = until(A, "CB.pending.length === 0 && CB.confirmed.notes['%s'].x" % nid)
    ok("A's drag wins; both screens converge on the same position", until(B, "CB.pending.length === 0 && CB.view.notes['%s'].x === %d" % (nid, final)) and final > bx_before, (bx_before, final))

    # 7. near-simultaneous grab: both press at once -> exactly one wins
    A.evaluate("""id => { window.__r = CB.requestLease(id, 'drag'); }""", nid)
    rb = B.evaluate("""id => CB.requestLease(id, 'drag')""", nid)
    ra = A.evaluate("window.__r")
    ok('simultaneous grabs: exactly one lease granted', (ra['ok'] != rb['ok']), (ra.get('ok'), rb.get('ok')))
    A.evaluate("id => CB.release(id)", nid); B.evaluate("id => CB.release(id)", nid)

    # 8. colour + delete sync
    A.evaluate("id => Board.select(id)", nid)
    A.click('.swatch[data-color="pink"]')
    ok('colour change syncs', until(B, "CB.view.notes['%s'].color === 'pink'" % nid))
    seed = A.evaluate("Object.keys(CB.view.notes).find(k => k !== '%s')" % nid)
    B.evaluate("id => Board.select(id)", seed); B.focus('#viewport'); B.keyboard.press('Delete')
    ok('B deletes a note; it disappears for A', until(A, "!CB.view.notes['%s'] && !document.querySelector('.note[data-id=\"%s\"]')" % (seed, seed)))
    ok('activity feed records actions', until(A, "document.querySelectorAll('#activity li').length >= 4"))
    shot(A, 'a-two-users.png')

    # 9. slow network: optimistic update is instant
    B.click('#netsim summary'); B.check('input[name="net"][value="slow"]')
    t0 = time.time()
    B.evaluate("Board.createAt(1400, 300, 'Slow-network note')")
    opt = B.evaluate("Object.values(CB.view.notes).some(n => n.text === 'Slow-network note') && CB.pending.length > 0")
    ok('optimistic: note appears for B immediately while the server has not acked yet', opt)
    ok("status shows 'Saving…' while pending", 'Saving' in B.evaluate("document.getElementById('conn-sub').textContent"))
    ok('A receives it after the simulated latency', until(A, "Object.values(CB.view.notes).some(n => n.text === 'Slow-network note')", 10000))
    ok('B returns to All changes saved', until(B, "document.getElementById('conn-sub').textContent === 'All changes saved'", 10000))

    # 10. offline queue + conflicting offline edit -> resolver
    B.check('input[name="net"][value="offline"]')
    ok('status shows Offline', until(B, "document.getElementById('conn-status').textContent === 'Offline'"))
    ok('A sees B as Reconnecting…', until(A, "[...document.querySelectorAll('#people .person-status')].some(e => e.textContent === 'Reconnecting…')"))
    B.evaluate("id => CB.submit({t:'text', id, text: 'Design Tasks\\n[x] Wireframes\\n[ ] UI Kit\\n[ ] Offline idea from B'})", nid)
    B.evaluate("Board.createAt(1500, 600, 'Made while offline')")
    ok('offline changes are queued', 'queued' in B.evaluate("document.getElementById('conn-sub').textContent"), B.evaluate("document.getElementById('conn-sub').textContent"))
    A.evaluate("id => CB.submit({t:'text', id, text: 'Design Tasks\\n[x] Wireframes\\n[x] UI Kit'})", nid)
    until(A, "CB.pending.length === 0")
    B.check('input[name="net"][value="normal"]')
    ok('B reconnects', until(B, "document.getElementById('conn-status').textContent === 'Connected'", 15000))
    ok('queued offline note reaches A', until(A, "Object.values(CB.view.notes).some(n => n.text === 'Made while offline')"))
    ok('stale offline edit is NOT silently applied; B gets a conflict resolver', until(B, "!!CB.conflicts['%s'] && !document.getElementById('conflict-dialog').hidden && document.getElementById('conflict-dialog').dataset.id === '%s'" % (nid, nid)) and 'Offline idea' not in A.evaluate("CB.view.notes['%s'].text" % nid))
    shot(B, 'b-conflict-resolver.png')
    B.click('#conflict-dialog [data-resolve="both"]')
    merged = until(A, "(() => { const t = CB.view.notes['%s'].text; return /Offline idea/.test(t) && t; })()" % nid)
    ok('"Keep both" merges both versions for everyone (no duplicated lines)', merged == 'Design Tasks\n[x] Wireframes\n[x] UI Kit\n[ ] Offline idea from B' and until(B, "!CB.conflicts['%s'] && document.getElementById('conflict-dialog').hidden" % nid), repr(merged))

    # 11. refresh restores state
    count = A.evaluate("Object.keys(CB.view.notes).length")
    name_before = A.evaluate('CB.me.name')
    A.reload()
    ok('after refresh A sees the same notes', until(A, "CB.welcomed && Object.keys(CB.view.notes).length === %d" % count))
    ok('after refresh A keeps the same temporary identity', A.evaluate('CB.me.name') == name_before)
    ok('B still sees 2 online after A refresh', until(B, "document.getElementById('online-count').textContent === '2'"))

    # 12. server restart -> reconnect, saved in DB
    restart = os.environ.get('RESTART_CMD')
    if restart:
        subprocess.run(['bash', '-c', os.environ['STOP_CMD']])
        ok('server down -> Reconnecting/Offline', until(A, "/Reconnecting|Offline/.test(document.getElementById('conn-status').textContent)", 10000))
        shot(A, 'a-reconnecting.png')
        A.evaluate("Board.createAt(1700, 900, 'Queued during outage')")
        subprocess.Popen(['bash', '-c', restart])
        ok('reconnects after the server comes back', until(A, "document.getElementById('conn-status').textContent === 'Connected'", 30000) and until(B, "document.getElementById('conn-status').textContent === 'Connected'", 30000))
        ok('change made during the outage syncs to B', until(B, "Object.values(CB.view.notes).some(n => n.text === 'Queued during outage')", 10000))
        ok('board state came back from the database', A.evaluate("Object.keys(CB.view.notes).length") == count + 1)
    snap = json.loads(A.evaluate("fetch('/api/workspaces/%s').then(r => r.text())" % wsid))
    ok('database snapshot equals what both browsers show', sorted(n['id'] for n in snap['notes']) == sorted(A.evaluate("Object.keys(CB.view.notes)")) == sorted(B.evaluate("Object.keys(CB.view.notes)")))

    # 13. export
    with A.expect_download() as dl: A.click('#export-btn')
    data = json.loads(open(dl.value.path()).read())
    ok('Export downloads board JSON', data['workspace']['id'] == wsid and len(data['notes']) == len(snap['notes']))
    A.mouse.move(vb['x'] + 600, vb['y'] + 300)
    B.mouse.move(vb['x'] + 900, vb['y'] + 420)
    A.wait_for_timeout(600)
    shot(A, 'a-final.png'); shot(B, 'b-final.png')

    # 14. mobile
    cm = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    M = cm.new_page(); M.set_default_timeout(120000)
    M.on('pageerror', lambda e: errors.append('M: ' + str(e)))
    M.goto(url)
    ok('mobile joins (3 online)', until(M, "document.getElementById('online-count').textContent === '3'"))
    ok('mobile has no horizontal overflow', M.evaluate("document.documentElement.scrollWidth <= innerWidth"), M.evaluate("document.documentElement.scrollWidth"))
    M.wait_for_timeout(500); shot(M, 'mobile.png')
    tb = M.evaluate("(() => { const r = document.querySelector('.toolbar').getBoundingClientRect(); return {l: r.left, r: r.right, b: r.bottom}; })()")
    ok('mobile toolbar fits on screen', tb['l'] >= 0 and tb['r'] <= 390, tb)
    # pick a note whose centre is visible and not covered by anything else
    mid = M.evaluate("""Object.keys(CB.view.notes).find(id => { const e = document.querySelector('.note[data-id="'+id+'"]'); const r = e.getBoundingClientRect();
        const h = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return h && h.closest('.note') === e; })""")
    mb = note_box(M, mid)
    tx, ty = mb['x'] + mb['w'] / 2, mb['y'] + mb['h'] / 2
    M.touchscreen.tap(tx, ty); M.wait_for_timeout(120); M.touchscreen.tap(tx, ty)
    ok('double-tap opens the editor on touch', until(M, "Board.editing && Board.editing.id === '%s'" % mid))
    ok('A sees the mobile user editing', until(A, "CB.leases['%s'] && CB.leases['%s'].kind === 'edit'" % (mid, mid)))
    M.evaluate("Board.stopEdit(true)")
    M.click('#panel-btn'); M.wait_for_timeout(400); shot(M, 'mobile-panel.png')

    ok('no JS errors', not errors, errors[:5])
    br.close()

passed = sum(1 for _, c in results if c)
print('\n%d/%d PASS, %d JS errors' % (passed, len(results), len(errors)))
sys.exit(0 if passed == len(results) else 1)
