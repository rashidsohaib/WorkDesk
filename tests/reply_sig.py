import json, os, subprocess, sys, time, urllib.request
BIN = sys.argv[1]; HOME = '/tmp/wdsig'
subprocess.run(['rm', '-rf', HOME]); os.makedirs(HOME + '/data'); os.makedirs(HOME + '/cfg')
imap = subprocess.Popen([sys.executable, os.path.dirname(os.path.abspath(__file__)) + '/fake_imap.py', '14147', HOME + '/imap.log'], env=dict(os.environ, WD_SIGTEST='1'))
time.sleep(0.8)
env = dict(os.environ, HOME=HOME, XDG_DATA_HOME=HOME + '/data', XDG_CONFIG_HOME=HOME + '/cfg', WORKDESK_SHELL='electron', MAILDESK_IMAP_ADDR='127.0.0.1:14147')
app = subprocess.Popen([BIN], env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
ready = json.loads(app.stdout.readline().decode().split(' ', 1)[1]); P, T = ready['port'], ready['token']
def rpc(cmd, **a):
    r = urllib.request.Request(f'http://127.0.0.1:{P}/rpc/{cmd}', data=json.dumps(a).encode(), headers={'X-WD': '1', 'Cookie': f'wd={T}', 'Content-Type': 'application/json'})
    j = json.loads(urllib.request.urlopen(r, timeout=60).read())
    if 'err' in j: raise Exception(j['err'])
    return j['ok']
U = 'me@gmail.com'
rpc('save_credentials', username=U, appPassword='x'); rpc('list_folders', username=U, refresh=True); rpc('sync_folder_now', username=U, folder='INBOX')
rpc('save_preferences', preferences=dict(identity=U, page_size=25, signatures={U: '<p>Support team NEWSIG</p>'}))
from playwright.sync_api import sync_playwright
ok = True
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900})
        pg.goto(f'http://127.0.0.1:{P}/?t={T}'); pg.wait_for_timeout(2500)
        for btn in ('#tReply', '#tReplyAll'):
            pg.goto(f'http://127.0.0.1:{P}/?t={T}'); pg.wait_for_timeout(2500); pg.locator('#mailRows > *', has_text='Subject 1').first.click(); pg.wait_for_timeout(1800)
            pg.click(btn); pg.wait_for_timeout(1500)
            html = pg.evaluate('document.getElementById("editor").innerHTML'); txt = pg.inner_text('#editor')
            q = pg.evaluate('document.querySelector("#editor [data-maildesk-quote]").innerText')
            own = pg.evaluate('(()=>{const q=document.querySelector("#editor [data-maildesk-quote]");return [...document.querySelectorAll("#editor [data-maildesk-signature]")].filter(x=>!q.contains(x)).map(x=>x.innerText)})()')
            checks = {'quote keeps body': 'We discussed this last night' in q, 'quote keeps old signature': 'OLDSIG' in q, 'quote has no NEWSIG': 'NEWSIG' not in q, 'own signature present once': len(own) == 1 and 'NEWSIG' in own[0]}
            print(btn, checks); ok &= all(checks.values())
            if btn == '#tReply': pg.screenshot(path='/tmp/shots/13-reply-signature.png')
        b.close()
finally:
    app.kill(); imap.kill()
print('REPLY SIG', 'OK' if ok else 'FAIL'); sys.exit(0 if ok else 1)
