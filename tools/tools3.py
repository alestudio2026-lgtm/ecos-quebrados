"""Herramientas e iconos de armadura con FORMA propia por material (no solo color).
Plata: clasica de caballero con anillo dorado. Lumen: cabezas de cristal facetado y mango de plata.
Umbrio: filos dentados de acero oscuro y mango de hueso. Eclipsium: medialunas doradas y nucleo violeta."""
import math
from tex import hexc, shade
from px import ramp, draw, metal, pal_join, WOOD_HANDLE
from items2 import _geom, handle_char, auto_tone, HELMET, CHEST, LEGS, BOOTS

HANDLES = {
    'silver': WOOD_HANDLE,
    'lumen': {'a': '#6a7280', 'b': '#a8b0bd', 'c': '#dfe5ee'},
    'umbral': {'a': '#8a8070', 'b': '#c9c0ae', 'c': '#ece4d4'},
    'eclipsium': {'a': '#1a0e2a', 'b': '#3d1f5c', 'c': '#6a2f8c'},
}
BASE = {'silver': '#c3cad6', 'lumen': '#9b84f0', 'umbral': '#4e4860', 'eclipsium': '#a04ac0'}
ACC = {'silver': '#c9a64a', 'lumen': '#e8e0ff', 'umbral': '#c23b5a', 'eclipsium': '#ffd060'}

def _band(a, p, at, ch='g'):
    """Anillo/collar en el mango."""
    return ch if abs(a - at) < 0.6 and abs(p) <= 1.2 else None

def make(mat, kind):
    def fn(a, p, x, y):
        b = _band(a, p, {'pickaxe': 10.6, 'axe': 10.0, 'shovel': 9.6, 'hoe': 11.4}.get(kind, 0))
        # ---------------------------------------------------------- PICO
        if kind == 'pickaxe':
            cx, cy = 4.2, 11.8
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            r = math.hypot(dx, dy)
            ang = math.degrees(math.atan2(dy, dx))
            if mat == 'lumen':
                # dos puntas de cristal rectas
                for (ex, ey) in ((3.0, 2.5), (13.5, 13.0)):
                    hx, hy = 11.0, 5.0
                    t = ((x + .5 - hx) * (ex - hx) + (y + .5 - hy) * (ey - hy)) / ((ex - hx) ** 2 + (ey - hy) ** 2)
                    if 0 <= t <= 1:
                        px_, py_ = hx + t * (ex - hx), hy + t * (ey - hy)
                        d = math.hypot(x + .5 - px_, y + .5 - py_)
                        if d < 1.6 - t * 1.1:
                            return 'w' if t > 0.75 else ('4' if d < 0.5 else '3')
                if math.hypot(x + .5 - 11, y + .5 - 5) < 1.8: return 'g'
            elif 7.4 <= r <= 9.3 and -98 <= ang <= 8:
                edge = min(ang + 98, 8 - ang)
                if mat == 'umbral' and r > 8.6 and int(ang) % 14 < 7: return None
                if mat == 'eclipsium' and r > 8.7: return 'g'
                if edge < 7: return '2'
                if r > 8.6: return 'w' if -62 < ang < -28 else '4'
                if r > 8.0: return '3'
                return 'G' if mat == 'eclipsium' else '2'
            if 0.5 <= a <= 13.4:
                return b or handle_char(a, p)
            return None
        # ---------------------------------------------------------- HACHA
        if kind == 'axe':
            if mat == 'lumen':
                if 9.0 <= a <= 15.0 and -5.0 <= p <= -0.5 and (a - 9.0) * 0.8 >= -p - 4.8 + (15 - a) * 0.0 and -p <= (15.2 - a) * 1.2 + 1.2:
                    return 'w' if -p > 3.6 else ('4' if (int(a) + int(-p)) % 2 else '3')
            elif mat == 'umbral':
                c = math.hypot(a - 12.0, p + 1.0)
                if 2.0 <= c <= 4.6 and p < -0.5:
                    return '4' if c > 4.0 else ('3' if c > 3.0 else '2')
                if 11.5 <= a <= 13.0 and 0.5 < p <= 3.2: return 'R'
            elif mat == 'eclipsium':
                for sg in (-1, 1):
                    c = math.hypot(a - 12.2, p - sg * 0.5)
                    if 1.4 <= c <= 4.2 and sg * p > 0.4:
                        return 'g' if c > 3.6 else ('4' if c > 2.6 else '3')
            else:
                if 9.2 <= a <= 14.6 and -4.8 <= p <= -0.6:
                    if p < -4.0: return 'w' if 10 < a < 14 else '4'
                    if p < -2.8: return '4'
                    if p < -1.6: return '3'
                    return '2'
                if 13.0 <= a <= 14.6 and -0.6 < p <= 1.4: return '2'
            if 0.5 <= a <= 14.2:
                return b or handle_char(a, p)
            return None
        # ---------------------------------------------------------- PALA
        if kind == 'shovel':
            if mat == 'lumen':
                d = abs(a - 13.6) / 3.4 + abs(p) / 2.4
                if d <= 1.0: return 'w' if d < 0.3 else ('4' if p < 0 else '3')
            elif mat == 'umbral':
                if 10.8 <= a <= 17.0 and abs(p) <= 2.3 and not (a > 15.6 and abs(p) < 0.7):
                    return '4' if p < -1.2 else ('3' if p < 1.0 else '2')
            elif mat == 'eclipsium':
                c = math.hypot(a - 13.0, p)
                if 1.6 <= c <= 3.6 and a > 11.8:
                    return 'g' if c > 3.0 else '4'
                if c < 1.2: return 'R'
            else:
                if 11.0 <= a <= 17.2:
                    w = 2.3 if a < 16.0 else 2.3 - (a - 16.0) * 1.6
                    if abs(p) <= w:
                        return 'w' if p < -1.2 and a > 12 else ('4' if p < 0 else ('3' if p < 1.2 else '2'))
            if 0.5 <= a < 10.6:
                return b or handle_char(a, p)
            return None
        # ---------------------------------------------------------- AZADA
        if kind == 'hoe':
            if mat == 'lumen':
                if 11.8 <= a <= 14.2 and -5.2 <= p <= 0.6 and abs((a - 13) + (p + 2) * 0.3) < 1.4:
                    return 'w' if p < -4 else '4'
            elif mat == 'umbral':
                c = math.hypot(a - 10.5, p + 0.5)
                if 3.2 <= c <= 4.6 and a > 10.5 and p < 0:
                    return '4' if c > 4.0 else '2'
            elif mat == 'eclipsium':
                c = math.hypot(a - 12.5, p + 2.2)
                if 1.3 <= c <= 2.9 and not (p > -1.0 and a < 12.5):
                    return 'g' if c > 2.3 else '4'
            else:
                if 12.0 <= a <= 14.4 and -4.6 <= p <= 0.8:
                    if p < -3.7: return '2'
                    return 'w' if a > 13.6 and p < -1 else ('4' if a > 13.6 else ('3' if a > 12.8 else '2'))
            if 0.5 <= a <= 13.6:
                return b or handle_char(a, p)
            return None
    rows = _geom(fn)
    g = ramp(ACC[mat], 3)
    red = ramp('#c23b5a' if mat == 'umbral' else '#ff6ae0', 3)
    pal = pal_join(metal(BASE[mat]), HANDLES[mat], {'g': g[2], 'G': g[0], 'R': red[1]})
    return draw(rows, pal)

# ------------------------------------------------------------------ iconos de armadura con motivos propios
OVERLAY = {
    ('silver', 'helmet'): ([".......RR.......", "......RRRR......", ".......RR......."], 0, {'R': '#a8243e'}),
    ('lumen', 'helmet'): (["....c..c..c.....", "....cc.c.cc.....", ".....c.c.c......"], 0, {'c': '#e8e0ff'}),
    ('umbral', 'helmet'): (["..b..........b..", "..bb........bb..", "...b........b..."], 1, {'b': '#e6dccc'}),
    ('eclipsium', 'helmet'): ([".....gggggg.....", "....g......g....", ".....gggggg....."], 0, {'g': '#ffd060'}),
    ('silver', 'chestplate'): (["", "", "", "", "", "......RRRR......", "......RmmR......", "......RRRR......", "......RRRR......",
                                 "......RRRR......", "......R..R......"], 0, {'R': '#8a1f36', 'm': '#e6eaf0'}),
    ('lumen', 'chestplate'): (["..c..........c..", ".cc..........cc.", "", "", "", ".......ww.......", "......wccw......", ".......cc......."],
                              0, {'c': '#e8e0ff', 'w': '#ffffff'}),
    ('umbral', 'chestplate'): (["", "", "", "", ".....bbbbbb.....", ".......bb.......", ".....bbbbbb.....", ".......bb.......",
                                 ".....bbbbbb.....", ".......rr......."], 0, {'b': '#e6dccc', 'r': '#c23b5a'}),
    ('eclipsium', 'chestplate'): (["", "", "", "..gggg....gggg..", "", "", ".......pp.......", "......pwwp......", ".......pp......."],
                                  0, {'g': '#ffd060', 'p': '#ff6ae0', 'w': '#ffffff'}),
    ('silver', 'leggings'): (["", "", "", "....gggggggg...."], 0, {'g': '#c9a64a'}),
    ('lumen', 'leggings'): (["", "", "", "", "", "", "", "", "....cc....cc....", "....cc....cc...."], 0, {'c': '#e8e0ff'}),
    ('umbral', 'leggings'): (["", "", "", "....rrrrrrrr....", "", "", "", "", "...b........b..."], 0, {'r': '#c23b5a', 'b': '#e6dccc'}),
    ('eclipsium', 'leggings'): (["", "", "", "....gggggggg....", "", "", "", "....g..gg..g....", "....g..gg..g...."], 0, {'g': '#ffd060'}),
    ('silver', 'boots'): (["", "", "", "", "", "", "", "", "", "...ggg....ggg..."], 0, {'g': '#c9a64a'}),
    ('lumen', 'boots'): (["", "", "", "", "", "", "", "...c........c...", "...cc......cc..."], 0, {'c': '#e8e0ff'}),
    ('umbral', 'boots'): (["", "", "", "", "", "", "", "", "", "", "", "", "..b..........b.."], 0, {'b': '#e6dccc'}),
    ('eclipsium', 'boots'): (["", "", "", "", "", "", "", "..g..........g..", "..gg........gg.."], 0, {'g': '#ffd060'}),
}

def armor_icon(mat, piece):
    rows = {'helmet': HELMET, 'chestplate': CHEST, 'leggings': LEGS, 'boots': BOOTS}[piece]
    t = auto_tone(rows, pal_join(metal(BASE[mat]), {'A': ramp(ACC[mat], 3)[1]}))
    ov, dy, pal = OVERLAY[(mat, piece)]
    for y, row in enumerate(ov):
        for x, ch in enumerate(row):
            if ch in pal:
                t.set(x, y + dy, hexc(pal[ch]))
    return t
