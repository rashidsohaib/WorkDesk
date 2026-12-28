import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Env
from playwright.sync_api import sync_playwright
env = Env(sys.argv[1], 'v2111', 14160, env=dict(WD_LINKTEST='1'), prefs=dict(check_minutes=1))
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(env.url); pg.wait_for_timeout(2500)
        print('avatars:', pg.locator('.avchip').count(), 'rows:', pg.locator('#mailRows tr').count(), 'initials:', pg.evaluate('[...document.querySelectorAll(".avl")].map(x=>x.textContent).join("")'))
        pg.locator('.avchip').nth(1).click(); pg.wait_for_timeout(200)
        print('after click: selected rows', pg.locator('#mailRows tr.selected').count(), 'on chips', pg.locator('.avchip.on').count(), 'thread open?', pg.evaluate('document.getElementById("threadView").classList.contains("active")'), 'archive enabled', not pg.evaluate('document.getElementById("archive").disabled'))
        pg.screenshot(path='/tmp/v2111-list.png')
        pg.locator('.avchip').nth(1).click(); print('toggle off:', pg.locator('.avchip.on').count())
        pg.check('#selectAll'); pg.wait_for_timeout(200); print('select all chips on:', pg.locator('.avchip.on').count())
        pg.uncheck('#selectAll')
        # plain text links
        pg.locator('#mailRows > *', has_text='Subject 3').first.click(); pg.wait_for_selector('#threadMessages .msgbody a', timeout=10000)
        print('plain links:', pg.evaluate('[...document.querySelectorAll("#threadMessages .msgbody a")].map(a=>a.dataset.mailLink)'))
        pg.screenshot(path='/tmp/v2111-plain.png')
        pg.locator('#threadMessages .msgbody a').first.click(); pg.wait_for_timeout(800)
        print('web tab opened:', pg.evaluate('state? 1:0') if False else pg.locator('#tabs .tab').count())
        # toolbar order
        pg.goto(env.url); pg.wait_for_timeout(1500)
        print('order before:', pg.evaluate('[...document.querySelectorAll(".listactions>button")].map(b=>b.id).join(",")'))
        pg.click('#settingsBtn'); pg.wait_for_timeout(500)
        print('settings rows:', pg.locator('#toolbarOrder .tbrow').count())
        pg.locator('#toolbarOrder .tbrow').nth(0).locator('button').nth(1).click(); pg.wait_for_timeout(500)
        o=pg.evaluate('[...document.querySelectorAll(".listactions>button")].map(b=>b.id).join(",")'); print('order after:', o)
        pg.screenshot(path='/tmp/v2111-settings.png', full_page=True)
        pg.goto(env.url); pg.wait_for_timeout(1500)
        print('persisted:', pg.evaluate('[...document.querySelectorAll(".listactions>button")].map(b=>b.id).join(",")')==o)
        # background newmail: add mail on server side? check event wiring only
        print('page errors:', errs)
        b.close()
finally:
    env.close()
