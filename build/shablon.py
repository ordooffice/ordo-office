# OrdoOffice: shablonlarni o'zbekchalashtirish (MPL-2.0)
# 1) hujjat shablonlari (xat, tarjimai hol, rezyume) ichidagi namuna matni o'zbekchaga o'giriladi (build/uz_shablon.json);
# 2) "Boshqa shablonlar" oynasidagi ko'rinish rasmlari o'zbekcha namuna matni bilan qayta chiziladi (LibreOffice bo'lsa).
# Ishlatish: python shablon.py <OrdoOffice papkasi> [soffice yo'li]
import sys, os, re, html, json, zipfile, glob, shutil, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newalpha
conv = newalpha.conv
S = sys.argv[1]
SOFFICE = sys.argv[2] if len(sys.argv) > 2 else ''
T = os.path.join(S, 'templates')
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uz_shablon.json'), encoding='utf-8'))


def qayta_yoz(path, fn):
    z = zipfile.ZipFile(path); items = [(i, z.read(i.filename)) for i in z.infolist()]; z.close()
    tmp = path + '.tmp'
    with zipfile.ZipFile(tmp, 'w') as w:
        for info, data in items:
            data = fn(info.filename, data)
            w.writestr(info, data, compress_type=zipfile.ZIP_STORED if info.filename == 'mimetype' else zipfile.ZIP_DEFLATED)
    os.replace(tmp, path)


def tarjima(path):
    n = [0]
    def fn(name, data):
        if name not in ('content.xml', 'styles.xml', 'meta.xml'): return data
        x = data.decode('utf-8')
        def rep(m):
            s = html.unescape(m.group(1))
            if s in M:
                n[0] += 1
                return '>' + html.escape(conv(M[s]), quote=False) + '<'
            return m.group(0)
        x = re.sub(r'>([^<>]+)<', rep, x)
        # xat sanasi: inglizcha qotirilgan sana o'rniga bugungi sana, 03.12.2026 ko'rinishida
        x = re.sub(r'(<text:date [^>]*?)text:fixed="true"([^>]*>)[^<]*(</text:date>)', r'\1text:fixed="false"\2\3', x)
        x = re.sub(r'(<number:date-style style:name="N41")[^>]*>.*?(</number:date-style>)',
                   r'\1><number:day number:style="long"/><number:text>.</number:text><number:month number:style="long"/>'
                   r'<number:text>.</number:text><number:year number:style="long"/>\2', x, flags=re.S)
        return x.encode('utf-8')
    qayta_yoz(path, fn)
    return n[0]


for f in sorted(glob.glob(os.path.join(T, 'files', 'text', '*.odt'))):
    print('shablon matni:', os.path.basename(f), tarjima(f))



def nusxa():  # interfeys "cool/templates" dagi nusxadan foydalanadi: o'zgarishlarni u yerga ham ko'chiramiz
    C = os.path.join(S, 'cool', 'templates')
    if not os.path.isdir(C): return
    n = 0
    for sub in ('files', 'previews'):
        for f in glob.glob(os.path.join(T, sub, '**', '*'), recursive=True):
            if not os.path.isfile(f): continue
            d = os.path.join(C, os.path.relpath(f, T))
            if os.path.exists(d): shutil.copy(f, d); n += 1
    print('cool/templates ga kochirildi:', n)

# --- ko'rinish rasmlari ---
if not SOFFICE or not os.path.exists(SOFFICE):
    print('LibreOffice topilmadi: ko\'rinish rasmlari o\'zgarmadi'); nusxa(); sys.exit(0)
from PIL import Image
js = open(os.path.join(T, 'templates.js'), encoding='utf-8').read()
pairs = re.findall(r'"path":\s*"templates/(files/[^"]+)".*?"preview":\s*"templates/(previews/[^"]+)"', js, re.S)
SARLAVHA, TAVSIF = conv("Taqdimot sarlavhasi"), conv("Qisqacha tavsif matni")
QISQA = {'Candy.odp': (conv("Sarlavha"), conv("Qisqa tavsif"))}
FIKR = [conv(x) for x in ["Birinchi asosiy fikr", "Ikkinchi asosiy fikr", "Uchinchi asosiy fikr"]]


def namuna(path):  # taqdimotning birinchi slaydiga namuna matn (faqat rasm uchun, shablonning o'zi bo'sh qoladi)
    t, s = QISQA.get(os.path.basename(path), (SARLAVHA, TAVSIF))
    def fn(name, data):
        if name != 'content.xml': return data
        x = data.decode('utf-8'); a = x.find('<draw:page '); b = x.find('</draw:page>', a)
        if a < 0: return data
        body = {'title': '<text:p>' + t + '</text:p>', 'subtitle': '<text:p>' + s + '</text:p>',
                'outline': ''.join('<text:list><text:list-item><text:p>' + o + '</text:p></text:list-item></text:list>' for o in FIKR)}
        def fill(m):
            return m.group(1).replace(' presentation:placeholder="true"', '') + '<draw:text-box>' + body[m.group(2)] + '</draw:text-box>'
        pg = re.sub(r'(<draw:frame [^>]*presentation:class="(title|subtitle|outline)"[^>]*>)<draw:text-box/>', fill, x[a:b])
        return (x[:a] + pg + x[b:]).encode('utf-8')
    qayta_yoz(path, fn)


tmp = tempfile.mkdtemp(prefix='ordo-shablon-')
ok = 0
for src, prev in pairs:
    fp = os.path.join(T, src); pp = os.path.join(T, prev)
    if not os.path.exists(fp) or not os.path.exists(pp): continue
    name = os.path.basename(fp); work = os.path.join(tmp, name)
    shutil.copy(fp, work)
    if name.endswith('.odp'): namuna(work)
    elif name.lower() in ('default.odt', 'modern.odt', 'simple.odt'): continue  # faqat shrift namunalari, inglizcha matn yo'q
    try:
        subprocess.run([SOFFICE, '--headless', '--norestore', '--convert-to', 'png', '--outdir', tmp, work],
                       timeout=180, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print('rasm chizilmadi:', name, e); continue
    png = os.path.splitext(work)[0] + '.png'
    if not os.path.exists(png): print('rasm chizilmadi:', name); continue
    im = Image.open(png).convert('RGB')
    if name.endswith('.odt'):  # sahifaning yuqori qismi (eski rasmlardagidek), bo'yi 512
        im.thumbnail((362, 512), Image.LANCZOS)
    else:
        im.thumbnail((512, 512), Image.LANCZOS)
    im.quantize(colors=256, method=Image.MEDIANCUT).save(pp, optimize=True)
    ok += 1; print('korinish rasmi:', prev, im.size)
shutil.rmtree(tmp, ignore_errors=True)
print('shablon rasmlari:', ok)
nusxa()
