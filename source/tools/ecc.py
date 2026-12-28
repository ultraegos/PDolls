# --- CD-ROM Mode 1 error detection / correction -----------------------------
ECC_F, ECC_B, EDC = [0] * 256, [0] * 256, [0] * 256
for _i in range(256):
    _j = (_i << 1) ^ (0x11D if _i & 0x80 else 0)
    ECC_F[_i] = _j
    ECC_B[_i ^ _j] = _i
    _e = _i
    for _ in range(8):
        _e = (_e >> 1) ^ (0xD8018001 if _e & 1 else 0)
    EDC[_i] = _e


def ecc_block(src, major_n, minor_n, major_mul, minor_inc):
    size = major_n * minor_n
    out = bytearray(major_n * 2)
    for major in range(major_n):
        idx = (major >> 1) * major_mul + (major & 1)
        a = b = 0
        for _ in range(minor_n):
            v = src[idx]
            idx += minor_inc
            if idx >= size:
                idx -= size
            a = ECC_F[a ^ v]
            b ^= v
        a = ECC_B[ECC_F[a] ^ b]
        out[major] = a
        out[major + major_n] = a ^ b
    return out


def fix_sector(sector):
    s = bytearray(sector)
    e = 0
    for v in s[:2064]:
        e = (e >> 8) ^ EDC[(e ^ v) & 0xFF]
    s[2064:2068] = e.to_bytes(4, "little")
    s[2068:2076] = bytes(8)
    s[2076:2248] = ecc_block(s[12:2076], 86, 24, 2, 86)
    s[2248:2352] = ecc_block(s[12:2248], 52, 43, 86, 88)
    return bytes(s)


