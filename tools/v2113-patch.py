#!/usr/bin/env python3
"""v2.11.3 frontend patch (idempotent, run after v2111-patch.py): "Move to…" button."""
import sys,glob
d=sys.argv[1] if len(sys.argv)>1 else 'dist'
js=glob.glob(d+'/assets/index-*.js')[0]; css=glob.glob(d+'/assets/index-*.css')[0]
s=open(js,encoding='utf8').read(); c=open(css,encoding='utf8').read(); h=open(d+'/index.html',encoding='utf8').read()
def rep(src,a,b):
    assert src.count(a)==1,(a[:70],src.count(a)); return src.replace(a,b)
if 'moveDialog' not in s:
    s=rep(s,'"spam","markRead","markUnread","starSelected","convToggle"','"spam","moveTo","markRead","markUnread","starSelected","convToggle"')   # TB.list.def
    s=rep(s,'grp:[0,0,0,0,1,1,1,2,2]','grp:[0,0,0,0,0,1,1,1,2,2]')
    s=rep(s,'"tSpam","tUnread"','"tSpam","tMove","tUnread"')
    s=rep(s,'grp:[0,0,0,0,0,1,1,1,1,1]','grp:[0,0,0,0,0,0,1,1,1,1,1]')
    s=rep(s,'for(const a of["archive","toInbox","delete","spam","markRead"','for(const a of["archive","toInbox","delete","spam","moveTo","markRead"')
    s=rep(s,'initSpell(r),','initSpell(r),$("moveTo").onclick=()=>moveDialog(selectedItems()),$("tMove").onclick=()=>{const q=state.thread;q&&moveDialog([{...q.item,refs:threadRefsForRemoval()}],()=>closeThread(q,!1))},')
    new=r'''
function moveDestinations(){const out=[];for(const f of state.folders.filter(f=>f.selectable)){if(f.name===state.folder&&!state.query)continue;const role=f.role;if(["sent","drafts"].includes(role))continue;let target=f.name,label=f.display;if(role==="all"){target="archive";label="All Mail (archive)"}else if(["inbox","spam","trash"].includes(role))target=role;out.push({target,label,role})}return out}
function moveDialog(items,after){items=(items||[]).filter(Boolean);if(!items.length)return;const ds=moveDestinations(),n=items.length;openModal(`Move ${n} ${state.grouped?"conversation":"message"}${n===1?"":"s"} to…`,'<div class="movelist">'+ds.map((d,i)=>`<label class="moveopt"><input type="radio" name="dest" value="${i}"> ${icon(ROLE_ICON[d.role]||"label","ic-sm")} <span>${esc(d.label)}</span></label>`).join("")+"</div>","Move",async v=>{const d=ds[Number(v.dest)];if(v.dest===void 0||!d)throw new Error("Choose a folder first.");const a=state.account;queueAction(items,`Moved to ${d.label}`,()=>call("move_messages",{username:a,refs:refsOf(items),target:d.target}));after&&after()})}
'''
    s=rep(s,'async function savePrefs(){',new+'async function savePrefs(){')
    open(js,'w',encoding='utf8').write(s)
if 'id="moveTo"' not in h:
    h=rep(h,'''<button class="iconbtn flat" id="spam" title="Report spam" aria-label="Report spam"><i data-icon="spam"></i></button>''','''<button class="iconbtn flat" id="spam" title="Report spam" aria-label="Report spam"><i data-icon="spam"></i></button>
          <button class="iconbtn flat" id="moveTo" title="Move to…" aria-label="Move to…" disabled><i data-icon="folder"></i></button>''')
    h=rep(h,'''<button class="iconbtn flat" id="tSpam" title="Report spam" aria-label="Report spam"><i data-icon="spam"></i></button>''','''<button class="iconbtn flat" id="tSpam" title="Report spam" aria-label="Report spam"><i data-icon="spam"></i></button>
        <button class="iconbtn flat" id="tMove" title="Move to…" aria-label="Move to…"><i data-icon="folder"></i></button>''')
    open(d+'/index.html','w',encoding='utf8').write(h)
if 'moveopt' not in c:
    c+='''
.modal .movelist{display:grid;grid-template-columns:1fr;gap:4px;max-height:52vh;overflow:auto;padding:2px}
.modal .movelist label.moveopt{display:flex;flex-direction:row;align-items:center;gap:8px;margin:0;padding:7px 10px;border:1px solid var(--line,rgba(127,127,127,.25));border-radius:8px;cursor:pointer;line-height:1.2;min-width:0}
.modal .movelist label.moveopt input{width:auto;margin:0;flex:none;accent-color:var(--accent)}
.modal .movelist label.moveopt .ic,.modal .movelist label.moveopt svg{flex:none}
.modal .movelist label.moveopt span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.modal .movelist label.moveopt:hover{background:var(--hover,rgba(127,127,127,.12))}
.modal .movelist label.moveopt:has(input:checked){border-color:var(--accent);background:color-mix(in srgb,var(--accent) 12%,transparent)}
'''
    open(css,'w',encoding='utf8').write(c)

s=open(js,encoding='utf8').read()
if 'spellKick' not in s:
    s=rep(s,'renderSpellWords();applySpell(!1)}','renderSpellWords();applySpell(!1);[2500,6e3,12e3,25e3].forEach(ms=>setTimeout(spellKick,ms))}function spellKick(){const c=spellCfg();if(!c.enabled)return;for(const id of["editor","notesEditor"]){const e=$(id);e&&e!==document.activeElement&&(e.spellcheck=!1,e.spellcheck=!0)}applySpell(!1)}')
    s=rep(s,'wdElectron.on("spell-status",showSpellStatus)','wdElectron.on("spell-status",r=>{showSpellStatus(r),r&&r.state==="ready"&&setTimeout(spellKick,300)})')
    # inline images must survive reply / forward quoting
    s=rep(s,'n=r.html&&r.html.trim()?sanitizeForEditor(r.html)','n=r.html&&r.html.trim()?sanitizeForEditor(withInlineImages(r.html,r.attachments))')
    open(js,'w',encoding='utf8').write(s)
print('patched v2113')

# ---- v2.11.8: thin circle outline around icons (Settings → Icon set) ----
s=open(js,encoding='utf8').read(); c=open(css,encoding='utf8').read(); h=open(d+'/index.html',encoding='utf8').read()
if 'iconRing' not in s:
    s=rep(s,'setIconPack($("iconPackSelect").value),initSpell(r),','setIconPack($("iconPackSelect").value),$("iconRing").checked=r.icon_ring===!0,document.documentElement.dataset.iconring=r.icon_ring===!0?"1":"0",$("iconRing").onchange=()=>{document.documentElement.dataset.iconring=$("iconRing").checked?"1":"0",savePrefs().catch(()=>{})},initSpell(r),')
    s=rep(s,'icon_pack:$("iconPackSelect").value,','icon_pack:$("iconPackSelect").value,icon_ring:$("iconRing").checked,')
    open(js,'w',encoding='utf8').write(s)
if 'id="iconRing"' not in h:
    h=rep(h,'<div class="settingsrow"><label>Icon set</label>','<div class="settingsrow"><label for="iconRing">Circle outline around icons<span class="hint">Draws a thin circle around every icon in the interface.</span></label><input id="iconRing" type="checkbox" class="pick"></div><div class="settingsrow"><label>Icon set</label>')
    open(d+'/index.html','w',encoding='utf8').write(h)
if 'data-iconring' not in c:
    c+='''
:root[data-iconring="1"] svg.ic,:root[data-iconring="1"] img.ic.favicon{box-sizing:content-box;padding:3px;margin:-4px;border:1px solid color-mix(in srgb,currentColor 55%,transparent);border-radius:50%}
:root[data-iconring="1"] .avchip svg,:root[data-iconring="1"] .avtick svg{border:0;padding:0;margin:0}
'''
    open(css,'w',encoding='utf8').write(c)

# ---- v2.11.9: Browser settings (web tabs): zoom, min font, language, fonts, download folder, clear cache / site data ----
s=open(js,encoding='utf8').read(); h=open(d+'/index.html',encoding='utf8').read(); c=open(css,encoding='utf8').read()
if 'initBrowser' not in s:
    s=rep(s,'initSpell(r),','initSpell(r),initBrowser(),')
    new=r'''
const BLANGS={"":"Browser default","en-US":"English (US)","en-GB":"English (UK)","en-AU":"English (Australia)","ms":"Bahasa Melayu","zh-CN":"中文 (简体)","zh-TW":"中文 (繁體)","id":"Bahasa Indonesia","ta":"தமிழ்","ja":"日本語","ko":"한국어","fr":"Français","de":"Deutsch","es":"Español","pt-BR":"Português (Brasil)","ar":"العربية","hi":"हिन्दी"};
const BFONTS=["Arial","Helvetica","Verdana","Tahoma","Trebuchet MS","Segoe UI","Calibri","Georgia","Times New Roman","Cambria","Palatino Linotype","Courier New","Consolas","Lucida Console","Roboto","Open Sans","Noto Sans","Noto Serif","Noto Sans Mono","DejaVu Sans","DejaVu Serif","DejaVu Sans Mono","Liberation Sans","Liberation Serif","Liberation Mono","Ubuntu","Inter","Cantarell","Fira Sans","Fira Code","Source Sans Pro","Source Code Pro","JetBrains Mono"];
let bCfg=null,bTimer=0;
function bCollect(){const g=i=>$(i).value;return{zoom:+g("bZoom"),minFont:+g("bMinFont"),lang:g("bLang"),fontStd:g("bFontStd").trim(),fontSerif:g("bFontSerif").trim(),fontSans:g("bFontSans").trim(),fontMono:g("bFontMono").trim(),sizeStd:+g("bSizeStd"),sizeMono:+g("bSizeMono"),downloadDir:bCfg?bCfg.downloadDir:""}}
function bFill(r){bCfg=r;$("bZoom").value=String(r.zoom);$("bMinFont").value=String(r.minFont);$("bLang").value=r.lang;$("bFontStd").value=r.fontStd;$("bFontSerif").value=r.fontSerif;$("bFontSans").value=r.fontSans;$("bFontMono").value=r.fontMono;$("bSizeStd").value=String(r.sizeStd);$("bSizeMono").value=String(r.sizeMono);$("bDir").value=r.downloadDir||r.defaultDownloads||""}
function bSave(){if(!window.wdElectron)return;clearTimeout(bTimer);bTimer=setTimeout(async()=>{try{const r=await wdElectron.invoke("browser_set",bCollect());bCfg={...bCfg,...r};$("bStatus").textContent="Saved. Zoom and language apply now; fonts and minimum size apply to tabs opened from now on."}catch(e){$("bStatus").textContent=String(e)}},350)}
function initBrowser(){const root=$("bZoom");if(!root||!window.wdElectron)return;if(!root.dataset.ready){root.dataset.ready="1";const fill=(id,list,fmt)=>{const el=$(id);el.innerHTML=list.map(v=>`<option value="${v}">${fmt(v)}</option>`).join("")};fill("bMinFont",[0,9,10,11,12,14,16,18,20,24],v=>v?v+" px":"None");fill("bSizeStd",[10,11,12,13,14,15,16,17,18,20,22,24,28,32],v=>v+" px");fill("bSizeMono",[10,11,12,13,14,15,16,18,20,22,24],v=>v+" px");$("bLang").innerHTML=Object.entries(BLANGS).map(([k,v])=>`<option value="${k}">${v}</option>`).join("");$("bFontList").innerHTML=BFONTS.map(f=>`<option value="${f}">`).join("");$("bZoom").onchange=()=>{let v=Math.round(+$("bZoom").value);Number.isFinite(v)&&v>0||(v=100);$("bZoom").value=String(Math.min(300,Math.max(50,v)));bSave()};for(const id of["bMinFont","bLang","bSizeStd","bSizeMono"])$(id).onchange=bSave;for(const id of["bFontStd","bFontSerif","bFontSans","bFontMono"])$(id).onchange=bSave;$("bDirPick").onclick=async()=>{try{const p=await wdElectron.invoke("browser_pick_dir");if(p){bCfg.downloadDir=p;$("bDir").value=p;bSave()}}catch(e){$("bStatus").textContent=String(e)}};$("bDirReset").onclick=()=>{bCfg.downloadDir="";$("bDir").value=bCfg.defaultDownloads||"";bSave()};$("bClearCache").onclick=async()=>{try{$("bStatus").textContent=await wdElectron.invoke("browser_clear",{what:"cache"})?"Cache cleared.":""}catch(e){$("bStatus").textContent=String(e)}};$("bClearData").onclick=async()=>{try{$("bStatus").textContent=await wdElectron.invoke("browser_clear",{what:"site-data"})?"Cookies and site data cleared. Reload your web tabs.":""}catch(e){$("bStatus").textContent=String(e)}}}wdElectron.invoke("browser_get").then(bFill).catch(()=>{})}
'''
    s=rep(s,'async function savePrefs(){',new+'async function savePrefs(){')
    open(js,'w',encoding='utf8').write(s)
if 'id="bZoom"' not in h:
    row=lambda lab,hint,ctl:f'<div class="settingsrow"><label>{lab}'+(f'<span class="hint">{hint}</span>' if hint else '')+f'</label>{ctl}</div>\n        '
    fi=lambda id,ph:f'<input id="{id}" list="bFontList" placeholder="{ph}" autocomplete="off" spellcheck="false">'
    html='<h2>Browser settings</h2>\n        '
    html+='<p class="sub" style="margin:0 0 6px">For the website tabs (Meet, Calendar, WhatsApp and your bookmarks). Mail is not affected.</p>\n        '
    html+=row('Page zoom','Type any value from 50 to 300, for example 105. Applies to every website tab.','<span class="bzoom"><input id="bZoom" type="number" min="50" max="300" step="1" inputmode="numeric"> %</span>')
    html+=row('Minimum font size','Text smaller than this is enlarged. Applies to tabs opened from now on.','<select id="bMinFont"></select>')
    html+=row('Page language','Language websites are asked to use.','<select id="bLang"></select>')
    html+=row('Standard font','Leave empty for the browser default. Fonts apply to tabs opened from now on; close and reopen a tab to see a change.',fi('bFontStd','Browser default'))
    html+=row('Serif font','',fi('bFontSerif','Browser default'))
    html+=row('Sans-serif font','',fi('bFontSans','Browser default'))
    html+=row('Fixed-width font','',fi('bFontMono','Browser default'))
    html+=row('Font size','Default size of page text.','<select id="bSizeStd"></select>')
    html+=row('Fixed-width font size','','<select id="bSizeMono"></select>')
    html+=row('Download folder','Where files downloaded from website tabs are saved.','<span class="bdir"><input id="bDir" readonly><button type="button" class="btnlabel" id="bDirPick">Choose…</button><button type="button" class="btnlabel" id="bDirReset">Default</button></span>')
    html+=row('Cache','Removes cached pages and images of the website tabs. You stay signed in.','<button type="button" class="btnlabel" id="bClearCache">Clear cache</button>')
    html+=row('Cookies and site data','Signs you out of every website opened in WorkDesk.','<button type="button" class="btnlabel" id="bClearData">Clear cookies and site data</button>')
    html+='<div class="settingsrow"><span class="hint" id="bStatus" role="status"></span><datalist id="bFontList"></datalist></div>\n        '
    h=rep(h,'<h2>Bookmarks</h2>',html+'<h2>Bookmarks</h2>')
    open(d+'/index.html','w',encoding='utf8').write(h)
if '.bzoom' not in c:
    c+='''
.bzoom{display:inline-flex;align-items:center;gap:6px}
.bzoom input{width:84px;text-align:right}
:root[data-iconring="1"] .brand svg.ic,:root[data-iconring="1"] #tabs .tab>svg.ic,:root[data-iconring="1"] #tableHead svg.ic,:root[data-iconring="1"] #mailRows svg.ic[data-ic="attach"]{border:0;padding:0;margin:0;border-radius:0}
'''
    open(css,'w',encoding='utf8').write(c)
if '.bdir' not in c:
    c+='''
.bdir{display:flex;gap:6px;align-items:center;min-width:0;max-width:440px;flex:1;justify-content:flex-end}
.bdir input{flex:1;min-width:0}
'''
    open(css,'w',encoding='utf8').write(c)
