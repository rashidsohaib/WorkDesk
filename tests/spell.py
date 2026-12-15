import json, os, subprocess, sys, time, urllib.request
BIN = sys.argv[1]; HOME = '/tmp/wdspell'; PORT_IMAP = 14145
subprocess.run(['rm', '-rf', HOME]); os.makedirs(HOME + '/data'); os.makedirs(HOME + '/cfg')
imap = subprocess.Popen([sys.executable, os.path.dirname(os.path.abspath(__file__)) + '/fake_imap.py', str(PORT_IMAP), HOME + '/imap.log'], env=dict(os.environ, WD_DEMO='1'))
time.sleep(0.8)
env = dict(os.environ, HOME=HOME, XDG_DATA_HOME=HOME + '/data', XDG_CONFIG_HOME=HOME + '/cfg', WORKDESK_SHELL='electron', MAILDESK_IMAP_ADDR=f'127.0.0.1:{PORT_IMAP}')
app = subprocess.Popen([BIN], env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
ready = json.loads(app.stdout.readline().decode().split(' ', 1)[1]); P, T = ready['port'], ready['token']
def rpc(cmd, **a):
    r = urllib.request.Request(f'http://127.0.0.1:{P}/rpc/{cmd}', data=json.dumps(a).encode(), headers={'X-WD': '1', 'Cookie': f'wd={T}', 'Content-Type': 'application/json'})
    j = json.loads(urllib.request.urlopen(r, timeout=60).read())
    if 'err' in j: raise Exception(j['err'])
    return j['ok']
U = 'me@gmail.com'
rpc('save_credentials', username=U, appPassword='x'); rpc('list_folders', username=U, refresh=True); rpc('sync_folder_now', username=U, folder='INBOX')
rpc('save_preferences', preferences=dict(identity=U, page_size=25))
STUB = '''window.__spell=[];window.__h={};window.wdElectron=Object.assign({},window.wdElectron||{},{spell:c=>{window.__spell.push(JSON.parse(JSON.stringify(c)));return Promise.resolve({lang:c.lang,state:"ready"})},on:(n,cb)=>{window.__h[n]=cb;return()=>{}}});'''
from playwright.sync_api import sync_playwright
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch(); ctx = b.new_context(viewport={'width': 1280, 'height': 900}); ctx.add_init_script(STUB)
        pg = ctx.new_page(); pg.goto(f'http://127.0.0.1:{P}/?t={T}'); pg.wait_for_timeout(2500)
        last = lambda: pg.evaluate('window.__spell[window.__spell.length-1]')
        assert pg.evaluate('document.getElementById("editor").spellcheck') is True
        assert pg.evaluate('document.getElementById("notesEditor").spellcheck') is True and pg.evaluate('document.getElementById("signatureEditor").spellcheck') is False
        print('startup cfg', last())
        pg.click('#settingsBtn'); pg.wait_for_timeout(800)
        pg.select_option('#spellLang', 'en-GB'); pg.fill('#spellWordInput', 'Rashid'); pg.click('#spellAdd'); pg.fill('#spellWordInput', 'Sdn'); pg.keyboard.press('Enter')
        pg.evaluate('window.__h["spell-word"]("Diadem")'); pg.wait_for_timeout(500)
        print('after edits', last()); assert last()['lang'] == 'en-GB' and last()['words'] == ['Diadem', 'Rashid', 'Sdn']
        pg.locator('#settingsBtn').scroll_into_view_if_needed()
        pg.locator('#spellWords').scroll_into_view_if_needed(); pg.screenshot(path='/tmp/shots/10-spell-settings.png')
        pg.click('.spellchip:has-text("Sdn") button'); pg.wait_for_timeout(300); assert 'Sdn' not in last()['words']
        pg.click('#spellEnabled'); pg.wait_for_timeout(300); assert last()['enabled'] is False and pg.evaluate('document.getElementById("editor").spellcheck') is False
        pg.click('#spellEnabled'); pg.wait_for_timeout(300)
        # persistence: reload WITHOUT pressing Save
        pg.reload(); pg.wait_for_timeout(2500)
        print('after reload', last()); assert last()['lang'] == 'en-GB' and last()['words'] == ['Diadem', 'Rashid'] and last()['enabled']
        b.close()
finally:
    app.kill(); imap.kill()
print('SPELL UI OK')
