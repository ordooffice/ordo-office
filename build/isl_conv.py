# Inno Setup o'zbekcha tilini (Uzbek.isl) yangi alifboga o'girish: python isl_conv.py kirish.isl chiqish.isl
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newalpha
CUSTOM = '''
DesktopIcon=Iş stolida yorliq yaratiş
Associate=Hujjatlarni (.docx, .xlsx, .pptx …) "Bilan oçiş" röyxatiga qöşiş
Extra=Qöşimça:
Launch=OrdoOffice'ni işga tuşiriş
DotNet=.NET 8 Desktop Runtime örnatilmoqda (Windows ruxsat sörasa, "Да" ni bosing)…
DocsName=OrdoDocs hujjati
SheetsName=OrdoSheets jadvali
SlidesName=OrdoSlides taqdimoti
ExitAsk=Örnatişdan çiqilsinmi?
ExitText1=Örnatiş tugallanmadi. Hozir çiqsangiz, dastur örnatilmaydi.
ExitText2=Örnatişni boşqa vaqtda yana işga tuşirişingiz mumkin.
ExitYes=Ha, çiqiş
ExitNo=Yöq, davom etiş
HamkorLabel=HAMKORIMIZ
HamkorText=Buxgalteriya, soliq va huquqiy xizmatlar
SiteLabel=Dastur sayti:
UnAsk=OrdoOffice öçirilsinmi?
UnText1=OrdoOffice dasturi kompyuterdan öçiriladi.
UnText2=Sizning hujjatlaringiz va jadvallaringiz öçirilmaydi.
UnYes=Ha, öçiriş
UnNo=Yöq, qoldiriş
'''
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8-sig').read()
out = []; sec = ''
for line in t.splitlines():
    s = line.strip()
    if s.startswith('['): sec = s.lower()
    if sec in ('[messages]', '[custommessages]') and '=' in line and not s.startswith(';'):
        k, v = line.split('=', 1)
        v = re.sub(r'\[[^\]]*\]', lambda m: '\x00' + m.group(0)[1:-1] + '\x01', v)  # [name] saqlanadi
        v = v.replace('%n', '\x02')
        v = newalpha.conv(v, 'Windows Microsoft Setup Uninstall README INI')
        v = v.replace('\x02', '%n')
        v = v.replace('\x00', '[').replace('\x01', ']')
        line = k + '=' + v
    elif s.startswith('LanguageName='):
        line = 'LanguageName=Özbekça'
    out.append(line)
if sec != '[custommessages]': out.append('[CustomMessages]')
out += CUSTOM.strip().splitlines()
open(dst, 'w', encoding='utf-8-sig', newline='\r\n').write('\n'.join(out) + '\n')
print('isl:', dst)
