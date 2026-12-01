# OrdoDocs / OrdoSheets hujjat ikonkalari: python fileicons.py chiqish_papka
import sys, os
from PIL import Image, ImageDraw
BLUE, GREEN, AMBER = '#2563EB', '#16A34A', '#F59E0B'
def icon(kind, S=1024):
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    col = BLUE if kind == 'docs' else GREEN
    # varaq (o'ng yuqori burchagi bukilgan)
    L, T, R, B = S*0.20, S*0.06, S*0.86, S*0.94; f = S*0.20
    g.polygon([(L, T), (R-f, T), (R, T+f), (R, B), (L, B)], fill='#FFFFFF', outline='#9CA3AF', width=int(S*0.018))
    g.polygon([(R-f, T), (R-f, T+f), (R, T+f)], fill='#E5E7EB', outline='#9CA3AF', width=int(S*0.018))
    # varaq ichidagi belgi: satrlar yoki katakcha
    if kind == 'docs':
        for i, w in enumerate([0.46, 0.46, 0.46, 0.30]):
            y = T + S*0.30 + i*S*0.10
            g.rounded_rectangle([R - S*0.06 - S*w, y, R - S*0.06, y + S*0.045], radius=S*0.02, fill='#C7D2FE')
    else:
        x0, y0, x1, y1 = R - S*0.48, T + S*0.27, R - S*0.07, T + S*0.68
        g.rectangle([x0, y0, x1, y1], fill='#DCFCE7', outline='#86EFAC', width=int(S*0.012))
        for k in (1, 2): g.line([(x0 + (x1-x0)*k/3, y0), (x0 + (x1-x0)*k/3, y1)], fill='#86EFAC', width=int(S*0.012))
        for k in (1, 2, 3): g.line([(x0, y0 + (y1-y0)*k/4), (x1, y0 + (y1-y0)*k/4)], fill='#86EFAC', width=int(S*0.012))
    # chap pastki burchakdagi rangli nishon (brend halqasi)
    bx0, by0, bx1, by1 = S*0.04, S*0.44, S*0.60, S*1.00
    g.rounded_rectangle([bx0, by0, bx1, by1], radius=S*0.10, fill=col)
    c = ((bx0+bx1)/2, (by0+by1)/2); r = (bx1-bx0)*0.30; w = r*0.36
    g.ellipse([c[0]-r-w/2, c[1]-r-w/2, c[0]+r+w/2, c[1]+r+w/2], outline='#FFFFFF', width=int(w))
    t = w*0.95; Lb = r*1.05
    g.rounded_rectangle([c[0]-Lb/2, c[1]-t/2, c[0]+Lb/2, c[1]+t/2], radius=t/2, fill=AMBER)
    if kind == 'sheets':
        g.rounded_rectangle([c[0]-t/2, c[1]-Lb/2, c[0]+t/2, c[1]+Lb/2], radius=t/2, fill=AMBER)
    return im
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    for k in ('docs', 'sheets'):
        big = icon(k)
        p = os.path.join(out, 'ordo-%s.ico' % k)
        big.save(p, sizes=[(16,16),(20,20),(24,24),(32,32),(40,40),(48,48),(64,64),(128,128),(256,256)])
        print('ikonka:', p)
