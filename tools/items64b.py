"""Rediseno a 64x de los objetos de Ashen Hollow que compartian la misma silueta
(minerales, lingotes, carnes, frutas, polvos y objetos magicos): cada uno con su forma."""
import numpy as np
from sprite64 import Spr, ell, poly, cap, rect, path, ring, sparkle, N, XX, YY
from items64 import GOLD, GEM, CYAN, gem

R = np.random.default_rng


def _hexgem(s, cx, cy, r, col, rot=0, squash=1.0):
    pts = [(cx + r * np.cos(np.radians(a + rot)), cy + r * squash * np.sin(np.radians(a + rot))) for a in range(0, 360, 60)]
    s.add(poly(pts), col, depth=r * 0.5, n=6)
    # faceta superior
    s.add(poly([(cx, cy - r * squash * 0.2), pts[3], pts[4], pts[5]]), col, depth=2, n=6, spread=0.35, sep=True)
    return s


# ---------------------------------------------------------------- minerales
def diamond():
    s = Spr()
    s.add(poly([(32, 58), (8, 26), (18, 12), (46, 12), (56, 26)]), '#4ad6d6', depth=8)
    s.add(poly([(18, 12), (46, 12), (56, 26), (8, 26)]), '#9cf2ee', depth=2, spread=0.4)
    s.add(poly([(24, 26), (40, 26), (32, 54)]), '#36b8c0', mode='flat', sep=True)
    s.add(poly([(26, 14), (38, 14), (42, 24), (22, 24)]), '#c8fffa', mode='flat')
    sparkle(s, 20, 18, 3)
    return s.render()


def emerald():
    s = Spr()
    s.add(poly([(32, 6), (48, 16), (48, 46), (32, 58), (16, 46), (16, 16)]), '#2fb86a', depth=8)
    s.add(poly([(32, 14), (40, 20), (40, 42), (32, 50), (24, 42), (24, 20)]), '#5ee39a', depth=3, spread=0.4)
    s.add(rect(28, 22, 36, 40), '#9af5c0', mode='flat')
    sparkle(s, 22, 18, 2)
    return s.render()


def quartz():
    s = Spr()
    for x0, y0, x1, y1, w in ((18, 54, 26, 14, 6), (32, 56, 40, 8, 7), (44, 54, 50, 22, 5)):
        s.add(poly([(x0 - w, y0), (x0 + w, y0), (x1 + w * 0.8, y1 + 6), (x1, y1), (x1 - w * 0.8, y1 + 6)]), '#ece4dc', depth=4, spread=0.45)
    s.add(cap(36, 50, 40, 14, 1), '#ffffff', mode='flat', sep=False)
    return s.render()


def amethyst_shard():
    s = Spr()
    s.add(poly([(20, 58), (12, 30), (26, 6), (34, 30), (30, 58)]), '#9a5ad8', depth=5)
    s.add(poly([(34, 58), (36, 30), (50, 12), (52, 38), (44, 58)]), '#c886f0', depth=5)
    s.add(cap(22, 50, 25, 12, 0.8), '#f0d0ff', mode='flat', sep=False)
    sparkle(s, 48, 18, 2, '#ffe0ff')
    return s.render()


def echo_shard():
    s = Spr()
    s.add(poly([(10, 50), (22, 12), (40, 8), (54, 22), (46, 52), (28, 58)]), '#0e3a44', depth=7)
    s.add(poly([(22, 44), (28, 20), (40, 16), (46, 26), (40, 46)]), '#1a6a78', depth=4)
    s.add(path([(24, 40), (32, 30), (38, 34), (42, 22)], 1.2), '#5ff0f0', mode='flat', emit=True)
    for x, y in ((32, 30), (42, 22)):
        s.px([(x, y)], '#e0ffff')
    return s.render()


def lapis_lazuli():
    s = Spr()
    s.add(poly([(10, 34), (20, 12), (44, 8), (56, 28), (48, 54), (22, 56)]), '#2848b8', depth=8)
    r = R(5)
    for _ in range(10):
        x, y = r.integers(18, 46), r.integers(16, 50)
        s.px([(x, y), (x + 1, y)], GOLD, 0.95)
    s.add(poly([(20, 14), (44, 10), (40, 18), (24, 22)]), '#5a7ae0', mode='flat')
    return s.render()


def _lump(col, spots, seed, dark=None):
    s = Spr()
    r = R(seed)
    for x, y, rr in ((26, 30, 13), (38, 26, 11), (36, 40, 12), (24, 42, 9), (44, 38, 8)):
        s.add(ell(x, y, rr, rr * 0.9, rot=r.integers(0, 90)), col, depth=6)
    for _ in range(spots):
        x, y = r.integers(18, 48), r.integers(20, 50)
        s.add(ell(x, y, 2.5, 2), dark or '#3a3440', depth=1.5)
    return s


def coal():
    return _lump('#2e2a34', 6, 1, '#4a4656').render()


def charcoal():
    s = _lump('#3a2e28', 0, 2)
    for y in (24, 32, 40):
        s.add(path([(18, y), (46, y - 4)], 0.7), '#1a1414', mode='flat', sep=False)
    return s.render()


def raw_iron(): return _lump('#b8a294', 8, 3, '#d8c8b8').render()
def raw_gold(): return _lump('#e0b040', 7, 4, '#fff0a0').render()
def raw_copper(): return _lump('#c8704a', 8, 5, '#4ab89a').render()


def netherite_scrap():
    s = Spr()
    s.add(poly([(12, 22), (30, 10), (52, 18), (54, 42), (36, 56), (14, 46)]), '#4a3e44', depth=7)
    for y in range(18, 52, 6):
        s.add(path([(14, y), (52, y - 6)], 0.8) & poly([(12, 22), (30, 10), (52, 18), (54, 42), (36, 56), (14, 46)]), '#2a2026', mode='flat', sep=False)
    s.add(poly([(24, 28), (34, 22), (40, 32), (30, 38)]), '#7a5a5a', depth=2)
    return s.render()


def flint():
    s = Spr()
    s.add(poly([(14, 50), (10, 28), (26, 8), (46, 14), (54, 34), (40, 56)]), '#3a3a44', depth=7)
    s.add(poly([(20, 22), (28, 12), (40, 16), (36, 26)]), '#6a6a78', depth=3)
    s.add(poly([(40, 30), (50, 34), (42, 50)]), '#26262e', depth=2)
    return s.render()


def prismarine_shard():
    s = Spr()
    s.add(poly([(12, 52), (20, 10), (34, 22), (52, 8), (46, 50), (30, 40)]), '#5ab0a0', depth=6)
    s.add(path([(20, 14), (30, 38), (48, 12)], 1), '#a8f0e0', mode='flat')
    return s.render()


def prismarine_crystals():
    s = Spr()
    for x, y, r in ((22, 24, 9), (40, 22, 8), (28, 42, 10), (44, 42, 7)):
        _hexgem(s, x, y, r, '#a8e8e0', rot=15)
    sparkle(s, 26, 38, 2)
    return s.render()


# ---------------------------------------------------------------- lingotes
INGOT = [(8, 40), (20, 22), (56, 22), (46, 40)]
TOP = [(18, 24), (24, 16), (52, 16), (54, 24)]


def _ingot(col, stamp=None, rune=None):
    s = Spr()
    s.add(poly([(8, 40), (18, 24), (54, 24), (46, 40)]) | poly([(8, 40), (46, 40), (46, 48), (8, 48)]) | poly([(46, 40), (54, 24), (56, 32), (48, 48)]), col, depth=5)
    s.add(poly([(10, 40), (19, 26), (53, 26), (45, 40)]), col, depth=3, spread=0.45)
    if stamp:
        gem(s, 31, 33, 4, stamp)
    if rune:
        s.add(path([(22, 36), (26, 30), (30, 36), (34, 30), (38, 36)], 0.7), rune, mode='flat')
    s.px([(20, 27), (21, 27), (22, 27), (23, 27)], '#ffffff', 0.7)
    return s.render()


def iron_ingot(): return _ingot('#c4c8d2', stamp='#7a8090')
def gold_ingot(): return _ingot('#f0c050', stamp=GEM)
def copper_ingot(): return _ingot('#d8784a', stamp=CYAN)
def netherite_ingot(): return _ingot('#4a3e48', rune='#e070e0')


def _brick(col, mortar):
    s = Spr()
    s.add(poly([(8, 34), (18, 22), (56, 22), (46, 34)]) | rect(8, 34, 46, 46) | poly([(46, 34), (56, 22), (56, 34), (46, 46)]), col, depth=4)
    r = R(9)
    for _ in range(10):
        s.px([(int(r.integers(10, 44)), int(r.integers(35, 45)))], mortar, 0.7)
    return s.render()


def brick(): return _brick('#a8503a', '#d8a080')
def nether_brick(): return _brick('#4a1c24', '#8a3a44')


# ---------------------------------------------------------------- carnes
def _bone(s, x0, y0, x1, y1):
    for x, y in ((x1 - 3, y1 + 2), (x1 + 2, y1 - 3)):
        s.add(ell(x, y, 4, 4), '#e6dcc4', depth=2.5)
    s.add(cap(x0, y0, x1, y1, 3), '#e6dcc4', depth=2)


def _marble(s, m, col, seed, freq=0.3):
    n = R(seed).random() * 6
    st = (np.abs(np.sin(XX * freq + YY * 0.18 + n + 2 * np.sin(YY * 0.15))) < 0.14) & m
    st &= ~ell(0, 0, 1, 1)
    s.add(st, col, mode='flat', sep=False)


def _steak(meat, fat, cooked=False, seed=1):
    s = Spr()
    outer = ell(30, 34, 22, 16, rot=-15) | ell(42, 26, 14, 12, rot=10)
    s.add(outer, fat, depth=5)
    inner = ell(30, 35, 18, 12.5, rot=-15) | ell(42, 27, 10, 8.5, rot=10)
    s.add(inner, meat, depth=7)
    _marble(s, inner & ~ell(37, 30, 4, 10, rot=25), fat, seed)
    tb = cap(36, 20, 38, 40, 1.8) | cap(31, 22, 43, 18, 1.8)
    s.add(tb, '#ece2cc', depth=1.5)
    if cooked:
        for k in range(4):
            s.add(cap(16 + k * 8, 42, 24 + k * 8, 24, 1.1) & inner & ~tb, '#3a1c10', mode='flat', sep=False)
    return s.render()


def beef(): return _steak('#b8303c', '#f0d0c0')
def cooked_beef(): return _steak('#7a3a22', '#d8a058', cooked=True)


def porkchop():
    return _chop('#e88a98', '#f8e0dc')


def cooked_porkchop():
    return _chop('#b8683a', '#e8c078', cooked=True)


def _chop(meat, fat, cooked=False):
    s = Spr()
    _bone(s, 22, 44, 10, 54)
    outer = ell(36, 28, 19, 15, rot=-25) | ell(26, 36, 10, 9)
    s.add(outer, fat, depth=6)
    inner = ell(38, 26, 14, 10, rot=-25)
    s.add(inner, meat, depth=7)
    _marble(s, inner, fat, 7, 0.22)
    if cooked:
        for k in range(3):
            s.add(cap(30 + k * 7, 34, 36 + k * 7, 18, 1.1) & inner, '#5a2a14', mode='flat', sep=False)
    return s.render()


def _leg(meat, fat, cooked=False, small=False):
    s = Spr()
    k = 0.75 if small else 1.0
    _bone(s, 34, 34, 50 - (1 - k) * 8, 18 + (1 - k) * 8)
    s.add(ell(26, 40, 16 * k, 13 * k, rot=-40), meat, depth=7)
    _marble(s, ell(26, 40, 12 * k, 9 * k, rot=-40), fat, 4, 0.25)
    if cooked:
        s.px([(18, 36), (19, 36), (22, 40), (23, 41), (28, 46)], '#4a2410', 0.9)
    return s.render()


def mutton(): return _leg('#c04a50', '#f0d8d0')
def cooked_mutton(): return _leg('#8a4628', '#d8a060', True)
def chicken(): return _leg('#f0c0b0', '#f8e4d8')
def cooked_chicken(): return _leg('#c87a3a', '#f0c070', True)
def rabbit(): return _leg('#d89090', '#f0d4d0', small=True)
def cooked_rabbit(): return _leg('#a86034', '#e0b068', True, small=True)


def rotten_flesh():
    s = Spr()
    shape = poly([(10, 20), (24, 10), (36, 16), (50, 10), (56, 28), (48, 40), (54, 54), (34, 50), (18, 56), (14, 40)])
    s.add(shape, '#7a8a5a', depth=6)
    s.add(ell(30, 30, 9, 7) | ell(42, 40, 6, 5), '#5a3040', depth=3)
    s.add(path([(20, 42), (28, 36), (36, 40)], 0.7), '#2a2028', mode='flat')
    for x in range(21, 36, 4):
        s.px([(x, 38), (x, 41)], '#d8d0b8', 0.9)
    return s.render()


# ---------------------------------------------------------------- frutas
def _apple(col, leaf='#5a8a3a', shine=None):
    s = Spr()
    s.add(ell(24, 36, 15, 18) | ell(40, 36, 15, 18), col, depth=9)
    s.add(cap(32, 22, 34, 10, 1.6), '#5a3a22', depth=1)
    s.add(ell(41, 13, 8, 4, rot=-25), leaf, depth=2)
    s.px([(20, 26), (21, 25), (22, 25), (19, 27), (19, 28)], shine or '#ffffff', 0.85)
    return s


def apple(): return _apple('#b02a30').render()


def golden_apple():
    s = _apple('#f0c040', '#e0b040', '#fffbe0')
    sparkle(s, 44, 44, 2)
    return s.render()


def enchanted_golden_apple():
    s = _apple('#f0c040', '#e070e0', '#fffbe0')
    sparkle(s, 44, 44, 3, '#ffd0ff')
    return s.render()


def _tuber(col, spots, seed, spotcol='#5a3a20'):
    s = Spr()
    s.add(ell(32, 34, 20, 14, rot=-25), col, depth=8)
    r = R(seed)
    for _ in range(spots):
        x, y = r.integers(18, 46), r.integers(26, 44)
        s.add(ell(x, y, 1.8, 1.4), spotcol, depth=1)
    return s


def potato(): return _tuber('#c8a060', 6, 1).render()


def baked_potato():
    s = _tuber('#a86a30', 4, 2, '#5a3010')
    s.add(path([(22, 32), (32, 28), (42, 30)], 2.2), '#f0d890', depth=1.5)
    return s.render()


def poisonous_potato():
    s = _tuber('#9aa850', 0, 3)
    for x, y in ((24, 32), (34, 36), (40, 28)):
        s.add(ell(x, y, 3.5, 3), '#6a2a7a', depth=2)
    return s.render()


def popped_chorus_fruit():
    s = Spr()
    for x, y, r in ((26, 30, 11), (38, 28, 10), (32, 40, 12), (42, 40, 8)):
        s.add(ell(x, y, r, r), '#c8a0d8', depth=5)
    s.px([(24, 24), (25, 23)], '#ffffff', 0.9)
    return s.render()


def chorus_fruit():
    s = Spr()
    for x, y, r in ((28, 34, 13), (40, 30, 11), (34, 44, 9)):
        s.add(ell(x, y, r, r), '#8a4a9a', depth=6)
        s.add(ell(x - 2, y - 2, r * 0.45, r * 0.45), '#c88ad8', depth=2, sep=False)
    s.add(cap(36, 20, 40, 10, 1.4), '#5a3a5a', depth=1)
    return s.render()


def _root(col, leaf='#4a8a3a', rings='#a8481a', glow=False, round_=False):
    s = Spr()
    for a in (-30, 0, 30):
        s.add(ell(46 + a * 0.15, 14 - abs(a) * 0.05, 3, 9, rot=a + 35), leaf, depth=2)
    if round_:
        s.add(ell(30, 36, 16, 16), col, depth=8)
        s.add(cap(22, 46, 12, 56, 1.4), col, depth=1)
    else:
        s.add(poly([(10, 56), (36, 24), (46, 18), (50, 28), (42, 34)]), col, depth=5)
        for t in (0.3, 0.5, 0.7):
            x, y = 10 + 34 * t, 56 - 34 * t
            s.add(cap(x - 3, y - 3, x + 2, y + 2, 0.7), rings, mode='flat', sep=False)
    if glow:
        sparkle(s, 34, 30, 2)
    return s.render()


def carrot(): return _root('#e8782a', rings='#a8481a')
def golden_carrot(): return _root('#f0c040', rings='#b88a20', glow=True)
def beetroot(): return _root('#a02848', leaf='#5a7a3a', round_=True)


def _berries(col, light, stem='#3a5a2a', glow=False):
    s = Spr()
    s.add(path([(30, 8), (32, 20), (24, 30)], 1.3) | path([(32, 20), (42, 28)], 1.3), stem, depth=1)
    for x, y in ((22, 36), (34, 32), (44, 40), (28, 48), (40, 52), (18, 50)):
        s.add(ell(x, y, 7, 7), col, depth=4)
        s.px([(x - 3, y - 3)], light, 0.9)
    if glow:
        for x, y in ((22, 36), (44, 40), (28, 48)):
            sparkle(s, x, y, 1, '#fff6c0')
    return s.render()


def sweet_berries(): return _berries('#b02040', '#ff90a0')
def glow_berries(): return _berries('#f0a030', '#fff0a0', '#4a7a3a', glow=True)


def melon_slice():
    s = Spr()
    rind = ell(32, 14, 26, 42) & (YY > 14)
    s.add(rind & ~ell(32, 14, 22, 38), '#3a7a3a', depth=2)
    s.add(ell(32, 14, 22, 38) & (YY > 14), '#d83a40', depth=5)
    s.add(ell(32, 14, 22, 38) & (YY > 14) & (YY < 17), '#f0a0a0', mode='flat')
    for x, y in ((24, 26), (36, 24), (30, 36), (40, 38), (26, 44)):
        s.add(ell(x, y, 1.5, 2.5), '#2a1a1a', depth=1)
    return s


def melon_item(): return melon_slice().render()


def glistering_melon_slice():
    s = melon_slice()
    s.add(ring(32, 14, 22, 26) & (YY > 14) & ell(32, 14, 26, 42), GOLD, depth=2, n=5)
    sparkle(s, 40, 30, 2)
    return s.render()


def bread():
    s = Spr()
    s.add(ell(32, 34, 26, 14, rot=-15), '#b07a3a', depth=8)
    for k in range(3):
        s.add(path([(18 + k * 10, 38 - k * 2), (24 + k * 10, 26 - k * 2)], 1.4), '#e8c080', depth=1)
    return s.render()


def cookie():
    s = Spr().add(ell(32, 32, 20, 18), '#c08848', depth=5)
    for x, y in ((24, 26), (38, 24), (30, 36), (42, 38), (22, 40)):
        s.add(ell(x, y, 2.6, 2.2), '#3a2014', depth=1.5)
    return s.render()


# ---------------------------------------------------------------- polvos y partes de mob
def _dust(col, light, glow=False, seed=1):
    s = Spr()
    s.add(ell(32, 44, 22, 10), col, depth=4)
    s.add(ell(32, 36, 13, 10), col, depth=5)
    s.add(ell(32, 30, 7, 6), col, depth=4)
    r = R(seed)
    s.px([(int(x), int(y)) for x, y in r.uniform([12, 28], [52, 52], (22, 2))], light, 0.9)
    if glow:
        sparkle(s, 30, 30, 2, '#ffffff')
    return s.render()


def redstone(): return _dust('#c01a1a', '#ff6a5a', True, 1)
def glowstone_dust(): return _dust('#e8b040', '#fff0a0', True, 2)
def gunpowder(): return _dust('#5a5a62', '#9a9aa4', False, 3)
def sugar(): return _dust('#eae6ee', '#ffffff', False, 4)
def blaze_powder(): return _dust('#f09020', '#fff070', True, 5)


def spider_eye():
    s = Spr()
    s.add(ell(32, 34, 18, 16), '#8a1a2a', depth=8)
    for x, y, r in ((26, 30, 4), (38, 30, 4), (32, 40, 3), (22, 40, 2.5), (42, 40, 2.5)):
        s.add(ell(x, y, r, r), '#2a0a12', depth=2)
        s.px([(int(x - 1), int(y - 1))], '#ff6a7a', 1)
    return s.render()


def fermented_spider_eye():
    s = Spr()
    s.add(ell(32, 38, 18, 14), '#6a3a3a', depth=7)
    s.add(ell(30, 22, 14, 8), '#8a3a5a', depth=4)
    s.add(cap(30, 26, 30, 36, 3), '#c8b8a0', depth=2)
    for x in (24, 32, 38):
        s.px([(x, 20), (x + 1, 20)], '#e8d0e0', 0.9)
    return s.render()


def ender_pearl():
    s = Spr()
    s.add(ell(32, 32, 18, 18), '#0e4a48', depth=10)
    s.add(ell(32, 32, 11, 11), '#1e8a7a', depth=6, sep=False)
    s.add(path([(32, 22), (38, 28), (34, 36), (26, 32)], 1.2), '#5ae8c8', mode='flat', sep=False)
    s.px([(24, 22), (25, 21), (23, 23)], '#ffffff', 0.9)
    return s.render()


def ender_eye():
    s = Spr()
    s.add(ell(32, 32, 18, 18), '#2a6a4a', depth=10)
    s.add(ell(32, 32, 12, 9), '#c8e070', depth=4)
    s.add(ell(32, 32, 2.6, 8), '#14101a', depth=2)
    s.px([(24, 22), (25, 21)], '#ffffff', 0.9)
    return s.render()


def ghast_tear():
    s = Spr()
    s.add(ell(32, 40, 13, 14) | poly([(32, 6), (20, 34), (44, 34)]), '#d8eef8', alpha=0.9, depth=8, spread=0.4)
    s.add(ell(28, 38, 3, 6), '#ffffff', mode='flat', sep=False)
    return s.render()


def magma_cream():
    s = Spr()
    s.add(ell(32, 34, 18, 15), '#3a1a14', depth=8)
    s.add(path([(18, 30), (28, 36), (36, 28), (46, 36)], 1.6) | path([(28, 36), (30, 46)], 1.4), '#f08a20', mode='flat')
    s.add(ell(36, 28, 3, 3), '#ffe060', depth=1)
    return s.render()


def fire_charge():
    s = Spr()
    s.add(ell(32, 32, 17, 17), '#2a1a1e', depth=9)
    s.add(path([(20, 26), (30, 32), (26, 42)], 1.4) | path([(30, 32), (42, 24)], 1.4) | path([(36, 40), (44, 44)], 1.2), '#ff7a20', mode='flat')
    sparkle(s, 30, 32, 2, '#fff070')
    return s.render()


def heart_of_the_sea():
    s = Spr()
    s.add(poly([(10, 30), (32, 8), (54, 30), (32, 58)]), '#3a5a8a', depth=6)
    s.add(ell(32, 32, 12, 12), '#2a6ae0', depth=7)
    s.add(ell(32, 32, 6, 6), '#9ad8ff', depth=3)
    sparkle(s, 28, 27, 2)
    return s.render()


ITEMS = {k: v for k, v in dict(
    diamond=diamond, emerald=emerald, quartz=quartz, amethyst_shard=amethyst_shard, echo_shard=echo_shard,
    lapis_lazuli=lapis_lazuli, coal=coal, charcoal=charcoal, raw_iron=raw_iron, raw_gold=raw_gold,
    raw_copper=raw_copper, netherite_scrap=netherite_scrap, flint=flint, prismarine_shard=prismarine_shard,
    prismarine_crystals=prismarine_crystals, iron_ingot=iron_ingot, gold_ingot=gold_ingot,
    copper_ingot=copper_ingot, netherite_ingot=netherite_ingot, brick=brick, nether_brick=nether_brick,
    beef=beef, cooked_beef=cooked_beef, porkchop=porkchop, cooked_porkchop=cooked_porkchop, mutton=mutton,
    cooked_mutton=cooked_mutton, chicken=chicken, cooked_chicken=cooked_chicken, rabbit=rabbit,
    cooked_rabbit=cooked_rabbit, rotten_flesh=rotten_flesh, apple=apple, golden_apple=golden_apple,
    enchanted_golden_apple=enchanted_golden_apple, potato=potato, baked_potato=baked_potato,
    poisonous_potato=poisonous_potato, popped_chorus_fruit=popped_chorus_fruit, chorus_fruit=chorus_fruit,
    carrot=carrot, golden_carrot=golden_carrot, beetroot=beetroot, sweet_berries=sweet_berries,
    glow_berries=glow_berries, melon_slice=melon_item, glistering_melon_slice=glistering_melon_slice,
    bread=bread, cookie=cookie, redstone=redstone, glowstone_dust=glowstone_dust, gunpowder=gunpowder,
    sugar=sugar, blaze_powder=blaze_powder, spider_eye=spider_eye, fermented_spider_eye=fermented_spider_eye,
    ender_pearl=ender_pearl, ender_eye=ender_eye, ghast_tear=ghast_tear, magma_cream=magma_cream,
    fire_charge=fire_charge, heart_of_the_sea=heart_of_the_sea).items()}
