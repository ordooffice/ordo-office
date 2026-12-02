# OrdoOffice: dasturdan Collabora nomi, havolalari va keraksiz fayllarini tozalash (MPL-2.0)
# Litsenziya sahifasidagi asl mualliflik yozuvlari (MPL/LGPL talabi) va manba kod sarlavhalari o'zgartirilmaydi.
# Ishlatish: python tozalash.py <OrdoOffice papkasi>
import sys, os, re, json, glob, shutil, html, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newalpha
S = sys.argv[1]
C = os.path.join(S, 'cool')
SAYT = 'https://www.ordooffice.uz'
B = os.path.dirname(os.path.abspath(__file__))
def conv(s, src=None): return newalpha.conv(s, src).replace('OrdoŞeets', 'OrdoSheets')
def rd(p): return open(p, encoding='utf-8', errors='surrogateescape').read()
def wr(p, t): open(p, 'w', encoding='utf-8', errors='surrogateescape', newline='').write(t)

# 1) interfeysdagi Collabora havolalari (yordam, yangiliklar, forum, xato yuborish) -> OrdoOffice sayti
URL = re.compile(r'https?://[^"\'\s<>)\\`]*collabora[^"\'\s<>)\\`]*', re.I)
_c = r'(?:\\\r?\n)?'
BOL = re.compile('h' + _c + 't' + _c + 't' + _c + 'p' + _c + 's?' + _c + ':' + _c + '/' + _c + '/' + r'(?:[^"\'\s<>)\\`]|\\\r?\n)+')
n = 0
for p in glob.glob(os.path.join(C, '*.js')) + glob.glob(os.path.join(C, '*.html')):
    t0 = t = rd(p)
    # satr davomi (\\ + yangi qator) bilan bo'lingan havolalar: JS satrida bu belgi hech narsa bermaydi
    def bol(m):
        u = m.group(0).replace('\\\r\n', '').replace('\\\n', '')
        return SAYT if 'collabora' in u.lower() else m.group(0)
    t, kb = BOL.subn(bol, t)
    t2, k = URL.subn(SAYT, t)
    if t2 != t0: wr(p, t2); n += k + (1 if t != t0 else 0)
print('havolalar almashtirildi:', n)

# 1b) interfeys matnlarida (barcha tillar tarjimalari, sarlavhalar) "Collabora ..." nomi -> OrdoOffice
#     (mualliflik izohlari - Copyright/SPDX qatorlari - MPL talabi bo'yicha o'zgarmaydi)
def _ib(s):
    q = ''
    for ch in s:
        q += (r'[ \xa0]' if ch == ' ' else re.escape(ch)) + r'(?:\\\r?\n)?'
    return q
NOM = re.compile('|'.join(_ib(s) for s in ['Collabora Online Development Edition', 'Collabora Productivity Limited',
      'Collabora Online', 'Collabora Office']) + '|' + _ib('Collabora') + r'(?!(?:\\\r?\n)?t)')
nn = 0
for p in glob.glob(os.path.join(C, '*.js')) + glob.glob(os.path.join(C, '*.html')):
    t = rd(p)
    def nom(m):
        a = t.rfind('\n', 0, m.start()) + 1; b = t.find('\n', m.end())
        line = t[a:b if b >= 0 else len(t)]
        if 'Copyright' in line or 'SPDX' in line: return m.group(0)
        return 'OrdoOffice'
    t2, k = NOM.subn(nom, t)
    if t2 != t: wr(p, t2); nn += k
print('interfeysdagi Collabora nomlari almashtirildi:', nn)

# 2) o'zbekcha tarjimalarda qolgan nom (masalan "... Collabora Online ...") -> OrdoOffice
p = os.path.join(C, 'ordo-uz.js')
if os.path.exists(p):
    t = rd(p)
    # faqat tarjima qiymatlari: "kalit":"qiymat" juftligida qiymat qismi
    def fix(m): return m.group(1) + m.group(2).replace('Collabora Online', 'OrdoOffice').replace('Collabora Office', 'OrdoOffice') + m.group(3)
    t = re.sub(r'(":")((?:[^"\\]|\\.)*)(")', fix, t)
    wr(p, t); print('tarjimalardagi nom tozalandi')

# 3) Qt qobig'i (saqlash/ochish/chop etish oynalari, yorliq menyusi) o'zbekcha: coda_ru.ts
QT = json.load(open(os.path.join(B, 'uz_qt.json'), encoding='utf-8'))
p = os.path.join(S, 'program', 'translations', 'coda_ru.ts')
if os.path.exists(p):
    t = rd(p); k = 0
    def msg(m):
        global k
        blk = m.group(0); s = re.search(r'<source>(.*?)</source>', blk, re.S)
        if not s: return blk
        src = html.unescape(s.group(1))
        if src not in QT: return blk
        k += 1
        tr = '<translation>' + html.escape(conv(QT[src], src), quote=False) + '</translation>'
        return re.sub(r'<translation[^>]*>.*?</translation>|<translation[^>]*/>', tr, blk, count=1, flags=re.S)
    t = re.sub(r'<message>.*?</message>', msg, t, flags=re.S)
    wr(p, t); print('Qt oynalari tarjimasi:', k)

# 4) keraksiz Collabora fayllari (EULA, mualliflar ro'yxati, SBOM)
for f in ['EULA_en-US.rtf', 'EULA.odt', 'CREDITS.fodt']:
    q = os.path.join(S, f)
    if os.path.exists(q): os.remove(q); print('olib tashlandi:', f)
shutil.rmtree(os.path.join(S, 'sbom'), ignore_errors=True)
p = os.path.join(S, 'program', 'version.ini')
if os.path.exists(p):
    t = rd(p); wr(p, re.sub(r'(?m)^Vendor=.*$', 'Vendor=OrdoOffice', t)); print('version.ini: Vendor=OrdoOffice')

# mahsulot nomi (dialoglardagi %PRODUCTNAME, saqlangan hujjat "generator" yozuvi) va ishlab chiqaruvchi
p = os.path.join(S, 'share', 'registry', 'main.xcd')
if os.path.exists(p):
    t = rd(p)
    t = t.replace('<prop oor:name="ooName"><value>Collabora Office</value></prop>', '<prop oor:name="ooName"><value>OrdoOffice</value></prop>')
    t = t.replace('<prop oor:name="ooVendor"><value>Collabora Productivity Limited</value></prop>', '<prop oor:name="ooVendor"><value>Ordo</value></prop>')
    wr(p, t); print('main.xcd: ooName/ooVendor ->', 'Collabora' not in t and 'tozalandi' or 'QOLDI')

# 5) exe ichidagi yozuvlar (uzunligi aynan bir xil qoldiriladi)
def pad(new, old): return new + ' ' * (len(old) - len(new))
LAT = [('You are a helpful assistant for Collabora Online.', 'You are a helpful assistant for OrdoOffice.'),
       ('call it Collabora Online and do not', 'call it OrdoOffice and do not'),
       ('Collabora Office Desktop (CODA)', 'OrdoOffice - Ofis paketi'),
       ("the CollaboraOffice version in '%s'", "the OrdoOffice version in '%s'")]
U16 = [('https://support.collaboraoffice.com/crashreport/submit/', None),  # nosozlik hisobotlari Collabora'ga yuborilmasin
       ('CollaboraOffice-CrashReporter/1.0 (Windows)', 'OrdoOffice-CrashReporter/1.0 (Windows)'),
       ('CollaboraOffice-', 'OrdoOfficeCrash-'),
       ('Collabora Office ODF IFilter Persistent Handler', 'OrdoOffice ODF IFilter Persistent Handler')]
for exe in glob.glob(os.path.join(S, 'program', '*.exe')):
    b = open(exe, 'rb').read(); o = b
    for old, new in LAT:
        b = b.replace(old.encode('latin1'), pad(new, old).encode('latin1'))
    for old, new in U16:
        if new is None:
            new = 'https://ordooffice.invalid/'; new = new + 'x' * (len(old) - len(new))
        assert len(pad(new, old)) == len(old)
        b = b.replace(old.encode('utf-16le'), pad(new, old).encode('utf-16le'))
    if b != o:
        assert len(b) == len(o)
        open(exe, 'wb').write(b); print('exe tozalandi:', os.path.basename(exe))

# 6) qo'llanmalardagi video havolalari va uslub nomlari
YT = re.compile(r'https://www\.youtube\.com/playlist\?list=[A-Za-z0-9_-]+')
USLUB = json.load(open(os.path.join(B, 'uz_uslub.json'), encoding='utf-8'))
for name in ('Calc-Intro-Template.ods', 'Impress-Intro-Template.odp'):
    p = os.path.join(C, 'introdocs', name)
    if not os.path.exists(p): continue
    z = zipfile.ZipFile(p); items = [(i, z.read(i.filename)) for i in z.infolist()]; z.close()
    out = []
    for info, data in items:
        if info.filename.endswith('.xml'):
            x = data.decode('utf-8'); x = YT.sub(SAYT, x)
            def dn(m):
                v = html.unescape(m.group(2))
                for a, bb in USLUB.items():
                    if v == a or v.startswith(a + '-') or v.startswith(a + ' '):
                        v = conv(bb) + v[len(a):]; break
                return m.group(1) + html.escape(v, quote=True) + '"'
            x = re.sub(r'(style:display-name=")([^"]*)"', dn, x)
            data = x.encode('utf-8')
        out.append((info, data))
    with zipfile.ZipFile(p + '.tmp', 'w') as w:
        for info, data in out:
            w.writestr(info, data, compress_type=zipfile.ZIP_STORED if info.filename == 'mimetype' else zipfile.ZIP_DEFLATED)
    os.replace(p + '.tmp', p); print('qollanma havola va uslublari:', name)

# 7) tekshiruv: foydalanuvchiga ko'rinadigan joylarda qolgan Collabora so'zi
qoldi = []
for p in [os.path.join(C, 'ordo-uz.js'), os.path.join(C, 'cool.html')] + glob.glob(os.path.join(S, 'program', 'translations', 'coda_ru.ts')):
    if os.path.exists(p):
        t = rd(p); k = len(re.findall(r'https?://[^"\']*collabora', t, re.I))
        if k: qoldi.append((os.path.basename(p), k))
print('qolgan Collabora havolalari:', qoldi or 'yoq')
