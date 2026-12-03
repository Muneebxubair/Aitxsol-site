#!/usr/bin/env python3
"""Load a page in real Chrome and report Content-Security-Policy violations and security headers.
Usage: python3 -I tests/csp_check.py https://aitxsol.com/   (or a local URL)
Exit code 1 if any CSP violation is seen or a required header is missing."""
import sys
from playwright.sync_api import sync_playwright
url = sys.argv[1] if len(sys.argv) > 1 else 'https://aitxsol.com/'
REQUIRED = ['strict-transport-security', 'x-content-type-options', 'x-frame-options', 'referrer-policy', 'permissions-policy']
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1280, 'height': 800})
    pg.add_init_script("window.__v=[];document.addEventListener('securitypolicyviolation',e=>window.__v.push(e.effectiveDirective+' blocked '+e.blockedURI+' ('+(e.disposition)+')'))")
    resp = pg.goto(url); h = {k.lower(): v for k, v in resp.headers.items()}
    pg.wait_for_timeout(2500)
    pg.mouse.move(400, 300); pg.mouse.move(700, 420)           # jellyfish + hero effects
    if pg.locator('#contact-form').count():
        pg.locator('#contact-form textarea').scroll_into_view_if_needed()
        pg.locator('#contact-form input[name=name]').focus()    # triggers reCAPTCHA load
        pg.wait_for_timeout(4000)
    v = pg.evaluate('window.__v')
    bad = False
    for k in REQUIRED:
        ok = k in h; bad |= not ok; print(('PASS ' if ok else 'FAIL ') + 'header ' + k)
    print('INFO csp header:', 'enforcing' if 'content-security-policy' in h else ('report-only' if 'content-security-policy-report-only' in h else 'none'))
    print('INFO x-powered-by:', h.get('x-powered-by'))
    for x in v: print('VIOLATION', x)
    print('PASS no CSP violations' if not v else 'FAIL CSP violations: %d' % len(v))
    sys.exit(1 if (v or bad) else 0)
