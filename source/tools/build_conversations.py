import struct,re,textwrap
from conversations import C
from build_briefings import enc
d=open('work/track09.bin','rb').read(); B9=0x10000
tab={struct.unpack_from('<I',d,i)[0]-B9:i for i in range(0x4a084,0x4a0cc,4)}
assert set(tab)==set(C),([hex(x) for x in set(tab)^set(C)])
def np_(s):
    k=n=0
    while k<len(s):
        if s[k]>=0x81:k+=2
        else:n+=s[k]==0x50;k+=1
    return n
EV=[struct.unpack_from('<I',d,i)[0]-B9 for i in range(0x4a084,0x4a114,4)]
def lim(o): return min([d.index(b'\0',o)+1]+[v for v in EV if v>o])
REC=[];Q=[];REG=[]
dr=0x225e; ank=dr+0xcb08-0xbaf2; REG.append((ank,ank+360))
for o,pg in C.items():
    e=lim(o)-1; e=e if d[e]==0 else e+1; assert np_(d[o:e])==len(pg),(hex(o),np_(d[o:e]),len(pg)); b=b''
    for p in pg:
        L=textwrap.wrap(p,26,break_on_hyphens=False)
        L24=textwrap.wrap(p,25,break_on_hyphens=False)
        pass
        assert len(L24)<=3,('page too long for the box',hex(o),L24)
        b+=b'N'.join(enc(l) for l in L24)+b'P'
    Q.append((o,b+b'\0')); REG.append((o,lim(o)))
print('need',sum(len(b) for _,b in Q),'have',sum(b-a for a,b in REG))

use={a:0 for a,_ in REG}; cap={a:b-a for a,b in REG}; buf={a:bytearray(cap[a]) for a in use}; pos={}
# keep a scene in its own slot when it fits, then place the rest
Q.sort(key=lambda q:-len(q[1])); rest=[]
for o,b in Q:
    if len(b)<=cap[o] and o!=0x4bf54: buf[o][:len(b)]=b; use[o]=len(b); pos[o]=o
    else: rest.append((o,b))
def solve(items):
    if not items: return True
    o,b=items[0]
    for r in sorted(use,key=lambda r:cap[r]-use[r]):
        if cap[r]-use[r]>=len(b):
            u=use[r]; pos[o]=r+u; use[r]+=len(b)
            if solve(items[1:]): buf[r][u:u+len(b)]=b; return True
            use[r]=u
    return False
if not solve(rest):
    import itertools,random
    random.seed(1); ok=False
    for trial in range(200000):
        use={a:0 for a in use}; its=Q[:]; 
        if trial%2: random.shuffle(its)
        pos={}; ok=True
        order=list(use)
        for o,b in its:
            f=[r for r in order if cap[r]-use[r]>=len(b)]
            if not f: ok=False;break
            r=min(f,key=lambda r:cap[r]-use[r]) if random.random()<.8 else random.choice(f); pos[o]=r+use[r]; use[r]+=len(b)
        if ok: break
    print('packed after',trial,ok); assert ok,'The conversations are too long in total: shorten some lines'
    buf={a:bytearray(cap[a]) for a in use}
    for o,b in Q:
        r=max(a for a in use if a<=pos[o]); buf[r][pos[o]-r:pos[o]-r+len(b)]=b
rep={}
REC=[(9,r,bytes(b)) for r,b in buf.items()]+[(9,tab[o],struct.pack('<I',pos[o]+B9)) for o in C]
print('moved',sum(pos[o]!=o for o in C))
