"""Escritor minimo de NBT (gzip) para plantillas de estructuras de Minecraft 1.21.1."""
import gzip, struct

class Int(int): pass
class Byte(int): pass
class Double(float): pass
class IntList(list): pass
class DoubleList(list): pass

def _str(s):
    b = s.encode('utf-8')
    return struct.pack('>H', len(b)) + b

def _tag_id(v):
    if isinstance(v, Byte): return 1
    if isinstance(v, bool): return 1
    if isinstance(v, Int) or isinstance(v, int): return 3
    if isinstance(v, Double) or isinstance(v, float): return 6
    if isinstance(v, str): return 8
    if isinstance(v, (IntList, DoubleList, list)): return 9
    if isinstance(v, dict): return 10
    raise TypeError(type(v))

def _payload(v):
    t = _tag_id(v)
    if t == 1: return struct.pack('>b', int(v))
    if t == 3: return struct.pack('>i', int(v))
    if t == 6: return struct.pack('>d', float(v))
    if t == 8: return _str(v)
    if t == 9:
        if isinstance(v, IntList): et = 3
        elif isinstance(v, DoubleList): et = 6
        elif len(v) == 0: et = 0
        else: et = _tag_id(v[0])
        out = struct.pack('>bi', et, len(v))
        for e in v:
            out += _payload(Int(e) if et == 3 else (Double(e) if et == 6 else e))
        return out
    if t == 10:
        out = b''
        for k, e in v.items():
            out += struct.pack('>b', _tag_id(e)) + _str(k) + _payload(e)
        return out + b'\x00'

def write(path, root):
    data = struct.pack('>b', 10) + _str('') + _payload(root)
    with gzip.open(path, 'wb') as f:
        f.write(data)

class Structure:
    """Constructor de plantillas: set(x,y,z,'minecraft:stone',{props}), entidades y cofres."""
    def __init__(self, sx, sy, sz):
        self.size = (sx, sy, sz)
        self.blocks = {}
        self.entities = []

    def set(self, x, y, z, name, props=None, nbt=None):
        if 0 <= x < self.size[0] and 0 <= y < self.size[1] and 0 <= z < self.size[2]:
            self.blocks[(x, y, z)] = (name, tuple(sorted((props or {}).items())), nbt)

    def fill(self, x0, y0, z0, x1, y1, z1, name, props=None):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self.set(x, y, z, name, props)

    def entity(self, x, y, z, eid, extra=None):
        nbt = {'id': eid, 'PersistenceRequired': Byte(1)}
        nbt.update(extra or {})
        self.entities.append({'pos': DoubleList([x + 0.5, y, z + 0.5]), 'blockPos': IntList([x, y, z]), 'nbt': nbt})

    def save(self, path):
        palette, index = [], {}
        blocks = []
        for (x, y, z), (name, props, nbt) in sorted(self.blocks.items()):
            key = (name, props)
            if key not in index:
                index[key] = len(palette)
                e = {'Name': name}
                if props: e['Properties'] = {k: str(v) for k, v in props}
                palette.append(e)
            b = {'pos': IntList([x, y, z]), 'state': Int(index[key])}
            if nbt: b['nbt'] = nbt
            blocks.append(b)
        write(path, {'DataVersion': Int(3955), 'size': IntList(list(self.size)), 'palette': palette,
                     'blocks': blocks, 'entities': self.entities})
