import struct
from narrow import patches
from build_briefings import enc
d=open('work/track18.bin','rb').read(); B=0x10000; dr=0x4d36
REC=[(18,a-B,b) for a,b in patches(dict(d4bpp=B+dr-0xbaf2+0xb7ec,bcd0=B+dr+0x1de,calls=[B+0x4dae,B+0x5b4c]))]
from credits_roll import M,PART
used=set();o=0x2405
while o<0x44f9:
    s=d[o:o+36].decode('cp932'); assert d[o+36]==0; t=s.strip('　')
    if t in M:
        used.add(t); en=M[t]; i=len(s)-len(s.lstrip('　')); 
        right=i>=5 and not t.startswith('－')
        if t.startswith('－'): x=(36-len(en))//2//2*2
        elif right: x=min(2*i,36-len(en)-len(en)%2)
        else: x=2*i
        l=(' '*x+en).ljust(36); assert len(l)==36,(en,x); REC.append((18,o,enc(l)))
    else:
        for k,en in PART.items():
            if t.startswith(k+'　'):
                i=s.index(k); assert i==4; j=i+len(k)
                while s[j]=='　': j+=1
                n=2*(j-i); REC.append((18,o+2*i,enc(en.ljust(n)))); assert len(en)<=n
    o+=37
s=d[0x4793:0x4793+36].decode('cp932'); assert '工画堂スタジオ' in s
REC.append((18,0x4793,enc('      Produced by  Kogado Studio'.ljust(36))))
print('credits',len(REC),'unused',set(M)-used)
