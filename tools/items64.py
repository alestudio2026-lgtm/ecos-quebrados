"""Objetos nuevos a 64x en el estilo de Ashen Hollow (oro viejo, gemas magenta/cian,
pizarra y carmesi)."""
import numpy as np
from sprite64 import Spr, ell, poly, cap, rect, path, ring, sparkle, N, XX, YY

GOLD = '#d4a85a'
GEM = '#e46ae0'
CYAN = '#5fe0e6'
WOOD = '#7a5432'
STEEL = '#9aa2b2'
GLASS = '#cfe6f0'


def gem(s, x, y, r=3, col=GEM):
    s.add(poly([(x, y - r), (x + r, y), (x, y + r), (x - r, y)]), col, depth=2, n=5)
    s.px([(x, y - r + 1)], '#ffffff')
    return s


def stick():
    s = Spr().add(cap(14, 50, 50, 14, 2.6), WOOD, depth=2.5)
    s.add(ell(30, 34, 2.2, 2.2), '#5a3a20', depth=1.5)
    return s.render()


def bone():
    s = Spr()
    for x, y in ((12, 46), (18, 52), (46, 12), (52, 18)):
        s.add(ell(x, y, 5, 5), '#e4d8bc', depth=3)
    s.add(cap(16, 48, 48, 16, 4), '#e4d8bc', depth=3)
    s.add(cap(22, 40, 36, 26, 0.9), '#b8a888', mode='flat', sep=False)
    return s.render()


def string():
    s = Spr()
    t = np.linspace(0, 1, 40)
    pts = [(10 + 44 * u, 32 + 12 * np.sin(u * 9) * (1 - u * 0.4)) for u in t]
    s.add(path(pts, 1.4), '#ddd6cc', depth=1.5)
    s.add(ell(52, 26, 5, 6), '#ddd6cc', depth=3)
    return s.render()


def feather():
    s = Spr()
    s.add(ell(34, 28, 9, 22, rot=40), '#2c2638', depth=4)
    s.add(ell(37, 25, 5, 15, rot=40), '#4a3e66', depth=3, sep=False)
    s.add(cap(14, 52, 46, 14, 1.0), '#c8b8d8', mode='flat')
    s.add(cap(14, 52, 22, 43, 1.4), '#8a7a90', depth=1)
    s.px([(41, 15), (42, 16)], '#b080f0', 0.8)
    return s.render()


def leather():
    s = Spr().add(poly([(12, 18), (26, 12), (40, 16), (54, 12), (52, 30), (56, 46), (40, 52), (28, 48), (14, 54), (16, 36)]), '#8a5636', depth=6)
    s.px([(x, 22) for x in range(20, 48, 4)] + [(x, 44) for x in range(22, 50, 4)], '#e0c090', 0.9)
    return s.render()


def paper():
    s = Spr().add(poly([(14, 10), (48, 8), (52, 54), (18, 56)]), '#e6dbc0', mode='flat')
    s.add(poly([(40, 8), (48, 8), (49, 16)]), '#b8aa8c', mode='flat')
    for y in range(18, 50, 5):
        s.px([(x, y + (x - 18) // 12) for x in range(20, 46)], '#9a8c70', 0.6)
    return s.render()


def _book(cover, trim=GOLD, gemc=GEM, extra=None):
    s = Spr()
    s.add(poly([(16, 12), (50, 8), (54, 50), (20, 56)]), '#e8dcc0', mode='flat')          # paginas
    s.add(poly([(12, 12), (46, 8), (50, 50), (16, 56)]), cover, depth=4)                  # tapa
    s.add(cap(14, 14, 18, 54, 2.2), cover, depth=2)                                       # lomo
    for cx, cy in ((14, 12), (46, 9), (49, 49), (17, 54)):
        s.add(poly([(cx - 3, cy), (cx, cy - 3), (cx + 3, cy), (cx, cy + 3)]), trim, depth=2, n=5)
    s.add(ring(31, 31, 7, 8.6) & poly([(12, 12), (46, 8), (50, 50), (16, 56)]), trim, depth=1.5, n=5)
    gem(s, 31, 31, 4, gemc)
    if extra:
        extra(s)
    return s


def book():
    return _book('#6a3428').render()


def enchanted_book():
    def runes(s):
        for x, y in ((22, 20), (40, 18), (24, 44), (42, 42)):
            s.px([(x, y), (x + 1, y), (x, y + 1)], '#ff9af4', 0.9)
        sparkle(s, 31, 31, 3)
    return _book('#3a2856', gemc='#ff7ef2', extra=runes).render()


def writable_book():
    def quill(s):
        s.add(ell(46, 20, 4, 14, rot=35), '#f0ecf4', depth=3)
        s.add(cap(38, 32, 54, 8, 0.9), '#a898b0', mode='flat')
        s.add(cap(36, 35, 39, 31, 1.2), '#30283a', depth=1)
    return _book('#5a4630', gemc=CYAN, extra=quill).render()


def written_book():
    def ribbon(s):
        s.add(poly([(34, 54), (38, 53), (39, 62), (36, 59), (34, 62)]), '#b02a3c', depth=2)
    return _book('#7a2632', extra=ribbon).render()


# ----------------------------------------------------------- frascos
BODY = (32, 41, 16, 15)


def _bottle(kind='potion', cork=True):
    s = Spr()
    cx, cy, rx, ry = BODY
    body = ell(cx, cy, rx, ry)
    inner = ell(cx, cy, rx - 2.5, ry - 2.5)
    s.add(body & ~inner, GLASS, alpha=0.75, depth=2)
    s.add(inner, GLASS, alpha=0.22, mode='flat', sep=False)
    if kind == 'lingering':
        s.add(rect(28, 8, 36, 28), GLASS, alpha=0.7, depth=2)
        s.add(path([(28, 22), (36, 18), (28, 14)], 1.0), '#c8a0f0', depth=1)
    else:
        s.add(rect(27, 14, 37, 28), GLASS, alpha=0.7, depth=2)
    s.add(ell(32, 14 if kind != 'lingering' else 8, 7, 2.6), '#e8f4f8', depth=1.5)
    if cork:
        top = 9 if kind != 'lingering' else 3
        s.add(rect(28, top, 36, top + 6), '#8a6040', depth=2)
    if kind == 'splash':
        s.add(ring(cx, cy, rx - 1, rx + 0.6) & (abs(YY - cy) > 9), GOLD, depth=1.5, n=5)
        s.add(rect(25, 22, 39, 25), GOLD, depth=1.5, n=5)
        gem(s, 32, 23, 2, GEM)
    s.px([(22, 34), (22, 35), (23, 33), (21, 37), (21, 38)], '#ffffff', 0.85)
    return s


def potion():
    return _bottle().render()


def glass_bottle():
    return _bottle(cork=False).render()


def splash_potion():
    return _bottle('splash').render()


def lingering_potion():
    return _bottle('lingering').render()


def potion_overlay():
    cx, cy, rx, ry = BODY
    m = ell(cx, cy, rx - 2.5, ry - 2.5) & (YY > cy - 8)
    s = Spr().add(m, '#e8e8e8', depth=5, spread=0.5)
    s.px([(24, 40), (25, 39), (25, 41)], '#ffffff', 0.9)
    return s.render(outline=False)


def _filled(col, glowc=None, kind='potion'):
    cx, cy, rx, ry = BODY
    s = Spr()
    s.add(ell(cx, cy, rx - 2.5, ry - 2.5) & (YY > cy - 8), col, depth=5)
    b = _bottle(kind)
    s.layers += b.layers
    s.post += b.post
    if glowc:
        sparkle(s, 36, 44, 2, glowc)
    return s.render()


def honey_bottle():
    return _filled('#e0a030')


def dragon_breath():
    return _filled('#c060d0', '#ffd0ff')


# ----------------------------------------------------------- cubos
BUCKET = [(14, 20), (50, 20), (45, 56), (19, 56)]


def _bucket(content=None, glow=False):
    s = Spr()
    s.add(path([(15, 22), (18, 8), (32, 4), (46, 8), (49, 22)], 1.6), '#5a5e6a', depth=1.5)
    s.add(poly(BUCKET), STEEL, depth=6)
    for y in (30, 46):
        s.add(rect(15, y, 49, y + 3) & poly(BUCKET), '#5a5e6c', depth=1.5)
    s.add(ell(32, 20, 18, 6), '#80889a', depth=2)
    s.add(ell(32, 20.5, 15.5, 4.2), content or '#24242e', mode='flat' if not content else 'dome', depth=2, spread=0.4)
    for x in (18, 46):
        s.px([(x, 32), (x, 48)], GOLD, 1)
    if glow:
        s.px([(26, 19), (33, 21), (38, 19)], '#fff0a0', 0.9)
    return s.render()


def bucket(): return _bucket()
def water_bucket(): return _bucket('#3460c8')
def lava_bucket(): return _bucket('#f06a20', glow=True)
def milk_bucket(): return _bucket('#eeeae0')
def powder_snow_bucket(): return _bucket('#dce8f8')


# ----------------------------------------------------------- otros
def _arrow(head, headc, glow=False):
    s = Spr()
    s.add(poly([(8, 50), (16, 40), (20, 44)]), '#a02838', depth=2)
    s.add(poly([(14, 56), (24, 48), (20, 44)]), '#2a2232', depth=2)
    s.add(cap(12, 52, 48, 16, 1.4), '#8a6440', depth=1.5)
    if head:
        s.add(poly([(56, 8), (52, 22), (46, 18), (42, 12)]), headc, depth=3, n=6)
        s.add(poly([(44, 22), (40, 26), (38, 18)]), headc, depth=2)
        if glow:
            sparkle(s, 52, 13, 2, '#fff6c0')
    return s.render()


def arrow(): return _arrow(True, '#5a5e70')
def spectral_arrow(): return _arrow(True, '#e8c050', glow=True)


def shears():
    s = Spr()
    s.add(poly([(28, 34), (42, 4), (47, 6), (34, 36)]), '#c8ccd8', depth=3)
    s.add(poly([(30, 30), (58, 16), (60, 21), (32, 37)]), STEEL, depth=3)
    s.add(cap(30, 34, 20, 44, 2.2) | cap(31, 35, 26, 50, 2.2), '#5a2028', depth=1.5)
    s.add(ring(15, 46, 3.5, 7), '#9a2a3a', depth=2)
    s.add(ring(26, 54, 3.5, 7), '#9a2a3a', depth=2)
    s.add(ell(31, 34, 2.6, 2.6), GOLD, depth=1)
    return s.render()


def flint_and_steel():
    s = Spr()
    s.add(ring(26, 34, 9, 15) & ~(XX > 34) | rect(26, 19, 46, 25) | rect(26, 43, 46, 49), '#8a90a0', depth=2.5)
    s.add(poly([(40, 30), (54, 26), (58, 40), (46, 44)]), '#3a3640', depth=4)
    s.px([(36, 30), (35, 28), (38, 27)], '#ffb040', 1)
    return s.render()


def egg():
    s = Spr().add(ell(32, 34, 15, 20), '#e8dcc4', depth=8)
    r = np.random.default_rng(3)
    s.px([(int(x), int(y)) for x, y in r.uniform([22, 22], [42, 50], (14, 2))], '#a89070', 0.7)
    return s.render()


def slime_ball():
    s = Spr().add(ell(32, 34, 17, 15), '#6ac050', alpha=0.85, depth=8)
    s.add(ell(30, 36, 7, 6), '#3a8030', alpha=0.8, sep=False)
    s.px([(22, 27), (23, 26), (24, 26), (22, 28)], '#e8ffe0', 0.95)
    return s.render()


def blaze_rod():
    s = Spr().add(cap(16, 50, 48, 14, 4.2), '#f0a030', depth=3)
    for t in (0.25, 0.5, 0.75):
        x, y = 16 + 32 * t, 50 - 36 * t
        s.add(cap(x - 3, y - 3, x + 3, y + 3, 1.6) & cap(16, 50, 48, 14, 5), '#a04018', depth=1)
    sparkle(s, 40, 22, 2, '#fff4b0')
    return s.render()


def _nugget(col):
    s = Spr()
    for x, y, r in ((26, 36, 9), (38, 30, 8), (36, 42, 6)):
        s.add(ell(x, y, r, r * 0.85), col, depth=4)
    sparkle(s, 36, 27, 2)
    return s.render()


def gold_nugget(): return _nugget('#e8b840')
def iron_nugget(): return _nugget('#b8bcc8')


def bowl():
    s = Spr()
    s.add(ell(32, 32, 24, 18) & (YY > 30), WOOD, depth=6)
    s.add(ell(32, 32, 24, 5), '#5a3c22', depth=2)
    return s


def _stew(col, bits):
    s = bowl()
    s.add(ell(32, 32, 21, 4), col, depth=2)
    for x, y, c in bits:
        s.add(ell(x, y, 3, 2), c, depth=1.5)
    s.px([(20, 30), (21, 30)], '#ffffff', 0.6)
    return s.render()


def bowl_item(): return bowl().render()
def mushroom_stew(): return _stew('#a07050', [(26, 32, '#d8c0a0'), (38, 31, '#c04030')])
def suspicious_stew(): return _stew('#7a8a50', [(28, 32, '#d8c0a0'), (38, 31, GEM)])
def rabbit_stew(): return _stew('#b07038', [(24, 32, '#e07020'), (34, 31, '#c09060'), (42, 33, '#e8d070')])
def beetroot_soup(): return _stew('#a02040', [(30, 31, '#d04060')])


def ink_sac():
    s = Spr().add(ell(32, 30, 15, 16), '#2a2436', depth=7)
    s.add(cap(32, 44, 32, 56, 3), '#2a2436', depth=2)
    s.px([(25, 22), (26, 21), (27, 21)], '#8070a0', 0.9)
    return s.render()


def glow_ink_sac():
    s = Spr().add(ell(32, 30, 15, 16), '#2a8a8a', depth=7)
    s.add(cap(32, 44, 32, 56, 3), '#2a8a8a', depth=2)
    for x, y in ((28, 28), (36, 24), (34, 36)):
        s.add(ell(x, y, 2.5, 2.5), CYAN, depth=1.5)
    sparkle(s, 26, 22, 2, '#e0ffff')
    return s.render()


def honeycomb():
    s = Spr()
    for i, (x, y) in enumerate([(22, 24), (34, 20), (42, 32), (30, 36), (20, 44), (40, 46)]):
        hx = [(x + 7 * np.cos(np.radians(a)), y + 7 * np.sin(np.radians(a))) for a in range(0, 360, 60)]
        s.add(poly(hx), '#e0a030', depth=3)
        s.add(ell(x, y, 2.5, 2.5), '#a06010', depth=1)
    return s.render()


def phantom_membrane():
    s = Spr().add(poly([(8, 20), (30, 10), (56, 14), (48, 30), (54, 48), (34, 42), (16, 54), (18, 36)]), '#8a90b8', alpha=0.8, depth=6)
    s.add(path([(30, 10), (32, 28), (16, 54)], 0.9) | path([(32, 28), (54, 48)], 0.9) | path([(32, 28), (56, 14)], 0.9), '#4a4e70', mode='flat')
    return s.render()


def rabbit_hide():
    s = Spr().add(poly([(14, 14), (50, 12), (54, 50), (32, 56), (12, 48)]), '#a07a56', depth=6)
    s.add(ell(32, 32, 10, 12), '#c8a880', depth=4, sep=False)
    return s.render()


def rabbit_foot():
    s = Spr().add(ell(32, 38, 11, 16, rot=-20), '#c8b090', depth=6)
    s.add(cap(38, 22, 44, 10, 4), '#8a6a48', depth=3)
    s.add(ring(43, 12, 3, 5), GOLD, depth=1.5)
    return s.render()


def snowball():
    s = Spr().add(ell(32, 33, 15, 15), '#e8f0fa', depth=8, spread=0.45)
    s.px([(24, 25), (25, 24), (26, 24)], '#ffffff', 1)
    return s.render()


def wheat():
    s = Spr()
    for dx in (-6, 0, 6):
        s.add(cap(28 + dx // 2, 58, 34 + dx, 22, 1.2), '#b09040', mode='flat')
        for k in range(5):
            y = 26 + k * 5
            x = 34 + dx - (y - 22) * (6 + dx) / 36 * 0.15
            s.add(ell(x - 2, y, 2, 3, rot=-30), '#e0b850', depth=1.5)
            s.add(ell(x + 2, y + 1, 2, 3, rot=30), '#d0a840', depth=1.5)
    s.add(rect(24, 44, 40, 48), '#8a2a34', depth=1)
    return s.render()


def _seeds(col):
    s = Spr()
    for x, y in ((24, 28), (36, 24), (30, 38), (42, 36), (22, 44), (36, 48)):
        s.add(ell(x, y, 4, 5.5, rot=30), col, depth=2.5)
    return s.render()


def wheat_seeds(): return _seeds('#6a9040')
def pumpkin_seeds(): return _seeds('#e0d090')
def melon_seeds(): return _seeds('#3a2a22')
def beetroot_seeds(): return _seeds('#a8804a')


def cocoa_beans():
    s = Spr()
    for x, y in ((26, 30), (38, 36), (28, 44)):
        s.add(ell(x, y, 7, 9, rot=20), '#6a3a20', depth=4)
        s.add(cap(x, y - 6, x, y + 6, 0.6), '#3a2010', mode='flat', sep=False)
    return s.render()


def clay_ball():
    s = Spr().add(ell(32, 34, 15, 13), '#9aa4b4', depth=7)
    return s.render()


def name_tag():
    s = Spr().add(poly([(10, 26), (20, 16), (54, 20), (54, 44), (20, 46), (10, 36)]), '#e0d0a8', depth=4)
    s.add(ell(18, 31, 3, 3), '#2a2232', mode='flat')
    s.add(ring(18, 31, 3, 4.5), GOLD, depth=1)
    s.add(path([(15, 31), (8, 40), (4, 54)], 1.0), '#c8c0b0', depth=1)
    for y in (27, 33, 39):
        s.px([(x, y) for x in range(28, 48, 2)], '#6a5a40', 0.8)
    return s.render()


def lead():
    s = Spr()
    for i, (cx, cy) in enumerate(((30, 30), (34, 34), (32, 38))):
        e = ell(cx, cy, 16, 12, rot=-20) & ~ell(cx, cy, 12.5, 8.5, rot=-20)
        s.add(e, '#a07a52' if i % 2 == 0 else '#8a6644', depth=2)
    s.add(path([(18, 44), (12, 52), (10, 58)], 2), '#a07a52', depth=2)
    s.add(ring(48, 14, 3.5, 6.5), GOLD, depth=1.5, n=5)
    s.add(cap(44, 18, 42, 22, 2), GOLD, depth=1, n=5)
    return s.render()


def fishing_rod():
    s = Spr()
    s.add(cap(10, 54, 52, 8, 2.2), '#5a3a24', depth=2)
    s.add(cap(10, 54, 20, 43, 3), '#2a2232', depth=2)
    s.add(path([(52, 8), (54, 30), (52, 50)], 0.6), '#d8d4cc', mode='flat')
    s.add(ell(52, 52, 2.5, 3.5), '#c02838', depth=1.5)
    return s.render()


def fishing_rod_cast():
    s = Spr()
    s.add(cap(10, 54, 52, 8, 2.2), '#5a3a24', depth=2)
    s.add(cap(10, 54, 20, 43, 3), '#2a2232', depth=2)
    return s.render()


ITEMS = {
    'stick': stick, 'bone': bone, 'string': string, 'feather': feather, 'leather': leather,
    'paper': paper, 'book': book, 'enchanted_book': enchanted_book, 'writable_book': writable_book,
    'written_book': written_book, 'potion': potion, 'glass_bottle': glass_bottle,
    'splash_potion': splash_potion, 'lingering_potion': lingering_potion, 'potion_overlay': potion_overlay,
    'honey_bottle': honey_bottle, 'dragon_breath': dragon_breath, 'bucket': bucket,
    'water_bucket': water_bucket, 'lava_bucket': lava_bucket, 'milk_bucket': milk_bucket,
    'powder_snow_bucket': powder_snow_bucket, 'arrow': arrow, 'spectral_arrow': spectral_arrow,
    'shears': shears, 'flint_and_steel': flint_and_steel, 'egg': egg, 'slime_ball': slime_ball,
    'blaze_rod': blaze_rod, 'gold_nugget': gold_nugget, 'iron_nugget': iron_nugget, 'bowl': bowl_item,
    'mushroom_stew': mushroom_stew, 'suspicious_stew': suspicious_stew, 'rabbit_stew': rabbit_stew,
    'beetroot_soup': beetroot_soup, 'ink_sac': ink_sac, 'glow_ink_sac': glow_ink_sac,
    'honeycomb': honeycomb, 'phantom_membrane': phantom_membrane, 'rabbit_hide': rabbit_hide,
    'rabbit_foot': rabbit_foot, 'snowball': snowball, 'wheat': wheat, 'wheat_seeds': wheat_seeds,
    'pumpkin_seeds': pumpkin_seeds, 'melon_seeds': melon_seeds, 'beetroot_seeds': beetroot_seeds,
    'cocoa_beans': cocoa_beans, 'clay_ball': clay_ball, 'name_tag': name_tag, 'lead': lead,
    'fishing_rod': fishing_rod, 'fishing_rod_cast': fishing_rod_cast,
}
