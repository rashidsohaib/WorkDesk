#!/usr/bin/env python3
"""v2.10.10: a reply/forward of a message that was itself sent from WorkDesk quoted that message together with its
data-maildesk-signature marker. updateComposeSignature() (and the "Insert signature" button) then found the QUOTED signature first
and replaced it with the sender's signature, so the quoted mail lost its own signature and the reply got none.
Fix: strip the marker from quoted HTML, and only ever look for the signature outside the quoted block. Idempotent."""
import glob, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); DIST = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'dist')
jsf = glob.glob(os.path.join(DIST, 'assets', 'index-*.js'))[0]; js = open(jsf, encoding='utf8').read()
EDITS = [
 # 1. quoted HTML must not carry our signature marker
 ('n=r.html&&r.html.trim()?sanitizeForEditor(r.html):', 'n=r.html&&r.html.trim()?sanitizeForEditor(r.html).replace(/ data-maildesk-(?:signature|quote)="yes"/g,""):'),
 # 2. only the signature outside the quote belongs to the new message
 ('e=r.querySelector("[data-maildesk-signature]");if(e)t?e.outerHTML=t:e.remove()', 'e=ownSignature(r);if(e)t?e.outerHTML=t:e.remove()'),
 ('$("editor").querySelector("[data-maildesk-signature]")?.remove()', 'ownSignature($("editor"))?.remove()'),
 ('function signatureHtml(r){', 'function ownSignature(r){return[...r.querySelectorAll("[data-maildesk-signature]")].find(t=>!t.closest("[data-maildesk-quote]"))}function signatureHtml(r){'),
]
if 'function ownSignature' not in js:
    for old, new in EDITS:
        assert js.count(old) == 1, old; js = js.replace(old, new)
    open(jsf, 'w', encoding='utf8').write(js)
subprocess.run([sys.executable, '-I', os.path.join(HERE, 'rehash-assets.py'), DIST])
