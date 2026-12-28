import struct,re,track04
from battle import *
from build_briefings import enc,pages,wr,build
from narrow import patches
d=track04.d; BS=-0x78800; OUT=[]
def ptrs(a): return [m.start()+0x87000 for m in re.finditer(re.escape(struct.pack('<I',a+BS)),d[0x87000:0x138000])]
end=lambda o:d.index(b'\0',o)
_ev=[]
for _i in list(range(0x132dc0,0x1330dc,4)):
    _v=struct.unpack_from('<I',d,_i)[0]-BS
    if 0x1330dc<=_v<0x135d00: _ev.append(_v)
def lim(o): return min([end(o)+1]+[v for v in _ev if v>o])
dr=0x8cf66
for a,b in patches(dict(d4bpp=dr-0xbaf2+0xb7ec+BS,bcd0=dr+0x1de+BS,calls=[0x8cfde+BS,0x8dd7c+BS])): OUT.append((a-BS,b))
def mixed(t):
    o=b'';run=''
    for c in t+'\0':
        if ord(c)>0x7f or c=='\0':
            if run: 
                assert c=='\0' or len(run)%2==0,t
                o+=enc(run); run=''
            if c!='\0': o+=c.encode('cp932')
        else: run+=c
    return o
for o,jp,t in LB:
    old=jp.encode('cp932'); assert d[o:o+len(old)+1]==old+b'\0',(hex(o),jp,track04.show(d[o:o+20]))
    b=mixed(t); assert len(b)<=len(old),(t,len(b),len(old))
    if '？' in jp: assert old.index('？'.encode('cp932'))==b.index('？'.encode('cp932')),(jp,t,old.index('？'.encode('cp932')),b.index('？'.encode('cp932')))
    OUT.append((o,b+b' '*(len(old)-len(b))))
for i,t in enumerate(TER):
    o=0x12e95a+10*i; assert end(o)-o==8 and len(t)<=8; OUT.append((o,enc(t.ljust(8))))
for o,t in ANK: assert end(o)-o==len(t); OUT.append((o,t.encode()))
k=d.index(b'\xbd\xc0\xdd\xc5\xaf\xb8\xd9',0x9cb00); t="STUN KNUCKLE 99 99 --"; assert end(k)-k==21,(end(k)-k); OUT.append((k,t.encode()))
# pools
class Pool:
    def __init__(s,lo,hi): s.lo,s.hi,s.b,s.seen=lo,hi,bytearray(),{}
    def add(s,b):
        b=b+b'\0'
        if b in s.seen: return s.seen[b]
        a=s.lo+len(s.b); s.b+=b; s.seen[b]=a; assert a+len(b)<=s.hi,('pool full',a+len(b)-s.hi); return a
REG=[[0x12f990,0x131cb5],[0x12f436,0x12f625]]; Q=[]
rep={}
def move(o,b,n=None):
    p=ptrs(o); assert p and (n is None or len(p)==n),(hex(o),p); Q.append((b+b'\0',p))
def pages_ok(o,t):
    pg=pages(t); 
    return build(t)
over=0
for o,pg in R.items():
    L_=lim(o); old=d[o:L_] if d[L_-1] else d[o:L_-1]
    want=0;kk=0
    while kk<len(old):
        if old[kk]>=0x81: kk+=2
        else: want+=old[kk]==0x50; kk+=1
    assert want==len(pg),(hex(o),want,len(pg))
    b=b''
    for p in pg:
        L=wr(p); assert len(L)<=3,(hex(o),L); b+=b'N'.join(enc(l) for l in L)+b'P'
    if len(b)+1<=L_-o: OUT.append((o,b+bytes(L_-o-len(b))))
    else: over+=len(b)+1; move(o,b); REG.append([o,L_])
for o,t in F.items(): move(o,build(t))
o=0x12f436; NAMES={}
for t in NM: move(o,enc(t),1); o=end(o)+1
o=0x12f665
for t in FULL: move(o,t.encode(),1); o=end(o)+1
assert o==0x12f6a6
REG.append([0x12f665,0x12f6a6]); buf={r[0]:bytearray(r[1]-r[0]) for r in REG}; use={r[0]:0 for r in REG}; cap={r[0]:r[1]-r[0] for r in REG}; seen={}
need=sum(len(b) for b in {b for b,_ in Q}); print('need',need,'have',sum(cap.values()))
for b,p in sorted(Q,key=lambda q:-len(q[0])):
    if b not in seen:
        f=[r for r in use if cap[r]-use[r]>=len(b)]; assert f,('no room',len(b))
        r=min(f,key=lambda r:cap[r]-use[r]); seen[b]=r+use[r]; buf[r][use[r]:use[r]+len(b)]=b; use[r]+=len(b)
    for x in p: assert x not in rep; rep[x]=seen[b]+BS
for r in buf: OUT.append((r,bytes(buf[r])))
for x,v in rep.items(): OUT.append((x,struct.pack('<I',v)))
print('04b radio moved',over,'free',sum(cap[r]-use[r] for r in use),'ptrs',len(rep))
# overlap check
iv=sorted((o,o+len(b)) for o,b in OUT); assert all(a[1]<=b[0] for a,b in zip(iv,iv[1:])),[ (hex(a[0]),hex(b[0])) for a,b in zip(iv,iv[1:]) if a[1]>b[0]]
REC=[(4,o,b) for o,b in OUT]
