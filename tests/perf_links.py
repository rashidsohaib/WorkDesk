import sys, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from harness import Env
from playwright.sync_api import sync_playwright
env = Env(sys.argv[1], 'perf', 14150, env=dict(WD_LINKTEST='1', WD_HEAVY='1'))
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900}); pg.goto(env.url); pg.wait_for_timeout(2500)
        def open_subject(n):
            pg.goto(env.url); pg.wait_for_timeout(1800); t0 = time.time(); pg.locator('#mailRows > *', has_text=f'Subject {n}').first.click()
            pg.wait_for_selector('#threadMessages .msgbody .mail-html, #threadMessages .msgbody pre, #threadMessages .msgbody', timeout=30000)
            pg.wait_for_function('document.querySelector("#threadMessages .msgbody") && document.querySelector("#threadMessages .msgbody").innerText.trim().length>5', timeout=30000)
            return time.time() - t0
        for n in (1, 5, 4, 4):
            print(f'open Subject {n}: {open_subject(n):.2f}s')
        open_subject(2); print('html links:', pg.evaluate('[...document.querySelectorAll("#threadMessages .msgbody a")].map(a=>[a.textContent.trim().slice(0,12),a.getAttribute("href"),a.dataset.mailLink])'))
        open_subject(3); print('plain body:', pg.inner_text('#threadMessages .msgbody')[:120]); print('plain links:', pg.evaluate('document.querySelectorAll("#threadMessages .msgbody a").length'))
        b.close()
finally:
    env.close()
