# OrdoOffice: yadro (LibreOffice) satrlarini o'zbekchaga o'tkazish (MPL-2.0)
import struct, sys, os, re, json, glob, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import newalpha
def read_mo(path):
    d=open(path,'rb').read()
    magic=struct.unpack('<I',d[:4])[0]
    e='<' if magic==0x950412de else '>'
    _,n,oo,ot=struct.unpack(e+'4I',d[4:20])
    cat={}
    for i in range(n):
        l,o=struct.unpack(e+'2I',d[oo+8*i:oo+8*i+8]); k=d[o:o+l]
        l2,o2=struct.unpack(e+'2I',d[ot+8*i:ot+8*i+8]); v=d[o2:o2+l2]
        cat[k]=v
    return cat
def write_mo(path,cat):
    keys=sorted(cat)
    ids=b''; strs=b''; offs=[]
    for k in keys:
        offs.append((len(ids),len(k),len(strs),len(cat[k]))); ids+=k+b'\0'; strs+=cat[k]+b'\0'
    n=len(keys); ko=7*4; vo=ko+n*8; ido=vo+n*8; so=ido+len(ids)
    out=struct.pack('<7I',0x950412de,0,n,ko,vo,0,0)
    for a,l,b,l2 in offs: out+=struct.pack('<2I',l,ido+a)
    for a,l,b,l2 in offs: out+=struct.pack('<2I',l2,so+b)
    open(path,'wb').write(out+ids+strs)
def read_po(path, fuzzy=False):
    s=open(path,encoding='utf-8').read(); res={}
    for blk in s.split('\n\n'):
        if not fuzzy and re.search(r'^#,.*fuzzy',blk,re.M): continue
        def f(tag):
            m=re.search(r'^'+tag+r' ((?:".*"\n?)+)',blk,re.M)
            if not m: return None
            return json.loads('"'+''.join(re.findall(r'"((?:[^"\\]|\\.)*)"',m.group(1)))+'"')
        ctx=f('msgctxt'); mid=f('msgid'); ms=f('msgstr')
        if mid and ms: res[((ctx+'\x04') if ctx else '')+mid]=ms
    return res
MAP={'avmedia':'avmedia','basctl':'basctl','chart2':'chart','cui':'cui','desktop':'dkt','editeng':'editeng','filter':'flt','formula':'for','fpicker':'fps','framework':'fwk','oox':'oox','extensions':'pcr','basic':'sb','sc':'sc','scaddins':'sca','sd':'sd','sfx2':'sfx','starmath':'sm','svl':'svl','svtools':'svt','svx':'svx','sw':'sw','uui':'uui','vcl':'vcl','writerperfect':'wpt','xmlsecurity':'xsc'}
def load_uz(officecfg_dir, fuzzy=False, src=None):
    m={}
    for po in glob.glob(os.path.join(officecfg_dir,'**','*.po'),recursive=True):
        for k,v in read_po(po,fuzzy).items():
            if '\x04' not in k: continue
            ctx,mid=k.split('\x04',1); parts=ctx.split('\n')
            if len(parts)>=3:
                m[(parts[1],parts[2])]=v
                if src is not None: src[(parts[1],parts[2])]=mid
    return m
TOK=re.compile(r'<oor:component-data\b[^>]*?oor:name="([^"]*)"[^>]*>|</oor:component-data>|<node\b[^>]*?oor:name="([^"]*)"[^>]*?(/?)>|</node>|<prop\b[^>]*?oor:name="([^"]*)"[^>]*?(/?)>|</prop>|(<value xml:lang="[^"]*">)(.*?)(</value>)',re.S)
def merge(xcd, uz):
    s=open(xcd,encoding='utf-8').read(); out=[]; pos=0; stack=[]; prop=None; hit=0; n=0
    for m in TOK.finditer(s):
        out.append(s[pos:m.start()]); pos=m.end(); g=m.group(0)
        if g.startswith('<oor:component-data'): stack=[m.group(1)]
        elif g.startswith('</oor:component-data'): stack=[]
        elif g.startswith('<node'):
            if not m.group(3): stack.append(m.group(2))
        elif g=='</node>': stack.pop()
        elif g.startswith('<prop'): prop=None if m.group(5) else m.group(4)
        elif g=='</prop>': prop=None
        elif m.group(6) and prop:
            n+=1; key=('.'.join(['','']+stack),prop)
            if key in uz:
                g=m.group(6)+html.escape(newalpha.conv(uz[key]),quote=False)+m.group(8); hit+=1
        out.append(g)
    out.append(s[pos:]); open(xcd,'w',encoding='utf-8').write(''.join(out)); return n,hit

def apply(uzdir, root, extra=None):
    """uzdir: LibreOffice translations source/uz ; root: snapshot papkasi. Rus tilini o'zbekcha bilan ustidan yozadi (yo'q joyda rus qoladi)."""
    modir=os.path.join(root,'program','resource','ru','LC_MESSAGES'); tot=hit=0
    for src,mo in MAP.items():
        mp=os.path.join(modir,mo+'.mo')
        if not os.path.exists(mp): continue
        cat=read_mo(mp); uz={}
        for po in glob.glob(os.path.join(uzdir,src,'**','*.po'),recursive=True): uz.update(read_po(po))
        for k in list(cat):
            ks=k.decode('utf-8','replace') if k else ''
            if ks in uz:
                v=uz[ks]
                if mo!='for' and 'FUNCTION_NAMES' not in ks: v=newalpha.conv(v, ks)
                cat[k]=v.encode('utf-8'); hit+=1
        for ek,ev in (extra or {}).items():
            if ek.startswith('reg|'): continue
            emo,rest=ek.split('|',1); emid=rest.split('\x04',1)[1]; kk=rest.encode('utf-8')
            if emo==mo and kk in cat:
                ev=newalpha.conv(ev, emid)
                cat[kk]=('\0'.join([ev]*3) if '\0' in emid else ev).encode('utf-8'); hit+=1
        write_mo(mp,cat); tot+=len(cat)
    print('yadro .mo:',hit,'/',tot)
    xcd=os.path.join(root,'share','registry','res','registry_ru.xcd')
    if os.path.exists(xcd):
        ru=load_uz(os.path.join(uzdir,'officecfg'))
        for ek,ev in (extra or {}).items():
            if ek.startswith('reg|'):
                _,a,b=ek.split('|',2); ru[(a,b)]=ev
        print('registry:',merge(xcd,ru))
# OrdoOffice: yadro (LibreOffice) satrlarini o'zbekchaga o'tkazish (MPL-2.0)
import struct, sys, os, re, json, glob, html
def read_mo(path):
    d=open(path,'rb').read()
    magic=struct.unpack('<I',d[:4])[0]
    e='<' if magic==0x950412de else '>'
    _,n,oo,ot=struct.unpack(e+'4I',d[4:20])
    cat={}
    for i in range(n):
        l,o=struct.unpack(e+'2I',d[oo+8*i:oo+8*i+8]); k=d[o:o+l]
        l2,o2=struct.unpack(e+'2I',d[ot+8*i:ot+8*i+8]); v=d[o2:o2+l2]
        cat[k]=v
    return cat
def write_mo(path,cat):
    keys=sorted(cat)
    ids=b''; strs=b''; offs=[]
    for k in keys:
        offs.append((len(ids),len(k),len(strs),len(cat[k]))); ids+=k+b'\0'; strs+=cat[k]+b'\0'
    n=len(keys); ko=7*4; vo=ko+n*8; ido=vo+n*8; so=ido+len(ids)
    out=struct.pack('<7I',0x950412de,0,n,ko,vo,0,0)
    for a,l,b,l2 in offs: out+=struct.pack('<2I',l,ido+a)
    for a,l,b,l2 in offs: out+=struct.pack('<2I',l2,so+b)
    open(path,'wb').write(out+ids+strs)
def read_po(path):
    s=open(path,encoding='utf-8').read(); res={}
    for blk in s.split('\n\n'):
        def f(tag):
            m=re.search(r'^'+tag+r' ((?:".*"\n?)+)',blk,re.M)
            if not m: return None
            return json.loads('"'+''.join(re.findall(r'"((?:[^"\\]|\\.)*)"',m.group(1)))+'"')
        ctx=f('msgctxt'); mid=f('msgid'); ms=f('msgstr')
        if mid and ms: res[((ctx+'\x04') if ctx else '')+mid]=ms
    return res
MAP={'avmedia':'avmedia','basctl':'basctl','chart2':'chart','cui':'cui','desktop':'dkt','editeng':'editeng','filter':'flt','formula':'for','fpicker':'fps','framework':'fwk','oox':'oox','extensions':'pcr','basic':'sb','sc':'sc','scaddins':'sca','sd':'sd','sfx2':'sfx','starmath':'sm','svl':'svl','svtools':'svt','svx':'svx','sw':'sw','uui':'uui','vcl':'vcl','writerperfect':'wpt','xmlsecurity':'xsc'}
def load_uz(officecfg_dir):
    m={}
    for po in glob.glob(os.path.join(officecfg_dir,'**','*.po'),recursive=True):
        for k,v in read_po(po).items():
            if '\x04' not in k: continue
            ctx,mid=k.split('\x04',1); parts=ctx.split('\n')
            if len(parts)>=3: m[(parts[1],parts[2])]=v
    return m
TOK=re.compile(r'<oor:component-data\b[^>]*?oor:name="([^"]*)"[^>]*>|</oor:component-data>|<node\b[^>]*?oor:name="([^"]*)"[^>]*?(/?)>|</node>|<prop\b[^>]*?oor:name="([^"]*)"[^>]*?(/?)>|</prop>|(<value xml:lang="[^"]*">)(.*?)(</value>)',re.S)
def merge(xcd, uz):
    s=open(xcd,encoding='utf-8').read(); out=[]; pos=0; stack=[]; prop=None; hit=0; n=0
    for m in TOK.finditer(s):
        out.append(s[pos:m.start()]); pos=m.end(); g=m.group(0)
        if g.startswith('<oor:component-data'): stack=[m.group(1)]
        elif g.startswith('</oor:component-data'): stack=[]
        elif g.startswith('<node'):
            if not m.group(3): stack.append(m.group(2))
        elif g=='</node>': stack.pop()
        elif g.startswith('<prop'): prop=None if m.group(5) else m.group(4)
        elif g=='</prop>': prop=None
        elif m.group(6) and prop:
            n+=1; key=('.'.join(['','']+stack),prop)
            if key in uz:
                g=m.group(6)+html.escape(uz[key],quote=False)+m.group(8); hit+=1
        out.append(g)
    out.append(s[pos:]); open(xcd,'w',encoding='utf-8').write(''.join(out)); return n,hit

def apply(uzdir, root, extra=None):
    """uzdir: LibreOffice translations source/uz ; root: snapshot papkasi. Rus tilini o'zbekcha bilan ustidan yozadi (yo'q joyda rus qoladi)."""
    modir=os.path.join(root,'program','resource','ru','LC_MESSAGES'); tot=hit=0
    for src,mo in MAP.items():
        mp=os.path.join(modir,mo+'.mo')
        if not os.path.exists(mp): continue
        cat=read_mo(mp); uz={}
        for po in glob.glob(os.path.join(uzdir,src,'**','*.po'),recursive=True): uz.update(read_po(po))
        for k in list(cat):
            if k and k.decode('utf-8','replace') in uz: cat[k]=uz[k.decode('utf-8','replace')].encode('utf-8'); hit+=1
        for ek,ev in (extra or {}).items():
            emo,ectx,emid=ek.split('|',2); kk=(ectx+'\x04'+emid).encode('utf-8')
            if emo==mo and kk in cat:
                cat[kk]=('\0'.join([ev]*3) if '\0' in emid else ev).encode('utf-8'); hit+=1
        write_mo(mp,cat); tot+=len(cat)
    print('yadro .mo:',hit,'/',tot)
    xcd=os.path.join(root,'share','registry','res','registry_ru.xcd')
    if os.path.exists(xcd): print('registry:',merge(xcd,load_uz(os.path.join(uzdir,'officecfg'))))
