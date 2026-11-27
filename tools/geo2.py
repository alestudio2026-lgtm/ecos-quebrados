"""Constructor de modelos GeckoLib v2 con materiales estilizados (tela con pliegues, placas, pelaje,
cristal, cuero) y caras expresivas. Inspirado en el estilo "Blockbench artistico" de alto detalle."""
import json, os, random
from tex import Tex, hexc, shade
from px import ramp

A = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources', 'assets', 'ecosquebrados')

# ------------------------------------------------------------------ materiales
class Mat:
    def __init__(self, style, base, accent=None, glow=False, ragged=False, seed=0, face=None, trim=None):
        self.style, self.base, self.accent, self.glow = style, base, accent, glow
        self.ragged, self.seed, self.face, self.trim = ragged, seed, face, trim

def cloth(c, **k): return Mat('cloth', c, **k)
def plate(c, **k): return Mat('plate', c, **k)
def fur(c, **k): return Mat('fur', c, **k)
def stone(c, **k): return Mat('stone', c, **k)
def skin(c, **k): return Mat('skin', c, **k)
def crystal(c, **k): return Mat('crystal', c, glow=True, **k)
def leather(c, **k): return Mat('leather', c, **k)
def bone(c, **k): return Mat('bone', c, **k)
def flat(c, **k): return Mat('flat', c, **k)
def glowing(c, **k): return Mat('flat', c, glow=True, **k)
def void(c='#08060c', **k): return Mat('void', c, **k)

class Face:
    """Decoracion de la cara frontal (north) de un cubo."""
    def __init__(self, kind, color='#ffffff', eyes=((0, 0), (0, 0)), size=(1, 1), glow=True, blush=None, mouth=None, highlight=True):
        self.kind, self.color, self.eyes, self.size, self.glow = kind, color, eyes, size, glow
        self.blush, self.mouth, self.highlight = blush, mouth, highlight

# ------------------------------------------------------------------ modelo
class Cube:
    def __init__(self, origin, size, mat, inflate=0, pivot=None, rotation=None):
        self.origin, self.size, self.mat, self.inflate = origin, size, mat, inflate
        self.pivot, self.rotation, self.uv = pivot, rotation, None

class Bone:
    def __init__(self, name, pivot, parent=None, rotation=None):
        self.name, self.pivot, self.parent, self.rotation = name, pivot, parent, rotation
        self.cubes = []

    def cube(self, origin, size, mat, inflate=0, pivot=None, rotation=None):
        self.cubes.append(Cube(origin, [int(s) for s in size], mat, inflate, pivot, rotation))
        return self

class Model:
    def __init__(self, ident, tw=128, th=128):
        self.ident, self.tw, self.th = ident, tw, th
        self.bones = []
        self._names = set()

    def bone(self, name, pivot, parent=None, rotation=None):
        assert name not in self._names, name
        self._names.add(name)
        b = Bone(name, pivot, parent, rotation)
        self.bones.append(b)
        return b

    def pack(self):
        cubes = [c for b in self.bones for c in b.cubes]
        order = sorted(cubes, key=lambda c: (-(c.size[2] + c.size[1]), -c.size[0]))
        x = y = sh = 0
        for c in order:
            w, h, d = c.size
            rw, rh = 2 * (d + w), d + h
            if x + rw > self.tw:
                x = 0; y += sh; sh = 0
            c.uv = (x, y)
            x += rw
            sh = max(sh, rh)
        while y + sh > self.th:
            self.th *= 2
            return self.pack()

    def to_json(self):
        self.pack()
        bones = []
        for b in self.bones:
            jb = {'name': b.name, 'pivot': b.pivot}
            if b.parent: jb['parent'] = b.parent
            if b.rotation: jb['rotation'] = b.rotation
            if b.cubes:
                jb['cubes'] = []
                for c in b.cubes:
                    jc = {'origin': c.origin, 'size': c.size, 'uv': list(c.uv)}
                    if c.inflate: jc['inflate'] = c.inflate
                    if c.rotation:
                        jc['pivot'] = c.pivot or c.origin
                        jc['rotation'] = c.rotation
                    jb['cubes'].append(jc)
            bones.append(jb)
        return {'format_version': '1.12.0', 'minecraft:geometry': [{
            'description': {'identifier': f'geometry.{self.ident}', 'texture_width': self.tw, 'texture_height': self.th,
                            'visible_bounds_width': 6, 'visible_bounds_height': 6, 'visible_bounds_offset': [0, 2, 0]},
            'bones': bones}]}

    # -------------------------------------------------------------- pintura
    def paint(self):
        t = Tex(self.tw, self.th)
        g = Tex(self.tw, self.th)
        used_glow = False
        for b in self.bones:
            for ci, c in enumerate(b.cubes):
                u, v = c.uv
                w, h, d = c.size
                m = c.mat
                r = random.Random(m.seed + ci * 31 + sum(map(ord, b.name)))
                P = ramp(m.base, 5, spread=0.55)
                faces = {'up': (u + d, v, w, d), 'down': (u + d + w, v, w, d), 'east': (u, v + d, d, h),
                         'north': (u + d, v + d, w, h), 'west': (u + d + w, v + d, d, h), 'south': (u + 2 * d + w, v + d, w, h)}
                for fname, (fx, fy, fw, fh) in faces.items():
                    vertical = fname not in ('up', 'down')
                    for yy in range(fh):
                        for xx in range(fw):
                            col = style_pixel(m, P, fname, xx, yy, fw, fh, r)
                            if col is None:
                                continue
                            if vertical and m.ragged and yy >= fh - 2:
                                if r.random() < (0.45 if yy == fh - 1 else 0.15):
                                    continue
                            t.set(fx + xx, fy + yy, col)
                            if m.glow:
                                g.set(fx + xx, fy + yy, col); used_glow = True
                    if fname == 'north' and m.face:
                        if draw_face(t, g, m.face, fx, fy, fw, fh):
                            used_glow = True
                    if m.trim and vertical:
                        tc = ramp(m.trim, 3)
                        for xx in range(fw):
                            t.set(fx + xx, fy, tc[2]);
                            if fh > 3: t.set(fx + xx, fy + fh - 1, tc[0])
        return t, (g if used_glow else None)


def _cell(seed, face, cx, cy):
    return random.Random(seed * 1000003 + sum(map(ord, face)) * 9176 + cx * 131 + cy * 7919).random()


def style_pixel(m, P, face, x, y, w, h, r):
    s = m.style
    top = face == 'up'
    bot = face == 'down'
    if s == 'flat':
        c = P[2]
        if top: c = P[3]
        if bot: c = P[1]
        return c
    if s == 'void':
        return hexc(m.base)
    if s == 'cloth':
        if top: return P[3] if r.random() > 0.2 else P[2]
        if bot: return P[1]
        fold = (x + (m.seed % 3)) % 4
        c = [P[2], P[3], P[2], P[1]][fold]
        if r.random() < 0.1: c = P[max(0, [2, 3, 2, 1][fold] - 1)]
        if y == 0: c = P[3]
        if h > 6 and y > h * 0.7 and fold == 3: c = P[0]
        return c
    if s == 'plate':
        if top: return P[4] if (x + y) % 5 == 0 else P[3]
        if bot: return P[0]
        band = 5 if h >= 10 else (4 if h > 5 else max(2, h))
        ly = y % band
        c = P[2] if r.random() > 0.12 else P[3]
        if ly == 0: c = P[3] if x % 5 else P[4]
        elif ly == band - 1: c = P[1]
        if w >= 6 and x == w // 2 and ly not in (0,): c = shade(c, 0.88)
        if x == 0: c = shade(c, 1.12)
        if x == w - 1: c = shade(c, 0.8)
        if ly == 1 and (x == 1 or x == w - 2) and w > 4 and r.random() < 0.6:
            return hexc(m.accent) if m.accent else P[4]
        return c
    if s == 'stone':
        k = _cell(m.seed, face, x // max(3, w // 5), y // max(2, h // 8))
        c = P[2]
        if k < 0.22: c = P[1]
        elif k > 0.8: c = P[3]
        if (x + 2 * y) % 11 == 0 and k < 0.5: c = P[0]
        if y == 0 and not (top or bot): c = P[3]
        if top: c = P[3] if k > 0.35 else P[2]
        if bot: c = P[1]
        return c
    if s == 'fur':
        if top: return P[3] if r.random() > 0.3 else P[4]
        if bot: return P[1]
        k = _cell(m.seed, face, x, y // 2)
        c = P[2]
        if k < 0.2: c = P[1]
        elif k > 0.78: c = P[3]
        if (x * 7 + y * 3) % 17 == 0: c = P[4]
        if y == h - 1: c = P[1]
        return c
    if s == 'skin':
        c = P[2] if r.random() > 0.15 else P[1]
        if top: c = P[3]
        if bot: c = P[1]
        return c
    if s == 'crystal':
        band = ((x + y) // 2) % 3
        c = [P[2], P[3], P[1]][band]
        if x == 0 or y == 0: c = P[4]
        if x == w - 1: c = P[1]
        if top: c = P[4] if (x + y) % 3 else P[3]
        return c
    if s == 'leather':
        c = P[2] if (x + y) % 3 else P[1]
        if y == 0 and not top: c = P[3]
        if not top and not bot and w >= 4 and abs(x - w // 2) <= 1 and h >= 2:
            ac = ramp(m.accent or '#c9ced8', 3)
            c = ac[2] if x == w // 2 else ac[1]
        return c
    if s == 'bone':
        c = P[3] if r.random() > 0.2 else P[2]
        if top: c = P[4]
        if bot or y == h - 1: c = P[1]
        if (x + y * 2) % 7 == 0: c = P[2]
        return c
    return P[2]


def draw_face(t, g, f, fx, fy, fw, fh):
    glowed = False
    col = hexc(f.color)
    ew, eh = f.size
    if f.kind == 'hood':
        # interior oscuro de la capucha
        for yy in range(1, fh):
            for xx in range(1, fw - 1):
                t.set(fx + xx, fy + yy, hexc('#07050a') if yy > 1 else hexc('#16121c'))
    for (ex, ey) in f.eyes:
        for dy in range(eh):
            for dx in range(ew):
                if f.kind == 'cute':
                    c = hexc('#120f18')
                    if f.highlight and dx == 0 and dy == 0: c = hexc('#ffffff')
                    elif dy == eh - 1 and eh > 1: c = hexc(f.color)
                    t.set(fx + ex + dx, fy + ey + dy, c)
                else:
                    t.set(fx + ex + dx, fy + ey + dy, col)
                    if f.highlight and dx == 0 and dy == 0 and ew > 1:
                        t.set(fx + ex + dx, fy + ey + dy, shade(col, 1.4))
                    if f.glow:
                        g.set(fx + ex + dx, fy + ey + dy, col); glowed = True
        if f.blush:
            bc = hexc(f.blush)
            t.set(fx + ex - 1 + (0 if ex < fw // 2 else ew + 1), fy + ey + eh, bc)
    if f.mouth:
        mx, my, mw, mcol = f.mouth
        for dx in range(mw):
            t.set(fx + mx + dx, fy + my, hexc(mcol))
    return glowed


# ------------------------------------------------------------------ animacion
def kf(*pairs):
    out = {}
    for i in range(0, len(pairs), 2):
        out[f'{float(pairs[i]):.2f}'] = pairs[i + 1]
    return out

def swing(bone, length, axis_amp, phase=0.0, axis=0, offset=0.0):
    """Oscilacion sinusoidal simple en un eje, devuelve {'rotation': ...}."""
    pts = []
    import math
    n = 8
    for i in range(n + 1):
        tt = length * i / n
        val = offset + axis_amp * math.sin(2 * math.pi * (i / n) + phase)
        rot = [0, 0, 0]
        rot[axis] = round(val, 2)
        pts += [tt, rot]
    return {'rotation': kf(*pts)}

def anim(length, bones, loop=True):
    a = {'animation_length': length, 'bones': bones}
    if loop: a['loop'] = True
    return a

def save(model, anims):
    os.makedirs(f'{A}/geo/entity', exist_ok=True)
    os.makedirs(f'{A}/animations/entity', exist_ok=True)
    os.makedirs(f'{A}/textures/entity', exist_ok=True)
    j = model.to_json()
    t, g = model.paint()
    with open(f'{A}/geo/entity/{model.ident}.geo.json', 'w') as f:
        json.dump(j, f, indent=1)
    with open(f'{A}/animations/entity/{model.ident}.animation.json', 'w') as f:
        json.dump({'format_version': '1.8.0', 'animations': anims}, f, indent=1)
    t.save(f'{A}/textures/entity/{model.ident}.png')
    gm = f'{A}/textures/entity/{model.ident}_glowmask.png'
    if g is not None:
        g.save(gm)
    elif os.path.exists(gm):
        os.remove(gm)
    return g is not None
