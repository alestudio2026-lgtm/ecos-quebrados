"""Texturas de bloques detalladas (estilo vanilla)."""
import random, math
from tex import Tex, hexc, shade, mix
from px import ramp

def _pal(p):
    return [hexc(c) if isinstance(c, str) else c for c in p]

def stone(pal, seed, blobs=26, base_idx=1):
    """Piedra estilo vanilla: base media con manchas claras/oscuras de 2-5 px."""
    P = _pal(pal)
    r = random.Random(seed)
    t = Tex(fill=P[base_idx])
    for _ in range(blobs):
        x, y = r.randrange(16), r.randrange(16)
        c = r.choice(P)
        n = r.randint(2, 5)
        for _ in range(n):
            t.set(x % 16, y % 16, c)
            if c == P[-1]:
                t.set((x + 1) % 16, (y + 1) % 16, P[max(0, len(P) - 3)])
            x += r.choice((-1, 0, 1)); y += r.choice((0, 1))
    return t

def bricks(pal, mortar, seed, bw=8, bh=8, rows_off=None, crack=False, noise=True):
    """Ladrillos con bisel: arista sup/izq clara, inf/der oscura."""
    P = _pal(pal)
    M = hexc(mortar) if isinstance(mortar, str) else mortar
    r = random.Random(seed)
    t = Tex()
    nrows = 16 // bh
    for y in range(16):
        row = y // bh
        off = (rows_off[row] if rows_off else (bw // 2 if row % 2 else 0))
        ly = y % bh
        for x in range(16):
            lx = (x + off) % bw
            bid = (row, (x + off) // bw)
            if ly == bh - 1 or lx == bw - 1:
                t.set(x, y, M); continue
            base = P[1 + (hash(bid) + seed) % (len(P) - 2)] if len(P) > 3 else P[1]
            c = base
            if ly == 0 or lx == 0:
                c = P[-1]
            elif ly == bh - 2 or lx == bw - 2:
                c = P[0]
            elif noise and r.random() < 0.22:
                c = r.choice(P[1:-1])
            t.set(x, y, c)
    if crack:
        x, y = r.randint(3, 6), 0
        while y < 16:
            t.set(x, y, M); y += 1
            if r.random() < 0.5: x = max(1, min(14, x + r.choice((-1, 1))))
            if r.random() < 0.3: t.set(x + 1, y, shade(M, 1.3))
        x, y = r.randint(9, 13), r.randint(5, 9)
        for _ in range(6):
            t.set(x, y, M); x += r.choice((-1, 1)); y += 1
    return t

def planks(pal, seed):
    """Tablones: 4 tablas de 4px con veta horizontal y uniones."""
    P = _pal(pal)  # 0 oscuro (union) .. -1 claro
    r = random.Random(seed)
    t = Tex()
    seams = [3, 11, 7, 13]
    for b in range(4):
        for ly in range(4):
            y = b * 4 + ly
            for x in range(16):
                if ly == 3:
                    c = P[0]
                elif x == seams[b]:
                    c = P[0] if ly < 3 else P[0]
                elif x == (seams[b] + 1) % 16:
                    c = P[-1]
                else:
                    c = P[2]
                    g = (x * 7 + b * 13 + ly * 3) % 11
                    if g < 3: c = P[1]
                    elif g > 8: c = P[3] if len(P) > 3 else P[2]
                    if ly == 0 and r.random() < 0.5: c = P[3] if len(P) > 3 else c
                t.set(x, y, c)
        # nudo
        if r.random() < 0.5:
            kx = r.randint(1, 14)
            t.set(kx, b * 4 + 1, P[0]); t.set(kx + 1, b * 4 + 1, P[1])
    return t

def log_side(pal, seed):
    """Corteza con surcos verticales."""
    P = _pal(pal)
    r = random.Random(seed)
    t = Tex(fill=P[2])
    for x in range(16):
        base = P[1] if x % 4 in (0, 3) else P[2]
        for y in range(16):
            c = base
            if r.random() < 0.15: c = P[3] if len(P) > 3 else P[2]
            t.set(x, y, c)
    for _ in range(7):
        x = r.randrange(16); y = r.randrange(16); ln = r.randint(3, 8)
        for i in range(ln):
            t.set(x, (y + i) % 16, P[0])
            if r.random() < 0.4: t.set((x + 1) % 16, (y + i) % 16, P[1])
    for _ in range(3):
        x = r.randrange(16); y = r.randrange(16)
        t.set(x, y, P[-1])
    return t

def log_top(bark, rings, seed):
    B = _pal(bark); R = _pal(rings)
    t = Tex()
    for y in range(16):
        for x in range(16):
            if x in (0, 15) or y in (0, 15):
                t.set(x, y, B[(x * 3 + y) % len(B)])
            elif x in (1, 14) or y in (1, 14):
                t.set(x, y, B[0])
            else:
                d = max(abs(x - 7.5), abs(y - 7.5))
                ring = int(d) % 3
                t.set(x, y, R[ring])
    t.set(7, 7, R[-1]); t.set(8, 8, R[0])
    return t

def ore(base, ore_pal, seed, spots=None):
    """Mena: grupos de 2-4 px con brillo arriba-izq y sombra oscura abajo-der."""
    O = _pal(ore_pal)  # oscuro, medio, claro, brillo
    r = random.Random(seed)
    t = base.copy()
    spots = spots or [(2, 3), (9, 2), (12, 8), (4, 10), (8, 12)]
    shapes = [[(0, 0), (1, 0), (0, 1), (1, 1), (2, 1)], [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],
              [(0, 0), (1, 0), (2, 0), (1, 1), (2, 1)], [(0, 0), (1, 0), (0, 1), (1, 1)]]
    for (sx, sy) in spots:
        sh = r.choice(shapes)
        S = set(sh)
        for (dx, dy) in sh:
            if (dx, dy + 1) not in S:
                t.set(sx + dx, sy + dy + 1, shade(t.get(sx + dx, sy + dy + 1), 0.55))
            if (dx + 1, dy) not in S:
                t.set(sx + dx + 1, sy + dy, shade(t.get(sx + dx + 1, sy + dy), 0.7))
        for (dx, dy) in sh:
            up = (dx, dy - 1) in S
            left = (dx - 1, dy) in S
            c = O[1]
            if not up and not left: c = O[3]
            elif not up or not left: c = O[2]
            elif (dx + 1, dy + 1) not in S: c = O[0]
            t.set(sx + dx, sy + dy, c)
    return t

def framed(base, frame, inner=None):
    t = base.copy()
    F = hexc(frame) if isinstance(frame, str) else frame
    for i in range(16):
        for (x, y) in ((i, 0), (i, 15), (0, i), (15, i)):
            t.set(x, y, F)
        for (x, y) in ((i, 1), (1, i)):
            if 1 <= i <= 14: t.set(x, y, shade(t.get(x, y), 1.25))
        for (x, y) in ((i, 14), (14, i)):
            if 1 <= i <= 14: t.set(x, y, shade(t.get(x, y), 0.7))
    return t

def stamp(t, rows, pal, ox=0, oy=0):
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.':
                c = pal[ch]
                t.set(ox + x, oy + y, hexc(c) if isinstance(c, str) else c)
    return t

def crystal(pal, seed, facets=6):
    """Bloque de cristal facetado (tipo amatista)."""
    P = _pal(pal)
    r = random.Random(seed)
    t = Tex(fill=P[1])
    pts = [(r.uniform(0, 16), r.uniform(0, 16), r.randrange(len(P))) for _ in range(facets)]
    for y in range(16):
        for x in range(16):
            best = sorted(((min(abs(x - px), 16 - abs(x - px)) ** 2 + min(abs(y - py), 16 - abs(y - py)) ** 2, c) for px, py, c in pts))
            d0, c0 = best[0]
            d1 = best[1][0]
            c = P[c0]
            if d1 - d0 < 6: c = P[max(0, c0 - 1)] if c0 > 0 else P[0]
            t.set(x, y, c)
    for _ in range(6):
        x, y = r.randrange(16), r.randrange(16)
        t.set(x, y, P[-1])
    return t

def cluster_sprite(pal, size='cluster'):
    rows = {
        'cluster': ["", "", "", ".......W........", "......Wl........", "..W...Wl...W....", "..Wl..Wlm..Wl...",
                    "..Wlm.Wlm.Wlm...", "...lm.Wlm.Wlm...", "...lmWWlmWlm.W..", "...lmWllmWlmWl..", "....mWlmmlm.Wlm.",
                    "....mWlmdlm.lmd.", "..Wl.lmmdmdlmd..", "..lmdlmddmdmd...", "...mdmddddddd..."],
        'small': ["", "", "", "", "", "", "", "", "", "", ".......W........", "......Wl...W....", "...W..Wlm.Wl....",
                  "...Wl.Wlm.Wlm...", "...lmdlmddlmd...", "....mddmddmd...."],
    }[size]
    P = _pal(pal)
    pal_map = {'d': P[0], 'm': P[1], 'l': P[2], 'W': P[3]}
    t = Tex()
    for y, row in enumerate(rows + [""] * (16 - len(rows))):
        for x, ch in enumerate(row):
            if ch in pal_map: t.set(x, y, pal_map[ch])
    return t
