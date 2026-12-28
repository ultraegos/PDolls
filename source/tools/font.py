def bdf(fn):
    G={};cur=None
    asc=0
    for l in open(fn,encoding='latin1'):
        p=l.split()
        if not p: continue
        if p[0]=='FONT_ASCENT': asc=int(p[1])
        if p[0]=='ENCODING': cur=int(p[1])
        if p[0]=='BBX': bb=list(map(int,p[1:]))
        if p[0]=='BITMAP': rows=[]; inb=True; continue
        if p[0]=='ENDCHAR':
            w,h,xo,yo=bb; R=[0]*12; top=asc-(h+yo)
            for i,r in enumerate(rows):
                v=int(r,16)<<(24-4*len(r)); 
                y=top+i
                if 0<=y<12: R[y]|=(v>>16>>xo)&0xff if xo>=0 else (v>>16<<-xo)&0xff
            if 0<=cur<128: G[cur]=R
            rows=None
        elif cur is not None and 'rows' in dir() and rows is not None and len(p)==1: rows.append(p[0])
    return G
