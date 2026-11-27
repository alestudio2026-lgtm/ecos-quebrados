"""Motor de sprites 64x estilo Ashen Hollow: formas con volumen (sombreado por normales),
rampas con matiz desplazado, tramado ordenado, lineas de separacion y contorno oscuro."""
import colorsys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import ashen_fx as fx

N = 64
YY, XX = np.mgrid[0:N, 0:N] + 0.5
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
BAY = np.tile(BAYER, (N // 4, N // 4))
LIGHT = np.array([-0.55, -0.7, 0.95])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def hexrgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255


def ramp(base, n=6, spread=0.62):
    r, g, b = hexrgb(base)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    out = []
    for i in range(n):
        t = i / (n - 1)
        dl = (t - 0.5) * spread
        hh = (h + (-0.05 * (1 - t) + 0.035 * t)) % 1.0
        ll = min(0.96, max(0.04, l + dl))
        ss = min(1, s * (1.15 - 0.3 * abs(t - 0.5)))
        out.append(np.array(colorsys.hls_to_rgb(hh, ll, ss), np.float32))
    return out


# ---------------------------------------------------------------- formas
def ell(cx, cy, rx, ry, rot=0):
    c, s = np.cos(np.radians(rot)), np.sin(np.radians(rot))
    x, y = XX - cx, YY - cy
    u, v = x * c + y * s, -x * s + y * c
    return (u / rx) ** 2 + (v / ry) ** 2 <= 1


def poly(pts):
    im = Image.new('L', (N, N), 0)
    ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=255)
    return np.asarray(im) > 127


def cap(x0, y0, x1, y1, r):
    px, py = XX - x0, YY - y0
    dx, dy = x1 - x0, y1 - y0
    t = np.clip((px * dx + py * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return (px - t * dx) ** 2 + (py - t * dy) ** 2 <= r * r


def rect(x0, y0, x1, y1):
    return (XX >= x0) & (XX < x1) & (YY >= y0) & (YY < y1)


def path(points, r):
    m = np.zeros((N, N), bool)
    for a, b in zip(points, points[1:]):
        m |= cap(a[0], a[1], b[0], b[1], r)
    return m


def ring(cx, cy, r0, r1):
    d = np.hypot(XX - cx, YY - cy)
    return (d <= r1) & (d >= r0)


class Spr:
    def __init__(self):
        self.layers = []
        self.post = []

    def add(self, mask, col, mode='dome', alpha=1.0, depth=5.0, n=6, spread=0.62, sep=True, emit=False):
        self.layers.append(dict(m=mask, r=ramp(col, n, spread), mode=mode, a=alpha, depth=depth, sep=sep, emit=emit))
        return self

    def px(self, pts, col, a=1.0):
        self.post.append((pts, hexrgb(col) if isinstance(col, str) else col, a))
        return self

    def render(self, outline=True):
        rgb = np.zeros((N, N, 3), np.float32)
        al = np.zeros((N, N), np.float32)
        owner = -np.ones((N, N), int)
        for k, L in enumerate(self.layers):
            m = L['m']
            if not m.any():
                continue
            d = ndi.distance_transform_edt(m)
            if L['mode'] == 'flat':
                I = np.full((N, N), 0.55)
                I += 0.25 * (np.clip(fx.shift(d, -1, -1, False) - fx.shift(d, 1, 1, False), -1, 1))
            else:
                h = np.sqrt(np.clip(d / L['depth'], 0, 1)) * L['depth']
                gy, gx = np.gradient(ndi.gaussian_filter(h, 0.8))
                nz = np.stack([-gx, -gy, np.ones_like(h) * 1.1], -1)
                nz /= np.linalg.norm(nz, axis=-1, keepdims=True)
                I = np.clip(nz @ LIGHT, 0, 1)
                I = (I - 0.35) / 0.65
            n = len(L['r'])
            idx = np.clip(np.floor(I * (n - 1) + (BAY - 0.5) * 0.7 + 0.5), 0, n - 1).astype(int)
            col = np.stack(L['r'])[idx]
            a = L['a']
            rgb[m] = rgb[m] * (1 - a) + col[m] * a if a < 1 else col[m]
            al[m] = al[m] + a * (1 - al[m]) if a < 1 else 1
            if L['sep'] and k > 0:
                below = (owner >= 0) & ~m
                edge = m & (fx.shift(below, 1, 0, False) | fx.shift(below, 0, 1, False) |
                            fx.shift(below, -1, 0, False) | fx.shift(below, 0, -1, False))
                rgb[edge] *= 0.7
            owner[m] = k
        for pts, c, a in self.post:
            for x, y in pts:
                if 0 <= x < N and 0 <= y < N:
                    rgb[y, x] = rgb[y, x] * (1 - a) + c * a
                    al[y, x] = max(al[y, x], a)
        out = np.dstack([rgb, al])
        if outline:
            solid = out.copy()
            solid[..., 3] = (al > 0.05).astype(np.float32)
            o = fx.add_outline(solid, 0.85)
            ring_ = (o[..., 3] > 0.5) & (al <= 0.05)
            out[ring_] = o[ring_]
        return out


def sparkle(s, x, y, size=2, col='#ffffff'):
    pts = [(x, y)] + [(x + i, y) for i in range(-size, size + 1) if i] + [(x, y + i) for i in range(-size, size + 1) if i]
    s.px([(x, y)], col, 1.0)
    s.px([p for p in pts if p != (x, y)], col, 0.55)
    return s


def to_img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8), 'RGBA')
