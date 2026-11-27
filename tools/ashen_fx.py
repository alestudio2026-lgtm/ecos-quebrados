"""Filtros de mejora para Ashen Hollow: relieve, grano, facetas y brillo de gemas,
contornos limpios. Trabajan sobre arrays RGBA float 0..1."""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

OUTLINE = np.array([0.075, 0.06, 0.095])


def load(p):
    return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32) / 255


def save(a, p):
    a = np.clip(a, 0, 1)
    Image.fromarray((a * 255 + 0.5).astype(np.uint8), 'RGBA').save(p)


def lum(rgb):
    return rgb @ np.array([0.299, 0.587, 0.114], np.float32)


def satv(rgb):
    mx, mn = rgb.max(-1), rgb.min(-1)
    return np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0), mx


def noise(h, w, cell, seed, wrap=True):
    r = np.random.default_rng(seed)
    g = r.random((-(-h // cell), -(-w // cell)))
    up = np.kron(g, np.ones((cell, cell)))[:h, :w]
    return ndi.uniform_filter(up, size=cell, mode='wrap' if wrap else 'nearest') - 0.5


def shift(a, dy, dx, wrap):
    if wrap:
        return np.roll(a, (dy, dx), (0, 1))
    return ndi.shift(a, (dy, dx) + (0,) * (a.ndim - 2), order=0, mode='nearest')


def gem_mask(rgb, alpha, rel=0.24):
    s, v = satv(rgb)
    op = alpha > 0.5
    if op.sum() < 4:
        return np.zeros_like(op)
    ms, mv = np.median(s[op]), np.median(v[op])
    return op & (s > ms + rel) & (v > mv + 0.08) & (v > 0.5)


def facets(rgb, m, wrap, k_hi=0.38, k_lo=0.22):
    """Gemas talladas: borde superior-izquierdo claro, inferior-derecho oscuro."""
    up = shift(m, 1, 0, wrap)
    lf = shift(m, 0, 1, wrap)
    dn = shift(m, -1, 0, wrap)
    rt = shift(m, 0, -1, wrap)
    hi = m & (~up | ~lf)
    lo = m & (~dn | ~rt) & ~hi
    rgb[hi] = rgb[hi] + (1 - rgb[hi]) * k_hi
    rgb[lo] = rgb[lo] * (1 - k_lo)
    return rgb


def glow(rgb, m, alpha, wrap, strength=0.30, socket=False):
    if m.sum() == 0:
        return rgb
    col = rgb[m].mean(0)
    mode = 'wrap' if wrap else 'constant'
    d1 = ndi.binary_dilation(m, iterations=1, border_value=0) if not wrap else _dil_wrap(m, 1)
    d2 = ndi.binary_dilation(m, iterations=2, border_value=0) if not wrap else _dil_wrap(m, 2)
    r1 = d1 & ~m & (alpha > 0.5)
    r2 = d2 & ~d1 & (alpha > 0.5)
    if socket:
        rgb[r1] = rgb[r1] * 0.62
        rgb[r2] = rgb[r2] * (1 - strength * 0.5) + col * strength * 0.5
    else:
        rgb[r1] = rgb[r1] * (1 - strength) + col * strength
        rgb[r2] = rgb[r2] * (1 - strength * 0.45) + col * strength * 0.45
    return rgb


def _dil_wrap(m, it):
    out = m.copy()
    for _ in range(it):
        o = out.copy()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            o |= np.roll(out, (dy, dx), (0, 1))
        out = o
    return out


def emboss(rgb, alpha, wrap, k=0.9, sigma=0.7):
    L = lum(rgb)
    if not wrap:
        L = np.where(alpha > 0.5, L, ndi.grey_erosion(L, size=3))
    H = ndi.gaussian_filter(L, sigma, mode='wrap' if wrap else 'nearest')
    sh = shift(H, -1, -1, wrap) - shift(H, 1, 1, wrap)
    sh = np.clip(sh, -0.22, 0.22)
    return rgb * (1 + k * sh)[..., None]


def clarity(rgb, wrap, amt=0.35):
    b = ndi.gaussian_filter(rgb, (1.1, 1.1, 0), mode='wrap' if wrap else 'nearest')
    return rgb + amt * (rgb - b)


def tint_shadows(rgb, gray):
    if gray:
        return rgb
    L = lum(rgb)[..., None]
    t = (1 - L) ** 2
    return rgb + t * np.array([0.012, -0.012, 0.03]) - 0.025 * t


def block(a, name, seed):
    a = a.copy()
    rgb, al = a[..., :3], a[..., 3]
    h, w = al.shape
    cut = (al < 0.5).any()
    wrap = not cut
    s, _ = satv(rgb)
    gray = np.median(s[al > 0.5]) < 0.07 if (al > 0.5).any() else True
    gm = gem_mask(rgb, al)
    if gm.sum() > 0.35 * (al > 0.5).sum():
        gm[:] = False
    gm_rgb = rgb.copy()
    if not cut:
        rgb = units(rgb, al, seed, name)
        rgb = details(rgb, name, seed)
    rgb = emboss(rgb, al, wrap, k=1.7)
    n = 0.6 * noise(h, w, 2, seed, wrap) + 0.4 * noise(h, w, 4, seed + 7, wrap)
    rgb = rgb * (1 + 0.24 * n * (~gm))[..., None]
    rgb = clarity(rgb, wrap, 0.45)
    rgb[gm] = gm_rgb[gm]
    rgb = facets(rgb, gm, wrap)
    rgb = glow(rgb, gm, al, wrap, strength=0.28, socket='_ore' in name)
    rgb = tint_shadows(rgb, gray)
    if cut:
        op = al > 0.5
        edge = op & ndi.binary_dilation(~op, iterations=1)
        rgb[edge] = rgb[edge] * 0.74
    a[..., :3] = np.clip(rgb, 0, 1)
    return a


STONY = ('stone', 'brick', 'cobble', 'deepslate', 'blackstone', 'tuff', 'basalt', 'andesite',
         'diorite', 'granite', 'sandstone', 'end_stone', 'purpur', 'prismarine', 'netherrack',
         'obsidian', 'calcite', 'dripstone', 'mud_bricks', 'quartz', 'bedrock')


def units(rgb, al, seed, name):
    """Cada ladrillo/tabla/piedra (region separada por juntas oscuras) recibe su propio tono
    y un leve degradado, para que no se vea plano."""
    L = lum(rgb)
    loc = ndi.uniform_filter(L, 5, mode='wrap')
    groove = L < loc - 0.05
    lab, n = ndi.label(~groove)
    if n < 2 or n > 80:
        return rgb
    r = np.random.default_rng(seed + 11)
    f = np.ones_like(L)
    yy, xx = np.mgrid[0:L.shape[0], 0:L.shape[1]]
    for i in range(1, n + 1):
        m = lab == i
        if m.sum() < 6:
            continue
        k = 1 + r.uniform(-0.10, 0.10)
        ys, xs = yy[m], xx[m]
        t = ((xs - xs.min()) + (ys - ys.min())) / max(1, (np.ptp(xs) + np.ptp(ys)))
        f[m] = k * (1.06 - 0.12 * t)
    rgb = rgb * f[..., None]
    rgb[groove] *= 0.8
    return rgb


def details(rgb, name, seed):
    r = np.random.default_rng(seed + 23)
    h, w = rgb.shape[:2]
    L = lum(rgb)
    if any(k in name for k in STONY) and 'smooth' not in name and 'polished' not in name:
        for _ in range(r.integers(1, 4)):
            x, y = r.integers(0, w), r.integers(0, h)
            for _ in range(r.integers(4, 9)):
                rgb[y % h, x % w] *= 0.55
                rgb[(y + 1) % h, x % w] = rgb[(y + 1) % h, x % w] * 1.12
                x += r.choice([-1, 0, 1, 1]); y += r.choice([0, 1, 1])
        if 'mossy' in name:
            moss = noise(h, w, 3, seed + 5) > 0.18
            rgb[moss] = rgb[moss] * 0.55 + np.array([0.22, 0.30, 0.16]) * 0.45
    elif name.endswith('_planks'):
        for _ in range(8):
            x, y = r.integers(0, w), r.integers(0, h)
            ln = r.integers(4, 10)
            for i in range(ln):
                rgb[y % h, (x + i) % w] *= 0.9
    elif (name.endswith('_log') or name.endswith('_stem')) and 'stripped' not in name:
        for _ in range(7):
            x, y = r.integers(0, w), r.integers(0, h)
            for i in range(r.integers(4, 12)):
                rgb[(y + i) % h, x] *= 0.68
                rgb[(y + i) % h, (x + 1) % w] *= 1.1
                if r.random() < 0.25:
                    x = (x + r.choice([-1, 1])) % w
    elif name.endswith('_wool'):
        yy, xx = np.mgrid[0:h, 0:w]
        knit = (((xx // 2) + (yy // 2)) % 2) * 2 - 1
        v = ((xx + yy // 2) % 4 == 0)
        rgb = rgb * (1 + 0.05 * knit + -0.06 * v)[..., None]
    elif name.endswith('_terracotta') and 'glazed' not in name or name in ('dirt', 'coarse_dirt', 'mud', 'packed_mud', 'clay', 'rooted_dirt', 'farmland', 'soul_soil'):
        for _ in range(14):
            x, y = r.integers(0, w), r.integers(0, h)
            c = 0.7 if r.random() < 0.6 else 1.25
            rgb[y, x] *= c
    return rgb


def clean_mask(al, min_size=4):
    op = al >= 0.5
    lab, n = ndi.label(op, structure=np.ones((3, 3)))
    if n:
        sizes = ndi.sum(op, lab, range(1, n + 1))
        for i, sz in enumerate(sizes, 1):
            if sz < min_size:
                op[lab == i] = False
    return op


def item(a, seed=0, outline=True, sat=1.1):
    a = a.copy()
    op = clean_mask(a[..., 3])
    rgb = a[..., :3].copy()
    # quitar pixeles sueltos casi blancos y poco saturados del borde (restos de antialias)
    s, v = satv(rgb)
    border = op & ndi.binary_dilation(~op)
    stray = border & (s < 0.12) & (v > 0.78)
    op &= ~stray
    al = op.astype(np.float32)
    gm = gem_mask(rgb, al, rel=0.2)
    if gm.sum() > 0.4 * op.sum():
        gm[:] = False
    keep = rgb.copy()
    # volumen: cupula a partir de la distancia al borde
    d = ndi.distance_transform_edt(op)
    Hd = np.sqrt(np.clip(d / 5.0, 0, 1))
    shd = np.clip(shift(Hd, -1, -1, False) - shift(Hd, 1, 1, False), -0.5, 0.5)
    rgb = rgb * (1 + 0.5 * shd)[..., None]
    rgb = emboss(rgb, al, False, k=1.0)
    rgb = clarity(rgb, False, 0.35)
    rim = op & ~(shift(op, 1, 0, False) & shift(op, 0, 1, False))
    rgb[rim] = rgb[rim] + (1 - rgb[rim]) * 0.22
    rgb[gm] = keep[gm]
    rgb = facets(rgb, gm, False, 0.42, 0.25)
    rgb = glow(rgb, gm, al, False, 0.25)
    # saturacion
    L = lum(rgb)[..., None]
    rgb = L + (rgb - L) * sat
    # brillo puntual en la gema mas grande
    lab, n = ndi.label(gm)
    if n:
        sizes = ndi.sum(gm, lab, range(1, n + 1))
        for i in np.argsort(sizes)[::-1][:2]:
            if sizes[i] < 6:
                continue
            ys, xs = np.nonzero(lab == i + 1)
            j = np.argmin(xs + ys)
            y, x = ys[j] + 1, xs[j] + 1
            if 0 <= y < op.shape[0] and 0 <= x < op.shape[1] and gm[y, x]:
                rgb[y, x] = [1, 1, 0.97]
    a[..., :3] = np.clip(rgb, 0, 1)
    a[..., 3] = al
    if outline:
        a = add_outline(a)
    return a


def add_outline(a, inner_dark=0.82):
    op = a[..., 3] > 0.5
    ring = ndi.binary_dilation(op) & ~op
    rgb = a[..., :3]
    # color del contorno: el vecino oscurecido hacia un violeta casi negro
    nb = ndi.grey_dilation(np.where(op[..., None], rgb, 0), size=(3, 3, 1))
    oc = nb * 0.28 + OUTLINE * 0.72
    rgb[ring] = oc[ring]
    a[..., 3] = np.where(ring, 1.0, a[..., 3])
    # sombra interna abajo-derecha
    inner = op & ~shift(op, -1, -1, False)
    rgb[inner] = rgb[inner] * inner_dark
    return a


def entity(a, seed):
    a = a.copy()
    rgb, al = a[..., :3], a[..., 3]
    gm = gem_mask(rgb, al, rel=0.3)
    if gm.sum() > 0.2 * (al > 0.5).sum():
        gm[:] = False
    keep = rgb.copy()
    rgb = emboss(rgb, al, False, k=0.7, sigma=1.2)
    h, w = al.shape
    n = 0.6 * noise(h, w, 2, seed, False) + 0.4 * noise(h, w, 6, seed + 3, False)
    rgb = rgb * (1 + 0.12 * n)[..., None]
    rgb = clarity(rgb, False, 0.25)
    rgb[gm] = keep[gm]
    rgb = facets(rgb, gm, False)
    rgb = glow(rgb, gm, al, False, 0.3)
    rgb = tint_shadows(rgb, False)
    a[..., :3] = np.clip(rgb, 0, 1)
    return a
