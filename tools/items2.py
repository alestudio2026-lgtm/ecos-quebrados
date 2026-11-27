"""Sprites de objetos detallados (estilo vanilla): herramientas geometricas, armaduras,
materiales y comida con contorno exterior y sombreado de 4-5 tonos."""
import math, random
from tex import Tex, hexc, shade
from px import ramp, draw, metal, WOOD_HANDLE, pal_join

S2 = math.sqrt(2)

def _geom(fn):
    """fn(along, perp) -> char o None. Eje: mango desde abajo-izq (1,15) hacia arriba-der."""
    rows = []
    for y in range(16):
        row = ''
        for x in range(16):
            px, py = x + 0.5, y + 0.5
            dx, dy = px - 1.0, py - 15.0
            along = (dx - dy) / S2
            perp = (dx + dy) / S2  # >0 abajo-derecha (sombra), <0 arriba-izquierda (luz)
            row += fn(along, perp, x, y) or '.'
        rows.append(row)
    return rows

def handle_char(along, perp):
    if abs(perp) <= 0.72:
        return 'c' if perp < -0.1 else ('b' if perp < 0.35 else 'a')
    return None

def tool(kind, pal, handle=None, accent=None):
    handle = handle or WOOD_HANDLE
    def fn(a, p, x, y):
        if kind == 'sword':
            if 6.0 <= a <= 19.0:
                w = 1.25 if a < 16.5 else 1.25 - (a - 16.5) * 0.55
                if abs(p) <= w:
                    if p < -0.55: return 'w' if a > 7 else '4'
                    if p < 0.1: return '4' if (int(a * 1.3) % 5) else '3'
                    if p < 0.6: return '3'
                    return '2'
            if 4.7 <= a < 6.0 and abs(p) <= 3.3:
                return 'g' if abs(p) < 0.8 else ('G' if p < 0 else 'h')
            if 1.0 <= a < 4.7:
                return handle_char(a, p)
            if 0.0 <= a < 1.0 and abs(p) <= 1.0:
                return 'g'
            return None
        if kind == 'pickaxe':
            cx, cy = 4.2, 11.8
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            r = math.hypot(dx, dy)
            ang = math.degrees(math.atan2(dy, dx))
            if 7.4 <= r <= 9.3 and -98 <= ang <= 8:
                edge = min(ang + 98, 8 - ang)
                if edge < 7: return '2'
                if r > 8.7: return 'w' if -62 < ang < -28 else '4'
                if r > 8.0: return '3'
                return '2'
            if 0.5 <= a <= 13.4:
                return handle_char(a, p)
            return None
        if kind == 'axe':
            if 9.2 <= a <= 14.6 and -4.8 <= p <= -0.6:
                if p < -4.0: return 'w' if 10 < a < 14 else '4'
                if p < -2.8: return '4'
                if p < -1.6: return '3'
                return '2'
            if 13.0 <= a <= 14.6 and -0.6 < p <= 1.4:
                return '2'
            if 0.5 <= a <= 14.0:
                return handle_char(a, p)
            return None
        if kind == 'shovel':
            ca = 13.6
            if 11.0 <= a <= 17.2:
                w = 2.3 if a < 16.0 else 2.3 - (a - 16.0) * 1.6
                if abs(p) <= w:
                    if p < -1.2: return 'w' if a > 12 else '4'
                    if p < 0.0: return '4'
                    if p < 1.2: return '3'
                    return '2'
            if 10.0 <= a < 11.0 and abs(p) <= 1.0:
                return '2'
            if 0.5 <= a < 10.0:
                return handle_char(a, p)
            return None
        if kind == 'hoe':
            if 12.0 <= a <= 14.4 and -4.6 <= p <= 0.8:
                if p < -3.7: return '2'
                if a > 13.6: return 'w' if p < -1 else '4'
                if a > 12.8: return '3'
                return '2'
            if 0.5 <= a <= 13.6:
                return handle_char(a, p)
            return None
    rows = _geom(fn)
    m = metal(pal) if isinstance(pal, str) else pal
    acc = ramp(accent or '#6c5ae0', 3)
    p = pal_join(m, handle, {'g': acc[1], 'G': acc[2], 'h': acc[0]})
    return draw(rows, p)

def auto_tone(rows, pal):
    """Mascara 'X' -> tonos por vecinos (luz arriba-izq). Otros caracteres se dejan."""
    rows = [r.ljust(16, '.')[:16] for r in rows] + ['.' * 16] * (16 - len(rows))
    def f(x, y): return 0 <= x < 16 and 0 <= y < 16 and rows[y][x] not in '.'
    out = []
    for y in range(16):
        s = ''
        for x in range(16):
            ch = rows[y][x]
            if ch != 'X':
                s += ch; continue
            up, left, down, right = f(x, y - 1), f(x - 1, y), f(x, y + 1), f(x + 1, y)
            if not up and not left: s += 'w'
            elif not up or not left: s += '4'
            elif not down or not right: s += '2'
            elif not f(x + 1, y + 1): s += '2'
            else: s += '3'
        out.append(s)
    return draw(out, pal)

HELMET = ["", "", "",
          "....XXXXXXXX....",
          "...XXXXXXXXXX...",
          "..XXXXXXXXXXXX..",
          "..XXXAAAAAAXXX..",
          "..XXX......XXX..",
          "..XXX......XXX..",
          "..XX........XX.."]
CHEST = ["", "",
         "..XXXX....XXXX..",
         ".XXXXXX..XXXXXX.",
         ".XXXXXXXXXXXXXX.",
         ".XXXXXXAAXXXXXX.",
         ".XXX.XXAAXX.XXX.",
         ".XXX.XXXXXX.XXX.",
         ".XX..XXXXXX..XX.",
         ".....XXXXXX.....",
         ".....XXAAXX.....",
         ".....XXXXXX.....",
         ".....XXXXXX.....",
         ".....XXXXXX....."]
LEGS = ["", "",
        "....XXXXXXXX....",
        "....XAAAAAAX....",
        "....XXXXXXXX....",
        "....XXXXXXXX....",
        "....XXX..XXX....",
        "....XXX..XXX....",
        "....XXX..XXX....",
        "....XXX..XXX....",
        "....XXX..XXX....",
        "....XXX..XXX....",
        "....XXX..XXX....",
        "....XXX..XXX...."]
BOOTS = ["", "", "", "", "", "", "",
         "...XXX....XXX...",
         "...XXX....XXX...",
         "...XAX....XAX...",
         "...XXX....XXX...",
         "..XXXX....XXXX..",
         "..XXXX....XXXX.."]

def armor(piece, base, accent):
    rows = {'helmet': HELMET, 'chestplate': CHEST, 'leggings': LEGS, 'boots': BOOTS}[piece]
    a = ramp(accent, 3)
    return auto_tone(rows, pal_join(metal(base), {'A': a[1]}))

INGOT = ["", "", "", "", "",
         "....4wwwwwww4...",
         "...4www4444443..",
         "..3444444444433.",
         "..3333333333332.",
         "..2222222222221.",
         "...1111111111..."]
NUGGET = ["", "", "", "", "", "",
          "......4w4.......",
          ".....4ww43......",
          "....34443332....",
          ".....33322......",
          "......211......."]
RAW = ["", "", "",
       "......4w4.......",
       ".....4ww432.....",
       "...44w43332.....",
       "..4ww4433322....",
       "..44433w4332....",
       "..3433w44322....",
       "...3333332221...",
       "....32222211....",
       ".....2111.......", ]
SHARD = ["", "",
         "...........w4...",
         "..........w43...",
         ".........w432...",
         "........w4432...",
         ".......w4432....",
         "......w4432.....",
         ".....w4432......",
         "....44432.......",
         "...44332........",
         "...4332.........",
         "...332..........",
         "...22..........."]
GEM = ["", "", "",
       "......4ww4......",
       ".....4www44.....",
       "....44ww4433....",
       "....444w4333....",
       "....3444333 2...".replace(' ', '3'),
       ".....333332.....",
       "......3322......",
       ".......21.......", ]
SCRAP = ["", "", "",
         "....4w..........",
         "...4w43..44.....",
         "...4433.4w43....",
         "....333444322...",
         "...44w44333332..",
         "..4w44433322....",
         "..44433332221...",
         "...333.22211....",
         "....22....1.....", ]
ORB = ["", "", "",
       "......3443......",
       ".....34ww43.....",
       "....34ww4433....",
       "....3w44433 2...".replace(' ', '3'),
       "....344433322...",
       "....33333322....",
       ".....333222.....",
       "......2221......", ]
CORE = ["", "",
        "......4ww4......",
        "....44wwww44....",
        "...44ww44443....",
        "...4w4433333....",
        "..44443322233...",
        "..4433321122332.",
        "..3333212223322.",
        "...33322223322..",
        "...3333333332...",
        "....33333322....",
        "......2222......"]

def material(kind, base):
    rows = {'ingot': INGOT, 'nugget': NUGGET, 'raw': RAW, 'shard': SHARD, 'gem': GEM, 'scrap': SCRAP,
            'orb': ORB, 'core': CORE}[kind]
    return draw(rows, metal(base))

# ------------------------------------------------------------------ armas especiales
def staff(gem):
    def fn(a, p, x, y):
        if 12.0 <= a <= 16.5 and abs(p) <= 1.6 and (a - 14.2) ** 2 + p ** 2 <= 4.6:
            d = (a - 14.2) ** 2 + p ** 2
            return 'w' if d < 0.8 and p < 0 else ('4' if p < 0 else ('3' if d < 2.6 else '2'))
        if 10.8 <= a < 12.0 and abs(p) <= 2.2:
            return 'G' if p < 0 else 'g'
        if 0.4 <= a < 10.8:
            return handle_char(a, p)
        return None
    rows = _geom(fn)
    g = metal(gem)
    s = ramp('#b8bfcc', 3)
    return draw(rows, pal_join(g, {'a': '#2a1f2e', 'b': '#4a3550', 'c': '#6b5274', 'g': s[0], 'G': s[2]}))

def scythe(blade):
    def fn(a, p, x, y):
        cx, cy = 10.0, 9.8
        dx, dy = x + 0.5 - cx, y + 0.5 - cy
        r = math.hypot(dx, dy)
        ang = math.degrees(math.atan2(dy, dx))
        if 6.2 <= r <= 9.0 and -178 <= ang <= -92:
            if r > 8.3: return 'w' if ang > -150 else '4'
            if r > 7.2: return '3'
            return '2'
        if 0.4 <= a <= 13.0:
            return handle_char(a, p)
        return None
    rows = _geom(fn)
    return draw(rows, pal_join(metal(blade), {'a': '#1d1a1f', 'b': '#3a3440', 'c': '#5a5162'}))

def hammer(head):
    def fn(a, p, x, y):
        if 10.3 <= a <= 14.8 and abs(p) <= 3.6:
            if a > 14.0 or p < -2.8: return '4' if p < 0 else '3'
            if p > 2.8 or a < 11.0: return '2'
            return '3' if (int(a) + int(p)) % 3 else 'g'
        if 0.4 <= a < 10.3:
            return handle_char(a, p)
        return None
    rows = _geom(fn)
    acc = ramp('#c23b5a', 3)
    return draw(rows, pal_join(metal(head), WOOD_HANDLE, {'g': acc[1]}))

def dagger(blade):
    def fn(a, p, x, y):
        if 6.5 <= a <= 14.0:
            w = 1.1 if a < 12 else 1.1 - (a - 12) * 0.5
            if abs(p) <= w:
                return 'w' if p < -0.4 else ('4' if p < 0.3 else '2')
        if 5.4 <= a < 6.5 and abs(p) <= 2.4:
            return 'g'
        if 2.0 <= a < 5.4:
            return handle_char(a, p)
        if 1.2 <= a < 2.0 and abs(p) <= 1.0:
            return 'g'
        return None
    rows = _geom(fn)
    acc = ramp('#6c5ae0', 3)
    return draw(rows, pal_join(metal(blade), {'a': '#1d1a1f', 'b': '#3a3440', 'c': '#5a5162', 'g': acc[1]}))

def bow(string_col='#d8d2c4'):
    rows = ["",
            ".........aab....",
            "...........bc...",
            "............bc..",
            "...........s.bc.",
            "..........s...b.",
            ".........s....bc",
            "........s.....bc",
            ".......s......bc",
            "......s.......b.",
            ".....s.......bc.",
            "....s.......bc..",
            "...s.......bc...",
            "..aab....bbc....",
            "..ab..bbbc......",
            "................"]
    return draw(rows, {'a': '#3a3a44', 'b': '#8d96a6', 'c': '#c3cad6', 's': string_col}, outline_color='#1a1a20')

# ------------------------------------------------------------------ comida / misc
def food(name):
    F = {
        'ash_berries': (["", "", ".......s........", "......ss........", ".....s..s.......", "....RR...rR.....",
                         "...RwRR.RwRR....", "...RRRr.RRRr....", "....rr.RR.rr....", "......RwRR......",
                         "......RRRr......", ".......rr.......", ],
                        {'s': '#5a5650', 'R': '#9a2a40', 'r': '#5e1424', 'w': '#f08aa0'}),
        'vigil_bread': (["", "", "", "", ".....bbbbbb.....", "...bBBBBBBBBb...", "..bBBwBBBwBBBb..",
                         "..bBBBBBBBBBBb..", "..bBBBwBBBwBBb..", "..dbBBBBBBBBbd..", "...ddbbbbbbdd...", ".....dddddd....."],
                        {'b': '#9a6a2e', 'B': '#c9904a', 'w': '#ecd08e', 'd': '#6a4218'}),
        'raw_venison': (["", "", "", "......mmmm......", "....mmMMMMm.....", "...mMMfMMMMm....", "..mMMMMfMMMMm...",
                         "..mMfMMMMMfMm...", "..mMMMMMMMMm....", "...mMMMMMMm.....", "....mmmmmw......", ".........ww.....", "..........w....."],
                        {'m': '#8a2a30', 'M': '#c24c50', 'f': '#f0d0c8', 'w': '#ece6dc'}),
        'cooked_venison': (["", "", "", "......mmmm......", "....mmMMMMm.....", "...mMMfMMMMm....", "..mMMMMfMMMMm...",
                            "..mMfMMMMMfMm...", "..mMMMMMMMMm....", "...mMMMMMMm.....", "....mmmmmw......", ".........ww.....", "..........w....."],
                           {'m': '#4e2a16', 'M': '#8e5430', 'f': '#c08a52', 'w': '#ece6dc'}),
        'ash_berry_pie': (["", "", "", "", "", "....cccccccc....", "..ccCwCCCCwCcc..", ".cCCRCCCCRCCCCc.",
                           ".cCCCCRCCCCRCCc.", ".dcCCCCCCCCCCcd.", ".ddcccccccccccd.", "..dddddddddddd.."],
                          {'c': '#b07c3c', 'C': '#e0ac5c', 'w': '#f4d494', 'R': '#8a1f36', 'd': '#6e4a22'}),
        'venison_stew': (["", "", "", "", "", "..oooooooooooo..", ".oSSsSSSmSSsSSo.", ".oSmSSSsSSgSmSo.",
                          "..bSSSSSSSsSSb..", "..bBBBBBBBBBBb..", "...bBBBBBBBBb...", ".....bbbbbb....."],
                         {'o': '#3d2a1a', 'S': '#8a5232', 's': '#c9864a', 'm': '#c24c50', 'g': '#e0a050', 'b': '#4a3220', 'B': '#7a5638'}),
        'umbral_mushroom_stew': (["", "", "", "", "", "..oooooooooooo..", ".oSSsSSSmSSsSSo.", ".oSmSSSsSSmSmSo.",
                                  "..bSSSSSSSsSSb..", "..bBBBBBBBBBBb..", "...bBBBBBBBBb...", ".....bbbbbb....."],
                                 {'o': '#1d1830', 'S': '#4a3a7a', 's': '#8a7ad0', 'm': '#c9a6ff', 'b': '#4a3220', 'B': '#7a5638'}),
        'lumen_fruit': (["", "", ".......l........", "......lL........", ".....RRRRR......", "....RwwRRRR.....",
                         "...RwRRRRRRr....", "...RRRRRRRRr....", "...RRRRRRRrr....", "....RRRRRrr.....", ".....rrrrr......"],
                        {'l': '#4a6a4a', 'L': '#7aa07a', 'R': '#b89cff', 'w': '#f4eeff', 'r': '#6a4ac0'}),
    }
    rows, pal = F[name]
    return draw(rows, pal)

def bottle(liquid, light, cork='#7a5a38'):
    rows = ["", "......kkkk......", "......KKKK......", ".......gg.......", ".......gg.......",
            "......gLLg......", ".....gLlLLg.....", "....gLlLLLLg....", "....gLLLLLLg....",
            "....gLLLLLLg....", "....gLLLLLLg....", ".....gLLLLg.....", "......gggg......"]
    return draw(rows, {'k': cork, 'K': shade(hexc(cork), 1.3), 'g': '#c8d4e0', 'L': liquid, 'l': light})

def simple_map(rows, pal, outline=True):
    return draw(rows, pal, outline=outline)

FEATHER = ["............F4..", "...........F44..", "..........F4f4..", ".........F4f4...", "........F4f4....",
           ".......F4f4.....", "......F4f4......", ".....F4f4.......", "....F4f4........", "....F4f4........",
           "...F4f4.........", "...4f4..........", "..f.............", ".f.............."]
DUST = ["", "", "", "", "", "", "", ".......d........", "......dDd.......", ".....dDwDd..d...",
        "....dDDdDDd.....", "...dDDDDwDDd....", "..ddddddddddd..."]
ANTLER = ["", "", "...a.......a....", "...a..a....a.a..", "...aa.a....aaa..", "....aaa....aa...", ".....aa...aa....",
          "......aa.aa.....", ".......aaa......", ".......aa.......", "......AAA......."]
KEY = ["", "", "", "......444.......", ".....4w..4......", ".....4...4......", "......444.......", ".......3........",
       ".......3........", ".......33.......", ".......3........", ".......33.......", ".......3........"]
CROWN = ["", "", "", "", "..4...4...4.....", "..44.444.44.....", "..4444444444....", "..3RR33G33RR3...",
         "..33333333333...", "..22222222222...", ""]
LANTERN_ITEM = ["", "", ".......s........", "......s.s.......", ".......s........", ".....mmmmm......", "....mMMMMMm.....",
                "....mCCcCCm.....", "....mCcCCCm.....", "....mCCCcCm.....", "....mCcCCCm.....", "....mCCCCCm.....",
                "....mMMMMMm.....", ".....mmmmm......"]
BOOK = ["", "", "...bbbbbbbbb....", "..bBBBBBBBBpb...", "..bBBBBBBBBpb...", "..bBBggBBBBpb...", "..bBBggBBBBpb...",
        "..bBBBBBBBBpb...", "..bBBBBBBBBpb...", "..bBBBBBBBBpb...", "..bBBBBBBBBpb...", "..bbbbbbbbbpb...", "...ppppppppp...."]

# ------------------------------------------------------------------ espadas ornamentadas (estilo referencia)
ORNATE = [
    "..............w4",
    ".............w43",
    "............w432",
    "...........w432.",
    "..........w432..",
    ".........w432...",
    "........w432....",
    "...g...w432.....",
    "..gGg.w432......",
    "...gGrw32.......",
    "....rRr2........",
    "...gGrGg........",
    "..ab.gGg........",
    ".ab...g.........",
    "rR..............",
    "R...............",
]
CURVED = [
    "...........w4...",
    "..........w443..",
    ".........w4432..",
    "........w4432...",
    "........w432....",
    ".......w432.....",
    "......w432......",
    "...g..w32.......",
    "..gGgw432.......",
    "...gGr32........",
    "....rRr2........",
    "...gGrGg........",
    "..ab.gGg........",
    ".ab...g.........",
    "rR..............",
    "R...............",
]

def ornate_sword(blade, gold, gem, grip=('#2a1f18', '#5a4030'), curved=False):
    b = metal(blade)
    g = ramp(gold, 3)
    r = ramp(gem, 3)
    pal = pal_join(b, {'g': g[2], 'G': g[0], 'r': r[2], 'R': r[0], 'a': grip[0], 'b': grip[1]})
    return draw(CURVED if curved else ORNATE, pal)
