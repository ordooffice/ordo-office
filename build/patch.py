# OrdoOffice brendlash skripti (MPL-2.0). Ishlatish: python patch.py <snapshot_papka>
import sys, os, re, shutil, base64, glob
S = sys.argv[1]
C = os.path.join(S, 'cool')
SVG = {'mark-suite.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><path d="M50 14 A36 36 0 0 0 50 86" fill="none" stroke="#2563EB" stroke-width="11.52"/><path d="M50 14 A36 36 0 0 1 50 86" fill="none" stroke="#16A34A" stroke-width="11.52"/><rect x="32.900000000000006" y="44.24" width="34.199999999999996" height="11.52" rx="5.76" fill="#F59E0B"/></svg>', 'mark-docs.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><circle cx="50" cy="50" r="36" fill="none" stroke="#2563EB" stroke-width="11.52"/><rect x="32.900000000000006" y="44.24" width="34.199999999999996" height="11.52" rx="5.76" fill="#F59E0B"/></svg>', 'mark-sheets.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><circle cx="50" cy="50" r="36" fill="none" stroke="#16A34A" stroke-width="11.52"/><rect x="32.900000000000006" y="44.24" width="34.199999999999996" height="11.52" rx="5.76" fill="#F59E0B"/><rect x="44.24" y="32.900000000000006" width="11.52" height="34.199999999999996" rx="5.76" fill="#F59E0B"/></svg>', 'full-logo.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 120" width="520" height="120"><path d="M60 20 A40 40 0 0 0 60 100" fill="none" stroke="#2563EB" stroke-width="12.8"/><path d="M60 20 A40 40 0 0 1 60 100" fill="none" stroke="#16A34A" stroke-width="12.8"/><rect x="41" y="53.6" width="38" height="12.8" rx="6.4" fill="#F59E0B"/><text x="128" y="78" style="font-family:Segoe UI,Inter,Arial,sans-serif;font-weight:600;font-size:52px;fill:#1F2937;letter-spacing:-1px">OrdoOffice</text></svg>', 'full-logo-white.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 120" width="520" height="120"><path d="M60 20 A40 40 0 0 0 60 100" fill="none" stroke="#2563EB" stroke-width="12.8"/><path d="M60 20 A40 40 0 0 1 60 100" fill="none" stroke="#16A34A" stroke-width="12.8"/><rect x="41" y="53.6" width="38" height="12.8" rx="6.4" fill="#F59E0B"/><text x="128" y="78" style="font-family:Segoe UI,Inter,Arial,sans-serif;font-weight:600;font-size:52px;fill:#FFFFFF;letter-spacing:-1px">OrdoOffice</text></svg>'}


def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, t): open(p, 'w', encoding='utf-8', errors='surrogateescape', newline='').write(t)
KEEP = ['Copyright the Collabora Online contributors', 'Copyright Collabora Productivity Limited',
        '(C) Collabora Productivity', 'Copyright (C) Collabora Productivity']
def sub(p, pairs):
    t = rd(p); o = t
    for i, k in enumerate(KEEP): t = t.replace(k, '@@KEEP%d@@' % i)
    for a, b in pairs: t = t.replace(a, b)
    for i, k in enumerate(KEEP): t = t.replace('@@KEEP%d@@' % i, k)
    wr(p, t); print('patch', p, 'ozgardi' if t != o else 'OZGARMADI')

# 1) logolar
img = os.path.join(C, 'images')
m = {
 'full-logo.svg': 'full-logo.svg', 'full-logo-white.svg': 'full-logo-white.svg',
 'toolbar-bg-logo.svg': 'mark-suite.svg', 'toolbar-bg-logo-dark.svg': 'mark-suite.svg',
 'toolbar-bg-logo-notebookbar.svg': 'mark-suite.svg',
 'compact-logo-text.svg': 'mark-docs.svg', 'compact-logo-spreadsheet.svg': 'mark-sheets.svg',
 'compact-logo-presentation.svg': 'mark-suite.svg', 'compact-logo-drawing.svg': 'mark-suite.svg',
}
for dst, s in m.items():
    wr(os.path.join(img, dst), SVG[s]); print('logo', dst)
for f in ['product-logo.svg', 'about-logo.svg', 'lokit-extra-img.svg', 'integrator-logo.svg']:
    for p in glob.glob(os.path.join(C, '**', f), recursive=True):
        wr(p, SVG['mark-suite.svg']); print('logo', p)
wr(os.path.join(C, 'ordo-logo.svg'), SVG['mark-suite.svg'])

# 2) ranglar (Collabora binafsha -> Ordo ko'k)
cols = [('#504999', '#2563EB'), ('#38257a', '#1D4ED8'), ('#38257A', '#1D4ED8'), ('#8C86BC', '#93C5FD'), ('#8c86bc', '#93C5FD')]
for f in glob.glob(os.path.join(C, 'branding*.css')) + [os.path.join(C, 'bundle.css')]:
    if os.path.exists(f): sub(f, cols)

# 3) nomlar
names = [
 ('Collabora Online Development Edition', 'OrdoOffice'),
 ('Collabora Office Preview', 'OrdoOffice'),
 ('Collabora Productivity Limited', 'Ordo'),
 ('Collabora Productivity', 'Ordo'),
 ('Collabora Online', 'OrdoOffice'),
 ('Collabora Office', 'OrdoOffice'),
 ('https://www.collaboraonline.com/', 'https://github.com/ordooffice/ordo-office'),
]
for f in ['cool.html', 'branding.js', 'bundle.js']:
    sub(os.path.join(C, f), names)
sub(os.path.join(S, 'program', 'bootstrap.ini'), [('ProductKey=Collabora Office 26.04', 'ProductKey=OrdoOffice 1.0'), ('CollaboraOffice/4', 'OrdoOffice/1')])

# 4) ortiqcha imlo lug'atlari (faqat en va ru qoladi)
d = os.path.join(S, 'share', 'dictionaries')
for x in os.listdir(d):
    if x not in ('dict-en', 'dict-ru'):
        shutil.rmtree(os.path.join(d, x), ignore_errors=True)
print('lugatlar:', os.listdir(d))

# 5) ikonka fayli (Pillow bilan chiziladi)
from PIL import Image, ImageDraw
Z = 1024; im = Image.new('RGBA', (Z, Z), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
c = Z / 2; r = Z * 0.36; w = r * 0.32; L = r * 0.95; t = r * 0.32
box = [c - r - w / 2, c - r - w / 2, c + r + w / 2, c + r + w / 2]
g.arc(box, 90, 270, fill='#2563EB', width=int(w))
g.arc(box, 270, 90, fill='#16A34A', width=int(w))
g.rounded_rectangle([c - L / 2, c - t / 2, c + L / 2, c + t / 2], radius=t / 2, fill='#F59E0B')
im = im.resize((256, 256), Image.LANCZOS)
im.save(os.path.join(S, 'ordo.ico'), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])

# 6) ochilish ekrani (Collabora "Welcome!" o'rniga)
LOADER = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 810" width="1920" height="1080" preserveAspectRatio="xMidYMid meet">'
  '<rect width="1440" height="810" fill="#ffffff"/>'
  '<g transform="translate(470 330)">'
  '<path d="M75 15 A60 60 0 0 0 75 135" fill="none" stroke="#2563EB" stroke-width="19"/>'
  '<path d="M75 15 A60 60 0 0 1 75 135" fill="none" stroke="#16A34A" stroke-width="19"/>'
  '<rect x="46.5" y="65.5" width="57" height="19" rx="9.5" fill="#F59E0B"/>'
  '<text x="175" y="100" style="font-family:Segoe UI,Arial,sans-serif;font-weight:600;font-size:72px;fill:#1F2937">OrdoOffice</text></g>'
  '<g transform="translate(720 560)"><circle r="16" fill="none" stroke="#E5E7EB" stroke-width="4"/>'
  '<path d="M0 -16 A16 16 0 0 1 16 0" fill="none" stroke="#2563EB" stroke-width="4" stroke-linecap="round">'
  '<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="0.9s" repeatCount="indefinite"/></path></g></svg>')
wr(os.path.join(C, 'welcome', 'welcome.svg'), LOADER)
sub(os.path.join(C, 'global.js'), [('background-color: #faf8fc;', 'background-color: #ffffff;')])

# 7) bosh oyna sarlavhasidagi oq logo
WHITE = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
  '<circle cx="50" cy="50" r="36" fill="none" stroke="#ffffff" stroke-width="11.5"/>'
  '<rect x="32.9" y="44.24" width="34.2" height="11.52" rx="5.76" fill="#F59E0B"/></svg>')
wr(os.path.join(img, 'collabora-office-white.svg'), WHITE)

# 8) bundle.js: Collabora slaydlarini o'chirish, faqat Hujjat va Jadval
sub(os.path.join(C, 'bundle.js'), [
 ('shouldWelcomeWithSlideshow:function(){if(!r.mode.isCODesktop())return!1;', 'shouldWelcomeWithSlideshow:function(){return!1;if(!r.mode.isCODesktop())return!1;'),
 (',this.getBlankTemplate("impress"),this.getBlankTemplate("draw")]', ']'),
 ('getNewViewBlankTemplates(){return["writer","calc","i\\\nmpress","draw"]', 'getNewViewBlankTemplates(){return["writer","calc"]'),
 ('r.coolParams.get("startreadonly")==="true"', '!1'),  # mavjud fayllar (docx, xlsx...) darhol tahrirlash rejimida ochilsin
])

# 9) Ordo ranglari va yashiriladigan qismlar
ORDO_CSS = """
/* OrdoOffice */
body:not([data-doctype]) .backstage-view{--doc-type:37,99,235 !important}
[data-doctype='text']{--doc-type:37,99,235}
[data-doctype='spreadsheet']{--doc-type:22,163,74}
[data-theme='dark'] [data-doctype='text']{--doc-type:96,165,250}
[data-theme='dark'] [data-doctype='spreadsheet']{--doc-type:74,222,128}
#AIAssistant-tab-label,.AIAssistant-tab-label,[id^='AIAssistant']{display:none !important}
"""
p = os.path.join(C, 'branding.css'); wr(p, rd(p) + ORDO_CSS); print('ordo css qoshildi')

# 10) exe ichidagi oyna sarlavhasi (bu nom AppData papka nomi ham, uzunligi aynan 27 bayt bo'lishi shart)
for exe in glob.glob(os.path.join(S, 'program', '*.exe')):
    b = open(exe, 'rb').read(); old = b' - Collabora Office Preview'
    if old in b:
        new = b' - OrdoOffice - Ofis paketi'; assert len(new) == len(old); b = b.replace(old, new)  # NUL bilan qisqartirish dasturni ishdan chiqaradi
        open(exe, 'wb').write(b); print('sarlavha', exe)

# 11) havolalar (Collabora sayti o'rniga)
p = os.path.join(C, 'branding.js'); t = rd(p)
t = re.sub(r"var brandProductURL = [^;]*;", "var brandProductURL = 'https://github.com/ordooffice/ordo-office';", t)
t = re.sub(r"var brandWebsiteURL = [^;]*;", "var brandWebsiteURL = '';", t)
wr(p, t); print('havolalar')

# 12) o'zbek tili (lotin): build/uz.json -> cool/ordo-uz.js
import json
UZ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uz.json'), encoding='utf-8'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newalpha
UZ = {k: newalpha.conv(v, k) for k, v in UZ.items()}  # yangi alifbo
HELP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uz_help.json'), encoding='utf-8'))
HELP = {k: newalpha.conv(v, k) for k, v in HELP.items()}  # yordam oynasi
UZ = dict(HELP, **UZ)
UZ['\u0000plural-forms'] = 'nplurals=1; plural=0;'
HELP['\u0000plural-forms'] = 'nplurals=1; plural=0;'
js = ("/* OrdoOffice: o'zbek tili (lotin) */\n(function(){var UZ=" + json.dumps(UZ, ensure_ascii=False, separators=(',', ':')) +
      ";var cur=Object.assign({},UZ);try{Object.defineProperty(window,'LOCALIZATIONS',{configurable:true,"
      "get:function(){return cur;},set:function(v){cur=Object.assign({},v||{},UZ);}});}catch(e){window.LOCALIZATIONS=cur;}"
      "window.ORDO_UZ=UZ;var H=" + json.dumps(HELP, ensure_ascii=False, separators=(',', ':')) +
      ";var ch=Object.assign({},H);try{Object.defineProperty(window,'LOCALIZATIONS_HELP',{configurable:true,"
      "get:function(){return ch;},set:function(v){ch=Object.assign({},v||{},H);}});}catch(e){window.LOCALIZATIONS_HELP=ch;}})();\n")
wr(os.path.join(C, 'ordo-uz.js'), js)
p = os.path.join(C, 'cool.html'); t = rd(p); tag = '<script src="branding.js"></script>'
if 'ordo-uz.js' not in t: t = t.replace(tag, '<script src="ordo-uz.js"></script>\n' + tag, 1)
wr(p, t); print('ozbek tili:', len(UZ), 'satr')

# 13) yadro satrlari o'zbekcha (LibreOffice tarjimalari) + interfeys tilini ru ga majburlash (ru ustiga uz yoziladi)
TR = os.environ.get('ORDO_UZ_TR')
if TR and os.path.isdir(TR):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import core_uz
    import glob as _g
    EX = {}
    for ex in sorted(_g.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'core_extra*.json'))):
        EX.update(json.load(open(ex, encoding='utf-8')))
    core_uz.apply(TR, S, EX)
shutil.rmtree(os.path.join(C, 'images', 'ru'), ignore_errors=True)  # Ж/Ч belgilar o'rniga B/U
sub_re = os.path.join(C, 'bundle.js'); _b = rd(sub_re); _b2 = re.sub(r'ru:\[[^\]]*\],', '', _b, count=1); wr(sub_re, _b2); print('ru ikonkalari:', _b != _b2)
sub(os.path.join(C, 'global.js'), [('var k=e.coolParams.get("lang");', 'var k="ru-RU";')])
# 14) hujjat tili standart o'zbekcha (ruscha imlo tekshiruvi qizil chiziq tortmasin)
XCD = ('<?xml version="1.0" encoding="UTF-8"?>\n'
  '<oor:data xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:oor="http://openoffice.org/2001/registry">'
  '<dependency file="main"/>'
  '<oor:component-data oor:name="Linguistic" oor:package="org.openoffice.Office"><node oor:name="General">'
  '<prop oor:name="DefaultLocale" oor:op="fuse"><value>uz-UZ</value></prop>'
  '</node></oor:component-data></oor:data>\n')
wr(os.path.join(S, 'share', 'registry', 'ordo.xcd'), XCD); print('hujjat tili: uz-UZ')
print('tayyor')
