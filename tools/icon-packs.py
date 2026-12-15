#!/usr/bin/env python3
"""WorkDesk icon packs (selectable in Settings > Icon set).

  workdesk  - WorkDesk icon pack: the original line icons (tools/icons/workdesk.json)
  material  - Material Icons (Google, Apache-2.0; github.com/google/material-design-icons / fonts.google.com/icons), outlined
  symbols   - Material Symbols (Google, Apache-2.0; the family current Gmail uses), outlined, weight 400

Usage
  npm i @material-design-icons/svg @material-symbols/svg-400        (anywhere)
  python3 tools/icon-packs.py fetch <node_modules>                 -> writes tools/icons/material.json, symbols.json
  python3 tools/icon-packs.py build <pristine-dist> [out-dist]     -> patches the built frontend, then rehashes assets
`build` starts from a dist whose bundle still has the original `const ICONS={...}` block (or an already built one).
"""
import json, os, re, sys, glob, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ICONS_DIR = os.path.join(HERE, 'icons')
sys.path.insert(0, ICONS_DIR); from meta import MAP, BOOKMARK, TITLE
# Material Symbols naming differences vs classic Material Icons
SYM = {'drafts': 'draft', 'paragraph': 'format_paragraph', 'starFilled': 'star-fill', 'star': 'star'}

def path_of(f):
    svg = open(f, encoding='utf8').read()
    ds = [m for m in re.findall(r'<path\b([^>]*)/?>', svg) if 'fill="none"' not in m]
    return ' '.join(re.search(r'\bd="([^"]+)"', a).group(1) for a in ds)

def fetch(nm):
    classic = os.path.join(nm, '@material-design-icons', 'svg'); sym = os.path.join(nm, '@material-symbols', 'svg-400', 'outlined')
    mat, sy = {}, {}
    for k, (style, name) in MAP.items():
        mat[k] = path_of(os.path.join(classic, style, name + '.svg'))
        cand = [SYM[k]] if k in SYM else []
        cand += [name.replace('_', '-') and name, name + ('-fill' if style == 'filled' else '')]
        f = next((os.path.join(sym, c + '.svg') for c in cand if os.path.exists(os.path.join(sym, c + '.svg'))), None)
        if f is None: print('symbols: no', name, '- using classic path scaled'); sy[k] = None
        else: sy[k] = path_of(f)
    json.dump(mat, open(os.path.join(ICONS_DIR, 'material.json'), 'w'), separators=(',', ':'))
    # missing Symbols glyphs fall back to the classic icon at runtime (see build)
    json.dump({k: v for k, v in sy.items() if v}, open(os.path.join(ICONS_DIR, 'symbols.json'), 'w'), separators=(',', ':'))
    print(len(mat), 'material,', sum(1 for v in sy.values() if v), 'symbols')

NEW_FN = r'''function iconPath(r){const p=ICON_PACKS[iconPack]||ICONS;return p[r]!=null?p[r]:ICON_PACKS.material[r]!=null&&iconPack==="symbols"?ICON_PACKS.material[r]:ICONS[r]||ICONS.more}
function iconBox(r){return iconPack==="symbols"&&ICON_PACKS.symbols[r]!=null?"0 -960 960 960":"0 0 24 24"}
function setIconPack(r){iconPack=ICON_PACKS[r]?r:"workdesk";document.documentElement.dataset.iconpack=iconPack;document.querySelectorAll("svg.ic[data-ic]").forEach(t=>{const e=t.dataset.ic;const[n,a]=iconPath(e).split("|");t.setAttribute("viewBox",iconBox(e));const p=t.querySelectorAll("path");p[0]&&p[0].setAttribute("d",n);a&&p[1]&&p[1].setAttribute("d",a)})}
'''

def build(src, out):
    if os.path.abspath(src) != os.path.abspath(out):
        subprocess.run(['rm', '-rf', out]); subprocess.run(['cp', '-r', src, out])
    packs = {n: json.load(open(os.path.join(ICONS_DIR, n + '.json'))) for n in ('workdesk', 'material', 'symbols')}
    names = {'workdesk': 'WorkDesk icon pack', 'material': 'Material Icons (Google)', 'symbols': 'Material Symbols (Google, as in Gmail)'}
    block = ('const ICON_PACKS=' + json.dumps(packs, separators=(',', ':')) + ',ICONS=ICON_PACKS.workdesk,BOOKMARK_ICONS=' + json.dumps(BOOKMARK, separators=(',', ':'))
             + ',ICON_TITLES=' + json.dumps(TITLE, separators=(',', ':')) + ',ICON_PACK_NAMES=' + json.dumps(names, separators=(',', ':')) + ';let iconPack="workdesk";\n' + NEW_FN
             + 'const LEGACY={"🌐":"globe","📅":"calendar","📁":"folder","📝":"note","💼":"briefcase","🏠":"home","📊":"chart","💰":"wallet","🛠️":"tools","⭐":"star","🔗":"link"},'
             + 'bookmarkIcon=r=>typeof r=="string"&&r.startsWith("data:image/")||ICONS[r]?r:LEGACY[r]||"globe";'
             + 'function icon(r,t=""){if(typeof r=="string"&&r.startsWith("data:image/"))return`<img class="ic favicon ${t}" src="${r}" alt="" draggable="false">`;'
             + 'const[n,a]=iconPath(r).split("|");return`<svg class="ic ${t}" data-ic="${r}" viewBox="${iconBox(r)}" width="24" height="24" aria-hidden="true" focusable="false"><path d="${n}"/>${a?`<path class="solid" d="${a}"/>`:""}</svg>`}'
             + 'function hydrateIcons(r=document){r.querySelectorAll("i[data-icon]").forEach(t=>{const e=document.createElement("span");e.innerHTML=icon(t.dataset.icon,t.className),t.replaceWith(e.firstElementChild)})}function setIcon(r,t){r&&(r.innerHTML=icon(t))}\n')
    jsf = glob.glob(os.path.join(out, 'assets', 'index-*.js'))[0]; js = open(jsf, encoding='utf8').read()
    a = js.index('const ICONS={') if 'const ICONS={' in js else js.index('const ICON_PACKS=')
    b = js.index('const ALLOWED=new Set')
    js = js[:a] + block + js[b:]
    js = js.replace('<label title="${s}"><input type="radio" name="icon"', '<label title="${ICON_TITLES[s]||s}"><input type="radio" name="icon"')
    if 'icon_pack:' not in js:
        for old, new in [('theme:$("themeSelect").value,', 'theme:$("themeSelect").value,icon_pack:$("iconPackSelect").value,'),
                         ('$("themeSelect").value=r.theme||"light",', '$("themeSelect").value=r.theme||"light",$("iconPackSelect").value=ICON_PACKS[r.icon_pack]?r.icon_pack:"workdesk",setIconPack($("iconPackSelect").value),'),
                         ('$("themeSelect").onchange=applyTheme;', '$("themeSelect").onchange=applyTheme;$("iconPackSelect").onchange=()=>{setIconPack($("iconPackSelect").value),typeof savePrefs=="function"&&savePrefs()};')]:
            assert js.count(old) == 1, old; js = js.replace(old, new)
    open(jsf, 'w', encoding='utf8').write(js)
    cssf = glob.glob(os.path.join(out, 'assets', 'index-*.css'))[0]; css = open(cssf, encoding='utf8').read()
    css = re.sub(r'\.ic\{width:24px;height:24px;flex:none;display:block;fill:[^}]*\}',
                 '.ic{width:24px;height:24px;flex:none;display:block;fill:none;stroke:currentColor;stroke-width:2px;stroke-linecap:square;stroke-linejoin:miter;stroke-miterlimit:10;overflow:visible}', css, count=1)
    if 'data-iconpack' not in css:
        css += '\nhtml[data-iconpack=material] .ic:not(.favicon),html[data-iconpack=symbols] .ic:not(.favicon){fill:currentColor;stroke:none}html[data-iconpack=material] .ic path,html[data-iconpack=symbols] .ic path{vector-effect:none}\n.iconpackprev{display:flex;gap:14px;align-items:center;margin:2px 0 10px;color:var(--muted)}.iconpackprev .ic{width:22px;height:22px}\n'
    if '.iconlist{max-height' not in css: css = css.replace('.iconlist{display:grid;', '.iconlist{max-height:288px;overflow-y:auto;display:grid;', 1)
    open(cssf, 'w', encoding='utf8').write(css)
    hf = os.path.join(out, 'index.html'); h = open(hf, encoding='utf8').read()
    if 'iconPackSelect' not in h:
        row = '<div class="settingsrow"><label>Icon set</label><select id="iconPackSelect">' + ''.join(f'<option value="{k}">{v}</option>' for k, v in names.items()) + '</select></div>'
        prev = '<div class="iconpackprev" id="iconPackPreview">' + ''.join(f'<i data-icon="{k}"></i>' for k in ('mail', 'inbox', 'starFilled', 'send', 'trash', 'archive', 'settings', 'meet')) + '</div>'
        anchor = '<option value="dark">Dark</option></select></div>'
        assert h.count(anchor) == 1; h = h.replace(anchor, anchor + row + prev)
        open(hf, 'w', encoding='utf8').write(h)
    subprocess.run([sys.executable, '-I', os.path.join(HERE, 'rehash-assets.py'), out])
    print('built', os.path.basename(jsf))

if __name__ == '__main__':
    if sys.argv[1] == 'fetch': fetch(sys.argv[2])
    else: build(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else sys.argv[2])
