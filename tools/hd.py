"""Motor 32x 'dark fantasy' para el texture pack. Todas las texturas son originales:
de vanilla solo se toman los NOMBRES y una paleta de colores de referencia (no los pixeles)."""
import colorsys, math, os, random, re
from PIL import Image
from tex import Tex, hexc, shade

N = 32
VAN = '/home/claude/ref/vassets/assets/minecraft/textures'

# ------------------------------------------------------------------ color
def _hls(c):
    return colorsys.rgb_to_hls(c[0] / 255, c[1] / 255, c[2] / 255)

def _rgb(h, l, s, a=255):
    r, g, b = colorsys.hls_to_rgb(h % 1.0, max(0, min(1, l)), max(0, min(1, s)))
    return (int(r * 255), int(g * 255), int(b * 255), a)

def grade(c, dark=0.70, sat=0.74, shadow_hue=0.72, keep_glow=False):
    """Filtro dark fantasy: mas oscuro, menos saturado, sombras hacia violeta."""
    h, l, s = _hls(c)
    if keep_glow and s > 0.45 and l > 0.45:
        return _rgb(h, min(0.92, l * 1.05), min(1, s * 1.1), c[3] if len(c) > 3 else 255)
    l2 = max((0.5 + (l - 0.5) * 1.25) * dark - 0.02, 0.07 + l * 0.32)
    w = max(0, 0.55 - l) * 0.35
    dh = ((shadow_hue - h + 0.5) % 1.0) - 0.5
    return _rgb(h + dh * w, l2, s * sat, c[3] if len(c) > 3 else 255)

def palette_from(path, n=5, glow=False):
    """Paleta de referencia: n tonos ordenados por luminosidad (cuantiles)."""
    im = Image.open(path).convert('RGBA')
    w, h = im.size
    im = im.crop((0, 0, w, min(h, w)))
    px = [p for p in im.getdata() if p[3] > 128]
    if not px:
        return None
    px.sort(key=lambda p: 0.3 * p[0] + 0.59 * p[1] + 0.11 * p[2])
    out = []
    for i in range(n):
        seg = px[int(len(px) * i / n): max(int(len(px) * (i + 1) / n), int(len(px) * i / n) + 1)]
        r = sum(p[0] for p in seg) // len(seg); g = sum(p[1] for p in seg) // len(seg); b = sum(p[2] for p in seg) // len(seg)
        out.append(grade((r, g, b, 255), keep_glow=glow))
    lum = lambda c: 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
    if lum(out[-1]) - lum(out[0]) < 40:
        out = ramp_from(out[n // 2], n, 0.32)
    return out

def accent_from(path):
    """Color mas saturado de la textura (p.ej. el mineral de una mena)."""
    im = Image.open(path).convert('RGBA')
    best, bs = None, -1
    for p in im.getdata():
        if p[3] < 128: continue
        h, l, s = _hls(p)
        score = s * (1 - abs(l - 0.55))
        if score > bs:
            bs, best = score, p
    return best

def ramp_from(c, n=5, spread=0.5):
    h, l, s = _hls(c)
    return [_rgb(h + (0.03 * (i / (n - 1)) - 0.04 * (1 - i / (n - 1))), l + (i / (n - 1) - 0.5) * spread, s * (0.9 + 0.2 * (1 - abs(i / (n - 1) - 0.5) * 2))) for i in range(n)]

def gray(p):
    out = []
    for c in p:
        h, l, s = _hls(c)
        out.append(_rgb(0, min(0.95, l * 1.25 + 0.08), 0))
    return out

def mix(a, b, t):
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3)) + (255,)

# ------------------------------------------------------------------ ruido
def vnoise(seed, scale):
    r = random.Random(seed)
    g = [[r.random() for _ in range(N // scale + 2)] for _ in range(N // scale + 2)]
    def f(x, y):
        gx, gy = x / scale, y / scale
        x0, y0 = int(gx), int(gy)
        tx, ty = gx - x0, gy - y0
        tx = tx * tx * (3 - 2 * tx); ty = ty * ty * (3 - 2 * ty)
        n = N // scale
        a = g[y0 % n][x0 % n]; b = g[y0 % n][(x0 + 1) % n]
        c = g[(y0 + 1) % n][x0 % n]; d = g[(y0 + 1) % n][(x0 + 1) % n]
        return (a * (1 - tx) + b * tx) * (1 - ty) + (c * (1 - tx) + d * tx) * ty
    return f

def fbm(seed):
    a, b, c = vnoise(seed, 8), vnoise(seed + 1, 4), vnoise(seed + 2, 2)
    return lambda x, y: a(x, y) * 0.55 + b(x, y) * 0.3 + c(x, y) * 0.15

def pick(P, v):
    return P[max(0, min(len(P) - 1, int(v * len(P))))]

# ------------------------------------------------------------------ generadores base
def stone(P, seed, cracks=2, moss=None, glow=None, veins=0):
    f = fbm(seed)
    r = random.Random(seed)
    t = Tex(N, N)
    for y in range(N):
        for x in range(N):
            v = f(x, y)
            v = (v - 0.25) / 0.5
            t.set(x, y, pick(P, v))
    # bordes de piedras (relieve)
    for y in range(N):
        for x in range(N):
            if f(x, y) > 0.62 and f(x, (y - 1) % N) <= 0.62:
                t.set(x, y, P[-1])
            if f(x, y) < 0.36 and f(x, (y + 1) % N) >= 0.36:
                t.set(x, y, P[0])
    for _ in range(cracks):
        x, y = r.randrange(N), r.randrange(N)
        for _ in range(r.randint(6, 14)):
            t.set(x % N, y % N, shade(P[0], 0.7))
            x += r.choice((-1, 0, 1)); y += r.choice((0, 1, 1))
    for _ in range(veins):
        x, y = r.randrange(N), r.randrange(N)
        for _ in range(r.randint(8, 20)):
            t.set(x % N, y % N, glow or P[-1]); x += r.choice((-1, 1)); y += r.choice((-1, 0, 1))
    if moss:
        mf = vnoise(seed + 9, 8)
        M = moss
        for y in range(N):
            for x in range(N):
                if mf(x, y) > 0.7:
                    t.set(x, y, M[int((mf(x, y) - 0.7) * 10) % len(M)])
    return t

def cobble(P, seed, mortar=None, moss=None):
    """Adoquines: celdas de Voronoi con contorno oscuro y brillo arriba-izquierda."""
    r = random.Random(seed)
    pts = [(r.uniform(0, N), r.uniform(0, N), r.randint(1, len(P) - 2)) for _ in range(14)]
    t = Tex(N, N)
    M = mortar or shade(P[0], 0.7)
    def nearest(x, y):
        best = []
        for (px, py, c) in pts:
            dx = min(abs(x - px), N - abs(x - px)); dy = min(abs(y - py), N - abs(y - py))
            best.append((dx * dx + dy * dy, c, px, py))
        best.sort()
        return best
    for y in range(N):
        for x in range(N):
            b = nearest(x + .5, y + .5)
            d0, c, px, py = b[0]
            edge = math.sqrt(b[1][0]) - math.sqrt(d0)
            if edge < 1.0:
                col = M
            else:
                col = P[c]
                dy = (y + .5) - py
                dx = (x + .5) - px
                if dy < -1.5 and dx < 1: col = P[min(len(P) - 1, c + 1)]
                if dy > 2.0: col = P[max(0, c - 1)]
                if r.random() < 0.08: col = shade(col, 0.9)
            t.set(x, y, col)
    if moss:
        mf = vnoise(seed + 5, 8)
        for y in range(N):
            for x in range(N):
                if mf(x, y) > 0.66 and t.get(x, y) != M:
                    t.set(x, y, moss[int((mf(x, y) - 0.58) * 12) % len(moss)])
    return t

def granular(P, seed, specks=None, pebbles=False):
    r = random.Random(seed)
    f = vnoise(seed, 4)
    t = Tex(N, N)
    for y in range(N):
        for x in range(N):
            v = f(x, y) * 0.6 + r.random() * 0.4
            t.set(x, y, pick(P, v))
    if pebbles:
        for _ in range(22):
            x, y = r.randrange(N), r.randrange(N)
            c = r.randint(1, len(P) - 1)
            for (dx, dy) in ((0, 0), (1, 0), (0, 1), (1, 1)):
                t.set((x + dx) % N, (y + dy) % N, P[c])
            t.set(x % N, y % N, P[min(len(P) - 1, c + 1)])
            t.set((x + 1) % N, (y + 2) % N, P[0]); t.set((x + 2) % N, (y + 1) % N, P[0])
    for _ in range(10 if specks else 0):
        t.set(r.randrange(N), r.randrange(N), specks)
    return t

def smooth(P, seed, bevel=True, panels=1):
    f = vnoise(seed, 16)
    r = random.Random(seed)
    t = Tex(N, N)
    for y in range(N):
        for x in range(N):
            v = 0.35 + f(x, y) * 0.3 + (r.random() - 0.5) * 0.08
            t.set(x, y, pick(P, v))
    if bevel:
        step = N // panels
        for y in range(N):
            for x in range(N):
                lx, ly = x % step, y % step
                if lx == 0 or ly == 0: t.set(x, y, P[-1])
                elif lx == step - 1 or ly == step - 1: t.set(x, y, P[0])
                elif lx == 1 or ly == 1: t.set(x, y, mix(t.get(x, y), P[-1], 0.4))
    return t

def bricks(P, seed, bw=16, bh=8, mortar=None, crack=False, moss=None, offset=True, glow=None):
    r = random.Random(seed)
    M = mortar or shade(P[0], 0.6)
    f = fbm(seed)
    t = Tex(N, N)
    for y in range(N):
        row = y // bh
        off = (bw // 2) if (offset and row % 2) else 0
        for x in range(N):
            lx, ly = (x + off) % bw, y % bh
            if ly == bh - 1 or lx == bw - 1:
                t.set(x, y, M); continue
            bid = (row * 7 + ((x + off) // bw) * 13 + seed) % 5
            base = 0.3 + bid * 0.07 + f(x, y) * 0.3
            c = pick(P, base)
            if ly == 0 or lx == 0: c = mix(c, P[-1], 0.55)
            elif ly == bh - 2 or lx == bw - 2: c = mix(c, P[0], 0.5)
            t.set(x, y, c)
    if crack:
        for _ in range(3):
            x, y = r.randrange(N), r.randrange(N)
            for _ in range(r.randint(8, 16)):
                t.set(x % N, y % N, M); x += r.choice((-1, 0, 1)); y += 1
    if moss:
        mf = vnoise(seed + 3, 8)
        for y in range(N):
            for x in range(N):
                if mf(x, y) > 0.68: t.set(x, y, moss[int((mf(x, y) - 0.68) * 12) % len(moss)])
    if glow:
        for _ in range(3):
            x, y = r.randrange(N), r.randrange(N)
            for _ in range(r.randint(6, 12)):
                if t.get(x % N, y % N) == M: t.set(x % N, y % N, glow)
                x += r.choice((-1, 1, 1)); y += r.choice((0, 0, 1))
    return t

def frame(t, P, w=2):
    for i in range(N):
        for k in range(w):
            for (x, y) in ((i, k), (k, i)): t.set(x, y, P[-1] if k else P[0])
            for (x, y) in ((i, N - 1 - k), (N - 1 - k, i)): t.set(x, y, P[0])
    return t

def chiseled(P, seed, motif='eye', accent=None):
    t = frame(smooth(P, seed, False), P, 3)
    A = accent or P[-1]
    c = N / 2 - .5
    for y in range(N):
        for x in range(N):
            dx, dy = x - c, y - c
            d = math.hypot(dx, dy)
            if motif == 'eye':
                if 8.5 < d < 10.2: t.set(x, y, P[0])
                if 9.5 < d < 10.2 and dy < 0: t.set(x, y, P[-1])
                if abs(dy) < 3.2 - abs(dx) * 0.35 and abs(dx) < 7: t.set(x, y, P[1])
                if d < 2.2: t.set(x, y, A)
            elif motif == 'rune':
                if (abs(dx) < 1 and abs(dy) < 9) or (abs(dy - dx) < 1 and abs(dx) < 6) or (abs(dy + dx) < 1 and abs(dx) < 6):
                    t.set(x, y, A)
                if 9 < d < 10.5: t.set(x, y, P[0])
            else:
                if max(abs(dx), abs(dy)) in (6.5, 7.5): t.set(x, y, P[0])
                if max(abs(dx), abs(dy)) < 3: t.set(x, y, A)
    return t

def planks(P, seed):
    r = random.Random(seed)
    t = Tex(N, N)
    seams = [r.randrange(N) for _ in range(4)]
    for b in range(4):
        grain = vnoise(seed + b, 4)
        for ly in range(8):
            y = b * 8 + ly
            for x in range(N):
                if ly == 7: c = P[0]
                elif ly == 0: c = P[-2]
                elif x == seams[b]: c = P[0]
                elif x == (seams[b] + 1) % N: c = P[-1]
                else:
                    v = grain(x * 0.25, ly * 2) * 0.7 + (math.sin(x * 0.7 + ly * 2.3 + b) + 1) * 0.15
                    c = pick(P[1:-1], v)
                t.set(x, y, c)
        for _ in range(2):
            nx, ny = r.randrange(2, N - 3), b * 8 + r.randint(1, 4)
            t.set(nx, ny, P[0]); t.set(nx + 1, ny, P[0]); t.set(nx, ny + 1, P[1]); t.set(nx + 2, ny, P[1])
        # clavos
        t.set((seams[b] + 3) % N, b * 8 + 3, shade(P[0], 0.6))
    return t

def log_side(P, seed, glow=None):
    r = random.Random(seed)
    t = Tex(N, N)
    f = vnoise(seed, 4)
    for x in range(N):
        col = 0.25 + 0.5 * f(x, 0) + (0.1 if x % 6 in (0, 1) else 0)
        for y in range(N):
            v = col + (f(x * 0.5, y * 0.25) - 0.5) * 0.35
            t.set(x, y, pick(P, v))
    for _ in range(12):
        x = r.randrange(N); y = r.randrange(N); ln = r.randint(5, 14)
        for i in range(ln):
            t.set(x, (y + i) % N, P[0]); t.set((x + 1) % N, (y + i) % N, P[1])
    for _ in range(3 if glow else 0):
        x = r.randrange(N); y = r.randrange(N)
        for i in range(r.randint(3, 7)): t.set(x, (y + i) % N, glow)
    return t

def log_top(bark, rings, seed):
    t = Tex(N, N)
    for y in range(N):
        for x in range(N):
            if min(x, y, N - 1 - x, N - 1 - y) < 2:
                t.set(x, y, bark[(x * 3 + y * 5) % len(bark)] if min(x, y, N - 1 - x, N - 1 - y) == 0 else bark[0])
            else:
                d = math.hypot(x - N / 2 + .5, y - N / 2 + .5) + math.sin(math.atan2(y - 16, x - 16) * 5) * 0.6
                t.set(x, y, rings[int(d) % 3 if int(d) % 5 else 0])
    return t

def leaves(P, seed, holes=0.14, accent=None, accent_chance=0.02):
    r = random.Random(seed)
    t = Tex(N, N)
    for cy in range(0, N, 6):
        for cx in range(0, N, 6):
            ox, oy = cx + r.randint(-2, 2), cy + r.randint(-2, 2)
            rad = r.uniform(3.0, 4.6)
            for dy in range(-5, 6):
                for dx in range(-5, 6):
                    d = math.hypot(dx, dy)
                    if d > rad: continue
                    c = P[2]
                    if dx + dy < -2: c = P[3]
                    if dx + dy < -4: c = P[4]
                    if dx + dy > 3: c = P[1]
                    if d > rad - 1 and dx + dy > 0: c = P[0]
                    t.set((ox + dx) % N, (oy + dy) % N, c)
    for _ in range(int(N * N * holes)):
        t.set(r.randrange(N), r.randrange(N), (0, 0, 0, 0))
    if accent:
        for _ in range(int(N * N * accent_chance)):
            t.set(r.randrange(N), r.randrange(N), accent)
    return t

def ore(base, O, seed, n=6, glow_halo=False):
    """O: rampa de 5 del mineral. Grupos con brillo y sombra."""
    r = random.Random(seed)
    t = base.copy()
    for _ in range(n):
        cx, cy = r.randrange(3, N - 4), r.randrange(3, N - 4)
        cells = set()
        x, y = cx, cy
        for _ in range(r.randint(5, 9)):
            cells.add((x, y)); cells.add((x + 1, y))
            x += r.choice((-1, 0, 1)); y += r.choice((-1, 0, 1))
        for (x, y) in cells:
            if (x + 1, y + 1) not in cells: t.set(x + 1, y + 1, shade(t.get(x + 1, y + 1), 0.5))
            if glow_halo:
                for (dx, dy) in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                    if (x + dx, y + dy) not in cells: t.set(x + dx, y + dy, mix(t.get(x + dx, y + dy), O[2], 0.35))
        for (x, y) in cells:
            up = (x, y - 1) in cells; lf = (x - 1, y) in cells
            c = O[2]
            if not up and not lf: c = O[4]
            elif not up or not lf: c = O[3]
            elif (x + 1, y + 1) not in cells: c = O[1]
            t.set(x, y, c)
    return t

def metal_block(P, seed, accent=None, style='plate'):
    t = Tex(N, N)
    f = vnoise(seed, 8)
    for y in range(N):
        for x in range(N):
            t.set(x, y, pick(P[1:-1], 0.3 + f(x, y) * 0.5))
    frame(t, P, 2)
    if style == 'plate':
        for i in range(4, N - 4):
            t.set(i, N // 2, P[0]); t.set(i, N // 2 + 1, P[-1])
        for (x, y) in ((4, 4), (N - 5, 4), (4, N - 5), (N - 5, N - 5)):
            t.set(x, y, P[-1]); t.set(x + 1, y + 1, P[0])
    elif style == 'gem':
        for y in range(N):
            for x in range(N):
                if 3 < x < N - 4 and 3 < y < N - 4:
                    band = ((x + y) // 4) % 3
                    t.set(x, y, [P[2], P[3], P[1]][band])
        for i in range(4, N - 4):
            t.set(i, i, P[-1])
    elif style == 'raw':
        return granular(P, seed, pebbles=True)
    if accent:
        for (x, y) in ((N // 2, 6), (N // 2 - 1, 6), (N // 2, N - 7), (N // 2 - 1, N - 7)):
            t.set(x, y, accent)
    return t

def wool(P, seed):
    t = Tex(N, N)
    r = random.Random(seed)
    for y in range(N):
        for x in range(N):
            k = ((x // 2) + (y // 2)) % 2
            v = 0.45 + (0.12 if k else -0.05) + (r.random() - 0.5) * 0.15
            if (x + y * 3) % 11 == 0: v -= 0.2
            t.set(x, y, pick(P, v))
    return t

def glazed(P, A, seed):
    """Terracota esmaltada: patron simetrico original (runas y rombos)."""
    t = Tex(N, N)
    c = N / 2 - .5
    for y in range(N):
        for x in range(N):
            dx, dy = abs(x - c), abs(y - c)
            d = dx + dy
            col = P[2]
            if int(d) % 6 in (0, 1): col = P[0]
            if int(d) % 6 == 2: col = A
            if max(dx, dy) > 14: col = P[1]
            if dx < 1.5 and dy < 1.5: col = P[-1]
            t.set(x, y, col)
    for i in range(4):
        x0 = 3 if i % 2 == 0 else N - 7
        y0 = 3 if i < 2 else N - 7
        for k in range(4):
            t.set(x0 + k, y0 + k, A); t.set(x0 + 3 - k, y0 + k, A)
    return t

def glass(tint, seed, alpha=110):
    r = random.Random(seed)
    t = Tex(N, N)
    L = (30, 28, 36, 255)
    for y in range(N):
        for x in range(N):
            if x in (0, N - 1) or y in (0, N - 1):
                t.set(x, y, L)
            elif x in (1, N - 2) or y in (1, N - 2):
                t.set(x, y, shade(tint, 1.3)[:3] + (200,))
            else:
                t.set(x, y, tint[:3] + (alpha,))
    for k in range(3):
        sx = r.randint(4, N - 10)
        for i in range(r.randint(4, 8)):
            t.set(sx + i, 4 + i + k * 9, (255, 255, 255, 150))
    return t

def plant(P, seed, kind='flower', petal=None, center=None):
    """Plantas originales: flor, hierba, retono, hongo."""
    r = random.Random(seed)
    t = Tex(N, N)
    stem = P[1]
    if kind in ('flower', 'tall_flower'):
        x = N // 2
        for y in range(12, N):
            t.set(x + (1 if y % 7 == 0 else 0), y, stem)
        for (lx, ly, dx) in ((x - 1, 22, -1), (x + 1, 18, 1)):
            for i in range(4):
                t.set(lx + dx * i, ly - i // 2, P[2])
        pc = petal or P[3]
        PR = ramp_from(pc, 4, 0.4)
        cx, cy = x, 9
        for a in range(5):
            ang = a * 2 * math.pi / 5 + r.random() * 0.2
            for k in range(1, 5):
                px_, py_ = int(cx + math.cos(ang) * k * 1.2), int(cy + math.sin(ang) * k * 1.2)
                t.set(px_, py_, PR[3 - min(3, k - 1)])
                t.set(px_ + 1, py_, PR[2 - min(2, k - 1)])
        for (dx, dy) in ((0, 0), (1, 0), (0, 1), (1, 1)):
            t.set(cx + dx, cy + dy, center or (240, 210, 120, 255))
    elif kind == 'grass':
        for b in range(14):
            x = r.randrange(2, N - 2); h = r.randint(10, 26); lean = r.choice((-1, 0, 1))
            for i in range(h):
                xx = x + int(lean * i / 6)
                t.set(xx, N - 1 - i, P[min(4, 1 + i * 4 // h)])
    elif kind == 'sapling':
        x = N // 2
        for y in range(16, N): t.set(x, y, P[0])
        for _ in range(60):
            a = r.random() * 2 * math.pi; d = r.random() * 9
            px_, py_ = int(x + math.cos(a) * d), int(12 + math.sin(a) * d * 0.8)
            t.set(px_, py_, P[2 + (py_ < 12)])
    elif kind == 'mushroom':
        x = N // 2
        for y in range(18, N - 2):
            t.set(x, y, P[3]); t.set(x + 1, y, P[2])
        PR = ramp_from(petal or P[2], 5, 0.5)
        for y in range(8, 19):
            w = int(math.sqrt(max(0, 81 - (y - 18) ** 2)))
            for xx in range(x - w, x + w + 2):
                t.set(xx, y, PR[3] if y < 12 else PR[2])
        for (sx, sy) in ((x - 4, 12), (x + 3, 10), (x, 14)):
            t.set(sx, sy, PR[4])
    return t

def crop(P, stage, maxstage, seed, fruit=None):
    r = random.Random(seed)
    t = Tex(N, N)
    h = int(6 + (N - 8) * stage / max(1, maxstage))
    for b in range(9):
        x = 2 + b * 3 + r.randint(0, 1)
        hh = h - r.randint(0, 4)
        for i in range(max(2, hh)):
            t.set(x, N - 1 - i, P[1 + min(3, i * 3 // max(1, hh))])
        if fruit and stage == maxstage:
            for i in range(3):
                t.set(x, N - hh - i, fruit); t.set(x + 1, N - hh - i, shade(fruit, 0.8))
    return t

def door(P, seed, top, window=True):
    t = planks(P, seed)
    for y in range(N):
        for x in range(N):
            if x < 2 or x > N - 3: t.set(x, y, P[0] if x in (0, N - 1) else P[-1])
    if top:
        for x in range(N): t.set(x, 0, P[0]); t.set(x, 1, P[-1])
        if window:
            for y in range(6, 18):
                for x in range(7, 25):
                    edge = x in (7, 24) or y in (6, 17) or x == 15 or x == 16 or y == 11
                    t.set(x, y, P[0] if edge else (0, 0, 0, 0))
    else:
        for x in range(N): t.set(x, N - 1, P[0])
        for (x, y) in ((25, 4), (26, 4), (25, 5), (26, 5), (25, 6)):
            t.set(x, y, (90, 84, 96, 255))
        for x in range(6, 26): t.set(x, 14, P[0]); t.set(x, 15, P[-1])
    return t

def trapdoor(P, seed):
    t = planks(P, seed)
    for i in range(N):
        for (x, y) in ((i, 0), (i, N - 1), (0, i), (N - 1, i), (i, 15), (15, i), (i, 16), (16, i)):
            t.set(x, y, P[0])
    for (x0, y0) in ((5, 5), (21, 5), (5, 21), (21, 21)):
        for y in range(y0, y0 + 6):
            for x in range(x0, x0 + 6):
                t.set(x, y, (0, 0, 0, 0))
    return t

def save(t, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    t.img.save(path)

# ------------------------------------------------------------------ bloques utilitarios
def stamp(t, rows, pal, ox, oy):
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in pal: t.set(ox + x, oy + y, pal[ch])
    return t

def face_opening(P, seed, lit=False, glowc=(255, 140, 40, 255)):
    t = bricks(P, seed, 16, 8)
    for y in range(14, 27):
        for x in range(8, 24):
            edge = x in (8, 23) or y in (14, 26)
            c = P[-1] if edge and y == 14 else (P[0] if edge else (20, 16, 22, 255))
            if not edge and lit:
                v = (y - 14) / 12
                c = mix((60, 20, 10, 255), glowc, v * 0.9 + random.Random(seed + x * 7 + y).random() * 0.2)
            t.set(x, y, c)
    for x in range(10, 22, 3):
        t.set(x, 26, P[-1])
    return t

def pumpkin_side(P, seed):
    t = Tex(N, N)
    f = vnoise(seed, 4)
    for y in range(N):
        for x in range(N):
            rib = (x % 8)
            v = 0.55 - abs(rib - 3.5) * 0.08 + (f(x, y) - 0.5) * 0.2
            t.set(x, y, pick(P, v))
            if rib == 0: t.set(x, y, P[0])
    return t

def carved(P, seed, glow=None):
    t = pumpkin_side(P, seed)
    inner = glow or (18, 10, 8, 255)
    eyes = ["..XX......XX..", ".XXXX....XXXX.", "XXXXX....XXXXX", ".XXX......XXX."]
    mouth = ["X..X..X..X..X..X", "XXXXXXXXXXXXXXXX", ".XXXXXXXXXXXXXX.", "..X.XX.XX.XX.X.."]
    stamp(t, eyes, {'X': inner}, 9, 9)
    stamp(t, mouth, {'X': inner}, 8, 19)
    if glow:
        for y in range(N):
            for x in range(N):
                c = t.get(x, y)
                if c == inner and random.Random(x * 31 + y).random() < 0.3:
                    t.set(x, y, shade(glow, 1.2))
    return t

def torch_sprite(flame, stick=(70, 48, 28, 255), head=None):
    """El modelo vanilla usa la franja x 14-17, y 12-31 (a 32x): llama arriba, palo abajo."""
    t = Tex(N, N)
    for y in range(18, 32):
        t.set(14, y, shade(stick, 1.15)); t.set(15, y, stick); t.set(16, y, stick); t.set(17, y, shade(stick, 0.7))
    hc = head or (40, 30, 30, 255)
    for x in range(14, 18): t.set(x, 17, hc); t.set(x, 16, shade(hc, 1.3))
    F = ramp_from(flame, 4, 0.5)
    for y in range(12, 16):
        for x in range(14, 18):
            k = 3 if (x in (15, 16) and y >= 13) else (2 if y >= 13 else 1)
            t.set(x, y, F[k])
    return t

def candle_sprite(col, lit=False):
    t = Tex(N, N)
    C = ramp_from(col, 4, 0.4)
    for y in range(14, 30):
        for x in range(13, 19):
            t.set(x, y, C[3] if x == 13 else (C[1] if x == 18 else C[2]))
    t.set(13, 16, C[3]); t.set(14, 15, C[3])
    for y in range(11, 14): t.set(16, y, (30, 26, 24, 255))
    if lit:
        for (x, y) in ((16, 9), (16, 10), (15, 10), (17, 10), (16, 8)): t.set(x, y, (255, 200, 90, 255))
    return t
