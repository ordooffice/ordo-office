# OrdoOffice brendlash skripti (MPL-2.0). Ishlatish: python patch.py <snapshot_papka>
import sys, os, re, shutil, base64, glob
S = sys.argv[1]
C = os.path.join(S, 'cool')
SVG = {'mark-suite.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><path d="M50 14 A36 36 0 0 0 50 86" fill="none" stroke="#2563EB" stroke-width="11.52"/><path d="M50 14 A36 36 0 0 1 50 86" fill="none" stroke="#16A34A" stroke-width="11.52"/><circle cx="50" cy="50" r="15" fill="none" stroke="#F59E0B" stroke-width="10"/></svg>', 'mark-docs.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><circle cx="50" cy="50" r="36" fill="none" stroke="#2563EB" stroke-width="11.52"/><rect x="32.9" y="44.24" width="34.2" height="11.52" rx="5.76" fill="#2563EB"/></svg>', 'mark-sheets.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><circle cx="50" cy="50" r="36" fill="none" stroke="#16A34A" stroke-width="11.52"/><rect x="32.9" y="44.24" width="34.2" height="11.52" rx="5.76" fill="#16A34A"/><rect x="44.24" y="32.9" width="11.52" height="34.2" rx="5.76" fill="#16A34A"/></svg>', 'mark-slides.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><circle cx="50" cy="50" r="36" fill="none" stroke="#F59E0B" stroke-width="11.52"/><path d="M43 36 L64 50 L43 64 Z" fill="#F59E0B" stroke="#F59E0B" stroke-width="6" stroke-linejoin="round"/></svg>', 'mark-docs-white.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><circle cx="50" cy="50" r="36" fill="none" stroke="#FFFFFF" stroke-width="11.52"/><rect x="32.9" y="44.24" width="34.2" height="11.52" rx="5.76" fill="#FFFFFF"/></svg>', 'mark-sheets-white.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><circle cx="50" cy="50" r="36" fill="none" stroke="#FFFFFF" stroke-width="11.52"/><rect x="32.9" y="44.24" width="34.2" height="11.52" rx="5.76" fill="#FFFFFF"/><rect x="44.24" y="32.9" width="11.52" height="34.2" rx="5.76" fill="#FFFFFF"/></svg>', 'mark-slides-white.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><circle cx="50" cy="50" r="36" fill="none" stroke="#FFFFFF" stroke-width="11.52"/><path d="M43 36 L64 50 L43 64 Z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="6" stroke-linejoin="round"/></svg>', 'full-logo.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 120" width="520" height="120"><path d="M60 20 A40 40 0 0 0 60 100" fill="none" stroke="#2563EB" stroke-width="12.8"/><path d="M60 20 A40 40 0 0 1 60 100" fill="none" stroke="#16A34A" stroke-width="12.8"/><circle cx="60" cy="60" r="16.7" fill="none" stroke="#F59E0B" stroke-width="11.1"/><text x="128" y="78" style="font-family:Segoe UI,Inter,Arial,sans-serif;font-weight:600;font-size:52px;fill:#1F2937;letter-spacing:-1px">OrdoOffice</text></svg>', 'full-logo-white.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 120" width="520" height="120"><path d="M60 20 A40 40 0 0 0 60 100" fill="none" stroke="#2563EB" stroke-width="12.8"/><path d="M60 20 A40 40 0 0 1 60 100" fill="none" stroke="#16A34A" stroke-width="12.8"/><circle cx="60" cy="60" r="16.7" fill="none" stroke="#F59E0B" stroke-width="11.1"/><text x="128" y="78" style="font-family:Segoe UI,Inter,Arial,sans-serif;font-weight:600;font-size:52px;fill:#FFFFFF;letter-spacing:-1px">OrdoOffice</text></svg>'}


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
 'compact-logo-text.svg': 'mark-docs-white.svg', 'compact-logo-spreadsheet.svg': 'mark-sheets-white.svg',  # rangli panelda oq belgi
 'compact-logo-presentation.svg': 'mark-slides-white.svg', 'compact-logo-drawing.svg': 'mark-slides-white.svg',
}
for dst, s in m.items():
    wr(os.path.join(img, dst), SVG[s]); print('logo', dst)
for k in ('mark-docs.svg', 'mark-sheets.svg', 'mark-slides.svg'):
    wr(os.path.join(C, 'ordo-' + k), SVG[k])  # rangli belgilar (kerak joylar uchun)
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
 ('Collabora Productivity Limited', 'OrdoOffice'),
 ('Collabora Productivity', 'OrdoOffice'),
 ('Collabora Online', 'OrdoOffice'),
 ('Collabora Office', 'OrdoOffice'),
 ('https://www.collaboraonline.com/', 'https://www.ordooffice.uz'),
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
c = Z / 2; r = Z * 0.36; w = r * 0.32
box = [c - r - w / 2, c - r - w / 2, c + r + w / 2, c + r + w / 2]
g.arc(box, 90, 270, fill='#2563EB', width=int(w))
g.arc(box, 270, 90, fill='#16A34A', width=int(w))
ri = Z * 0.15; wi = Z * 0.10  # ichki sariq halqa
g.ellipse([c - ri - wi / 2, c - ri - wi / 2, c + ri + wi / 2, c + ri + wi / 2], outline='#F59E0B', width=int(wi))
im = im.resize((256, 256), Image.LANCZOS)
im.save(os.path.join(S, 'ordo.ico'), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])

# 6) ochilish ekrani (Collabora "Welcome!" o'rniga)
LOADER = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 810" width="1920" height="1080" preserveAspectRatio="xMidYMid meet">'
  '<rect width="1440" height="810" fill="#ffffff"/>'
  '<g transform="translate(470 330)">'
  '<path d="M75 15 A60 60 0 0 0 75 135" fill="none" stroke="#2563EB" stroke-width="19"/>'
  '<path d="M75 15 A60 60 0 0 1 75 135" fill="none" stroke="#16A34A" stroke-width="19"/>'
  '<circle cx="75" cy="75" r="25" fill="none" stroke="#F59E0B" stroke-width="16.7"/>'
  '<text x="175" y="100" style="font-family:Segoe UI,Arial,sans-serif;font-weight:600;font-size:72px;fill:#1F2937">OrdoOffice</text></g>'
  '<g transform="translate(720 560)"><circle r="16" fill="none" stroke="#E5E7EB" stroke-width="4"/>'
  '<path d="M0 -16 A16 16 0 0 1 16 0" fill="none" stroke="#2563EB" stroke-width="4" stroke-linecap="round">'
  '<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="0.9s" repeatCount="indefinite"/></path></g></svg>')
wr(os.path.join(C, 'welcome', 'welcome.svg'), LOADER)
sub(os.path.join(C, 'global.js'), [('background-color: #faf8fc;', 'background-color: #ffffff;')])

# 7) bosh oyna sarlavhasidagi oq logo
WHITE = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
  '<rect x="0" y="0" width="100" height="100" rx="20" fill="#ffffff"/>'  # oq tagliq ichida rangli logo
  '<g transform="translate(9 9) scale(0.82)">' + SVG['mark-suite.svg'].split('>', 1)[1].rsplit('</svg>', 1)[0] + '</g></svg>')
wr(os.path.join(img, 'collabora-office-white.svg'), WHITE)

# 8) bundle.js: Collabora slaydlarini o'chirish; Hujjat, Jadval va Taqdimot (Chizma yashiriladi)
sub(os.path.join(C, 'bundle.js'), [
 ('shouldWelcomeWithSlideshow:function(){if(!r.mode.isCODesktop())return!1;', 'shouldWelcomeWithSlideshow:function(){return!1;if(!r.mode.isCODesktop())return!1;'),
 ('r.coolParams.get("startreadonly")==="true"', '!1'),  # mavjud fayllar (docx, xlsx...) darhol tahrirlash rejimida ochilsin
])
def fz(lit):  # bundle.js qatorlari istalgan joyda bo'linishi mumkin: har belgidan keyin ixtiyoriy "\<yangi qator>" yoki yangi qator
    return ''.join(re.escape(ch) + r'(?:\\?\n)?' for ch in lit)
p = os.path.join(C, 'bundle.js'); t = rd(p)
for a, b in [
    (fz(',this.getBlankTemplate("impress"),this.getBlankTemplate("draw")]'), ',this.getBlankTemplate("impress")]'),  # bosh oyna: Bo'sh taqdimot
    (fz('getNewViewBlankTemplates(){return["writer","calc","impress","draw"]'), 'getNewViewBlankTemplates(){return["writer","calc","impress"]'),  # "Yangi" bo'limi
    (fz('...["writer","calc","impress","draw"].map('), '...["writer","calc","impress"].map('),  # andoza filtri: Chizma tugmasi yo'q
    (r'return (\w)\.filter\((\w)=>\(this\.templateFilter==="all"', r'return \1.filter(\2=>\2.type!=="draw"&&(this.templateFilter==="all"'),  # chizma andozalari ko'rinmasin
]:
    t, n = re.subn(a, b, t); print('slides:', n, b[:40])
wr(p, t)

# 9) Ordo ranglari va yashiriladigan qismlar
ORDO_CSS = """
/* OrdoOffice */
body:not([data-doctype]) .backstage-view{--doc-type:37,99,235 !important}
[data-doctype='text']{--doc-type:37,99,235}
[data-doctype='spreadsheet']{--doc-type:22,163,74}
[data-theme='dark'] [data-doctype='text']{--doc-type:96,165,250}
[data-theme='dark'] [data-doctype='spreadsheet']{--doc-type:74,222,128}
[data-doctype='presentation']{--doc-type:217,119,6}
[data-theme='dark'] [data-doctype='presentation']{--doc-type:251,191,36}
#AIAssistant-tab-label,.AIAssistant-tab-label,[id^='AIAssistant']{display:none !important}
[data-doctype='text'] #document-header .document-logo{background-image:url('images/compact-logo-text.svg') !important}
[data-doctype='spreadsheet'] #document-header .document-logo{background-image:url('images/compact-logo-spreadsheet.svg') !important}
[data-doctype='presentation'] #document-header .document-logo{background-image:url('images/compact-logo-presentation.svg') !important}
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
t = re.sub(r"var brandProductURL = [^;]*;", "var brandProductURL = 'https://www.ordooffice.uz';", t)
t = re.sub(r"var brandWebsiteURL = [^;]*;", "var brandWebsiteURL = 'https://www.ordooffice.uz';", t)  # bosh oyna chap paneli va "Haqida" oynasida
wr(p, t); print('havolalar')
# sayt manzili "www." bilan ko'rinsin (Collabora uni olib tashlaydi)
p = os.path.join(C, 'bundle.js'); t = rd(p); n = t.count('.hostname.replace(/^www\\./,"")')
wr(p, t.replace('.hostname.replace(/^www\\./,"")', '.hostname')); print('www saqlandi:', n)

# 12) o'zbek tili (lotin): build/uz.json -> cool/ordo-uz.js
import json
UZ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uz.json'), encoding='utf-8'))
UZ.update(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uz_slides.json'), encoding='utf-8')))  # OrdoSlides satrlari
UZ.update(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uz_qoshimcha.json'), encoding='utf-8')))  # qolib ketgan satrlar (saqlash, nosozlik, shablonlar)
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
# 15) hamkor reklamasi: THE HISOBCHI (bosh oyna yon paneli, hujjat oynasining yuqori paneli, "OrdoOffice haqida" oynasi)
HAMKOR_JS = r"""
/* OrdoOffice: hamkor - THE HISOBCHI */
(function () {
  var VER = '@VER@';
  var L = [
    ['Telegram', 'https://t.me/thehisobchi', 'M21.5 4.2 2.9 11.4c-1 .4-1 1.5 0 1.8l4.6 1.4 1.8 5.5c.2.7 1.1.9 1.6.4l2.6-2.4 4.8 3.5c.6.4 1.4.1 1.6-.6l3.2-15.4c.2-.9-.7-1.6-1.6-1.4zM9.8 14.3l8.4-6.2-6.6 7.4-.3 3.3-1.5-4.5z'],
    ['Instagram', 'https://instagram.com/thehisobchi', 'M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3H7zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.3 5.5a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4z'],
    ['www.thehisobchi.uz', 'https://www.thehisobchi.uz', 'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-3a15.6 15.6 0 0 0-1.3-3.9A8 8 0 0 1 18.9 8zM12 4.1c.8 1.1 1.5 2.4 1.9 3.9h-3.8c.4-1.5 1.1-2.8 1.9-3.9zM4.3 14a8 8 0 0 1 0-4h3.4a16.5 16.5 0 0 0 0 4H4.3zm.8 2h3c.3 1.4.8 2.7 1.3 3.9A8 8 0 0 1 5.1 16zm3-8h-3a8 8 0 0 1 4.3-3.9C8.9 5.3 8.4 6.6 8.1 8zM12 19.9c-.8-1.1-1.5-2.4-1.9-3.9h3.8c-.4 1.5-1.1 2.8-1.9 3.9zm2.3-5.9H9.7a14.7 14.7 0 0 1 0-4h4.6a14.7 14.7 0 0 1 0 4zm.3 5.9c.5-1.2 1-2.5 1.3-3.9h3a8 8 0 0 1-4.3 3.9zm1.7-5.9a16.5 16.5 0 0 0 0-4h3.4a8 8 0 0 1 0 4h-3.4z']
    ,['www.ordooffice.uz', 'https://www.ordooffice.uz', '']
  ];
  function och(url) { return function (e) { e.preventDefault(); e.stopPropagation(); window.open(url, '_blank'); }; }
  function havola(x) {
    var a = document.createElement('a'); a.href = x[1]; a.title = x[1]; a.addEventListener('click', och(x[1]));
    a.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + x[2] + '"/></svg>';
    var s = document.createElement('span'); s.textContent = x[0]; a.appendChild(s); return a;
  }
  function kartochka() {
    var d = document.createElement('div'); d.className = 'ordo-hamkor';
    d.innerHTML = '<div class="ordo-hamkor-yorliq">Hamkorimiz</div><div class="ordo-hamkor-logo" role="img" aria-label="THE HISOBCHI"></div>'
      + '<div class="ordo-hamkor-tavsif">Buxgalteriya, soliq va huquqiy xizmatlar</div>';
    var a = havola(L[2]); a.className = 'ordo-hamkor-sayt'; d.appendChild(a); return d;
  }
  function qoy() {
    document.querySelectorAll('.backstage-sidebar').forEach(function (sb) {
      if (!sb.querySelector('.ordo-hamkor')) sb.appendChild(kartochka());
    });
    haqida();
    yuqori();
  }
  // "Dastur haqida" oynasi: logo tepada, nom, versiya, sayt, chiziq, hamkor
  function haqida() {
    var box = document.getElementById('about-dialog-box'); if (!box) return;
    var d = box.querySelector('#about-dialog'); if (!d || d.classList.contains('ordo-about')) return;
    var info = d.querySelector('#about-dialog-info'), head = d.querySelector('#about-dialog-header');
    if (!info || !head || !info.querySelector('#coolwsd-version')) return;
    d.classList.add('ordo-about');
    var logo = d.querySelector('#product-logo'), nom = d.querySelector('#product-name');
    if (logo) head.insertBefore(logo, head.firstChild);
    var sub = document.createElement('div'); sub.className = 'ordo-about-sub';
    sub.textContent = 'OrdoDocs \u00b7 OrdoSheets \u00b7 OrdoSlides \u2014 versiya ' + VER;
    if (nom) nom.after(sub); else head.appendChild(sub);
    var sayt = document.createElement('a'); sayt.className = 'ordo-about-sayt'; sayt.href = L[3][1]; sayt.textContent = L[3][0];
    sayt.addEventListener('click', och(L[3][1])); sub.after(sayt);
    var w = info.querySelector('.about-dialog-website'); if (w) w.remove();
    var v = info.querySelector('#coolwsd-version'); if (v && v.parentElement) v.parentElement.classList.add('ordo-yashir');
    var win = box.closest('.jsdialog-window') || box.parentElement;
    if (win) win.querySelectorAll('*').forEach(function (e) {
      if (!d.contains(e) && e.children.length === 0 && e.textContent.trim() === 'OrdoOffice') e.textContent = 'OrdoOffice haqida';
    });
    var ok = document.getElementById('modal-dialog-about-dialog-box-yesbutton');
    if (ok) {  // faqat "OK" matnini almashtiramiz, tugma tuzilishiga tegmaymiz
      var tw = document.createTreeWalker(ok, NodeFilter.SHOW_TEXT), n;
      while ((n = tw.nextNode())) if (n.nodeValue.trim() === 'OK') n.nodeValue = n.nodeValue.replace('OK', 'Yopi\u015f');
    }
  }
  // hujjat oynasining yuqori rangli paneli: menyu bilan "Tahrirlas" orasida
  function yuqori() {
    var nav = document.querySelector('.main-nav'), ul = document.getElementById('userListHeader');
    if (!nav || !ul || ul.parentElement !== nav || nav.querySelector('.ordo-hamkor-yuqori')) return;
    var s = document.createElement('div'); s.className = 'ordo-hamkor-yuqori'; s.title = L[2][1];
    s.innerHTML = '<span class="ordo-hy-yorliq">Hamkorimiz:</span><span class="ordo-hy-logo" role="img" aria-label="THE HISOBCHI"></span><span class="ordo-hy-sayt">www.thehisobchi.uz</span>';
    s.addEventListener('click', och(L[2][1]));
    nav.insertBefore(s, ul);
  }
  function boshla() {
    qoy(); new MutationObserver(qoy).observe(document.body, { childList: true, subtree: true });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boshla); else boshla();
})();
"""
import importlib.util as _iu
_sp = _iu.spec_from_file_location('hisobchi_logo', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hisobchi_logo.py'))
HL = _iu.module_from_spec(_sp); _sp.loader.exec_module(HL)
HAMKOR_CSS = (
  '\n/* OrdoOffice: hamkor - THE HISOBCHI */\n'
  '.ordo-hamkor{margin:8px 10px 16px;padding:10px 10px 10px;border:1px solid var(--color-toolbar-border,#ddd);border-radius:8px;font-family:inherit;text-align:center}\n'
  '.ordo-hamkor-yorliq{font-size:10px;letter-spacing:.6px;text-transform:uppercase;opacity:.6;margin-bottom:4px}\n'
  '.ordo-hamkor-logo{width:96px;height:44px;margin:2px auto 6px;background-color:#696A30;'
  '-webkit-mask:url(' + HL.data_uri() + ') center/contain no-repeat;mask:url(' + HL.data_uri() + ') center/contain no-repeat}\n'
  '[data-theme=dark] .ordo-hamkor-logo{background-color:#D6D9B0}\n'
  '.ordo-hamkor-tavsif{font-size:11px;line-height:1.35;opacity:.8;margin:3px 0 8px}\n'
  '.ordo-hamkor a.ordo-hamkor-sayt{display:flex;justify-content:center;align-items:center;gap:6px;padding:3px 2px;font-size:12px;font-weight:600;color:#696A30;text-decoration:none;border-radius:4px;cursor:pointer}\n'
  '[data-theme=dark] .ordo-hamkor a.ordo-hamkor-sayt{color:#D6D9B0}\n'
  '.ordo-hamkor a.ordo-hamkor-sayt:hover{background:var(--color-background-darker,rgba(0,0,0,.06));text-decoration:underline}\n'
  '.ordo-hamkor svg{width:14px;height:14px;flex:none;fill:currentColor;opacity:.8}\n'
  '.ordo-hamkor a.ordo-hamkor-sayt svg{display:none}\n'
  '.ordo-hamkor-yuqori{display:flex;align-items:center;gap:10px;flex-shrink:0;margin-left:auto;margin-right:18px;padding-left:18px;height:28px;'
  'border-left:1px solid rgba(255,255,255,.45);color:#fff;cursor:pointer;white-space:nowrap;font-family:var(--cool-font,inherit);align-self:center}\n'
  '.ordo-hy-yorliq{font-size:12px;color:rgba(255,255,255,.75)}\n'
  '.ordo-hy-logo{width:62px;height:28px;background-color:#fff;'
  '-webkit-mask:url(' + HL.data_uri() + ') center/contain no-repeat;mask:url(' + HL.data_uri() + ') center/contain no-repeat}\n'
  '.ordo-hy-sayt{font-size:14px;color:#fff}\n'
  '.ordo-hamkor-yuqori:hover .ordo-hy-sayt{text-decoration:underline}\n'
  '.backstage-sidebar .backstage-sidebar-link{font-size:12px !important;margin:0 8px 0 !important;padding:2px 8px !important;justify-content:center !important;text-align:center !important}\n'
  '.backstage-sidebar .ordo-hamkor{margin-top:4px !important}\n'
  '.ordo-about #about-dialog-header{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding-top:6px}\n'
  '.ordo-about #about-dialog-header #product-logo{width:72px !important;height:72px !important;margin:0 auto !important;background-size:contain !important}\n'
  '.ordo-about #product-name{margin:2px 0 0 !important;font-size:26px !important}\n'
  '.ordo-about > hr,.ordo-about #about-dialog-logos,.ordo-about .ordo-yashir{display:none !important}\n'
  '.ordo-about-sub{font-size:13px;opacity:.7}\n'
  '.ordo-about a.ordo-about-sayt{font-size:15px;color:#2563EB;margin-top:4px}\n'
  '.ordo-about #about-dialog-container{display:block !important}\n'
  '.ordo-about #about-dialog-info-container{width:100% !important;max-width:none !important;margin:0 !important}\n'
  '.ordo-about #about-dialog-info-container{justify-content:center !important}\n'
  '.ordo-about #about-dialog-info{align-items:center !important;width:100%}\n'
  '.ordo-about #about-dialog-info > *{justify-content:center !important;margin-inline:auto !important;text-align:center !important}\n'
  '.ordo-about #about-dialog-info{text-align:center;font-size:11px;color:#777;gap:0 !important;max-width:420px;margin:18px auto 0 !important;padding-top:12px;border-top:1px solid var(--color-border,#e5e7eb)}\n'
  '.ordo-about #about-dialog-info > :empty{display:none !important}\n'
  '.ordo-about #about-dialog-info p,.ordo-about #about-dialog-info > *{margin-top:0 !important;margin-bottom:0 !important;padding:0 !important;line-height:1.5}\n'
  '@media (max-width:1150px){.ordo-hamkor-yuqori{display:none}}\n')
p = os.path.join(C, 'branding.css'); wr(p, rd(p) + HAMKOR_CSS)  # CSP ichki <style> ni to'sadi, shuning uchun alohida faylda
_v = re.search(r'#define APPVER "([^"]+)"', rd(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ordo.iss'))).group(1)
p = os.path.join(C, 'branding.js'); wr(p, rd(p) + HAMKOR_JS.replace('@VER@', _v)); print('hamkor kartochkasi')
# 16) yangilanishdan xabar berish: internet bo'lsa build/versiya.json tekshiriladi, yangi versiya bo'lsa bosh oynada xabar
_iss = rd(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ordo.iss'))
VER = re.search(r'#define APPVER "([^"]+)"', _iss).group(1)
YANGI_JS = r"""
/* OrdoOffice: yangilanish */
(function () {
  var V = '@VER@', U = 'https://raw.githubusercontent.com/ordooffice/ordo-office/main/build/versiya.json';
  var info = null;
  function solishtir(a, b) {
    a = String(a).split('.'); b = String(b).split('.');
    for (var i = 0; i < Math.max(a.length, b.length); i++) { var x = +a[i] || 0, y = +b[i] || 0; if (x !== y) return x - y; }
    return 0;
  }
  function qoy() {
    if (!info) return;
    document.querySelectorAll('.backstage-sidebar').forEach(function (sb) {
      if (sb.querySelector('.ordo-yangi')) return;
      var d = document.createElement('div'); d.className = 'ordo-yangi';
      d.innerHTML = '<div class="ordo-yangi-t">Yangi versiya mavjud</div><div class="ordo-yangi-v">OrdoOffice ' + info.versiya + '</div>';
      var b = document.createElement('button'); b.type = 'button'; b.textContent = 'Yuklab oliş';
      b.addEventListener('click', function (e) { e.preventDefault(); window.open(info.havola, '_blank'); });
      d.appendChild(b);
      sb.insertBefore(d, sb.querySelector('.ordo-hamkor'));
    });
  }
  function tekshir() {
    if (!window.fetch || navigator.onLine === false) return;
    fetch(U + '?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) { if (j && j.versiya && j.havola && solishtir(j.versiya, V) > 0) { info = j; qoy(); } })
      .catch(function () {});
  }
  function boshla() { tekshir(); new MutationObserver(qoy).observe(document.body, { childList: true, subtree: true }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boshla); else boshla();
})();
""".replace('@VER@', VER)
YANGI_CSS = ('\n/* OrdoOffice: yangilanish */\n'
  '.ordo-yangi{margin:0 10px 10px;padding:10px;border-radius:8px;background:#EFF6FF;border:1px solid #BFDBFE;text-align:center;font-size:12px;color:#1F2937}\n'
  '.ordo-yangi-t{font-weight:700;color:#1D4ED8}\n'
  '.ordo-yangi-v{margin:2px 0 8px;opacity:.8}\n'
  '.backstage-sidebar .ordo-yangi button{background:#2563EB !important;color:#fff !important;border:0 !important;border-radius:6px !important;padding:6px 14px !important;font-size:12px !important;cursor:pointer;box-shadow:none !important}\n'
  '.backstage-sidebar .ordo-yangi button:hover{background:#1D4ED8 !important}\n'
  '.backstage-sidebar .backstage-sidebar-tabs{flex:1 0 auto !important}\n'
  '[data-theme=dark] .ordo-yangi{background:#1E293B;border-color:#334155;color:#E5E7EB}\n'
  '[data-theme=dark] .ordo-yangi-t{color:#93C5FD}\n')
p = os.path.join(C, 'branding.css'); wr(p, rd(p) + YANGI_CSS)
p = os.path.join(C, 'branding.js'); wr(p, rd(p) + YANGI_JS); print('yangilanish tekshiruvi, versiya', VER)
# 17) "Litsenziya ma'lumoti" sahifasi: tepasiga o'zbekcha OrdoOffice bloki (asl inglizcha matn MPL talabi bilan o'zgarmaydi)
p = os.path.join(S, 'LICENSE.html'); t = rd(p)
if 'ordo-litsenziya' not in t:
    UZL = [newalpha.conv(x) for x in [
        "Litsenziya va huquqiy maʼlumot",
        "Barcha huquqlar himoyalangan.",
        "OrdoOffice ochiq kodli Collabora Office va LibreOffice dasturlari asosida yaratilgan. Ular Mozilla Public License 2.0 (MPL 2.0) va boshqa ochiq litsenziyalar bilan tarqatiladi.",
        "Quyida asl mualliflar va litsenziyalarning to'liq matni keltirilgan. Litsenziya talabiga ko'ra bu matn inglizcha, o'zgartirilmagan holda saqlanadi va faqat u yuridik kuchga ega."]]
    BLOK = ('<div class="ordo-litsenziya" style="font-family:Segoe UI,Arial,sans-serif;margin:0 0 24px;border:1px solid #DBEAFE;border-radius:10px;overflow:hidden">'
            '<div style="background:#1D4ED8;color:#fff;padding:14px 20px;display:flex;align-items:center;gap:12px">'
            '<span style="display:inline-block;width:40px;height:40px;background:#fff;border-radius:50%;flex:none">' + SVG['mark-suite.svg'].replace('width="100" height="100"', 'width="40" height="40"') + '</span>'
            '<div><div style="font-size:20px;font-weight:600">' + UZL[0] + '</div>'
            '<div style="font-size:13px;opacity:.85">OrdoOffice — OrdoDocs · OrdoSheets · OrdoSlides</div></div></div>'
            '<div style="padding:14px 20px;font-size:14px;line-height:1.6;color:#1F2937">'
            '<p style="margin:0 0 8px"><b>© 2026 OrdoOffice.</b> ' + UZL[1] + '</p>'
            '<p style="margin:0 0 8px">' + UZL[2] + '</p>'
            '<p style="margin:0;color:#6B7280;font-size:13px">' + UZL[3] + '</p></div></div>\n')
    t = t.replace('<body>', '<body>\n' + BLOK, 1)
    t = re.sub(r'(<title[^>]*>)Licensing and Legal information(</title>)', r'\1' + UZL[0] + r' — OrdoOffice\2', t, count=1)
    wr(p, t); print('litsenziya sahifasi: ozbekcha blok')

# 18) bosh oynadagi "Songgi" ro'yxati sanasi: "2026/12/02 at 23:17:17" -> "02.12.2026 23:17"
p = os.path.join(C, 'bundle.js'); t = rd(p)
t, n = re.subn(fz('return`${a}/${n}/${o} at ${s}:${l}:${d}`'), 'return`${o}.${n}.${a} ${s}:${l}`', t)
wr(p, t); print('songgi sana formati:', n)
print('tayyor')
