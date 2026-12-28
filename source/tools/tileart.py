import numpy as np
from art_names import G,bdf
import sprites
def tiles(b,sw):
    n=len(b)//32; w=b[:n*32].reshape(n,2,8,2)
    p=np.unpackbits(w[...,None],axis=4)   # n,2,8,2,8
    o=(0,1)
    return sum(p[:,g,:,k].astype(int)<<(g*2+k) for g in range(2) for k in range(2))
D={t:np.fromfile(f'work/track{t:02d}.bin',np.uint8) for t in (5,6)}
def get(t,base,rows,w=16):
    T=tiles(D[t][base:base+32*rows*w],0); return T.reshape(rows,w,8,8).transpose(0,2,1,3).reshape(rows*8,w*8).copy()
def enc_tile(a):
    o=bytearray(32)
    for y in range(8):
        for g in range(2):
            for k in range(2):
                v=0
                for x in range(8): v|=(int(a[y,x])>>(g*2+k)&1)<<(7-x)
                o[g*16+y*2+k]=v
    return bytes(o)
