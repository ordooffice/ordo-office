# O'rnatuvchi oynasi rasmlari (OrdoOffice belgisi): python wizimg.py chiqish_papka
import os, sys
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1] if len(sys.argv) > 1 else '.'
def mark(sz):
    Z = sz * 4; im = Image.new('RGBA', (Z, Z), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    c = Z / 2; r = Z * 0.36; w = r * 0.32
    box = [c - r - w / 2, c - r - w / 2, c + r + w / 2, c + r + w / 2]
    g.arc(box, 90, 270, fill='#2563EB', width=int(w))
    g.arc(box, 270, 90, fill='#16A34A', width=int(w))
    ri = Z * 0.15; wi = Z * 0.10  # ichki sariq halqa
    g.ellipse([c - ri - wi / 2, c - ri - wi / 2, c + ri + wi / 2, c + ri + wi / 2], outline='#F59E0B', width=int(wi))
    return im.resize((sz, sz), Image.LANCZOS)
def font(px, bold=True):
    for f in (['segoeuib.ttf', 'seguisb.ttf'] if bold else ['segoeui.ttf']) + ['arialbd.ttf', 'DejaVuSans-Bold.ttf']:
        for d in ['C:/Windows/Fonts', '/usr/share/fonts/truetype/dejavu', '']:
            p = os.path.join(d, f)
            try: return ImageFont.truetype(p, px)
            except Exception: pass
    return ImageFont.load_default()
def big(w, h):
    im = Image.new('RGB', (w, h), '#FFFFFF'); g = ImageDraw.Draw(im)
    for y in range(h):  # yumshoq gradient
        k = y / h; col = (int(239 + 16 * k), int(246 + 9 * k), 255)
        g.line([(0, y), (w, y)], fill=col)
    g.rectangle([0, h - max(3, h // 100), w, h], fill='#2563EB')
    m = mark(int(w * 0.62)); im.paste(m, ((w - m.width) // 2, int(h * 0.26)), m)
    f = font(int(w * 0.135)); t = 'OrdoOffice'
    tw = g.textlength(t, font=f); g.text(((w - tw) / 2, int(h * 0.26) + m.height + h * 0.04), t, font=f, fill='#1F2937')
    f2 = font(int(w * 0.047), False); t2 = 'OrdoDocs · OrdoSheets · OrdoSlides'
    tw = g.textlength(t2, font=f2); g.text(((w - tw) / 2, int(h * 0.26) + m.height + h * 0.04 + w * 0.19), t2, font=f2, fill='#6B7280')
    return im
def small(w, h):
    im = Image.new('RGB', (w, h), '#FFFFFF'); m = mark(int(min(w, h) * 0.92))
    im.paste(m, ((w - m.width) // 2, (h - m.height) // 2), m); return im
B = [(164, 314), (246, 459), (328, 604)]; S = [(55, 55), (83, 80), (110, 106)]
bn, sn = [], []
for i, (w, h) in enumerate(B):
    p = os.path.join(out, 'wiz%d.bmp' % i); big(w, h).save(p); bn.append(p)
for i, (w, h) in enumerate(S):
    p = os.path.join(out, 'wizs%d.bmp' % i); small(w, h).save(p); sn.append(p)
print('rasmlar:', bn + sn)

# hamkor logosi (o'rnatuvchining oxirgi sahifasi uchun)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hisobchi_logo
hisobchi_logo.bmp(os.path.join(out, 'hisobchi.bmp')); print('hisobchi.bmp')
