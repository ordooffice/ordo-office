# THE HISOBCHI Office — alohida yorliqlar uchun: dastur "--new=writer|calc|impress" parametri bilan
# ishga tushsa, bosh sahifa o'rniga darhol shu turdagi yangi bo'sh hujjat ochiladi.
# Ishlatish:  python yorliq.py <CODA.cpp yo'li>
import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()

# ---------- Yangilanish: dastur ichidagi "Yangilash" tugmasi yangi o'rnatuvchini yuklab, ishga tushiradi ----------
# Manzil kod ichida qat'iy yozilgan: sahifadan kelgan xabar faqat "boshla" degan buyruq, manzilni o'zgartira olmaydi.
YANGILA = r"""
#include <urlmon.h>
#pragma comment(lib, "urlmon.lib")
// THE HISOBCHI: yangi o'rnatuvchini vaqtinchalik papkaga yuklab, ishga tushiradi; yuklab bo'lmasa brauzerda ochadi.
static void thYangila()
{
    static std::atomic<bool> ishda{ false };
    if (ishda.exchange(true))
        return;
    std::thread([]() {
        const std::wstring manzil = L"https://github.com/thehisobchi/office/releases/latest/download/THE-HISOBCHI-Office.exe";
        const std::wstring yangisi = manzil + L"?t=" + std::to_wstring(GetTickCount64());
        wchar_t tmp[MAX_PATH + 1] = { 0 };
        std::wstring fayl;
        if (GetTempPathW(MAX_PATH, tmp) > 0)
            fayl = std::wstring(tmp) + L"THE-HISOBCHI-Office-yangi.exe";
        if (!fayl.empty() && URLDownloadToFileW(nullptr, yangisi.c_str(), fayl.c_str(), 0, nullptr) == S_OK)
            ShellExecuteW(nullptr, L"open", fayl.c_str(), L"/SILENT /CLOSEAPPLICATIONS /NOCANCEL", nullptr, SW_SHOWNORMAL);
        else
            ShellExecuteW(nullptr, L"open", manzil.c_str(), nullptr, nullptr, SW_SHOWNORMAL);
        ishda = false;
    }).detach();
}
"""
def yangila_qosh():
    global t
    if 'thYangila' in t: print('yangila: allaqachon qo\'shilgan'); return
    a = '#include "windows.hpp"\n'
    if t.count(a) != 1: sys.exit('XATO (yangila): windows.hpp qatori %d marta topildi' % t.count(a))
    t = t.replace(a, a + YANGILA, 1)
    b = 'else if (s == L"LICENSE")'
    if t.count(b) != 1: sys.exit('XATO (yangila): LICENSE xabari joyi %d marta topildi' % t.count(b))
    t = t.replace(b, 'else if (s == L"THYANGILA")\n        {\n            thYangila();\n        }\n        ' + b, 1)
    print('yangila: THYANGILA xabari qo\'shildi')
yangila_qosh()
if 'thResolveArg' in t:
    open(p, 'w', encoding='utf-8', newline='').write(t)
    print('yorliq: allaqachon qo\'shilgan'); sys.exit(0)

YORDAMCHI = r'''// THE HISOBCHI: "--new=writer|calc|impress" -> yangi bo'sh hujjat nusxasining yo'li; boshqa parametr -> o'zi.
static std::wstring thResolveArg(const wchar_t* arg)
{
    const std::wstring a(arg);
    if (a.rfind(L"--new=", 0) != 0)
        return a;
    const std::wstring kind = a.substr(6);
    DocumentType type;
    if (kind == L"writer")
        type = DocumentType::TEXT;
    else if (kind == L"calc")
        type = DocumentType::SPREADSHEET;
    else if (kind == L"impress")
        type = DocumentType::PRESENTATION;
    else
        return std::wstring();
    return new_document(type, std::string(), std::string());
}

'''
def bir(pat, rep, nom):
    global t
    t, c = re.subn(pat, rep, t, count=0, flags=re.S)
    if c != 1: sys.exit('XATO (yorliq): "%s" joyi %d marta topildi' % (nom, c))

bir(r'(static bool hasDocumentArguments\(\))', lambda m: YORDAMCHI + m.group(1), 'hasDocumentArguments')
bir(r'uris \+= pathToURI\(Poco::Path\(Util::wide_string_to_string\(__wargv\[i\]\)\)\) \+ \' \';',
    lambda m: '{\n            const std::wstring thArg = thResolveArg(__wargv[i]);\n            if (!thArg.empty())\n                uris += pathToURI(Poco::Path(Util::wide_string_to_string(thArg))) + \' \';\n        }',
    'ikkinchi nusxa')
bir(r'auto path = Poco::Path\(Util::wide_string_to_string\(__wargv\[i\]\)\);(\s*)filenamesAndUrisToOpen\.push_back\(\{ path\.getFileName\(\), pathToURI\(path\) \}\);(\s*\}\s*)\}',
    lambda m: 'const std::wstring thArg = thResolveArg(__wargv[i]);' + m.group(1) + 'if (thArg.empty())' + m.group(1) + '    continue;' + m.group(1)
              + 'auto path = Poco::Path(Util::wide_string_to_string(thArg));' + m.group(1)
              + 'filenamesAndUrisToOpen.push_back({ path.getFileName(), pathToURI(path) });' + m.group(2)
              + '    if (filenamesAndUrisToOpen.empty())\n            mode = DocumentMode::STARTER;\n    }',
    'birinchi nusxa')
open(p, 'w', encoding='utf-8', newline='').write(t)
print('yorliq: --new parametri qo\'shildi')
