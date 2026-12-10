#!/usr/bin/env python3
import json, sys
from playwright.sync_api import sync_playwright

SESSION_FILE = '/root/trw/session.json'

email = input('TRW Email: ')
password = input('TRW Password: ')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=['--no-sandbox','--disable-setuid-sandbox'])
    ctx = browser.new_context(user_agent='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36')
    page = ctx.new_page()
    print('Opening login page...')
    page.goto('https://therealworld.ag/login?from=%2F', timeout=30000)
    page.wait_for_load_state('networkidle', timeout=15000)
    page.click('text=LOG IN TO YOUR ACCOUNT', timeout=10000)
    page.wait_for_load_state('networkidle', timeout=15000)
    print('Filling credentials...')
    page.fill('input[name="email"]', email, timeout=10000)
    page.fill('input[name="password"]', password, timeout=10000)
    page.keyboard.press('Enter')
    print('Submitted, waiting for dashboard...')
    page.wait_for_url('**/dashboard**', timeout=60000)
    print('Logged in!')
    cookies = ctx.cookies()
    storage = page.evaluate('() => Object.entries(localStorage)')
    with open(SESSION_FILE, 'w') as f:
        json.dump({'cookies': cookies, 'localStorage': dict(storage)}, f, indent=2)
    print(f'Session saved: {len(cookies)} cookies')
    browser.close()
