"""Generador de texturas pixel-art (16x16) para Ecos Quebrados."""
import random
from PIL import Image

def hexc(h, a=255):
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (c[3] if len(c) > 3 else 255,)

def mix(a, b, t):
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3)) + (255,)

class Tex:
    def __init__(self, w=16, h=16, fill=(0, 0, 0, 0)):
        self.w, self.h = w, h
        self.img = Image.new('RGBA', (w, h), fill)
        self.px = self.img.load()

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[x, y] = c

    def get(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.px[x, y]
        return (0, 0, 0, 0)

    def save(self, path):
        import os
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.img.save(path)

    def copy(self):
        t = Tex(self.w, self.h)
        t.img = self.img.copy()
        t.px = t.img.load()
        return t

# ---------------------------------------------------------------- bases

def noise(pal, seed, weights=None):
    r = random.Random(seed)
    pal = [hexc(p) if isinstance(p, str) else p for p in pal]
    weights = weights or [1] * len(pal)
    t = Tex()
    for y in range(16):
        for x in range(16):
            t.set(x, y, r.choices(pal, weights)[0])
    return t

def smooth_noise(pal, seed, blob=3):
    """Ruido con manchas (mas organico)."""
    r = random.Random(seed)
    pal = [hexc(p) if isinstance(p, str) else p for p in pal]
    n = len(pal)
    grid = [[r.random() for _ in range(16)] for _ in range(16)]
    t = Tex()
    for y in range(16):
        for x in range(16):
            acc = 0; cnt = 0
            for dy in range(-1, 2):
                for dx in range(-1, 2):
                    acc += grid[(y + dy) % 16][(x + dx) % 16]; cnt += 1
            v = acc / cnt * 0.7 + grid[y][x] * 0.3
            idx = min(n - 1, int(v * n * 1.15 - 0.1 * n))
            t.set(x, y, pal[max(0, idx)])
    return t

def ore(base, ore_pal, seed, clusters=4):
    t = base.copy()
    r = random.Random(seed)
    op = [hexc(p) for p in ore_pal]
    shapes = [[(0, 0), (1, 0), (0, 1), (1, 1)], [(0, 0), (1, 0), (2, 0), (1, 1)], [(0, 0), (1, 1), (0, 1)], [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)]]
    spots = [(2, 2), (9, 3), (4, 9), (11, 10), (7, 6), (12, 1), (1, 13)]
    r.shuffle(spots)
    for (sx, sy) in spots[:clusters]:
        sh = r.choice(shapes)
        for i, (dx, dy) in enumerate(sh):
            c = op[min(len(op) - 1, (i + r.randint(0, 1)))]
            t.set(sx + dx, sy + dy, c)
        # sombra inferior
        for (dx, dy) in sh:
            if (dx, dy + 1) not in sh:
                t.set(sx + dx, sy + dy + 1, shade(t.get(sx + dx, sy + dy + 1), 0.7))
        t.set(sx + sh[0][0], sy + sh[0][1], op[-1])
    return t

def bricks(pal, mortar, seed, bw=8, bh=4, cracked=False):
    r = random.Random(seed)
    pal = [hexc(p) for p in pal]
    mortar = hexc(mortar)
    t = Tex()
    for y in range(16):
        row = y // bh
        off = (bw // 2) if row % 2 else 0
        for x in range(16):
            if y % bh == bh - 1 or (x + off) % bw == bw - 1:
                t.set(x, y, mortar)
            else:
                base = pal[(row * 7 + ((x + off) // bw) * 3) % len(pal)]
                v = r.random()
                c = shade(base, 1.08) if (y % bh == 0) else base
                if v < 0.15:
                    c = shade(c, 0.9)
                elif v > 0.9:
                    c = shade(c, 1.07)
                t.set(x, y, c)
    if cracked:
        x, y = r.randint(3, 6), 0
        while y < 16:
            t.set(x, y, shade(mortar, 0.8))
            y += 1
            x += r.choice([-1, 0, 0, 1])
            x = max(1, min(14, x))
        x, y = r.randint(9, 13), r.randint(6, 9)
        for i in range(6):
            t.set(x, y, shade(mortar, 0.8)); x += r.choice([-1, 1]); y += 1
    return t

def tiles(pal, mortar, seed):
    r = random.Random(seed)
    pal = [hexc(p) for p in pal]
    mortar = hexc(mortar)
    t = Tex()
    for y in range(16):
        for x in range(16):
            if x % 8 == 7 or y % 8 == 7:
                t.set(x, y, mortar)
            else:
                b = pal[((x // 8) + (y // 8)) % len(pal)]
                c = b
                if x % 8 == 0 or y % 8 == 0:
                    c = shade(b, 1.12)
                elif x % 8 == 6 or y % 8 == 6:
                    c = shade(b, 0.88)
                if r.random() < 0.08:
                    c = shade(c, 0.92)
                t.set(x, y, c)
    return t

def framed(base_pal, frame, seed, motif=None, motif_col=None):
    """Bloque cincelado: marco + motivo central."""
    t = smooth_noise(base_pal, seed)
    fr = hexc(frame)
    for i in range(16):
        for (x, y) in [(i, 0), (i, 15), (0, i), (15, i)]:
            t.set(x, y, fr)
        for (x, y) in [(i, 1), (1, i)]:
            if 1 <= i <= 14:
                t.set(x, y, shade(hexc(base_pal[-1]), 1.05))
        for (x, y) in [(i, 14), (14, i)]:
            if 1 <= i <= 14:
                t.set(x, y, shade(fr, 1.2))
    if motif:
        mc = hexc(motif_col)
        for (x, y) in motif:
            t.set(x, y, mc)
    return t

EYE_MOTIF = [(7, 4), (8, 4), (5, 5), (10, 5), (4, 6), (11, 6), (4, 7), (7, 7), (8, 7), (11, 7), (4, 8), (7, 8), (8, 8), (11, 8),
             (4, 9), (11, 9), (5, 10), (10, 10), (7, 11), (8, 11), (6, 4), (9, 4), (6, 11), (9, 11)]
CROSS_MOTIF = [(7, y) for y in range(4, 13)] + [(8, y) for y in range(4, 13)] + [(x, 6) for x in range(4, 12)] + [(x, 7) for x in range(4, 12)]

def pillar_side(pal, frame, seed):
    t = smooth_noise(pal, seed)
    fr = hexc(frame)
    for x in range(16):
        t.set(x, 0, fr); t.set(x, 15, fr)
        t.set(x, 1, shade(fr, 1.3)); t.set(x, 14, shade(fr, 1.3))
    for y in range(2, 14):
        for x in (3, 7, 11):
            t.set(x, y, shade(t.get(x, y), 0.8))
    return t

def pillar_top(pal, frame, seed):
    t = smooth_noise(pal, seed)
    fr = hexc(frame)
    for i in range(16):
        for (x, y) in [(i, 0), (i, 15), (0, i), (15, i), (i, 3) if 3 <= i <= 12 else (0, 0), (i, 12) if 3 <= i <= 12 else (0, 0), (3, i) if 3 <= i <= 12 else (0, 0), (12, i) if 3 <= i <= 12 else (0, 0)]:
            t.set(x, y, fr)
    return t

def log_side(pal, seed):
    r = random.Random(seed)
    pal = [hexc(p) for p in pal]
    t = Tex()
    cols = [r.randint(0, len(pal) - 1) for _ in range(16)]
    for x in range(16):
        for y in range(16):
            c = pal[cols[x]]
            if r.random() < 0.12:
                c = pal[max(0, cols[x] - 1)]
            t.set(x, y, c)
    # nudos
    for _ in range(2):
        kx, ky = r.randint(2, 13), r.randint(2, 13)
        t.set(kx, ky, pal[0]); t.set(kx, ky + 1, pal[0]); t.set(kx + 1, ky, shade(pal[0], 1.2))
    return t

def log_top(bark_pal, ring_pal, seed):
    bark = [hexc(p) for p in bark_pal]
    ring = [hexc(p) for p in ring_pal]
    t = Tex()
    for y in range(16):
        for x in range(16):
            if x in (0, 15) or y in (0, 15):
                t.set(x, y, bark[(x + y) % len(bark)])
            else:
                d = max(abs(x - 7.5), abs(y - 7.5))
                t.set(x, y, ring[int(d) % 2 + (1 if int(d) % 4 == 3 else 0)] if len(ring) > 2 else ring[int(d) % 2])
    return t

def planks(pal, seed):
    r = random.Random(seed)
    pal = [hexc(p) for p in pal]
    t = Tex()
    for y in range(16):
        board = y // 4
        seam = [5, 11, 2, 8][board]
        for x in range(16):
            if y % 4 == 3:
                c = pal[0]
            elif x == seam:
                c = pal[0]
            else:
                c = pal[1 + ((x * 3 + board * 5 + (y % 4)) % (len(pal) - 1))] if r.random() < 0.35 else pal[2]
            t.set(x, y, c)
    return t

def leaves(pal, accent, seed, accent_chance=0.04):
    r = random.Random(seed)
    pal = [hexc(p) for p in pal]
    ac = hexc(accent)
    t = Tex()
    for y in range(16):
        for x in range(16):
            v = r.random()
            if v < 0.16:
                continue
            c = r.choice(pal)
            if r.random() < accent_chance:
                c = ac
            t.set(x, y, c)
    return t

# ---------------------------------------------------------------- sprites ascii

def sprite(rows, colors):
    """rows: 16 strings; colors: dict char->hex. '.' = transparente."""
    t = Tex()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.' and ch != ' ':
                t.set(x, y, hexc(colors[ch]))
    return t

def pad(rows):
    out = [r.ljust(16, '.')[:16] for r in rows]
    while len(out) < 16:
        out.append('.' * 16)
    return out
