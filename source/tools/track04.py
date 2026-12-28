import struct,re
d=open('work/track04.bin','rb').read()
def show(x):
    o='';k=0
    while k<len(x):
        c=x[k]
        if (0x81<=c<=0x9f or 0xe0<=c<=0xfc) and k+1<len(x): o+=x[k:k+2].decode('cp932','replace');k+=2
        else: o+=chr(c) if 32<=c<127 else f'<{c:02x}>'; k+=1
    return o
def strings(lo,hi):
    rx=re.compile(rb'(?:(?:[\x81-\x84\x88-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc])|[NP])+\0')
    k=lo
    for m in rx.finditer(d,lo,hi):
        s=m.group()[:-1]
        if len(s)>=2 and any(c>0x7f for c in s):
            try:t=s.decode('cp932')
            except: continue
            yield m.start(),s,show(s)
