import numpy as np
from tileart import get,enc_tile,D
from art_names import G,put
import sprites
REC=[]; SHOW=[]
_t=[y for y in range(12) if G[ord('H')][y]]; _g=[0]*12
for _y,_v in zip(_t,[0b10001,0b11011,0b10101,0b10101]+[0b10001]*4): _g[_y]=_v<<3
G[ord('M')]=_g
def glyphs(t):
    cols=[]
    for ch in t:
        g=G[ord(ch)]; m=[[g[y]>>(7-x)&1 for x in range(5)] for y in range(12)]
        u=[x for x in range(5) if any(r[x] for r in m)]
        if not u: cols+=[[0]*12]*2; continue
        for x in range(u[0],u[-1]+1): cols.append([r[x] for r in m])
        cols.append([0]*12)
    a=np.array(cols[:-1]).T; top=min(y for c in range(65,91) for y in range(12) if G[c][y]); return a[top:top+7]
def draw(a,t,x,y,light=15,dark=12,center=False):
    g=glyphs(t); 
    if center: x=x-g.shape[1]//2
    assert x>=0 and x+g.shape[1]<=a.shape[1],(t,x,g.shape)
    for d,c in((1,dark),(0,light)):
        for yy,xx in zip(*np.nonzero(g)):
            if x+xx+d<a.shape[1] and y+yy+d<a.shape[0]: a[y+yy+d,x+xx+d]=c
    return g.shape[1]
def wipe(a,x0,x1,y0,y1,bgx):
    for y in range(y0,y1): a[y,x0:x1]=a[y,bgx]
def save(t,base,old,new):
    H,W=old.shape
    bad=[(x,y,int(old[y,x]),int(new[y,x])) for y,x in zip(*np.nonzero(old!=new)) if old[y,x] not in(12,13,14,15) and new[y,x] not in(12,15)]
    if bad: print('SIDE EFFECT',t,hex(base),len(bad),bad[:12])
    for r in range(H//8):
        for c in range(W//8):
            o,n=old[r*8:r*8+8,c*8:c*8+8],new[r*8:r*8+8,c*8:c*8+8]
            if (o!=n).any():
                p=base+(r*(W//8)+c)*32; assert enc_tile(o)==D[t][p:p+32].tobytes(); REC.append((t,p,enc_tile(n)))
def clusters(a,x0,x1,y0,y1,bgx):
    c=[x for x in range(x0,x1) if any(a[y,x]!=a[y,bgx] for y in range(y0,y1))]; out=[]
    for x in c:
        if out and x-out[-1][1]<=2: out[-1][1]=x
        else: out.append([x,x])
    return out
HEAD=["ATK","HIT","RNG","TYP","AMO"]
# weapon headings, equipment screen (the first heading is split over two pictures)
A=get(6,0xa4300,40); B=get(6,0xa9900,2); S=np.hstack([A[216:232,120:128],B]); o=S.copy()
cl=clusters(S,1,110,1,14,0); print('equip',cl)
wipe(S,0,8+113,1,14,8+12); cen=[(p+q)//2 for p,q in cl] if len(cl)==5 else [8,31,55,79,104]
for t,c in zip(HEAD,cen): draw(S,t,c,4,center=True)
An=A.copy(); An[216:232,120:128]=S[:,:8]; save(6,0xa4300,A,An); save(6,0xa9900,o[:,8:],S[:,8:]); SHOW.append(S)
# machine headings, equipment screen
A=get(6,0xaa500,2); n=A.copy(); cl=clusters(A,49,112,1,8,48); print('machine',cl)
wipe(n,48,111,1,14,111); 
for y in(9,10): n[y,40:50]=A[y,40:50]
for t,c in zip(["HP","MEL","MOB","DEF"],[55,70,87,104]): draw(n,t,c,4,center=True)
save(6,0xaa500,A,n); SHOW.append(n)
# machine types on the light panel
A=get(6,0xab900,2); n=A.copy(); n[0:16,0:40]=11; draw(n,"Armored",0,5); save(6,0xab900,A,n); SHOW.append(n)
A=get(6,0xabd00,4); n=A.copy(); n[0:32,0:64]=11; draw(n,"Assault Inf.",1,5); draw(n,"Support Inf.",1,21); save(6,0xabd00,A,n); SHOW.append(n)
# battle: weapon headings
A=get(5,0x41100,2); n=A.copy(); cl=clusters(A,34,124,1,8,33); print('battle',cl)
wipe(n,34,126,1,14,120)
for t,c in zip(HEAD,[41,57,73,89,105] if len(cl)!=5 else [(p+q)//2 for p,q in cl]): draw(n,t,c,4,center=True)
save(5,0x41100,A,n); SHOW.append(n)
# battle: bonuses
A=get(5,0x41b00,10); n=A.copy(); wipe(n,50,126,1,64,126)
R0=[y for y in range(80) if (A[y,50:126]==15).any()]; seg=[]
for y in R0:
    if seg and y-seg[-1][1]<=1: seg[-1][1]=y
    else: seg.append([y,y])
print('bonus rows',seg)
if len(seg)!=4: seg=[[3,14],[19,30],[35,46],[51,62]]
for t,(p,q) in zip(["Close Range","Long Range","Melee","Evasion"],seg): draw(n,t,58,(p+q)//2-3)
save(5,0x41b00,A,n); SHOW.append(n)
# battle: factions and machine stats
A=get(5,0x3a100,40); n=A.copy()
wipe(n,32,95,193,207,30); draw(n,"Earth Army",34,197)
for t,(p,q) in zip(["HP","Melee","Mobility","Defense"],[(236,250),(252,266),(268,282),(283,298)]):
    wipe(n,41,85,p,q,40); draw(n,t,41,(p+q)//2-4)
save(5,0x3a100,A,n); SHOW.append(n[184:312])
A=get(5,0x3f100,18); n=A.copy()
wipe(n,56,120,26,40,54); draw(n,"Earth Army",62,30); wipe(n,56,125,50,64,54); draw(n,"Omni Army",62,54); wipe(n,48,119,74,87,122); draw(n,"Omni Army",52,77)
save(5,0x3f100,A,n); SHOW.append(n[16:96])
# battle: weapon headings, sprite copy
for off,t,c in((0x24e00,"ATK",23),(0x25600,"HIT",18),(0x25e00,"AMO",8)):
    a=np.hstack([sprites.cell(D[5],off),sprites.cell(D[5],off+128)]); n=a.copy()
    if off==0x24e00: wipe(n,17,32,1,15,16) if False else [n.__setitem__((y,slice(17,32)),{**{i:4 for i in range(1,6)},**{i:5 for i in range(6,11)}}.get(y,6)) for y in range(1,15)]
    elif off==0x25600: wipe(n,9,25,1,15,31)
    else: wipe(n,0,16,1,15,17)
    draw(n,t,c,4,center=True); assert put(a[:,:16])==D[5][off:off+128].tobytes()
    REC+= [(5,off,put(n[:,:16])),(5,off+128,put(n[:,16:]))]; SHOW.append(n)
# equipment screen pictures: machine names
b=D[6]
for i,(x0,t) in enumerate([(24,"Armored Inf."),(31,"Support Inf."),(30,"Assault Inf."),(29,"Armored Inf."),(34,"Assault Inf."),(30,"Armored Inf.")]):
    p=0x2ca00+0x10800*i-9*256; a=np.array([[b[(p+y*256+x)^1] for x in range(100)] for y in range(20)]); n=a.copy()
    rows=[y for y in range(4,20) if (a[y,24:90]==255).any()]; y0,y1=rows[0],rows[-1]+2
    for y in range(y0,y1): n[y,x0-1:92]=251
    draw(n,t,x0,y0+3,255,253)
    for y,x in zip(*np.nonzero(a!=n)): REC.append((6,int((p+y*256+x)^1),bytes([int(n[y,x])])))
    SHOW.append(np.where(n>=251,(n-251)*3+3,1))
# join neighbouring single bytes
R=sorted(REC); M=[]
for t,o,x in R:
    if M and M[-1][0]==t and M[-1][1]+len(M[-1][2])==o: M[-1][2]+=x
    else: M.append([t,o,bytearray(x)])
REC=[(t,o,bytes(x)) for t,o,x in M]
for a,c in zip(REC,REC[1:]): assert a[0]!=c[0] or a[1]+len(a[2])<=c[1]
