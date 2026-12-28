"""Build the narrow-letter wrapper + font for one PC-FX program copy."""
import struct
from font import bdf
def font_blob():
    G=bdf('fonts/6x12.bdf'); G=dict(G)
    G[0x7c]=G[ord('N')]; G[0x7d]=G[ord('P')]     # N / P are control codes in story text
    out=bytearray()
    for c in range(0x21,0x7e):
        bits=0
        for y in range(2,12): bits=bits<<5|(G[c][y]>>3&31)
        out+=(bits<<6).to_bytes(7,'big')          # 50 bits + 6 spare
    return bytes(out)
class Asm:
    I='mov add sub cmp shl shr jmp sar mul div mulu divu or and xor not'.split()
    def __init__(s,base): s.b=bytearray(); s.base=base; s.L={}; s.fix=[]
    def h(s,v): s.b+=struct.pack('<H',v&0xffff)
    def lab(s,n): s.L[n]=len(s.b)
    def r(s,op,a,b): s.h(s.I.index(op)<<10|b<<5|a)
    def i(s,op,imm,b): s.h({'mov':0x10,'add':0x11,'cmp':0x13,'shl':0x14,'shr':0x15}[op]<<10|b<<5|(imm&31))
    def l(s,op,a,b,imm): s.h({'movea':0x28,'addi':0x29,'ori':0x2c,'andi':0x2d,'movhi':0x2f,'ld.b':0x30,'st.b':0x34}[op]<<10|b<<5|a); s.h(imm)
    def bc(s,cc,n): s.fix.append(('b',len(s.b),n)); s.h(0x8000|'bv bl be bnh bn br blt ble bnv bnl bne bh bp nop bge bgt'.split().index(cc)<<9)
    def jal(s,n): s.fix.append(('j',len(s.b),n)); s.h(0x2b<<10); s.h(0)
    def jala(s,t):
        d=t-(s.base+len(s.b)); s.h(0x2b<<10|(d>>16&0x3ff)); s.h(d)
    def jmp(s,a): s.h(6<<10|a)
    def adr(s,reg,a): s.l('movhi',0,reg,(a+0x8000)>>16); s.l('movea',reg,reg,a&0xffff)
    def done(s):
        for k,o,n in s.fix:
            d=s.L[n]-o
            if k=='b': assert -256<=d<256; v=struct.unpack_from('<H',s.b,o)[0]|d&0x1ff; struct.pack_into('<H',s.b,o,v)
            else: struct.pack_into('<HH',s.b,o,0x2b<<10|(d>>16&0x3ff),d&0xffff)
        return bytes(s.b)
def wrapper(base,fontaddr,buf,subs):
    """in: r6=2-byte code, r7=type. out: r10 -> 18-byte 12x12 glyph. clobbers r10-r19 like the BIOS call"""
    a=Asm(base)
    a.l('andi',6,10,0xff00); a.i('shr',8,10)
    a.l('movea',0,11,0x80); a.r('cmp',11,10); a.bc('blt','asc')
    a.l('movhi',0,11,0xfff0); a.l('movea',11,11,0xc); a.jmp(11)
    a.lab('asc')
    a.r('mov',31,19)
    a.jala(subs); a.r('mov',10,12)              # left glyph pointer
    a.l('andi',6,10,0xff); a.jala(subs); a.r('mov',10,13)
    a.adr(14,buf); a.i('mov',0,15)               # r15 = bit position
    a.i('mov',0,16)                              # accumulator (row 0 blank)
    a.i('mov',1,17)                              # row
    a.lab('row')
    a.i('shl',12,16)
    a.l('movea',0,11,50); a.r('cmp',11,15); a.bc('bge','emit')
    a.r('mov',12,10); a.jala(subs+SUBBITS); a.i('shl',7,10); a.r('or',10,16)
    a.r('mov',13,10); a.jala(subs+SUBBITS); a.r('or',10,16)
    a.lab('emit')
    a.i('add',5,15)
    a.l('andi',17,11,1); a.bc('be','next')
    a.r('mov',16,11); a.i('shr',16,11); a.l('st.b',14,11,0)
    a.r('mov',16,11); a.i('shr',8,11); a.l('st.b',14,11,1)
    a.l('st.b',14,16,2); a.i('add',3,14)
    a.lab('next')
    a.i('add',1,17); a.i('cmp',12,17); a.bc('blt','row')
    a.adr(10,buf); a.jmp(19)
    return a.done()
SUBBITS=0
def subs(base,fontaddr):
    global SUBBITS
    a=Asm(base)
    a.lab('gptr')                                 # r10=char -> r10=glyph ptr (blank for others)
    a.l('addi',10,10,-0x21); a.l('movea',0,11,93); a.r('cmp',11,10); a.bc('bl','ok')
    a.l('movea',0,10,93); a.lab('ok')
    a.r('mov',10,11); a.i('shl',3,10); a.r('sub',11,10)
    a.adr(11,fontaddr); a.r('add',11,10); a.jmp(31)
    SUBBITS=len(a.b)
    a.lab('bits')                                 # r10=ptr, r15=bitpos -> r10=5 bits
    a.r('mov',15,11); a.i('shr',3,11); a.r('add',11,10)
    a.l('ld.b',10,11,0); a.l('ld.b',10,10,1); a.i('shl',8,11); a.l('andi',10,10,0xff); a.r('or',11,10)
    a.r('mov',15,11); a.l('andi',11,11,7); a.r('mov',11,18)
    a.i('mov',11,11); a.r('sub',18,11); a.r('shr',11,10); a.l('andi',10,10,31); a.jmp(31)
    return a.done()

def patches(addr):
    """addr: dict of runtime addresses d4bpp, bcd0, calls[list of BIOS-font call sites]. -> [(addr, bytes)]"""
    f=font_blob()+bytes(7); fa=addr['d4bpp']; sa=fa+len(f)+(len(f)&1); sb=subs(sa,fa)
    buf=sa+len(sb); assert buf+18<=fa+774,(buf+18-fa)
    m=wrapper(addr['bcd0'],fa,buf,sa); assert len(m)<=148,len(m)
    out=[(fa,f),(sa,sb),(addr['bcd0'],m)]
    for c in addr['calls']:
        d=addr['bcd0']-c; out.append((c,struct.pack('<HH',0x2b<<10|(d>>16&0x3ff),d&0xffff)))
    return out
def patches_split(base_sub,room,base_main,fa,calls):
    """same, but the font lives at fa and subs+buffer at base_sub"""
    f=font_blob()+bytes(7); sb=subs(base_sub,fa); buf=base_sub+len(sb); m=wrapper(base_main,fa,buf,base_sub)
    assert len(m)<=148 and len(sb)+18<=room
    out=[(fa,f),(base_sub,sb),(base_main,m)]
    for c in calls:
        d=base_main-c; out.append((c,struct.pack('<HH',0x2b<<10|(d>>16&0x3ff),d&0xffff)))
    return out,buf+18
