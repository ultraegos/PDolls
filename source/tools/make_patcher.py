import json,struct,zlib,base64,re
from narrow import patches
from menus import MENUS
def enc(t):
    if len(t)&1: t+=' '
    return ''.join({'N':'|','P':'}'}.get(c,c) if i%2==0 else c for i,c in enumerate(t)).encode('ascii')
P=[]   # (track, cooked offset, new bytes)
# --- track 02
off=0x752f2-0xbaf2
for a,b in patches(dict(d4bpp=0xb7ec,bcd0=0xbcd0,calls=[0xbb6a,0xc908])): P.append((2,a+off,b))
for o,n,t in MENUS:
    q,r=divmod(o,2352); assert len(t)<=n
    P.append((2,q*2048+r-16,enc(t.ljust(n))))
# --- track 09
b9=0x10000; dr=0x225e
for a,b in patches(dict(d4bpp=0x11f58,bcd0=b9+dr+0x1de,calls=[b9+dr+0x78,b9+0x3074])): P.append((9,a-b9,b))
import build_conversations,build_credits,art_labels
P+=build_conversations.REC+build_credits.REC+art_labels.REC
from build_briefings import REC
P+=REC
import build_battle
P+=build_battle.REC
import art_names
P+=art_names.REC
_s=sorted((t,o,len(b)) for t,o,b in P)
assert all(a[0]!=c[0] or a[1]+a[2]<=c[1] for a,c in zip(_s,_s[1:])),'overlap'
def write():
    tr={t:open(f'work/track{t:02d}.bin','rb').read() for t in (2,4,5,6,9,18)}
    recs=[[t,o,zlib.crc32(tr[t][o:o+len(b)]),b.hex()] for t,o,b in P]
    blob=base64.b85encode(zlib.compress(json.dumps(recs,separators=(',',':')).encode(),9)).decode()
    ecc=open('tools/ecc.py').read()
    lines='\n'.join('    "'+blob[i:i+96]+'"' for i in range(0,len(blob),96))
    code='''#!/usr/bin/env python3
"""Power Dolls FX - English patcher (narrow letters).

Usage:  python pdfx_english.py "Power Dolls FX (Japan).cue"

Optional: add  before1 ... before9  or  after1 ... after9  to make a separate
preview disc, where a new Campaign opens with that mission's conversation.

Your original files are never changed. The changed tracks and a new .cue ending
in [English] are written next to them; open that .cue in the emulator.

Narrow font: X11 misc-fixed 6x12 (public domain).
"""
import base64
import json
import os
import re
import sys
import zlib

SECTOR, USER = 2352, 2048

# Compressed list of [track, offset, checksum of the original bytes, new bytes].
DATA = (
'''+lines+'''
)

'''+ecc+'''
def spans(off, size):
    """Split a range of user data into (raw file offset, start, length) per sector."""
    done = 0
    while done < size:
        sec, pos = divmod(off + done, USER)
        n = min(size - done, USER - pos)
        yield sec * SECTOR + 16 + pos, done, n
        done += n


def main():
    preview = re.fullmatch(r"(before|after)([1-9])", sys.argv[2]) if len(sys.argv) == 3 else None
    if len(sys.argv) != 2 and not preview:
        sys.exit(__doc__)
    tag = f"Preview {preview.group(0)}" if preview else "English"
    cue_path = sys.argv[1]
    with open(cue_path, encoding="utf-8", newline="") as f:
        cue = f.read()
    folder = os.path.dirname(os.path.abspath(cue_path))
    records = json.loads(zlib.decompress(base64.b85decode(DATA)))
    results = []
    for track in sorted({r[0] for r in records}):
        m = re.search(r'FILE "([^"]+)" BINARY\\s+TRACK %02d MODE1/2352' % track, cue)
        if not m:
            sys.exit(f"Track {track:02d} (MODE1/2352) not found in that .cue.")
        name = m.group(1)
        with open(os.path.join(folder, name), "rb") as f:
            data = bytearray(f.read())
        mine = [r for r in records if r[0] == track]
        touched = set()
        for _, off, crc, new in mine:
            size = len(new) // 2
            old = b"".join(bytes(data[a:a + n]) for a, _, n in spans(off, size))
            if zlib.crc32(old) != crc:
                sys.exit(f"Track {track:02d} differs from the expected dump at "
                         f"0x{off:X}. Use the original Japanese .cue. "
                         "Nothing was written.")
            touched.update(a // SECTOR for a, _, _ in spans(off, size))
        for sec in touched:
            s = bytes(data[sec * SECTOR:(sec + 1) * SECTOR])
            if fix_sector(s) != s:
                sys.exit(f"Track {track:02d}, sector {sec}: the original error-"
                         "correction data does not match. Nothing was written.")
        for _, off, _, new in mine:
            new = bytes.fromhex(new)
            for a, start, n in spans(off, len(new)):
                data[a:a + n] = new[start:start + n]
        if track == 9 and preview:
            i = 4 * (int(preview.group(2)) - 1)
            text, faces = (0x4A084, 0x4A0CC) if preview.group(1) == "after" else (0x4A0A8, 0x4A0F0)
            for src, dst in ((text + i, 0x4A0A8), (faces + i, 0x4A0F0)):
                a, b = next(spans(src, 4))[0], next(spans(dst, 4))[0]
                data[b:b + 4] = data[a:a + 4]
                touched.add(b // SECTOR)
        for sec in touched:
            a = sec * SECTOR
            data[a:a + SECTOR] = fix_sector(data[a:a + SECTOR])
        results.append((name, f"{os.path.splitext(name)[0]} [{tag}].bin", data))
        print(f"Track {track:02d}: {len(mine)} changes in {len(touched)} sectors")

    for name, out, data in results:
        with open(os.path.join(folder, out), "wb") as f:
            f.write(data)
        cue = cue.replace(f'"{name}"', f'"{out}"')
    out_cue = f"{os.path.splitext(os.path.basename(cue_path))[0]} [{tag}].cue"
    with open(os.path.join(folder, out_cue), "w", encoding="utf-8", newline="") as f:
        f.write(cue)
    print(f"Open this in the emulator: {out_cue}")


if __name__ == "__main__":
    main()
'''
    open('../pdfx_english.py','w').write(code); print(len(P),'changes',len(code))
