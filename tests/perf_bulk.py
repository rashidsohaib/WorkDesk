import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Env
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
t0 = time.time(); env = Env(sys.argv[1], 'bulk', 14151, env=dict(WD_BULK=str(N)))
try:
    print(f'initial sync of {N}: {time.time()-t0:.1f}s')
    def T(label, cmd, **a):
        t = time.time(); r = env.rpc(cmd, username=env.user, **a); print(f'{label}: {time.time()-t:.3f}s'); return r
    t = time.time(); env.rpc('sync_folder_now', username=env.user, folder='[Gmail]/All Mail'); print(f'sync All Mail: {time.time()-t:.1f}s')
    for grouped in (True, False):
        r = T(f'list INBOX grouped={grouped}', 'list_page', folder='INBOX', grouped=grouped, sort='date', desc=True, page=1, page_size=50)
        print('  items', len(r['items']), 'total', r['total'])
    T('list page 3', 'list_page', folder='INBOX', grouped=True, sort='date', desc=True, page=3, page_size=50)
    T('list All Mail', 'list_page', folder='[Gmail]/All Mail', grouped=True, sort='date', desc=True, page=1, page_size=50)
    T('sync INBOX again (no change)', 'sync_folder_now', folder='INBOX')
finally:
    env.close()
