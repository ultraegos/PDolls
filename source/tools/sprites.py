import numpy as np
b=np.fromfile('work/track06.bin',np.uint8)
def cell(b,o):
    w=b[o:o+128].astype(int); a=np.zeros((16,16),int)
    for p in range(4):
        for y in range(16):
            v=w[p*32+y*2]|w[p*32+y*2+1]<<8
            for x in range(16): a[y,x]|=(v>>(15-x)&1)<<p
    return a
def sheet(b,o,n,cols=16):
    im=np.zeros((-(-n//cols)*17,cols*17),int)-1
    for i in range(n): y,x=divmod(i,cols); im[y*17:y*17+16,x*17:x*17+16]=cell(b,o+i*128)
    return im
