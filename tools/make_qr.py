#!/usr/bin/env python3
"""Make a QR code for a web address. Plain Python, nothing to install.

Usage:
    python make_qr.py https://example.com my-qr            -> my-qr.svg and my-qr.png
    python make_qr.py https://example.com my-qr --level H  -> more damage-proof, larger code
    python make_qr.py --selftest                           -> check the maths against known values

Make the code only from the FINAL link. A printed code cannot be changed.
Limits: byte mode, QR versions 1 to 6 (links up to about 100 characters at level M).
Version 1.0 - 2026-12-27
"""
import argparse, struct, sys, zlib

# version: {level: (error-correction codewords per block, number of blocks)}
EC = {
    1: {'L': (7, 1), 'M': (10, 1), 'Q': (13, 1), 'H': (17, 1)},
    2: {'L': (10, 1), 'M': (16, 1), 'Q': (22, 1), 'H': (28, 1)},
    3: {'L': (15, 1), 'M': (26, 1), 'Q': (18, 2), 'H': (22, 2)},
    4: {'L': (20, 1), 'M': (18, 2), 'Q': (26, 2), 'H': (16, 4)},
    5: {'L': (26, 1), 'M': (24, 2), 'Q': (18, 4), 'H': (22, 4)},
    6: {'L': (18, 2), 'M': (16, 4), 'Q': (24, 4), 'H': (28, 4)},
}
TOTAL = {1: 26, 2: 44, 3: 70, 4: 100, 5: 134, 6: 172}      # codewords per version
ALIGN = {1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26], 5: [6, 30], 6: [6, 34]}
LEVEL_BITS = {'L': 1, 'M': 0, 'Q': 3, 'H': 2}

# ---- arithmetic in GF(256), polynomial 0x11d ----
EXP, LOG = [0] * 512, [0] * 256
_x = 1
for _i in range(255):
    EXP[_i], LOG[_x] = _x, _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11d
for _i in range(255, 512):
    EXP[_i] = EXP[_i - 255]


def gmul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]


def rs_generator(n):
    g = [1]
    for i in range(n):
        ng = [0] * (len(g) + 1)
        for j, c in enumerate(g):
            ng[j] ^= c
            ng[j + 1] ^= gmul(c, EXP[i])
        g = ng
    return g


def rs_ec(data, n):
    g, rem = rs_generator(n), [0] * n
    for d in data:
        f = d ^ rem[0]
        rem = rem[1:] + [0]
        for j in range(n):
            rem[j] ^= gmul(g[j + 1], f)
    return rem


# ---- the fixed patterns ----
def blank(version):
    n = 17 + 4 * version
    m = [[None] * n for _ in range(n)]            # None = free for data

    def finder(r0, c0):
        for r in range(-1, 8):
            for c in range(-1, 8):
                rr, cc = r0 + r, c0 + c
                if 0 <= rr < n and 0 <= cc < n:
                    inside = 0 <= r <= 6 and 0 <= c <= 6
                    dark = inside and (r in (0, 6) or c in (0, 6) or (2 <= r <= 4 and 2 <= c <= 4))
                    m[rr][cc] = 1 if dark else 0

    finder(0, 0); finder(0, n - 7); finder(n - 7, 0)
    for i in range(8, n - 8):                     # timing lines
        m[6][i] = m[i][6] = (i + 1) % 2
    pos = ALIGN[version]
    for r in pos:                                 # alignment squares
        for c in pos:
            if (r, c) in ((6, 6), (6, n - 7), (n - 7, 6)):
                continue
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    m[r + dr][c + dc] = 0 if max(abs(dr), abs(dc)) == 1 else 1
    for i in range(9):                            # keep room for the format bits
        if m[8][i] is None: m[8][i] = 0
        if m[i][8] is None: m[i][8] = 0
    for i in range(8):
        m[8][n - 1 - i] = 0
        m[n - 1 - i][8] = 0
    m[n - 8][8] = 1                               # the always-dark module
    return m


def format_bits(level, mask):
    data = (LEVEL_BITS[level] << 3) | mask
    rem = data
    for _ in range(10):
        rem = (rem << 1) ^ ((rem >> 9) * 0x537)
    return ((data << 10) | rem) ^ 0x5412


def draw_format(m, bits):
    n = len(m)
    b = lambda i: (bits >> i) & 1
    for i in range(6): m[i][8] = b(i)
    m[7][8], m[8][8], m[8][7] = b(6), b(7), b(8)
    for i in range(9, 15): m[8][14 - i] = b(i)
    for i in range(8): m[8][n - 1 - i] = b(i)
    for i in range(8, 15): m[n - 15 + i][8] = b(i)
    m[n - 8][8] = 1


MASKS = [
    lambda r, c: (r + c) % 2 == 0,
    lambda r, c: r % 2 == 0,
    lambda r, c: c % 3 == 0,
    lambda r, c: (r + c) % 3 == 0,
    lambda r, c: (r // 2 + c // 3) % 2 == 0,
    lambda r, c: (r * c) % 2 + (r * c) % 3 == 0,
    lambda r, c: ((r * c) % 2 + (r * c) % 3) % 2 == 0,
    lambda r, c: ((r + c) % 2 + (r * c) % 3) % 2 == 0,
]


def data_cells(func):
    """The order in which data bits are laid into the grid."""
    n, col, up, cells = len(func), len(func) - 1, True, []
    while col > 0:
        if col == 6:
            col -= 1
        for r in (range(n - 1, -1, -1) if up else range(n)):
            for c in (col, col - 1):
                if not func[r][c]:
                    cells.append((r, c))
        up, col = not up, col - 2
    return cells


def penalty(m):
    n, score = len(m), 0
    lines = [row[:] for row in m] + [[m[r][c] for r in range(n)] for c in range(n)]
    for line in lines:                            # runs of 5 or more
        run = 1
        for i in range(1, n):
            if line[i] == line[i - 1]:
                run += 1
            else:
                if run >= 5: score += run - 2
                run = 1
        if run >= 5: score += run - 2
        s = ''.join(map(str, line))               # finder-like patterns
        score += 40 * (s.count('10111010000') + s.count('00001011101'))
    for r in range(n - 1):                        # 2 x 2 blocks
        for c in range(n - 1):
            if m[r][c] == m[r][c + 1] == m[r + 1][c] == m[r + 1][c + 1]:
                score += 3
    dark = sum(map(sum, m)) * 100 // (n * n)      # balance of dark and light
    score += 10 * (abs(dark - 50) // 5)
    return score


def codewords(text, level):
    data = text.encode('utf-8')
    for version in sorted(EC):
        ecn, blocks = EC[version][level]
        ndata = TOTAL[version] - ecn * blocks
        if len(data) * 8 + 12 <= ndata * 8:
            break
    else:
        raise SystemExit('The link is too long for this tool. Use a shorter link or a lower --level.')
    bits = [0, 1, 0, 0] + [(len(data) >> i) & 1 for i in range(7, -1, -1)]
    for byte in data:
        bits += [(byte >> i) & 1 for i in range(7, -1, -1)]
    bits += [0] * min(4, ndata * 8 - len(bits))
    bits += [0] * (-len(bits) % 8)
    cw = [int(''.join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    pad = 0
    while len(cw) < ndata:
        cw.append((0xEC, 0x11)[pad % 2]); pad += 1
    short, nlong, dblocks, k = ndata // blocks, ndata % blocks, [], 0
    for b in range(blocks):
        ln = short + (1 if b >= blocks - nlong else 0)
        dblocks.append(cw[k:k + ln]); k += ln
    eblocks = [rs_ec(b, ecn) for b in dblocks]
    out = [b[i] for i in range(short + 1) for b in dblocks if i < len(b)]
    out += [b[i] for i in range(ecn) for b in eblocks]
    return version, out


def make(text, level='Q'):
    version, cw = codewords(text, level)
    base = blank(version)
    func = [[cell is not None for cell in row] for row in base]
    cells = data_cells(func)
    assert len(cells) // 8 == TOTAL[version], 'grid does not match the version table'
    bits = [(c >> i) & 1 for c in cw for i in range(7, -1, -1)]
    best = None
    for k, mask in enumerate(MASKS):
        m = [[0 if cell is None else cell for cell in row] for row in base]
        for i, (r, c) in enumerate(cells):
            m[r][c] = (bits[i] if i < len(bits) else 0) ^ (1 if mask(r, c) else 0)
        draw_format(m, format_bits(level, k))
        p = penalty(m)
        if best is None or p < best[0]:
            best = (p, k, m)
    return version, best[1], best[2]


def read_back(m, level, mask):
    """Read the grid back into text. A check on this tool, not a full QR reader."""
    n = len(m)
    version = (n - 17) // 4
    func = [[cell is not None for cell in row] for row in blank(version)]
    bits = [m[r][c] ^ (1 if MASKS[mask](r, c) else 0) for r, c in data_cells(func)]
    total = TOTAL[version]
    cw = [int(''.join(map(str, bits[i * 8:i * 8 + 8])), 2) for i in range(total)]
    ecn, blocks = EC[version][level]
    ndata = total - ecn * blocks
    short, nlong = ndata // blocks, ndata % blocks
    lens = [short + (1 if b >= blocks - nlong else 0) for b in range(blocks)]
    dblocks, k = [[] for _ in range(blocks)], 0
    for i in range(short + 1):
        for b in range(blocks):
            if i < lens[b]:
                dblocks[b].append(cw[k]); k += 1
    eblocks = [[] for _ in range(blocks)]
    for i in range(ecn):
        for b in range(blocks):
            eblocks[b].append(cw[k]); k += 1
    for d, e in zip(dblocks, eblocks):            # every block must divide cleanly
        assert rs_ec(d, ecn) == e, 'error-correction check failed'
    data = [c for d in dblocks for c in d]
    stream = ''.join(format(c, '08b') for c in data)
    assert stream[:4] == '0100'
    count = int(stream[4:12], 2)
    return bytes(int(stream[12 + i * 8:20 + i * 8], 2) for i in range(count)).decode('utf-8')


# ---- output ----
def to_svg(m, quiet=4):
    n = len(m) + quiet * 2
    d = ''.join(f'M{c + quiet},{r + quiet}h1v1h-1z' for r, row in enumerate(m) for c, v in enumerate(row) if v)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n * 10}" height="{n * 10}" '
            f'shape-rendering="crispEdges"><rect width="{n}" height="{n}" fill="#fff"/><path d="{d}" fill="#000"/></svg>\n')


def to_png(m, px=1200, quiet=4):
    n = len(m) + quiet * 2
    s = max(1, px // n)
    rows = []
    for r in range(n):
        line = bytearray()
        for c in range(n):
            rr, cc = r - quiet, c - quiet
            dark = 0 <= rr < len(m) and 0 <= cc < len(m) and m[rr][cc]
            line += (b'\x00' if dark else b'\xff') * s
        rows += [b'\x00' + bytes(line)] * s
    def chunk(tag, body):
        return struct.pack('>I', len(body)) + tag + body + struct.pack('>I', zlib.crc32(tag + body) & 0xffffffff)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', n * s, n * s, 8, 0, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(b''.join(rows), 9)) + chunk(b'IEND', b''))


def selftest():
    # Known values from the QR standard's worked example ("HELLO WORLD", version 1-M).
    data = [32, 91, 11, 120, 209, 114, 220, 77, 67, 64, 236, 17, 236, 17, 236, 17]
    assert rs_ec(data, 10) == [196, 35, 39, 119, 235, 215, 231, 226, 93, 23], 'Reed-Solomon'
    assert format(format_bits('M', 0), '015b') == '101010000010010', 'format M/0'
    assert format(format_bits('L', 4), '015b') == '110011000101111', 'format L/4'
    for v in EC:
        func = [[cell is not None for cell in row] for row in blank(v)]
        assert len(data_cells(func)) // 8 == TOTAL[v], f'grid size, version {v}'
    for level in 'LMQH':
        for text in ('https://example.com', 'https://example.com/a-much-longer-path/with-more-text?x=1'):
            v, k, m = make(text, level)
            assert read_back(m, level, k) == text, (level, text)
    print('selftest: all checks passed')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Make a QR code (SVG and PNG) for a web address.')
    ap.add_argument('link', nargs='?'); ap.add_argument('out', nargs='?', default='qr')
    ap.add_argument('--level', default='Q', choices=list('LMQH'), help='damage tolerance: L 7%%, M 15%%, Q 25%%, H 30%%')
    ap.add_argument('--px', type=int, default=1200, help='PNG size in pixels (about)')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        selftest(); sys.exit()
    if not a.link:
        ap.error('give the link')
    version, mask, grid = make(a.link, a.level)
    assert read_back(grid, a.level, mask) == a.link
    open(a.out + '.svg', 'w', encoding='utf-8', newline='\n').write(to_svg(grid))
    open(a.out + '.png', 'wb').write(to_png(grid, a.px))
    print(f'{a.out}.svg and {a.out}.png: version {version} ({len(grid)} x {len(grid)}), level {a.level}, reads back as {a.link}')
