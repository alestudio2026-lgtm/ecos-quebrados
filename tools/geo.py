"""Constructor de modelos GeckoLib (.geo.json), animaciones y texturas de entidades."""
import json, os, random
from tex import Tex, hexc, shade

class Cube:
    def __init__(self, origin, size, color, decor=None, inflate=0, mirror=False):
        self.origin, self.size, self.color, self.decor = origin, size, color, decor
        self.inflate, self.mirror = inflate, mirror
        self.uv = None

class Bone:
    def __init__(self, name, pivot, parent=None, rotation=None):
        self.name, self.pivot, self.parent, self.rotation = name, pivot, parent, rotation
        self.cubes = []

    def cube(self, origin, size, color, decor=None, inflate=0):
        self.cubes.append(Cube(origin, size, color, decor, inflate))
        return self

class Model:
    def __init__(self, ident, tw=64, th=64):
        self.ident, self.tw, self.th = ident, tw, th
        self.bones = []

    def bone(self, name, pivot, parent=None, rotation=None):
        b = Bone(name, pivot, parent, rotation)
        self.bones.append(b)
        return b

    def pack(self):
        """Empaquetado en estanteria de las regiones de box-UV."""
        cubes = [c for b in self.bones for c in b.cubes]
        order = sorted(cubes, key=lambda c: -(c.size[2] + c.size[1]))
        x = y = shelf_h = 0
        for c in order:
            w, h, d = [int(round(v)) for v in c.size]
            rw, rh = 2 * (d + w), d + h
            if x + rw > self.tw:
                x = 0; y += shelf_h; shelf_h = 0
            c.uv = (x, y)
            x += rw
            shelf_h = max(shelf_h, rh)
        if y + shelf_h > self.th:
            raise ValueError(f'{self.ident}: textura demasiado pequena ({y + shelf_h} > {self.th})')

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
                    jb['cubes'].append(jc)
            bones.append(jb)
        return {'format_version': '1.12.0', 'minecraft:geometry': [{
            'description': {'identifier': f'geometry.{self.ident}', 'texture_width': self.tw, 'texture_height': self.th,
                            'visible_bounds_width': 3, 'visible_bounds_height': 3, 'visible_bounds_offset': [0, 1, 0]},
            'bones': bones}]}

    def texture(self, seed=0, glow=None):
        """Pinta cada cubo con su color: caras superiores mas claras, inferiores oscuras, ruido suave."""
        t = Tex(self.tw, self.th)
        g = Tex(self.tw, self.th) if glow is not None else None
        r = random.Random(seed)
        for b in self.bones:
            for c in b.cubes:
                u, v = c.uv
                w, h, d = [int(round(x)) for x in c.size]
                base = hexc(c.color) if isinstance(c.color, str) else c.color
                faces = {
                    'up': (u + d, v, w, d, 1.15), 'down': (u + d + w, v, w, d, 0.7),
                    'east': (u, v + d, d, h, 0.85), 'north': (u + d, v + d, w, h, 1.0),
                    'west': (u + d + w, v + d, d, h, 0.85), 'south': (u + 2 * d + w, v + d, w, h, 0.92)}
                for fname, (fx, fy, fw, fh, f) in faces.items():
                    for yy in range(fh):
                        for xx in range(fw):
                            k = f * (1.0 + (r.random() - 0.5) * 0.12)
                            if fname not in ('up', 'down'):
                                k *= 1.06 - 0.12 * (yy / max(1, fh - 1))
                            t.set(fx + xx, fy + yy, shade(base, k))
                    if c.decor:
                        c.decor(t, fname, fx, fy, fw, fh, g)
        return t, g

def save_model(model, anims, tex, A, name, glow=None):
    os.makedirs(f'{A}/geo/entity', exist_ok=True)
    os.makedirs(f'{A}/animations/entity', exist_ok=True)
    with open(f'{A}/geo/entity/{name}.geo.json', 'w') as f:
        json.dump(model.to_json(), f, indent=1)
    with open(f'{A}/animations/entity/{name}.animation.json', 'w') as f:
        json.dump({'format_version': '1.8.0', 'animations': anims}, f, indent=1)
    t, g = model.texture(seed=sum(map(ord, name)), glow=glow)
    t.save(f'{A}/textures/entity/{name}.png')
    if g is not None:
        g.save(f'{A}/textures/entity/{name}_glowmask.png')

def kf(*pairs):
    """kf(0,[x,y,z], 0.5,[...]) -> {'0.0': [...], ...}"""
    out = {}
    for i in range(0, len(pairs), 2):
        out[f'{float(pairs[i]):.2f}'] = pairs[i + 1]
    return out

def anim(length, bones, loop=True):
    a = {'animation_length': length, 'bones': bones}
    if loop is True:
        a['loop'] = True
    elif loop == 'hold':
        a['loop'] = 'hold_on_last_frame'
    return a

# ------------------------------------------------------------------ decoradores

def eyes(color, positions, glowc=None):
    def deco(t, face, fx, fy, fw, fh, g):
        if face != 'north':
            return
        for (ex, ey) in positions:
            if 0 <= ex < fw and 0 <= ey < fh:
                t.set(fx + ex, fy + ey, hexc(color))
                if g is not None and glowc:
                    g.set(fx + ex, fy + ey, hexc(glowc))
    return deco

def speckle(color, chance, seed, glow=False):
    rr = random.Random(seed)
    def deco(t, face, fx, fy, fw, fh, g):
        for yy in range(fh):
            for xx in range(fw):
                if rr.random() < chance:
                    t.set(fx + xx, fy + yy, hexc(color))
                    if glow and g is not None:
                        g.set(fx + xx, fy + yy, hexc(color))
    return deco

def all_glow(color):
    def deco(t, face, fx, fy, fw, fh, g):
        for yy in range(fh):
            for xx in range(fw):
                c = shade(hexc(color), 1.25 if (xx + yy) % 3 == 0 else 1.0)
                t.set(fx + xx, fy + yy, c)
                if g is not None:
                    g.set(fx + xx, fy + yy, c)
    return deco

def combine(*ds):
    def deco(*a):
        for d in ds:
            d(*a)
    return deco
