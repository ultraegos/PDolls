from sprites import cell,sheet,b
from font import bdf
import numpy as np
G=bdf('fonts/5x7.bdf')
def _base(c): return [y for y in range(12) if G[ord(c)][y]]
_r=_base('n'); 
def _set(c,rows):
    g=[0]*12
    for y,v in zip(_r,rows): g[y]=v<<3
    G[ord(c)]=g
_set('m',[0b11010,0b10101,0b10101,0b10101][:len(_r)]); _set('w',[0b10001,0b10101,0b10101,0b01010][:len(_r)])
def text(t,w,light,dark,h,y0=0,tight=None):
    cols=[]
    for ch in t:
        g=G[ord(ch)]; m=[[g[y]>>(7-x)&1 for x in range(5)] for y in range(12)]
        used=[x for x in range(5) if any(r[x] for r in m)]
        if not used: cols+=[[0]*12]*2; continue
        for x in range(used[0],used[-1]+1): cols.append([r[x] for r in m])
        cols.append([0]*12)
    a=np.array(cols[:-1]).T; ys=[y for y in range(12) if any(any(g[y] for g in [G[c]]) for c in range(65,123))]
    a=a[ys[0]:ys[0]+7]; assert a.shape[1]+1<=w,(t,a.shape[1]); x0=(w-a.shape[1])//2
    out=np.zeros((h,w),int)
    for y,x in zip(*np.nonzero(a)): out[y0+y+1,x0+x+1]=dark
    for y,x in zip(*np.nonzero(a)): out[y0+y,x0+x]=light
    return out
def put(a):
    w=bytearray(128)
    for p in range(4):
        for y in range(16):
            v=0
            for x in range(16): v|=(int(a[y,x])>>p&1)<<(15-x)
            w[p*32+y*2]=v&255; w[p*32+y*2+1]=v>>8
    return bytes(w)
at=lambda r,c:0x9000+(r*16+c)*128
REC=[]
def plate(t,cells,light=15,dark=12,y0=0,h=16):
    a=text(t,16*len(cells),light,dark,16,y0)
    for i,(r,c) in enumerate(cells): REC.append((6,at(r,c),put(a[:,i*16:i*16+16])))
for i,t in enumerate(["Hardy Newland","Yao Feilun","Julia Reiburg","Alice Knox","Selma Schere","Fan Quanmei"]):
    c=2+2*i; plate(t,[(2,c),(2,c+1),(3,c),(3,c+1)])
print('label colours',np.unique(cell(b,at(9,12))),np.unique(cell(b,at(11,14))))
LAB=[("Assault Inf.",[(9,12),(9,13),(10,12),(10,13)],1),("Recon Inf.",[(9,14),(9,15),(10,14),(10,15)],1),("Armored Inf.",[(11,12),(11,13),(12,12),(12,13)],1),
 ("Strike",[(10,0),(10,1)],1),("Recon",[(11,0),(11,1)],1),("Assist",[(11,14),(11,15)],3)]
u=[int(v) for v in np.unique(cell(b,at(9,12))) if v]
for t,cs,y in LAB: plate(t,cs,u[-1],u[0] if u[0]!=u[-1] else 12,y)
