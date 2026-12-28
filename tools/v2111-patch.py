#!/usr/bin/env python3
"""v2.11.1 frontend patch (idempotent): newmail listener, linkified plain text,
Ctrl-click opens system browser, toolbar order setting, avatar select chips.
Run: python3 tools/v2111-patch.py dist && python3 tools/rehash-assets.py dist"""
import sys,glob,re,os
d=sys.argv[1] if len(sys.argv)>1 else 'dist'
js=glob.glob(d+'/assets/index-*.js')[0]; css=glob.glob(d+'/assets/index-*.css')[0]
s=open(js,encoding='utf8').read(); c=open(css,encoding='utf8').read(); h=open(d+'/index.html',encoding='utf8').read()
def rep(src,a,b):
    assert src.count(a)==1,(a[:60],src.count(a))
    return src.replace(a,b)
if 'applyToolbarOrder' not in s:
    s=rep(s,'await listen("sync",r=>onSync(r.payload)),','await listen("sync",r=>onSync(r.payload)),await listen("newmail",r=>onNewMail(r.payload)),')
    s=rep(s,'initSpell(r),','initSpell(r),applyToolbarOrder(),renderToolbarOrder(),$("toolbarReset").onclick=resetToolbarOrder,')
    s=rep(s,'<pre class="plain">${esc(s.text||"(Message has no text.)")}</pre>','<pre class="plain">${linkify(esc(s.text||"(Message has no text.)"))}</pre>')
    s=rep(s,'/^https?:\\/\\//i.test(g)?openWeb({url:g}):','/^https?:\\/\\//i.test(g)?(r.ctrlKey||r.metaKey?openExternal(g):openWeb({url:g})):')
    s=rep(s,'select:{label:"Select",width:36,fixed:!0}','select:{label:"Select",width:48,fixed:!0}')
    s=rep(s,'case"select":return`<td><input type="checkbox" class="pick rowcheck" data-key="${esc(r.key)}" ${state.selected.has(r.key)?"checked":""} aria-label="Select"></td>`;',
      'case"select":{const on=state.selected.has(r.key);return`<td><button type="button" class="avchip ${on?"on":""}" data-pick="${esc(r.key)}" style="--avh:${avHue(r)}" aria-pressed="${on}" aria-label="Select this message" title="Select"><span class="avl">${esc(avInit(r))}</span><span class="avtick"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span></button></td>`}')
    s=rep(s,'if(r.target.closest("input.rowcheck")){',
      'const av=r.target.closest("[data-pick]");if(av){const on=!state.selected.has(e);on?state.selected.add(e):state.selected.delete(e),t.classList.toggle("selected",on),av.classList.toggle("on",on),av.setAttribute("aria-pressed",String(on)),updateSelectState();return}if(r.target.closest("input.rowcheck")){')
    new=r'''
function linkify(h){return h.replace(/(https?:\/\/|www\.)((?:(?!&(?:gt|lt|quot);)[^\s<>"])+)|([\w.+-]+@[\w-]+(?:\.[\w-]+)+)/gi,(m,p,rest,em)=>{if(em)return`<a class="autolink" data-mail-link="mailto:${em}" title="mailto:${em}">${em}</a>`;let t=m,tail="";const x=/[.,;:!?'*\]]+$|\)+$/.exec(t);if(x&&!(x[0][0]===")"&&t.includes("("))){tail=x[0];t=t.slice(0,-tail.length)}if(!/[.\/]/.test(t.replace(/^(https?:\/\/|www\.)/i,"")))return m;const u=/^www\./i.test(t)?"https://"+t:t;return`<a class="autolink" data-mail-link="${u}" title="${u}">${t}</a>${tail}`})}
function avInit(r){const raw=(["sent","drafts"].includes(roleOf(state.folder))&&r.to)||r.from||"",nm=raw.replace(/<[^>]*>/g,"").replace(/["']/g,"").trim()||raw.replace(/[<>"]/g,""),m=/[\p{L}\p{N}]/u.exec(nm);return(m?m[0]:"?").toUpperCase()}
function avHue(r){const raw=String((["sent","drafts"].includes(roleOf(state.folder))&&r.to)||r.from||"").toLowerCase();let x=0;for(let i=0;i<raw.length;i++)x=(x*31+raw.charCodeAt(i))>>>0;return x%360}
function onNewMail(p){if(!p||p.account&&p.account!==state.account)return;reloadFolders();state.view==="mail"&&!state.query&&!state.selected.size&&loadList();p.added>0&&toast(`${p.added} new message${p.added===1?"":"s"} in your Inbox.`)}
const TB={list:{box:".listactions",anchor:"selectAll",def:["archive","toInbox","delete","spam","markRead","markUnread","starSelected","convToggle","columnsBtn"],grp:[0,0,0,0,1,1,1,2,2],name:"Message list toolbar"},thread:{box:"#threadView .threadhead",anchor:"backMail",def:["tArchive","tTrash","tSpam","tUnread","tStar","tReply","tReplyAll","tForward","tPrint","tExpand"],grp:[0,0,0,0,0,1,1,1,1,1],name:"Conversation toolbar"}};
function tbOrder(k){const d=TB[k].def,sv=state.prefs.toolbar_order?.[k];if(!Array.isArray(sv))return d.slice();const o=[...new Set(sv.filter(x=>d.includes(x)))];return o.concat(d.filter(x=>!o.includes(x)))}
function applyToolbarOrder(){for(const k in TB){const T=TB[k],box=document.querySelector(T.box),an=$(T.anchor);if(!box||!an)continue;box.querySelectorAll(":scope>.sep").forEach(e=>e.remove());const mk=()=>{const e=document.createElement("span");e.className="sep";e.style.cssText="width:1px;height:22px;background:var(--line);margin:0 5px";return e};let ref=an,sp=mk();ref.after(sp);ref=sp;let last=-1;for(const id of tbOrder(k)){const el=$(id);if(!el)continue;const g=T.grp[T.def.indexOf(id)];if(last!==-1&&g!==last){sp=mk();ref.after(sp);ref=sp}el.parentNode!==box||ref.after(el);ref=el;last=g}}}
function renderToolbarOrder(){const b=$("toolbarOrder");if(!b)return;b.textContent="";for(const k in TB){const T=TB[k],h=document.createElement("div");h.className="tbhead";h.textContent=T.name;b.append(h);const ord=tbOrder(k);ord.forEach((id,i)=>{const row=document.createElement("div");row.className="tbrow";const ic=document.createElement("span");ic.className="tbic";ic.innerHTML=$(id)?.innerHTML||"";const lb=document.createElement("span");lb.className="tbname";lb.textContent=$(id)?.getAttribute("aria-label")||id;row.append(ic,lb);for(const [dir,txt,ttl] of[[-1,"↑","Move earlier"],[1,"↓","Move later"]]){const bt=document.createElement("button");bt.type="button";bt.className="btnlabel tbmove";bt.textContent=txt;bt.title=ttl;bt.setAttribute("aria-label",`${ttl}: ${lb.textContent}`);const j=i+dir;bt.disabled=j<0||j>=ord.length;bt.onclick=()=>{const o=ord.slice();[o[i],o[j]]=[o[j],o[i]];state.prefs.toolbar_order={...(state.prefs.toolbar_order||{}),[k]:o};applyToolbarOrder();renderToolbarOrder();savePrefs().catch(()=>{})};row.append(bt)}b.append(row)})}}
function resetToolbarOrder(){delete state.prefs.toolbar_order;applyToolbarOrder();renderToolbarOrder();savePrefs().catch(()=>{})}
'''
    s=rep(s,'async function savePrefs(){',new+'async function savePrefs(){')
    open(js,'w',encoding='utf8').write(s)
if 'toolbarOrder' not in h:
    row='''<div class="settingsrow stack"><label>Toolbar buttons<span class="hint">Use the arrows to change the order of the toolbar buttons.</span></label><div id="toolbarOrder" class="tborder"></div><div><button type="button" class="btnlabel" id="toolbarReset">Restore default order</button></div></div>
        '''
    h=rep(h,'<div class="settingsrow"><label>Default compose font',row+'<div class="settingsrow"><label>Default compose font')
    open(d+'/index.html','w',encoding='utf8').write(h)
if 'avchip' not in c:
    c+='''
.avchip{width:28px;height:28px;border-radius:50%;border:0;padding:0;cursor:pointer;position:relative;display:inline-grid;place-items:center;background:hsl(var(--avh) 45% 42%);color:#fff;font:600 13px/1 inherit;vertical-align:middle}
.avchip .avtick{position:absolute;inset:0;display:none;place-items:center;border-radius:50%;background:var(--accent)}
.avchip.on .avtick{display:grid}
.avchip .avtick svg{width:16px;height:16px;fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.avchip:hover:not(.on){box-shadow:0 0 0 2px var(--accent)}
.autolink,pre.plain a{color:var(--accent);text-decoration:underline;cursor:pointer}
.tborder{display:flex;flex-direction:column;gap:2px;max-width:420px}
.tbhead{font-weight:600;margin:8px 0 2px}
.tbrow{display:flex;align-items:center;gap:8px;padding:2px 4px;border-radius:6px}
.tbrow:hover{background:var(--hover,rgba(127,127,127,.12))}
.tbic{width:22px;display:inline-grid;place-items:center}
.tbname{flex:1}
.tbmove{padding:0 8px;min-width:28px}
'''
    open(css,'w',encoding='utf8').write(c)
print('patched')

# ---- v2.11.2: pastel avatars, Gravatar photos and domain logos ----
s=open(js,encoding='utf8').read(); c=open(css,encoding='utf8').read(); h=open(d+'/index.html',encoding='utf8').read()
if 'hydrateAvatars' not in s:
    s=rep(s,'syncConvButton(),updateSelectState()}function rowHtml','syncConvButton(),updateSelectState(),hydrateAvatars()}function rowHtml')
    s=rep(s,'data-pick="${esc(r.key)}" style="--avh:${avHue(r)}"','data-pick="${esc(r.key)}" data-em="${esc(avEmail(r))}" style="--avh:${avHue(r)}"')
    s=rep(s,'initSpell(r),applyToolbarOrder(),','initSpell(r),$("avatarPhotos").checked=r.avatar_photos!==!1,$("avatarPhotos").onchange=()=>{savePrefs().catch(()=>{}),renderList()},applyToolbarOrder(),')
    s=rep(s,'spell_words:spellWords,','spell_words:spellWords,avatar_photos:$("avatarPhotos").checked,')
    new=r'''
const FREEMAIL=new Set(["gmail.com","googlemail.com","yahoo.com","hotmail.com","outlook.com","live.com","icloud.com","me.com","aol.com","msn.com","proton.me","protonmail.com","qq.com","163.com","126.com","yahoo.com.my","yahoo.com.sg","gmx.com","mail.com"]);
const avMem=new Map;let avStore=null;
function avLoad(){if(avStore)return avStore;try{avStore=JSON.parse(localStorage.getItem("wd-avatars-v1")||"{}")}catch{avStore={}}return avStore}
function avSave(){try{const k=Object.keys(avStore);if(k.length>6000)for(const x of k.slice(0,1500))delete avStore[x];localStorage.setItem("wd-avatars-v1",JSON.stringify(avStore))}catch{}}
function avEmail(r){if(!["sent","drafts"].includes(roleOf(state.folder))&&r.email&&r.email.includes("@"))return r.email.trim().toLowerCase();const raw=String((["sent","drafts"].includes(roleOf(state.folder))&&r.to)||r.from||""),m=/<([^>]+@[^>]+)>/.exec(raw)||/([\w.+-]+@[\w-]+(?:\.[\w-]+)+)/.exec(raw);return m?m[1].trim().toLowerCase().split(",")[0]:""}
async function avSha(e){if(avMem.has("h:"+e))return avMem.get("h:"+e);const b=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(e)),x=[...new Uint8Array(b)].map(v=>v.toString(16).padStart(2,"0")).join("");avMem.set("h:"+e,x);return x}
function avTry(url){return new Promise(ok=>{const i=new Image;i.referrerPolicy="no-referrer";i.onload=()=>ok(i.naturalWidth>1?i:null);i.onerror=()=>ok(null);i.src=url})}
async function avResolve(e){const st=avLoad(),t=st[e];if(t&&t[0]==="n"&&Date.now()-t[1]<6048e5)return null;const dom=e.split("@")[1]||"";if(!t||t[0]==="n"){const g=await avTry(`https://gravatar.com/avatar/${await avSha(e)}?s=64&d=404`);if(g)return st[e]=["g",Date.now()],avSave(),{img:g,logo:!1}}else if(t[0]==="g"){const g=await avTry(`https://gravatar.com/avatar/${await avSha(e)}?s=64&d=404`);if(g)return{img:g,logo:!1}}if(dom&&!FREEMAIL.has(dom)){const l=await avTry(`https://icons.duckduckgo.com/ip3/${dom}.ico`);if(l)return st[e]=["d",Date.now()],avSave(),{img:l,logo:!0}}st[e]=["n",Date.now()];avSave();return null}
function avPaint(chip,res){if(!res||chip.querySelector(".avimg"))return;const i=res.img.cloneNode();i.className="avimg"+(res.logo?" logo":"");i.alt="";chip.insertBefore(i,chip.querySelector(".avtick"));chip.classList.add("hasimg")}
function hydrateAvatars(){if(state.prefs.avatar_photos===!1&&!(document.getElementById("avatarPhotos")?.checked))return;if(!$("avatarPhotos").checked||!window.crypto?.subtle)return;document.querySelectorAll(".avchip[data-em]").forEach(ch=>{const e=ch.dataset.em;if(!e||ch.querySelector(".avimg"))return;if(avMem.has(e)){avPaint(ch,avMem.get(e));return}avMem.set(e,null);avResolve(e).then(res=>{avMem.set(e,res);document.querySelectorAll(".avchip").forEach(x=>{x.dataset.em===e&&avPaint(x,res)})}).catch(()=>{})})}
'''
    s=rep(s,'async function savePrefs(){',new+'async function savePrefs(){')
    open(js,'w',encoding='utf8').write(s)
if 'avatarPhotos' not in h:
    row='''<div class="settingsrow"><label for="avatarPhotos">Sender photos and logos<span class="hint">Shows the sender's Gravatar photo, or the company logo for business addresses, in place of the initial. Looks up the sender's address (as a hash) at gravatar.com and duckduckgo.com; results are cached. Turn off to keep every lookup offline.</span></label><input id="avatarPhotos" type="checkbox" class="pick"></div>
        '''
    h=rep(h,'<div class="settingsrow stack"><label>Toolbar buttons',row+'<div class="settingsrow stack"><label>Toolbar buttons')
    open(d+'/index.html','w',encoding='utf8').write(h)
if 'avimg' not in c:
    c+='''
.avchip{background:hsl(var(--avh) 60% 86%);color:hsl(var(--avh) 45% 26%)}
body.dark .avchip{background:hsl(var(--avh) 35% 30%);color:hsl(var(--avh) 60% 88%)}
.avchip .avimg{position:absolute;inset:0;width:100%;height:100%;border-radius:50%;object-fit:cover}
.avchip .avimg.logo{object-fit:contain;background:#fff;padding:5px;box-sizing:border-box}
.avchip.on .avimg{opacity:.35}
'''
    open(css,'w',encoding='utf8').write(c)
print('patched 2')
