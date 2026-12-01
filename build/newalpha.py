# OrdoOffice: o'zbekcha matnni yangi lotin alifbosiga o'girish (O' -> Ö, G' -> Ğ, Sh -> Ş, Ch -> Ç).
# Inglizcha asl matnda (src) ham bor so'zlar, maxsus belgilar (%s, $(ARG), {x}, <teg>, &amp;) o'zgarmaydi.
import re
KEEP = {'Shift', 'SHIFT', 'Ctrl', 'Chrome', 'Show', 'checksum', 'StarChart', 'Flash', 'Push', 'Bash', 'SHA',
        'Microsoft', 'Search', 'Chart', 'Sheet', 'Sheets', 'Hash', 'Cache', 'cache', 'Sketch', 'Touch',
        'Watch', 'Switch', 'Branch', 'Launch', 'English', 'Dutch', 'Czech', 'Fresh', 'Splash', 'Finish',
        'Mesh', 'Dash', 'Chat', 'ChatGPT', 'Chinese', 'Schema', 'Scheme', 'Shape', 'Shapes', 'Shadow',
        'Archive', 'Batch', 'Match', 'Patch', 'Sharp', 'Chain', 'Check', 'Choice', 'Cheque', 'Flash',
        'Collabora', 'OrdoOffice', 'Windows', 'macOS', 'Linux', 'PostScript', 'Ghostscript', 'Scheduler'}
PROT = re.compile(r"%\w+|%\d+\$?\w*|\$\([^)]*\)|\$\w+\$?|\{[^{}]*\}|<[^<>]*>|&\w+;|https?://\S+|[\w.+-]+@[\w.-]+|\b[A-Z][A-Z0-9_]*\(")
AP = "ʻ'’‘`"
def _word(w):
    w = re.sub(r'([Oo])[' + AP + ']', lambda m: 'Ö' if m.group(1) == 'O' else 'ö', w)
    w = re.sub(r'([Gg])[' + AP + ']', lambda m: 'Ğ' if m.group(1) == 'G' else 'ğ', w)
    def sh(m, U, L):
        a, b = m.group(1), m.group(2)
        if a.isupper() and (b.isupper()): return U          # SH -> Ş (katta harfli so'z)
        return U if a.isupper() else L
    w = re.sub(r'([Ss])([Hh])', lambda m: sh(m, 'Ş', 'ş'), w)
    w = re.sub(r'([Cc])([Hh])', lambda m: sh(m, 'Ç', 'ç'), w)
    return w
TOK = re.compile(r"[A-Za-zÀ-ÿĞğŞşÇçÖö" + AP + "]+")
def conv(text, src=None):
    if not text: return text
    srcw = set(TOK.findall(src)) if src else set()
    out = []; pos = 0
    for m in PROT.finditer(text):
        out.append(_conv_plain(text[pos:m.start()], srcw)); out.append(m.group(0)); pos = m.end()
    out.append(_conv_plain(text[pos:], srcw))
    return ''.join(out)
def _conv_plain(s, srcw):
    def rep(m):
        w = m.group(0); core = w.strip(AP)
        if core in KEEP or core in srcw: return w
        return _word(w)
    return TOK.sub(rep, s)
if __name__ == '__main__':
    for t in ["Oʻchirish", "Bosh sahifa", "Gʻarbiy", "Ctrl+Shift+S bosing", "Ko'chirish %1 / %2", "OCHISH", "Taʼrifi", "Yo'q", "CHAR funksiyasi"]:
        print(t, '->', conv(t, "CHAR function Ctrl+Shift+S"))
