import re,struct,textwrap,track04
from briefings import T,LAB
from narrow import patches_split
d=track04.d; BA=0x10000
def enc(t):
    if len(t)&1: t+=' '
    return ''.join({'N':'|','P':'}'}.get(c,c) if i%2==0 else c for i,c in enumerate(t)).encode('ascii')
W=31   # briefing box; the battle box takes 32 (set back at the end)
wr=lambda t,w=None: textwrap.wrap(t,w or W,break_on_hyphens=False)
WEAK=set('the a an of to in and our its or for is are at by it that will we their this with not be any every on as if'.split())
def para(t):
    """pages of <=3 lines; best overall set of break points"""
    w=t.split(); n=len(w); INF=1e9; best=[INF]*n+[0]; nx=[0]*n
    def brk(j):
        if j==n: return 0
        p=w[j-1]
        if p[-1] in '.!?' and p not in('Lt.','Col.'): return 0
        if p in('Lt.','Col.'): return 40
        if p[-1] in ',;:': return 7
        return 30+(12 if p.lower() in WEAK else 0)
    for i in range(n-1,-1,-1):
        for j in range(i+1,n+1):
            L=wr(' '.join(w[i:j]))
            if len(L)>3: break
            c=10+brk(j)+(9 if len(L)==1 and len(L[0])<26 and n>6 else 0)+best[j]
            if c<best[i]: best[i]=c;nx[i]=j
    out=[];i=0
    while i<n: out.append(wr(' '.join(w[i:nx[i]]))); i=nx[i]
    return out
def pages(t):
    segs=[];hold=''
    for p in t.split('|'):
        if '\n' in p: segs.append([l for x in p.split('\n') for l in wr(x)]); assert len(segs[-1])<=3,segs[-1]; continue
        hold+=(' ' if hold else '')+p
        if hold[-1] in '.!?:' and not hold.endswith('..'): segs+=para(hold); hold=''
        elif re.match(r'^(X4|DRu|M6|M7|ARX|MC8|DSG)',hold): segs.append(wr(hold)); hold=''
    if hold: segs+=para(hold)
    # merge very short neighbours
    out=[]
    for s in segs:
        if out and s[0].startswith(('X4','DRu','M6','M7','ARX','MC8','DSG')) and len(out[-1])<3 and out[-1][0].startswith('New weapons'): out[-1]+=s
        elif out and s[0].startswith(('M6','M7','DRu','ARX','MC8')) and len(out[-1])<3 and re.match('X4|DRu|M6|ARX|DSG',out[-1][-1]): out[-1]+=s
        else: out.append(list(s))
    return out
def build(t):
    if t.endswith('\0'):
        t=t[:-1]
        if '\n' not in t: return enc(t)
        return b''.join(enc(l)+b'N' for l in t.split('\n')[:-1])
    P=pages(t); assert all(len(p)<=3 and all(len(l)<=W for l in p) for p in P)
    return b''.join(b'N'.join(enc(l) for l in p)+b'P' for p in P)
S={o:s for o,s,t in track04.strings(0x5b500,0x5ffc0)}
LO=0x5b574; HI=max(o+len(s) for o,s in S.items())+1
dr=0x6b86; ank=dr+(0xcb08-0xbaf2); bc=dr+0x1de
fa=LO; FL=658
sp,endsub=patches_split(BA+ank,360,BA+bc,BA+fa,[BA+dr+0x78,BA+0x799c,BA+0x6922])
R=[(a-BA,b) for a,b in sp[1:]]
pool=bytearray(sp[0][1]); extra=bytearray(); ea=endsub-BA; ecap=ank+360-ea
loc={};seen={}
for o in sorted(T,key=lambda o:len(build(T[o]))):
    b=build(T[o])+b'\0'
    if b in seen: loc[o]=seen[b]; continue
    if len(extra)+len(b)<=ecap: a=ea+len(extra); extra+=b
    else: a=LO+len(pool); pool+=b
    loc[o]=seen[b]=a
R+=[(LO,bytes(pool)),(ea,bytes(extra))]
tab=bytearray(d[0x48000:0x48300]);cnt=0
for i in range(0,0x300,4):
    v=struct.unpack_from('<I',tab,i)[0]-BA
    if v in loc: struct.pack_into('<I',tab,i,loc[v]+BA);cnt+=1
R.append((0x48000,bytes(tab)))
for o,t in LAB.items():
    e=d.index(b'\0',o); n=e-o; assert len(t)<=n,(t,n); R.append((o,enc(t.ljust(n))))
print('pool used',len(pool),'of',HI-LO,'extra',len(extra),ecap,'pointers',cnt); assert len(pool)<=HI-LO
REC=[(4,o,b) for o,b in R]
MAXW=max(len(l) for t in T.values() if not t.endswith('\0') for p in pages(t) for l in p)
print('briefing widest line',MAXW)
W=32
