#!/usr/bin/env python3
"""Give the built frontend assets new content-hash file names and point index.html at them.

The backend serves /assets/* with `Cache-Control: immutable, max-age=1 year`, so a changed file that keeps its name is
never re-fetched by an existing install (it keeps showing the old UI). Run this after EVERY edit of dist/assets/*.
Usage: python3 tools/rehash-assets.py [dist-dir]
"""
import glob, hashlib, os, re, sys
dist = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'dist')
html_f = os.path.join(dist, 'index.html'); html = open(html_f, encoding='utf8').read()
for ext in ('js', 'css'):
    for f in glob.glob(os.path.join(dist, 'assets', f'index-*.{ext}')):
        data = open(f, 'rb').read(); h = hashlib.sha256(data).hexdigest()[:8]
        old = os.path.basename(f); new = f'index-{h}.{ext}'
        if old != new:
            os.rename(f, os.path.join(dist, 'assets', new)); html = html.replace(old, new); print(old, '->', new)
open(html_f, 'w', encoding='utf8').write(html)
