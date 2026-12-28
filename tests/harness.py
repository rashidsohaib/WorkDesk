"""Shared launcher for the browser-driven tests: fake Gmail IMAP + debug backend + Playwright page."""
import json, os, subprocess, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
class Env:
    def __init__(self, binary, name, port, env=None, prefs=None):
        self.home = f'/tmp/wd-{name}'; subprocess.run(['rm', '-rf', self.home]); os.makedirs(self.home + '/data'); os.makedirs(self.home + '/cfg')
        self.imap = subprocess.Popen([sys.executable, HERE + '/fake_imap.py', str(port), self.home + '/imap.log'], env=dict(os.environ, **(env or {})))
        time.sleep(0.8)
        e = dict(os.environ, HOME=self.home, XDG_DATA_HOME=self.home + '/data', XDG_CONFIG_HOME=self.home + '/cfg', WORKDESK_SHELL='electron', MAILDESK_IMAP_ADDR=f'127.0.0.1:{port}')
        self.app = subprocess.Popen([binary], env=e, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        r = json.loads(self.app.stdout.readline().decode().split(' ', 1)[1]); self.port, self.token = r['port'], r['token']
        self.user = 'me@gmail.com'
        self.rpc('save_credentials', username=self.user, appPassword='x'); self.rpc('list_folders', username=self.user, refresh=True); self.rpc('sync_folder_now', username=self.user, folder='INBOX')
        self.rpc('save_preferences', preferences=dict(identity=self.user, page_size=25, **(prefs or {})))
    def rpc(self, cmd, **a):
        r = urllib.request.Request(f'http://127.0.0.1:{self.port}/rpc/{cmd}', data=json.dumps(a).encode(), headers={'X-WD': '1', 'Cookie': f'wd={self.token}', 'Content-Type': 'application/json'})
        j = json.loads(urllib.request.urlopen(r, timeout=120).read())
        if 'err' in j: raise Exception(j['err'])
        return j['ok']
    @property
    def url(self): return f'http://127.0.0.1:{self.port}/?t={self.token}'
    def close(self):
        self.app.kill(); self.imap.kill()
