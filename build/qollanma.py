# OrdoOffice: "Jadvalga / Taqdimotga xush kelibsiz" qo'llanmalarini o'zbekchalashtirish (MPL-2.0)
# Matn build/uz_qollanma.json dan olinadi; "Collabora" rasmlari OrdoOffice rasmiga almashtiriladi;
# ko'rinish rasmlari LibreOffice bo'lsa qayta chiziladi.
# Ishlatish: python qollanma.py <OrdoOffice papkasi> [soffice yo'li]
import sys, os, re, html, json, zipfile, shutil, subprocess, tempfile, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newalpha
def conv(s, src=None):  # brend nomlari (OrdoSheets) o'zgarmasin
    return newalpha.conv(s, src).replace('OrdoŞeets', 'OrdoSheets')
S = sys.argv[1]
SOFFICE = sys.argv[2] if len(sys.argv) > 2 else ''
D = os.path.join(S, 'cool', 'introdocs')
MAP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uz_qollanma.json'), encoding='utf-8'))
DOCS = {'Calc-Intro-Template.ods': MAP['calc'], 'Impress-Intro-Template.odp': MAP['impress']}
from PIL import Image, ImageDraw, ImageFont


def shrift(size, bold=False):
    for f in (['seguisb.ttf', 'segoeuib.ttf', 'arialbd.ttf', 'DejaVuSans-Bold.ttf'] if bold else ['segoeui.ttf', 'arial.ttf', 'DejaVuSans.ttf']):
        for d in ('C:/Windows/Fonts/', '/usr/share/fonts/truetype/dejavu/', ''):
            try: return ImageFont.truetype(d + f, size)
            except Exception: pass
    return ImageFont.load_default()


def muqova(w, h):  # OrdoSlides muqova slaydi (Collabora reklama slaydi o'rniga)
    k = 4; W, H = w * k, h * k
    im = Image.new('RGB', (W, H), (217, 119, 6)); d = ImageDraw.Draw(im)
    d.rectangle([0, int(H * .78), W, H], fill=(180, 83, 9))
    r = int(H * .16); cx, cy = int(W * .82), int(H * .40); sw = max(4, int(r * .30))
    d.ellipse([cx - r - sw, cy - r - sw, cx + r + sw, cy + r + sw], fill=(255, 255, 255))
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 90, 270, fill=(37, 99, 235)); d.pieslice([cx - r, cy - r, cx + r, cy + r], 270, 90, fill=(22, 163, 74))
    ri = int(r * .62); d.ellipse([cx - ri, cy - ri, cx + ri, cy + ri], fill=(255, 255, 255))
    rr = int(r * .40); d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(245, 158, 11)); r3 = int(r * .22); d.ellipse([cx - r3, cy - r3, cx + r3, cy + r3], fill=(255, 255, 255))
    d.text((int(W * .07), int(H * .22)), 'OrdoSlides', font=shrift(int(H * .15), True), fill=(255, 255, 255))
    d.text((int(W * .07), int(H * .44)), conv("Taqdimotlar – oson va chiroyli"), font=shrift(int(H * .07)), fill=(255, 247, 237))
    d.text((int(W * .07), int(H * .85)), 'OrdoOffice', font=shrift(int(H * .06), True), fill=(255, 255, 255))
    return im.resize((w, h), Image.LANCZOS)


def noutbuk(data):  # Impress noutbuk rasmi: ekrandagi Collabora slaydi o'rniga OrdoSlides muqovasi
    im = Image.open(io.BytesIO(data)).convert('RGB')
    if im.size != (1536, 864): return data
    im.paste(muqova(477, 280), (496, 335))
    for y in (53, 105, 156, 208, 260, 311, 363):  # chapdagi kichik slaydlar
        im.paste(muqova(73, 44), (397, 250 + y))
    b = io.BytesIO(); im.save(b, 'PNG'); return b.getvalue()


def tarjima(path, M):
    z = zipfile.ZipFile(path); items = [(i, z.read(i.filename)) for i in z.infolist()]; z.close()
    n = 0; out = []
    for info, data in items:
        nm = info.filename
        if nm.endswith('.xml') and not nm.startswith('META-INF'):
            x = data.decode('utf-8')
            for old, new in MAP.get('varaqlar', {}).items():  # varaq nomlari (formulalar va sozlamalarda ham)
                x = x.replace(html.escape(old, quote=False), html.escape(conv(new), quote=False))
            data = x.encode('utf-8')
        if nm.endswith('.xml') and not nm.startswith('META-INF') and 'settings' not in nm:
            x = data.decode('utf-8')
            def rep(m):
                nonlocal n
                s = html.unescape(m.group(1))
                if s in M:
                    n += 1
                    return '>' + html.escape(conv(M[s], s + ' OrdoSheets OrdoSlides OrdoDocs OrdoOffice'), quote=False) + '<'
                return m.group(0)
            x = re.sub(r'>([^<>]+)<', rep, x)
            x = x.replace('fo:language="en"', 'fo:language="uz"').replace('fo:country="GB"', 'fo:country="UZ"').replace('fo:country="US"', 'fo:country="UZ"')
            x = x.replace('Collabora Office', 'OrdoOffice').replace('Collabora Online', 'OrdoOffice')
            data = x.encode('utf-8')
        elif nm == 'Pictures/1000000100000600000003602A9856E0.png':
            data = noutbuk(data)
        out.append((info, data))
    tmp = path + '.tmp'
    with zipfile.ZipFile(tmp, 'w') as w:
        for info, data in out:
            w.writestr(info, data, compress_type=zipfile.ZIP_STORED if info.filename == 'mimetype' else zipfile.ZIP_DEFLATED)
    os.replace(tmp, path)
    return n


for name, M in DOCS.items():
    p = os.path.join(D, name)
    if os.path.exists(p): print('qollanma:', name, tarjima(p, M))
p = os.path.join(D, 'introdocs.js')
if os.path.exists(p):
    t = open(p, encoding='utf-8').read()
    print('qollanma nomlari:', 'Welcome to Spreadsheet' in t)

if not SOFFICE or not os.path.exists(SOFFICE):
    print('LibreOffice topilmadi: qollanma rasmlari ozgarmadi'); sys.exit(0)


def chiz(src, out, keep_page=None):  # hujjatning birinchi sahifasi (yoki keep_page-slayd) rasmi
    tmp = tempfile.mkdtemp(prefix='ordo-q-'); work = os.path.join(tmp, os.path.basename(src)); shutil.copy(src, work)
    if keep_page is not None:  # faqat bitta slayd qoldiriladi
        z = zipfile.ZipFile(work); items = [(i, z.read(i.filename)) for i in z.infolist()]; z.close()
        with zipfile.ZipFile(work, 'w') as w:
            for info, data in items:
                if info.filename in ('content.xml', 'l10n_template.xml'):
                    x = data.decode('utf-8'); pages = list(re.finditer(r'<draw:page .*?</draw:page>', x, re.S))
                    if len(pages) > keep_page:
                        keep = pages[keep_page].group(0)
                        x = x[:pages[0].start()] + keep + x[pages[-1].end():]
                    data = x.encode('utf-8')
                w.writestr(info, data, compress_type=zipfile.ZIP_STORED if info.filename == 'mimetype' else zipfile.ZIP_DEFLATED)
    try:
        subprocess.run([SOFFICE, '--headless', '--norestore', '--convert-to', 'png', '--outdir', tmp, work], timeout=180,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        png = os.path.splitext(work)[0] + '.png'
        if os.path.exists(png): shutil.copy(png, out); return True
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return False


def konsol(doc, s2, s3):  # "Ma'ruzachi oynasi" rasmi: inglizcha slaydlar o'rniga o'zbekcha slaydlar va yozuvlar
    nm = 'Pictures/1000000100000BD0000006C618E29A0F.png'
    z = zipfile.ZipFile(doc); items = [(i, z.read(i.filename)) for i in z.infolist()]; z.close()
    ok = False; out = []
    for info, data in items:
        if info.filename == nm:
            im = Image.open(io.BytesIO(data)).convert('RGB')
            if im.size == (3024, 1734):
                im.paste(Image.open(s2).convert('RGB').resize((1694, 953), Image.LANCZOS), (60, 269))
                im.paste(Image.open(s3).convert('RGB').resize((756, 426), Image.LANCZOS), (1939, 271))
                d = ImageDraw.Draw(im); f = shrift(46); bg = (26, 26, 26); fg = (200, 200, 200)
                d.rectangle([1930, 180, 2700, 250], fill=bg); d.text((1940, 188), conv("Keyingi slayd"), font=f, fill=fg)
                d.rectangle([1930, 770, 2700, 845], fill=bg); d.text((1940, 780), conv("Izoh yo'q"), font=f, fill=fg)
                d.rectangle([180, 1262, 430, 1330], fill=bg); d.text((192, 1272), 'Slayd 2 / 7', font=shrift(40), fill=fg)
                b = io.BytesIO(); im.save(b, 'PNG'); data = b.getvalue(); ok = True
        out.append((info, data))
    with zipfile.ZipFile(doc + '.tmp', 'w') as w:
        for info, data in out:
            w.writestr(info, data, compress_type=zipfile.ZIP_STORED if info.filename == 'mimetype' else zipfile.ZIP_DEFLATED)
    os.replace(doc + '.tmp', doc)
    print("ma'ruzachi oynasi rasmi:", ok)


tmp = tempfile.mkdtemp(prefix='ordo-qr-')
for name, prev in (('Impress-Intro-Template.odp', 'Impress-Intro-Template.png'), ('Calc-Intro-Template.ods', 'Calc-Intro-Template.png')):
    src = os.path.join(D, name); pp = os.path.join(D, 'preview', prev)
    if not (os.path.exists(src) and os.path.exists(pp)): continue
    # rasm uchun "_" belgilarini olib tashlangan nusxa
    work = os.path.join(tmp, name); shutil.copy(src, work)
    z = zipfile.ZipFile(work); items = [(i, z.read(i.filename)) for i in z.infolist()]; z.close()
    with zipfile.ZipFile(work, 'w') as w:
        for info, data in items:
            if info.filename.endswith('.xml'):
                data = re.sub(r'>_', '>', data.decode('utf-8')).encode('utf-8')
            w.writestr(info, data, compress_type=zipfile.ZIP_STORED if info.filename == 'mimetype' else zipfile.ZIP_DEFLATED)
    out = os.path.join(tmp, prev)
    if chiz(work, out):
        old = Image.open(pp).size
        im = Image.open(out).convert('RGB')
        if name.endswith('.ods'):  # jadval: eski rasmdagidek yuqori chap qism
            w0, h0 = im.size; px = im.load(); top = 0
            for y in range(h0):  # birinchi yashil sarlavhadan boshlab (varaq nomi yozilgan sahifa boshi kerak emas)
                if any(px[x, y][1] > 90 and px[x, y][0] < 40 and px[x, y][2] < 40 for x in range(0, w0, 4)): top = max(0, y - 12); break
            x0 = int(w0 * 0.18); im = im.crop((x0, top, w0, min(h0, top + int((w0 - x0) * old[1] / old[0]))))
        im.thumbnail((old[0] * 2, old[1] * 2), Image.LANCZOS)
        im.quantize(colors=256, method=Image.MEDIANCUT).save(pp, optimize=True)
        print('qollanma rasmi:', prev, im.size)
    if name.endswith('.odp'):
        s2, s3 = os.path.join(tmp, 's2.png'), os.path.join(tmp, 's3.png')
        if chiz(work, s2, 1) and chiz(work, s3, 2): konsol(src, s2, s3)
for f in os.listdir(os.path.join(D, 'preview')):
    if re.search(r'-(de|hu|nl|sv|zh-Hans)\.png$', f): os.remove(os.path.join(D, 'preview', f))
shutil.rmtree(tmp, ignore_errors=True)
