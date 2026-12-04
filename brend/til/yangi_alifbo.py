# O'zbek lotin yozuvini yangi alifboga o'tkazish: o‘→ö, g‘→ğ, sh→ş, ch→ç
import re
SAQLA = re.compile(r'THE HISOBCHI|thehisobchi|Interchange|Monarch|Shift|chroot|Chat\b|https?://\S+|cell://\S+|\{[A-Za-z0-9]+\}|%[A-Z]+%?|<[^>]+>|`[^`]*`')
JUFT = [('O‘','Ö'),('o‘','ö'),('G‘','Ğ'),('g‘','ğ'),('SH','Ş'),('Sh','Ş'),('sh','ş'),('CH','Ç'),('Ch','Ç'),('ch','ç')]
def yangi(s):
    out=[]; i=0
    for m in SAQLA.finditer(s):
        out.append(_a(s[i:m.start()])); out.append(m.group(0)); i=m.end()
    out.append(_a(s[i:])); return ''.join(out)
def _a(t):
    for a,b in JUFT: t=t.replace(a,b)
    return t
