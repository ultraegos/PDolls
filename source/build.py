#!/usr/bin/env python3
"""Rebuild pdfx_english.py from the text in source/text, using your own disc.

Usage:  python build.py "path/to/Power Dolls FX (Japan).cue"

Needs Python 3.9+ and numpy. Also writes review.csv: the Japanese from your
disc next to the English, for proofreading. review.csv and the work folder
contain the original game's data, so please do not publish them.
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TRACKS = (2, 4, 5, 6, 9, 18)


def extract(cue_path):
    cue = open(cue_path, encoding="utf-8").read()
    os.makedirs(os.path.join(HERE, "work"), exist_ok=True)
    for t in TRACKS:
        m = re.search(r'FILE "([^"]+)" BINARY\s+TRACK %02d MODE1/2352' % t, cue)
        if not m:
            sys.exit(f"Track {t:02d} not found in that .cue.")
        raw = open(os.path.join(os.path.dirname(os.path.abspath(cue_path)), m.group(1)), "rb").read()
        data = b"".join(raw[i + 16:i + 2064] for i in range(0, len(raw), 2352))
        with open(os.path.join(HERE, "work", f"track{t:02d}.bin"), "wb") as f:
            f.write(data)


def japanese(data, off, stop=None):
    """Text at off, with N shown as a line break and P as a page break."""
    out, i = "", off
    while i < len(data) and i != stop and data[i]:
        c = data[i]
        if 0x81 <= c <= 0x9F or 0xE0 <= c <= 0xFC:
            out += data[i:i + 2].decode("cp932", "replace")
            i += 2
        else:
            out += {0x4E: " / ", 0x50: " | "}.get(c, chr(c))
            i += 1
    return out.strip(" |/")


def review():
    import battle, briefings, build_battle, build_conversations, conversations, menus
    d = {t: open(f"work/track{t:02d}.bin", "rb").read() for t in TRACKS}
    rows = []
    for o, n, en in menus.MENUS:
        a = o // 2352 * 2048 + o % 2352 - 16
        rows.append(("menus.py", f"0x{o:06X}", japanese(d[2], a), en))
    for o in sorted(conversations.C):
        rows.append(("conversations.py", f"0x{o:x}", japanese(d[9], o, build_conversations.lim(o)),
                     " | ".join(conversations.C[o])))
    clean = lambda t: t.replace("\0", "").strip().replace("\n", " / ").replace("|", " | ")
    for src in (briefings.T, briefings.LAB):
        for o in sorted(src):
            rows.append(("briefings.py", f"0x{o:x}", japanese(d[4], o), clean(src[o])))
    for o in sorted(battle.R):
        rows.append(("battle.py", f"0x{o:x}", japanese(d[4], o, build_battle.lim(o)), " | ".join(battle.R[o])))
    for o in sorted(battle.F):
        rows.append(("battle.py", f"0x{o:x}", japanese(d[4], o), clean(battle.F[o])))
    for o, jp, en in battle.LB:
        rows.append(("battle.py", f"0x{o:x}", jp, en))
    with open("review.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(("File", "ID", "Japanese (your disc)", "English"))
        w.writerows(rows)
    return len(rows)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    extract(sys.argv[1])
    os.chdir(HERE)
    sys.path[:0] = [os.path.join(HERE, "text"), os.path.join(HERE, "tools")]
    try:
        import make_patcher
    except AssertionError as e:
        import traceback
        traceback.print_exc()
        sys.exit("\nThe build stopped: a line is probably too long, or a page was "
                 f"added or removed.\nDetails: {e}")
    make_patcher.write()
    print(review(), "text entries written to review.csv")
    print("Done: pdfx_english.py is rebuilt. Run it on your original .cue to test.")


if __name__ == "__main__":
    main()
