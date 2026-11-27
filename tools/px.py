"""Motor de pixel-art estilo Minecraft: rampas de color con desplazamiento de tono,
contorno exterior automatico y mapas ASCII con tonos explicitos."""
import colorsys, random
from tex import Tex, hexc, shade

def ramp(base_hex, n=5, light_shift=0.04, dark_shift=-0.06, spread=0.55, sat_boost=0.15):
    """Rampa de n tonos (oscuro->claro) con desplazamiento de matiz como el arte vanilla:
    sombras hacia azul/morado, luces hacia calido."""
    r, g, b, _ = hexc(base_hex)
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    out = []
    for i in range(n):
        t = i / (n - 1)  # 0 oscuro .. 1 claro
        dl = (t - 0.5) * spread
        hh = (h + (dark_shift * (1 - t) + light_shift * t)) % 1.0
        ll = max(0.03, min(0.97, l + dl))
        ss = max(0, min(1, s * (1 + sat_boost * (1 - abs(t - 0.5) * 2))))
        rr, gg, bb = colorsys.hls_to_rgb(hh, ll, ss)
        out.append((int(rr * 255), int(gg * 255), int(bb * 255), 255))
    return out

def draw(rows, pal, outline=True, outline_color=None):
    """rows: 16 strings. pal: dict char -> color (tupla o hex). '.' transparente.
    Se agrega contorno exterior (4-vecinos) con el color mas oscuro de la region vecina."""
    rows = [r.ljust(16, '.')[:16] for r in rows] + ['.' * 16] * (16 - len(rows))
    t = Tex()
    col = {}
    for k, v in pal.items():
        col[k] = hexc(v) if isinstance(v, str) else v
    for y in range(16):
        for x in range(16):
            ch = rows[y][x]
            if ch != '.':
                t.set(x, y, col[ch])
    if outline:
        oc = hexc(outline_color) if isinstance(outline_color, str) else outline_color
        out = t.copy()
        for y in range(16):
            for x in range(16):
                if rows[y][x] != '.':
                    continue
                nb = [rows[yy][xx] for xx, yy in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
                      if 0 <= xx < 16 and 0 <= yy < 16 and rows[yy][xx] != '.']
                if nb:
                    if oc:
                        out.set(x, y, oc)
                    else:
                        c = col[nb[0]]
                        out.set(x, y, shade(c, 0.35))
        return out
    return t

def metal(base):
    """Paleta 1..4 + w para metales."""
    r = ramp(base, 5, spread=0.62)
    return {'1': r[0], '2': r[1], '3': r[2], '4': r[3], 'w': r[4]}

WOOD_HANDLE = {'a': '#3b2814', 'b': '#684a28', 'c': '#8f6a3a'}

def pal_join(*ds):
    out = {}
    for d in ds:
        out.update(d)
    return out

# ------------------------------------------------------------------ bloques
def vary(t, seed, amount=0.06, chance=0.25):
    r = random.Random(seed)
    o = t.copy()
    for y in range(t.h):
        for x in range(t.w):
            c = t.get(x, y)
            if c[3] and r.random() < chance:
                o.set(x, y, shade(c, 1 + (r.random() - 0.5) * 2 * amount))
    return o

def from_map(rows, pal):
    """Bloque completo desde mapa (sin contorno)."""
    return draw(rows, pal, outline=False)

def clusters(base_rows_pal, seed):
    return base_rows_pal
