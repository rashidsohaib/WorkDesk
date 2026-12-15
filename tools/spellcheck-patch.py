#!/usr/bin/env python3
"""Add spell-check settings (language US/UK/AU, on/off, personal dictionary) to the built frontend. Idempotent.
Usage: python3 tools/spellcheck-patch.py [dist-dir]   (then rehashes the assets)
The checking itself is Chromium's built-in spellchecker, driven from electron/main.js (IPC 'wd-spell')."""
import glob, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); DIST = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'dist')
JS_FN = r'''let spellWords=[];
function spellCfg(){return{enabled:$("spellEnabled").checked,lang:$("spellLang").value,words:spellWords}}
function showSpellStatus(s){const e=$("spellStatus");if(!e)return;if(!$("spellEnabled").checked){e.textContent="Spell check is off.";return}if(!s||s.lang&&s.lang!==$("spellLang").value)return;e.textContent=s.state==="ready"?"Dictionary ready.":s.state==="failed"?"The dictionary could not be downloaded. Connect to the internet once (it is then kept on this computer).":"Preparing the dictionary…"}
function renderSpellWords(){const b=$("spellWords");b.textContent="";spellWords.forEach(w=>{const s=document.createElement("span");s.className="spellchip";s.append(w);const x=document.createElement("button");x.type="button";x.title="Remove";x.setAttribute("aria-label","Remove "+w);x.textContent="×";x.onclick=()=>{spellWords=spellWords.filter(v=>v!==w);renderSpellWords();applySpell(!0)};s.append(x);b.append(s)});$("spellEmpty").hidden=spellWords.length>0}
function addSpellWord(w){w=String(w||"").trim();if(!w||w.length>64||/\s/.test(w)||spellWords.includes(w))return!1;spellWords.push(w);spellWords.sort((a,b)=>a.localeCompare(b));renderSpellWords();applySpell(!0);return!0}
function applySpell(save){const c=spellCfg(),ed=$("editor"),nt=$("notesEditor");ed&&(ed.spellcheck=c.enabled);nt&&(nt.spellcheck=c.enabled);$("spellLang").disabled=!c.enabled;window.wdElectron&&wdElectron.spell&&wdElectron.spell(c).then(showSpellStatus).catch(()=>{});showSpellStatus({lang:c.lang,state:"loading"});save&&typeof savePrefs=="function"&&savePrefs()}
function initSpell(r){$("spellEnabled").checked=r.spell_enabled!==!1;$("spellLang").value=["en-US","en-GB","en-AU"].includes(r.spell_lang)?r.spell_lang:"en-US";spellWords=Array.isArray(r.spell_words)?r.spell_words.map(String):[];renderSpellWords();applySpell(!1)}
function wireSpell(){$("spellEnabled").onchange=()=>applySpell(!0);$("spellLang").onchange=()=>applySpell(!0);const add=()=>{const i=$("spellWordInput");addSpellWord(i.value)&&(i.value="");i.focus()};$("spellAdd").onclick=add;$("spellWordInput").onkeydown=e=>{e.key==="Enter"&&(e.preventDefault(),add())};if(window.wdElectron){wdElectron.on("spell-word",addSpellWord);wdElectron.on("spell-status",showSpellStatus)}}
'''
HTML = '''<div class="settingsrow"><label>Spell check<span class="hint">Underlines misspelled words in the message body and in Notepad while you type. Right-click a word for suggestions or to add it to your dictionary.</span></label><input id="spellEnabled" type="checkbox" class="pick" checked></div>
        <div class="settingsrow"><label>Spelling language<span class="hint" id="spellStatus"></span></label><select id="spellLang"><option value="en-US">English (US)</option><option value="en-GB">English (UK)</option><option value="en-AU">English (Australia)</option></select></div>
        <div class="settingsrow stack"><label>Personal dictionary<span class="hint">Words listed here are never underlined. Add names, company terms or Malay words.</span></label>
          <div class="spelladd"><input id="spellWordInput" type="text" placeholder="Add a word" maxlength="64" spellcheck="false" autocomplete="off"><button type="button" class="btn" id="spellAdd">Add</button></div>
          <div class="spellwords" id="spellWords"></div><div class="hint" id="spellEmpty">No words added yet.</div></div>
        '''
CSS = '\n.spelladd{display:flex;gap:8px;width:100%}.spelladd input{flex:1;min-width:0}.spellwords{display:flex;flex-wrap:wrap;gap:6px;max-height:180px;overflow-y:auto;width:100%}.spellchip{display:inline-flex;align-items:center;gap:4px;padding:2px 4px 2px 10px;border:1px solid var(--line);border-radius:14px;background:var(--panel2);font-size:13px}.spellchip button{border:0;background:none;cursor:pointer;color:var(--muted);font-size:16px;line-height:1;padding:0 4px}.spellchip button:hover{color:var(--text)}\n'
jsf = glob.glob(os.path.join(DIST, 'assets', 'index-*.js'))[0]; js = open(jsf, encoding='utf8').read()
if 'function initSpell' not in js:
    a = js.index('const ALLOWED=new Set'); js = js[:a] + JS_FN + js[a:]
    for old, new in [('icon_pack:$("iconPackSelect").value,', 'icon_pack:$("iconPackSelect").value,spell_enabled:$("spellEnabled").checked,spell_lang:$("spellLang").value,spell_words:spellWords,'),
                     ('setIconPack($("iconPackSelect").value),$("pageSize")', 'setIconPack($("iconPackSelect").value),initSpell(r),$("pageSize")'),
                     ('$("themeSelect").onchange=applyTheme;', '$("themeSelect").onchange=applyTheme;wireSpell();')]:
        assert js.count(old) == 1, old; js = js.replace(old, new)
    open(jsf, 'w', encoding='utf8').write(js)
cssf = glob.glob(os.path.join(DIST, 'assets', 'index-*.css'))[0]; css = open(cssf, encoding='utf8').read()
if '.spellchip' not in css: open(cssf, 'w', encoding='utf8').write(css + CSS)
hf = os.path.join(DIST, 'index.html'); h = open(hf, encoding='utf8').read()
if 'spellEnabled' not in h:
    m = re.search(r'<div class="iconpackprev" id="iconPackPreview">.*?</div>', h, re.S); assert m
    h = h[:m.end()] + '\n        ' + HTML + h[m.end():]
    # message body and Notepad are spell-checked (not the signature editor)
    for i in ('signatureEditor',):
        h = re.sub(r'(id="%s"[^>]*?)spellcheck="true"' % i, r'\1spellcheck="false"', h)
    open(hf, 'w', encoding='utf8').write(h)
subprocess.run([sys.executable, '-I', os.path.join(HERE, 'rehash-assets.py'), DIST])
