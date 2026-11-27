"""Armas y herramientas ornamentadas a 32x (estilo de referencia: contorno fuerte, mango envuelto,
anillos dorados, gemas en guarda y pomo, destellos)."""
import math, random
from tex import Tex, hexc, shade
from px import ramp

N = 32
S2 = math.sqrt(2)
OUT = (14, 10, 18, 255)

THEMES = {
    # blade, trim, gem, grip
    'wooden': ('#8a6438', '#6a6e78', '#e0a030', '#4a2e1a'),
    'stone': ('#7c7c86', '#a0703a', '#5ac06a', '#3a2a24'),
    'iron': ('#c8ced8', '#3a3a46', '#d03a4a', '#2a2430'),
    'golden': ('#f0c040', '#7a3a1a', '#e02a40', '#5a1e24'),
    'diamond': ('#5ae0e0', '#f0c040', '#3a6aff', '#3a1e4a'),
    'netherite': ('#4a4652', '#e8d8a8', '#c040ff', '#24202a'),
    'silver': ('#d4dbe5', '#e0b040', '#8a5aff', '#3a2440'),
    'lumen': ('#b39cff', '#e6eaf0', '#ffffff', '#3a3a52'),
    'umbral': ('#4e4860', '#e6dccc', '#ff3a5a', '#1e1a22'),
    'eclipsium': ('#a04ac0', '#ffd060', '#ff6ae0', '#1a0e2a'),
}

def _axis(x, y):
    px, py = x + 0.5, y + 0.5
    dx, dy = px - 2.0, py - 30.0
    return (dx - dy) / S2, (dx + dy) / S2   # a (a lo largo), p (perpendicular, + abajo-derecha)

def region(kind, a, p):
    # pomo con gema
    if abs(a - 2.6) + abs(p) <= 2.8:
        return 'gem' if abs(a - 2.6) + abs(p) <= 1.3 else 'trim'
    grip_end = 13.0 if kind == 'sword' else 19.5
    # anillos
    for ring in ((5.0,) + ((12.6,) if kind == 'sword' else (12.0,))):
        if abs(a - ring) <= 0.8 and abs(p) <= 1.9:
            return 'trim'
    if 4.2 <= a <= grip_end and abs(p) <= 1.35:
        return 'gripD' if int(a * 1.2) % 3 == 0 else 'grip'
    if kind == 'sword':
        # guarda con alas y gema
        if 13.0 <= a <= 16.6:
            w = 6.0 - abs(a - 14.8) * 1.4
            if abs(p) <= w:
                if abs(a - 14.8) + abs(p) <= 1.6: return 'gem'
                return 'trim'
        if 16.6 <= a <= 39.5:
            w = 2.7 if a < 33 else 2.7 - (a - 33) * 0.42
            if abs(p) <= w:
                if a < 32 and abs(p) < 0.5: return 'fuller'
                return 'edge' if p < -w + 1.0 else ('bladeD' if p > w - 1.0 else 'blade')
        return None
    # collar de la cabeza
    if 19.5 <= a <= 22.5 and abs(p) <= 2.8:
        if abs(a - 21.0) + abs(p) <= 1.5: return 'gem'
        return 'trim'
    if kind == 'pickaxe':
        c = 26.0 - 0.05 * p * p
        if abs(p) <= 11.5 and abs(a - c) <= 2.6 - abs(p) * 0.1:
            if abs(p) > 9.8: return 'edge'
            return 'edge' if a > c + 1.2 else ('bladeD' if a < c - 1.2 else 'blade')
        return None
    if kind == 'axe':
        if 20.0 <= a <= 33.0 and p < -2.4:
            edge = -12.0 + 0.12 * (a - 26.5) ** 2
            if p >= edge:
                return 'edge' if p < edge + 1.6 else ('blade' if p < -5.5 else 'bladeD')
        if 23.5 <= a <= 29.5 and 2.4 < p <= 6.5 - abs(a - 26.5) * 1.2:
            return 'trim'
        if 22.5 <= a <= 30.0 and abs(p) <= 2.4:
            return 'blade' if p < 0 else 'bladeD'
        return None
    if kind == 'shovel':
        if 22.5 <= a <= 34.5:
            w = 5.6 - max(0.0, a - 29.5) * 1.1
            if abs(p) <= w:
                if abs(a - 26.0) + abs(p) <= 1.4: return 'gem'
                return 'edge' if p < -w + 1.3 else ('bladeD' if p > w - 1.3 else 'blade')
        return None
    if kind == 'hoe':
        if 22.5 <= a <= 27.0 and -11.0 <= p <= 2.4:
            return 'edge' if a > 25.8 else ('bladeD' if a < 23.6 else 'blade')
        if 18.5 <= a < 22.5 and -11.0 <= p <= -8.6:
            return 'edge'
        if 22.5 <= a <= 27.0 and 2.4 < p <= 4.5:
            return 'trim'
        return None
    if kind == 'staff':
        if abs(a - 26.5) + abs(p) <= 5.0:
            d = abs(a - 26.5) + abs(p)
            return 'gemL' if d < 2.0 else ('gem' if d < 3.4 else 'trim')
        return None
    return None

def make(kind, theme, sparkle=True, seed=0):
    blade, trim, gem, grip = THEMES[theme] if isinstance(theme, str) else theme
    B = ramp(blade, 5, spread=0.62)
    T = ramp(trim, 4, spread=0.55)
    G = ramp(gem, 4, spread=0.6)
    H = ramp(grip, 3, spread=0.4)
    tags = [[None] * N for _ in range(N)]
    for y in range(N):
        for x in range(N):
            a, p = _axis(x, y)
            tags[y][x] = region(kind, a, p)
    t = Tex(N, N)
    for y in range(N):
        for x in range(N):
            tg = tags[y][x]
            if not tg: continue
            a, p = _axis(x, y)
            up = tags[y - 1][x] if y > 0 else None
            lf = tags[y][x - 1] if x > 0 else None
            dn = tags[y + 1][x] if y < N - 1 else None
            rt = tags[y][x + 1] if x < N - 1 else None
            lit = (up is None or lf is None)
            dark = (dn is None or rt is None)
            if tg == 'trim':
                c = T[3] if lit else (T[0] if dark else (T[2] if p < 0 else T[1]))
            elif tg == 'gem':
                c = G[3] if lit else (G[0] if dark else G[2])
            elif tg == 'gemL':
                c = (255, 255, 255, 255) if lit or abs(p) < 0.7 else G[3]
            elif tg == 'grip':
                c = H[2] if p < 0 else H[1]
            elif tg == 'gripD':
                c = H[0]
            elif tg == 'edge':
                c = B[4]
            elif tg == 'fuller':
                c = B[1]
            elif tg == 'bladeD':
                c = B[1] if not dark else B[0]
            else:
                c = B[3] if lit else (B[2] if not dark else B[1])
            t.set(x, y, c)
    # contorno exterior fuerte
    out = t.copy()
    for y in range(N):
        for x in range(N):
            if tags[y][x]: continue
            if any(0 <= x + dx < N and 0 <= y + dy < N and tags[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out.set(x, y, OUT)
    # destellos junto a las gemas
    if sparkle:
        r = random.Random(seed + len(kind) * 7 + sum(map(ord, str(theme))))
        gems = [(x, y) for y in range(N) for x in range(N) if tags[y][x] in ('gem', 'gemL')]
        for _ in range(3 if theme in ('diamond', 'netherite', 'lumen', 'eclipsium', 'umbral') else 1):
            if not gems: break
            gx, gy = r.choice(gems)
            sx, sy = gx + r.choice((-4, -3, 3, 4)), gy + r.choice((-4, -3, 3, 4))
            if 0 <= sx < N and 0 <= sy < N and out.get(sx, sy)[3] == 0:
                out.set(sx, sy, G[3])
                if r.random() < 0.5 and 0 <= sx + 1 < N and out.get(sx + 1, sy)[3] == 0:
                    out.set(sx + 1, sy, G[2])
    return out
