# OrdoDocs / OrdoSheets / OrdoSlides hujjat ikonkalari: python fileicons.py chiqish_papka
import sys, os
from PIL import Image, ImageDraw
COL = {'docs': '#2563EB', 'sheets': '#16A34A', 'slides': '#F59E0B'}
def icon(kind, S=1024):
    Z = S * 2; k = Z / 100  # 100 birlikli to'r, keyin kichraytiriladi (silliq chiziqlar)
    im = Image.new('RGBA', (Z, Z), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    P = lambda *xy: [(x * k, y * k) for x, y in zip(xy[::2], xy[1::2])]
    R = lambda x0, y0, x1, y1: [x0 * k, y0 * k, x1 * k, y1 * k]
    lw = int(2 * k)
    # varaq (o'ng yuqori burchagi bukilgan)
    g.polygon(P(22, 6, 66, 6, 86, 26, 86, 94, 22, 94), fill='#FFFFFF', outline='#9CA3AF', width=lw)
    g.polygon(P(66, 6, 66, 26, 86, 26), fill='#E5E7EB', outline='#9CA3AF', width=lw)
    if kind == 'docs':  # matn satrlari
        for i, w in enumerate([30, 30, 30, 20]):
            y = 36 + i * 10; g.rounded_rectangle(R(48, y, 48 + w, y + 4), radius=2 * k, fill='#BFD0F8')
    elif kind == 'sheets':  # katakchalar
        g.rectangle(R(46, 34, 80, 72), fill='#DCFCE7', outline='#86EFAC', width=int(1.5 * k))
        for x in (57.3, 68.6): g.line(P(x, 34, x, 72), fill='#86EFAC', width=int(1.5 * k))
        for y in (43.5, 53, 62.5): g.line(P(46, y, 80, y), fill='#86EFAC', width=int(1.5 * k))
    else:  # slayd
        g.rounded_rectangle(R(46, 34, 80, 60), radius=2 * k, fill='#FDECC8', outline='#F8C873', width=int(1.5 * k))
        g.rounded_rectangle(R(51, 40, 71, 43.5), radius=1.7 * k, fill='#F59E0B')
        g.rounded_rectangle(R(51, 47, 75, 49.5), radius=1.2 * k, fill='#F8C873')
        g.rounded_rectangle(R(51, 52, 67, 54.5), radius=1.2 * k, fill='#F8C873')
    # chap pastdagi rangli nishon: oq halqa + belgi
    g.rounded_rectangle(R(4, 44, 54, 94), radius=9 * k, fill=COL[kind])
    cx, cy, r, w = 29, 69, 14, 5
    g.ellipse(R(cx - r - w / 2, cy - r - w / 2, cx + r + w / 2, cy + r + w / 2), outline='#FFFFFF', width=int(w * k))
    if kind in ('docs', 'sheets'):
        g.rounded_rectangle(R(22, 66.5, 36, 71.5), radius=2.5 * k, fill='#FFFFFF')
    if kind == 'sheets':
        g.rounded_rectangle(R(26.5, 62, 31.5, 76), radius=2.5 * k, fill='#FFFFFF')
    if kind == 'slides':
        g.polygon(P(26, 63, 35, 69, 26, 75), fill='#FFFFFF')
        g.line(P(26, 63, 35, 69, 26, 75, 26, 63), fill='#FFFFFF', width=int(2.5 * k), joint='curve')
    return im.resize((S, S), Image.LANCZOS)
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    for kd in ('docs', 'sheets', 'slides'):
        p = os.path.join(out, 'ordo-%s.ico' % kd)
        icon(kd).save(p, sizes=[(16,16),(20,20),(24,24),(32,32),(40,40),(48,48),(64,64),(128,128),(256,256)])
        print('ikonka:', p)
