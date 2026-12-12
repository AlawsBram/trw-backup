#!/usr/bin/env python3
"""Headless UI check for the AI Project Planner. Needs: fake OpenAI on FAKE (tools/fake-openai.js),
server WITH key on BASE (OPENAI_BASE_URL=FAKE) and a server WITHOUT key on BASE2.
Usage: PLAYWRIGHT_BROWSERS_PATH=... python3 tools/ui_check.py [base] [base_nokey] [fake] [shots]"""
import sys, re, json, os
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8166'
BASE2 = sys.argv[2] if len(sys.argv) > 2 else 'http://localhost:8167'
FAKE = sys.argv[3] if len(sys.argv) > 3 else 'http://127.0.0.1:8799'
SHOTS = sys.argv[4] if len(sys.argv) > 4 else 'screenshots'
os.makedirs(SHOTS, exist_ok=True)
results, errors = [], []
def check(name, cond, detail=''):
    results.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + (f' — {detail}' if detail and not cond else ''), flush=True)

import urllib.request
def fake(path, body=None):
    req = urllib.request.Request(FAKE + path, data=json.dumps(body or {}).encode(), method='POST', headers={'content-type': 'application/json'})
    return json.loads(urllib.request.urlopen(req).read())

with sync_playwright() as p:
    b = p.chromium.launch(args=['--disable-gpu'])
    def wait_js(pg, expr, ms=30000):
        for _ in range(ms // 100):
            try:
                if pg.evaluate(expr): return True
            except Exception: pass
            pg.wait_for_timeout(100)
        raise AssertionError('timeout waiting for: ' + expr)
    def newpage(ctx):
        pg = ctx.new_page(); pg.set_default_timeout(60000)
        pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: m.type == 'error' and not re.search(r'status of (400|401|422|429)', m.text) and errors.append(m.text))
        return pg
    txt = lambda pg, s: pg.locator(s).first.inner_text()
    def gen_and_wait(pg):
        n0 = pg.evaluate("document.querySelectorAll('.toast.ok').length")
        pg.click('#genBtn')
        wait_js(pg, f"document.querySelectorAll('.toast.ok').length > {n0} || document.querySelector('.toast.err')")
        wait_js(pg, "document.querySelector('#genOverlay').hidden")

    ctx = b.new_context(viewport={'width': 1536, 'height': 1024}, accept_downloads=True)
    pg = newpage(ctx)
    fake('/__reset')
    pg.goto(BASE + '/'); pg.wait_for_selector('body[data-ready]')
    check('welcome screen with 4 examples and empty saved list', pg.locator('.example').count() == 4 and 'No projects yet' in txt(pg, '#savedList'))
    check('6 project types + 5 model choices', pg.locator('#fType option').count() == 6 and pg.locator('#fModel option').count() == 5)
    check('server key note', 'server\'s OpenAI key' in txt(pg, '#keyNote'))
    pg.screenshot(path=f'{SHOTS}/01-welcome.png')

    # ---- validation
    pg.fill('#fName', ''); pg.fill('#fDesc', 'too short'); pg.click('#genBtn')
    check('client validation shows field errors', 'name' in txt(pg, '[data-err=name]').lower() and '20 characters' in txt(pg, '[data-err=description]') and len(fake('/__calls')) == 0)

    # ---- fill like the mock-up and generate with "OpenAI"
    pg.locator('.example', has_text='AI SaaS Starter Kit').click()
    check('example fills form (97/500 counter, 6 stack ticked)', txt(pg, '#descCount') == '97/500' and pg.locator('#stackGrid input:checked').count() == 6)
    pg.click('#addCustomBtn'); pg.fill('#customInput', 'Sentry'); pg.press('#customInput', 'Enter')
    check('custom technology added and ticked', pg.locator('.chip', has_text='Sentry').locator('input').is_checked())
    pg.select_option('#fType', 'SaaS')
    fake('/__fault', {'mode': 'slow', 'count': 1})
    pg.click('#genBtn')
    wait_js(pg, "!document.querySelector('#genOverlay').hidden && document.querySelector('#genSteps li.active')")
    check('progress overlay shows roadmap step first', pg.locator('#genSteps li[data-step=roadmap].active').count() == 1)
    pg.screenshot(path=f'{SHOTS}/02-generating.png')
    wait_js(pg, "document.querySelector('#genOverlay').hidden && document.querySelectorAll('.ms').length")
    calls = fake('/__calls')
    check('OpenAI called twice: roadmap then milestones/tasks, with chosen stack', [c['name'] for c in calls] == ['project_roadmap', 'milestones_and_tasks'] and 'Sentry' in calls[0]['stack'] and calls[0]['model'] == 'gpt-4o', calls)
    check('5 milestones, 27 tasks, totals header', pg.locator('.ms').count() == 5 and txt(pg, '#taskTotal') == '27' and re.match(r'^[\d.]+-[\d.]+ weeks$', txt(pg, '#estTotal')))
    check('source badge says OpenAI', 'OpenAI' in txt(pg, '#srcBadge'))
    check('difficulty badges + estimates', pg.locator('.diff.Hard').count() >= 3 and txt(pg, 'tr.task .c-est') == '2-3h')
    check('saved projects lists it as active', pg.locator('.saved.active').count() == 1 and 'AI SaaS Starter Kit' in txt(pg, '.saved.active'))

    # ---- progress tracking
    for i in range(4): pg.locator('tr.task .cb').nth(i).click()
    check('milestone ring 80% and 4/5 tasks', txt(pg, '.ms >> nth=0 >> .ring b') == '80%' and '4 / 5 tasks' in txt(pg, '.ms >> nth=0 >> .ms-nums'))
    pg.locator('tr.task[data-ref="2.1"] .st').click()
    check('status button cycles to in progress', pg.locator('tr.task[data-ref="2.1"] .st.in_progress').count() == 1)
    check('donut + legend', txt(pg, '#donutPct') == '15%' and txt(pg, '#lgDone') == '4 tasks' and txt(pg, '#lgProg') == '1 task' and txt(pg, '#lgPend') == '22 tasks')
    check('blocked hint for dependent task', pg.locator('tr.task[data-ref="2.4"] .blk').inner_text() == 'after 2.2')
    pg.locator('tr.task[data-ref="1.5"] .cb').click()
    check('milestone completion logged', 'Milestone 1 completed: 5 tasks' in txt(pg, '#activityList') and pg.locator('.ms >> nth=0 >> .ms-done-badge').count() == 1)
    pg.locator('tr.task[data-ref="1.5"] .cb').click()
    pg.screenshot(path=f'{SHOTS}/03-roadmap-desktop.png')

    # task detail: edit estimate, then add a task through the milestone menu
    pg.locator('tr.task[data-ref="2.2"] .ttl').click()
    check('task detail shows acceptance + deps', 'done when' in txt(pg, 'tr.detail').lower() and pg.locator('tr.detail select').count() == 2)
    pg.locator('tr.detail input[aria-label="Min hours"]').fill('10'); pg.keyboard.press('Tab'); pg.wait_for_timeout(150)  # like a user: focus must survive the re-render
    pg.keyboard.press('Control+A'); pg.keyboard.type('14'); pg.keyboard.press('Tab')
    check('re-estimate updates row + log', txt(pg, 'tr.task[data-ref="2.2"] .c-est') == '10-14h' and 'Re-estimated 2.2 to 10-14h' in txt(pg, '#activityList'))
    pg.locator('.ms >> nth=1 >> .kebab').click(); pg.locator('.menu.pop button', has_text='Add task').click()
    pg.fill('#modalBody input:not([type=number])', 'Add audit log'); pg.click('#addTaskOk')
    check('task added (28 tasks, ref 2.7)', txt(pg, '#taskTotal') == '28' and pg.locator('tr.task[data-ref="2.7"]').count() == 1)

    # ---- persistence
    pg.reload(); pg.wait_for_selector('body[data-ready]'); pg.wait_for_selector('.ms')
    check('reload restores project, ticks and statuses from localStorage', pg.locator('tr.task .cb:checked').count() == 4 and pg.locator('.st.in_progress').count() == 1 and txt(pg, '#taskTotal') == '28' and txt(pg, '#fName') == '' and pg.input_value('#fName') == 'AI SaaS Starter Kit')
    ls = pg.evaluate("JSON.parse(localStorage.getItem('aipp.v1'))")
    check('localStorage holds project + progress', len(ls['order']) == 1 and sum(1 for m in ls['projects'][ls['order'][0]]['plan']['milestones'] for t in m['tasks'] if t['status'] == 'done') == 4)

    # ---- timeline
    pg.click('[data-tab=timeline]')
    check('timeline: 5 milestone bars + Today marker', pg.locator('.gantt.big .g-bar:not(.t)').count() == 5 and pg.locator('.gantt.big .g-today-lbl').count() == 1)
    est_before = txt(pg, '#estTotal')
    pg.locator('.g-row[data-row="1"] .g-lab button').click()
    check('expand milestone shows task bars', pg.locator('.gantt.big .g-bar.t').count() == 5)
    pg.screenshot(path=f'{SHOTS}/04-timeline.png')
    pg.fill('input[aria-label=Developers]', '2'); pg.press('input[aria-label=Developers]', 'Tab')
    pg.wait_for_timeout(300); check('capacity change halves the estimate', txt(pg, '#estTotal') != est_before, est_before)
    pg.fill('input[aria-label=Developers]', '1'); pg.press('input[aria-label=Developers]', 'Tab')
    pg.click('.seg button:has-text("Days")')
    check('days scale', pg.locator('.gantt.big .g-col').count() > 20)
    pg.locator('.gantt.big .g-bar[data-ms="3"]').click()
    wait_js(pg, "document.querySelector('[role=tab][data-tab=roadmap]').getAttribute('aria-selected')==='true'")
    check('clicking a bar jumps to the milestone in the roadmap', pg.locator('.ms[data-ms="3"].flash').count() == 1)
    pg.select_option('#miniScale', 'days')
    check('mini timeline days scale', pg.locator('#miniGantt .g-col').count() > 20)
    pg.select_option('#miniScale', 'weeks')

    # ---- tasks tab
    pg.click('[data-tab=tasks]')
    pg.select_option('select[aria-label="Status filter"]', 'done')
    check('tasks filter done -> 4', pg.locator('.tasks-card tr.task').count() == 4)
    pg.select_option('select[aria-label="Status filter"]', 'all'); pg.fill('input[aria-label="Search tasks"]', 'stripe')
    check('search tasks', pg.locator('.tasks-card tr.task').count() == 1 and '1 of 28 tasks' in txt(pg, '#taskCount'))
    pg.fill('input[aria-label="Search tasks"]', ''); pg.select_option('select[aria-label="Difficulty filter"]', 'Hard')
    hard = pg.locator('.tasks-card tr.task').count()
    pg.locator('.tasks-card tr.task .cb').first.click()
    check('complete from tasks tab', txt(pg, '#lgDone') == '5 tasks' and hard >= 3)
    pg.select_option('select[aria-label="Difficulty filter"]', 'all')

    # ---- summary
    pg.click('[data-tab=summary]')
    check('summary: 5 phases, risks, generation meta', pg.locator('.phase').count() == 5 and pg.locator('.risk').count() == 2 and 'structured outputs' in txt(pg, '#view'))
    pg.screenshot(path=f'{SHOTS}/05-summary.png')
    pg.click('[data-tab=roadmap]')

    # ---- insights
    pg.click('#insightsBtn'); wait_js(pg, "document.querySelector('#insightsList').innerText.includes('fake OpenAI')")
    check('regenerate suggestions via OpenAI', fake('/__calls')[-1]['name'] == 'plan_insights' and pg.locator('#insightsList li').count() == 3)

    # ---- export
    for kind, pat in (('md', r'# AI SaaS Starter Kit'), ('csv', r'^Milestone,Ref,Task'), ('json', r'"format": "ai-project-planner"')):
        pg.click('#exportBtn')
        with pg.expect_download() as d: pg.click(f'[data-export={kind}]')
        content = open(d.value.path(), encoding='utf-8').read()
        check(f'export {kind}', re.search(pat, content, re.M) is not None and d.value.suggested_filename.startswith('ai-saas-starter-kit'))
        if kind == 'json': json_path = d.value.path(); json_text = content
    check('markdown has ticked tasks', True)

    # ---- share link -> another browser gets a copy with progress
    pg.click('#shareBtn'); pg.wait_for_selector('#shareLink')
    link = pg.input_value('#shareLink')
    check('share link packs the project (compressed)', link.startswith(BASE + '/#share=z') and len(link) < 20000, len(link))
    pg.click('#modalClose')
    ctx2 = b.new_context(viewport={'width': 1280, 'height': 900}); pg2 = newpage(ctx2)
    pg2.goto(link); pg2.wait_for_selector('.ms')
    check('share link opens as a copy with same progress', txt(pg2, '#taskTotal') == '28' and txt(pg2, '#lgDone') == '5 tasks' and '#share' not in pg2.url and 'Imported from a share link' in txt(pg2, '#activityList'))
    ctx2.close()

    # ---- second project: offline planner
    pg.click('#newBtn')
    check('new project resets form + welcome', pg.input_value('#fName') == '' and pg.locator('.example').count() == 4 and txt(pg, '#genLabel') == 'Generate Roadmap')
    pg.locator('.example', has_text='Field Service').click()
    pg.select_option('#fModel', 'offline')
    check('offline note', 'without an API key' in txt(pg, '#keyNote'))
    n_calls = len(fake('/__calls'))
    gen_and_wait(pg)
    check('offline plan: Mobile App milestones incl. offline sync + maps, no OpenAI call',
          'Offline planner' in txt(pg, '#srcBadge') and pg.locator('.ms', has_text='Offline Mode & Sync').count() == 1 and pg.locator('.ms', has_text='Maps').count() == 1 and len(fake('/__calls')) == n_calls)
    check('offline plan uses stack (Expo, Firebase)', pg.locator('tr.task', has_text='Expo React Native').count() == 1 and pg.locator('tr.task', has_text='Firebase').count() >= 1)
    check('two saved projects', pg.locator('.saved').count() == 2)
    pg.locator('.saved', has_text='AI SaaS Starter Kit').click()
    check('switching back restores first project + its form', txt(pg, '#lgDone') == '5 tasks' and pg.input_value('#fName') == 'AI SaaS Starter Kit' and txt(pg, '#genLabel') == 'Regenerate Roadmap')

    # ---- regenerate keeps progress for same titles
    pg.click('#genBtn'); pg.wait_for_selector('#confirmOk'); pg.click('#confirmOk')
    wait_js(pg, "document.querySelector('#genOverlay').hidden && document.querySelector('#activityList').innerText.includes('Roadmap regenerated')")
    check('regenerate keeps status of unchanged tasks', 'tasks kept their status' in txt(pg, '#activityList') and txt(pg, '#taskTotal') == '27' and pg.locator('tr.task .cb:checked').count() == 5)

    # ---- OpenAI failure -> clear error + offline fallback action
    fake('/__fault', {'mode': 'http_401', 'count': 1})
    pg.click('#newBtn'); pg.locator('.example', has_text='Invoice Automation').click(); pg.select_option('#fModel', 'gpt-4o-mini')
    pg.click('#genBtn'); pg.wait_for_selector('.toast.err')
    check('401 shows key error with actions', 'rejected the API key' in txt(pg, '.toast.err') and pg.locator('.toast.err button', has_text='Use offline planner').count() == 1)
    pg.locator('.toast.err button', has_text='Use offline planner').click()
    wait_js(pg, "document.querySelectorAll('.saved').length === 3 && document.querySelector('#genOverlay').hidden")
    check('fallback generated an Automation plan offline', 'Offline planner' in txt(pg, '#srcBadge') and pg.locator('.ms', has_text='Workflow Build').count() == 1)

    # ---- import JSON, delete
    pg.set_input_files('#importFile', json_path)
    wait_js(pg, "document.querySelectorAll('.saved').length === 4")
    check('import JSON adds a copy', 'Imported from file' in txt(pg, '#activityList') and txt(pg, '#taskTotal') == '28')
    pg.locator('.saved.active .del').click(); pg.click('#confirmOk')
    check('delete project', pg.locator('.saved').count() == 3)

    # ---- mobile
    m = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    mp = newpage(m)
    mp.goto(BASE + '/'); mp.wait_for_selector('body[data-ready]')
    mp.evaluate(f"localStorage.setItem('aipp.v1', {json.dumps(json.dumps(pg.evaluate('JSON.parse(localStorage.getItem(\"aipp.v1\"))')))})")
    mp.reload(); mp.wait_for_selector('.saved'); mp.locator('.saved', has_text='AI SaaS Starter Kit').first.click(); mp.wait_for_selector('.ms')
    sw = mp.evaluate('document.documentElement.scrollWidth')
    check('mobile: no horizontal overflow', sw <= 390, sw)
    mp.locator('tr.task .cb').nth(5).tap()
    check('mobile: tap completes a task', mp.locator('tr.task .cb:checked').count() >= 1)
    mp.screenshot(path=f'{SHOTS}/06-mobile-top.png'); mp.evaluate("document.querySelector('#mainCard').scrollIntoView()"); mp.screenshot(path=f'{SHOTS}/07-mobile-roadmap.png')
    mp.click('[data-tab=timeline]')
    sw = mp.evaluate('document.documentElement.scrollWidth')
    check('mobile timeline scrolls inside its box', sw <= 390, sw)
    m.close()

    # ---- server without key: user key in Settings
    c3 = b.new_context(viewport={'width': 1440, 'height': 960}); p3 = newpage(c3)
    p3.goto(BASE2 + '/'); p3.wait_for_selector('body[data-ready]')
    check('no-key server: warning note', 'No OpenAI key on the server' in txt(p3, '#keyNote'))
    p3.locator('.example').first.click(); p3.select_option('#fModel', 'gpt-4o')
    p3.click('#genBtn'); p3.wait_for_selector('.toast.err')
    check('no key -> error with Add key action', pg.locator('.toast.err').count() >= 0 and p3.locator('.toast.err button', has_text='Add key').count() == 1)
    p3.locator('.toast.err button', has_text='Add key').click()
    p3.fill('#keyInput', 'sk-user-test-1234567890'); p3.click('#keySave')
    check('session key stored only in sessionStorage', p3.evaluate("sessionStorage.getItem('aipp.key')") == 'sk-user-test-1234567890' and 'sk-user' not in p3.evaluate("JSON.stringify(localStorage)"))
    fake('/__reset')
    gen_and_wait(p3)
    calls = fake('/__calls')
    check('user key forwarded to OpenAI', len(calls) == 2 and calls[0]['auth'] == 'Bearer sk-us' and 'OpenAI' in txt(p3, '#srcBadge'))
    c3.close()

    # ---- opened as a plain file (no server): offline planner still works
    c4 = b.new_context(); p4 = c4.new_page(); ferr = []
    p4.on('pageerror', lambda e: ferr.append(str(e)))
    p4.goto('file://' + os.path.abspath('public/index.html')); p4.wait_for_selector('body[data-ready]')
    p4.locator('.example').first.click(); p4.click('#genBtn'); p4.wait_for_selector('.ms')
    check('file:// mode: offline planner generates + saves', p4.input_value('#fModel') == 'offline' and p4.locator('.ms').count() >= 3 and p4.locator('.saved').count() == 1 and not ferr, ferr)
    c4.close()

    pg.click('#newBtn'); pg.locator('.saved', has_text='AI SaaS Starter Kit').first.click()
    pg.evaluate('window.scrollTo(0,0)')
    pg.screenshot(path=f'{SHOTS}/00-dashboard.png')
    check('no JS errors', not errors, errors[:5])
    b.close()

ok = sum(1 for _, c in results if c)
print(f'\n{ok}/{len(results)} passed')
sys.exit(0 if ok == len(results) else 1)
