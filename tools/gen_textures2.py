"""Texturas detalladas v2 de todos los bloques y objetos de Ecos Quebrados."""
import random
from tex import Tex, hexc, shade, mix
from px import ramp, draw, metal, pal_join
import blocks2 as B
import items2 as I
import gen_assets as G

btex, itex = G.btex, G.itex

# Paletas (oscuro -> claro)
STONE = ['#5f5f62', '#6f6f73', '#7e7e82', '#8f8f93', '#a0a0a4']
DEEP = ['#2e2e33', '#3a3a40', '#45454c', '#525259', '#606068']
SILVER_ORE = ['#6a7280', '#a8b0bd', '#dfe5ee', '#ffffff']
BARK = ['#231e1c', '#332c29', '#433a35', '#544943', '#665a52']
RINGS = ['#9a9187', '#b3aa9e', '#7f776e']
STRIP = ['#6e655c', '#857b70', '#9a9084', '#ada396', '#c0b6a8']
PLANK = ['#4a443e', '#625b54', '#746c64', '#867e75', '#9a9288']
LEAF = ['#4f4e54', '#636268', '#77767c', '#8c8b91', '#a3a2a8']
SLATE = ['#15151c', '#1d1d26', '#262631', '#30303c', '#3c3c4a']
MARBLE = ['#b9b3a8', '#cbc6bc', '#dad6cd', '#e7e4dd', '#f3f1ec']
CRIMSON = ['#3d0a1a', '#6a1430', '#9e2545', '#d0466a', '#f08aa0']
LUMEN = ['#3a2a78', '#5a44b0', '#8468e0', '#b39cff', '#e8e0ff']
VEIL = ['#1e1230', '#2a1a42', '#382456', '#47306a', '#58407e']
ECLIPSIUM = ['#1a0f2a', '#3d1f5c', '#6a2f8c', '#a04ac0', '#e090ff']

def blocks():
    st = B.stone(STONE, 1, 30)
    dp = B.stone(DEEP, 2, 30)
    btex('silver_ore', B.ore(st, SILVER_ORE, 3))
    btex('deepslate_silver_ore', B.ore(dp, SILVER_ORE, 4))
    rb = B.stone(['#5c636f', '#757d8b', '#8e96a4', '#a9b1bf', '#c8cfda'], 5, 40, 2)
    btex('raw_silver_block', rb)
    sv = [hexc(c) for c in ['#7d8695', '#9aa3b2', '#b9c2cf', '#d4dbe5', '#eef2f7']]
    t = B.bricks(['#7d8695', '#9aa3b2', '#b9c2cf', '#d4dbe5', '#eef2f7'], '#5d6472', 6, bw=16, bh=8, rows_off=[0, 0], noise=False)
    for i in range(2, 14):
        t.set(i, 3, sv[4]); t.set(i, 11, sv[4])
    btex('silver_block', t)

    btex('ash_log', B.log_side(BARK, 10))
    btex('ash_log_top', B.log_top(BARK, RINGS, 11))
    btex('stripped_ash_log', B.log_side(STRIP, 12))
    btex('stripped_ash_log_top', B.log_top(STRIP, RINGS, 13))
    btex('ash_planks', B.planks(PLANK, 14))
    lv = Tex()
    r = random.Random(15)
    L = [hexc(c) for c in LEAF]
    for cy in range(0, 16, 4):
        for cx in range(0, 16, 4):
            ox, oy = cx + r.randint(-1, 1), cy + r.randint(-1, 1)
            for dy in range(4):
                for dx in range(4):
                    if r.random() < 0.12: continue
                    c = L[2]
                    if dx == 0 or dy == 0: c = L[3]
                    if dx == 3 or dy == 3: c = L[1]
                    if dx == 0 and dy == 0: c = L[4]
                    lv.set((ox + dx) % 16, (oy + dy) % 16, c)
    for _ in range(6):
        lv.set(r.randrange(16), r.randrange(16), hexc(CRIMSON[3]))
    for _ in range(14):
        lv.set(r.randrange(16), r.randrange(16), (0, 0, 0, 0))
    btex('ash_leaves', lv)
    btex('ash_sapling', I.simple_map(["", "", "......l..l......", ".....lLl.lLl....", "....lLwlLLl.....", ".....lLLLl.l....",
                                     "...l..lLl..lL...", "...lL..t..lLw...", "....ll.t.ll.....", "......tt........", ".......t........",
                                     ".......t........", ".......T........", ".......T........", "......TTT......."],
                                    {'l': LEAF[1], 'L': LEAF[3], 'w': LEAF[4], 't': BARK[2], 'T': BARK[1]}, outline=False))
    # puerta y trampilla
    P = [hexc(c) for c in PLANK]
    def door(top):
        t = B.planks(PLANK, 16 if top else 17)
        for y in range(16):
            t.set(0, y, P[0]); t.set(15, y, P[0]); t.set(1, y, P[4]); t.set(14, y, P[1])
        if top:
            for x in range(16): t.set(x, 0, P[0]); t.set(x, 1, P[4])
            for (x0, y0) in ((3, 3), (9, 3)):
                for yy in range(y0, y0 + 6):
                    for xx in range(x0, x0 + 4):
                        edge = xx in (x0, x0 + 3) or yy in (y0, y0 + 5)
                        t.set(xx, yy, P[0] if edge else (0, 0, 0, 0))
                t.set(x0 + 1, y0 + 2, P[0]); t.set(x0 + 2, y0 + 2, P[0])
        else:
            for x in range(16): t.set(x, 15, P[0])
            for (x, y) in ((12, 1), (12, 2), (13, 1)): t.set(x, y, sv[3])
            for x in range(3, 13): t.set(x, 7, P[0]); t.set(x, 8, P[4])
        return t
    btex('ash_door_top', door(True))
    btex('ash_door_bottom', door(False))
    tr = B.planks(PLANK, 18)
    for i in range(16):
        for (x, y) in ((i, 0), (i, 15), (0, i), (15, i)): tr.set(x, y, P[0])
    for (x0, y0) in ((3, 3), (9, 3), (3, 9), (9, 9)):
        for yy in range(y0, y0 + 4):
            for xx in range(x0, x0 + 4):
                tr.set(xx, yy, P[0] if (xx in (x0, x0 + 3) or yy in (y0, y0 + 3)) else (0, 0, 0, 0))
    btex('ash_trapdoor', tr)

    btex('shadow_slate', B.stone(SLATE, 20, 34))
    btex('shadow_slate_bricks', B.bricks(SLATE, '#0c0c11', 21, bw=8, bh=4))
    btex('cracked_shadow_slate_bricks', B.bricks(SLATE, '#0c0c11', 21, bw=8, bh=4, crack=True))
    btex('shadow_slate_tiles', B.bricks(SLATE, '#0c0c11', 22, bw=8, bh=8, rows_off=[0, 0]))
    ch = B.framed(B.stone(SLATE, 23, 20), '#0c0c11')
    B.stamp(ch, ["....aaaa....", "..aaRRRRaa..", ".aRRrrrrRRa.", "aRrrbbbbrrRa", "aRrbbwwbbrRa", ".aRRrrrrRRa.", "..aaRRRRaa..", "....aaaa...."],
            {'a': SLATE[4], 'R': CRIMSON[1], 'r': CRIMSON[2], 'b': CRIMSON[3], 'w': CRIMSON[4]}, 2, 4)
    btex('chiseled_shadow_slate', ch)
    ps = B.stone(SLATE, 24, 24)
    for x in range(16):
        for y in (0, 15): ps.set(x, y, hexc('#0c0c11'))
        ps.set(x, 1, hexc(SLATE[4])); ps.set(x, 14, hexc(SLATE[0]))
    for y in range(2, 14):
        for x in (4, 11): ps.set(x, y, hexc(SLATE[0]))
        for x in (5, 12): ps.set(x, y, hexc(SLATE[3]))
    btex('shadow_slate_pillar', ps)
    pt = B.framed(B.stone(SLATE, 25, 20), '#0c0c11')
    B.stamp(pt, ["aaaaaaaa", "abbbbbba", "ab....ba", "ab....ba", "ab....ba", "ab....ba", "abbbbbba", "aaaaaaaa"], {'a': SLATE[0], 'b': SLATE[4]}, 4, 4)
    btex('shadow_slate_pillar_top', pt)

    mb = B.stone(MARBLE, 30, 26, 2)
    r = random.Random(31)
    for _ in range(2):
        x, y = r.randrange(16), 0
        while y < 16:
            mb.set(x % 16, y, hexc('#a39d92')); y += 1; x += r.choice((0, 1, 1, -1))
    btex('pale_marble', mb)
    btex('pale_marble_bricks', B.bricks(MARBLE, '#9a9488', 32, bw=8, bh=8))
    cm = B.framed(B.stone(MARBLE, 33, 20, 2), '#9a9488')
    B.stamp(cm, ["...ss...", "...ss...", "..sggs..", "ssggggss", "ssggggss", "..sggs..", "...ss...", "...ss..."],
            {'s': '#8d96a6', 'g': LUMEN[3]}, 4, 4)
    btex('chiseled_pale_marble', cm)
    pm = B.stone(MARBLE, 34, 20, 2)
    for x in range(16):
        for y in (0, 15): pm.set(x, y, hexc('#9a9488'))
        pm.set(x, 1, hexc(MARBLE[4])); pm.set(x, 14, hexc(MARBLE[0]))
    for y in range(2, 14):
        for x in (3, 7, 11): pm.set(x, y, hexc(MARBLE[0]))
        for x in (4, 8, 12): pm.set(x, y, hexc(MARBLE[4]))
    btex('pale_marble_pillar', pm)
    pmt = B.framed(B.stone(MARBLE, 35, 20, 2), '#9a9488')
    B.stamp(pmt, ["aaaaaaaa", "abbbbbba", "ab....ba", "ab....ba", "ab....ba", "ab....ba", "abbbbbba", "aaaaaaaa"], {'a': MARBLE[0], 'b': MARBLE[4]}, 4, 4)
    btex('pale_marble_pillar_top', pmt)

    so = B.stone(['#2f2b29', '#3e3936', '#504a45', '#655e57', '#7c746b'], 40, 30)
    r = random.Random(41)
    for _ in range(12):
        so.set(r.randrange(16), r.randrange(16), hexc('#c9c2b8'))
    btex('ashen_soil', so)

    shelf = B.planks(PLANK, 42)
    books = ['#3b1d4a', '#5a2a6e', '#2a2f5c', '#6e1f3a', '#1f4a4a', '#4a3a1a']
    rr = random.Random(43)
    for row in (1, 9):
        x = 1
        while x < 15:
            w = rr.choice([1, 2, 2])
            col = hexc(rr.choice(books))
            h = rr.randint(4, 6)
            for xx in range(x, min(15, x + w)):
                for yy in range(row + (6 - h), row + 6):
                    shelf.set(xx, yy, shade(col, 1.3) if xx == x else col)
                shelf.set(xx, row + (6 - h), hexc('#d4b058') if rr.random() < 0.35 else shade(col, 1.5))
                shelf.set(xx, row + 3, hexc('#d4b058') if rr.random() < 0.2 else shelf.get(xx, row + 3))
            x += w
        for xx in range(16): shelf.set(xx, row + 6, P[0]); shelf.set(xx, row - 1 if row > 1 else 0, P[1])
    for (x, y) in ((3, 2), (11, 10), (7, 3), (13, 11)):
        shelf.set(x, y, hexc(LUMEN[4]))
    btex('arcane_bookshelf', shelf)

    g = Tex()
    lead = hexc('#14141a')
    glass = {0: '#3e2470', 1: '#6a1430', 2: '#24386e', 3: '#6e5a1a'}
    for y in range(16):
        for x in range(16):
            if x in (0, 15) or y in (0, 15) or x == 7 or y == 7 or (abs(x - 7) + abs(y - 7) == 5 and 0 < x < 15):
                g.set(x, y, lead)
            else:
                q = (x > 7) + 2 * (y > 7)
                c = hexc(glass[q], 155)
                if (x + y) % 5 == 0: c = shade(c, 1.5)[:3] + (175,)
                g.set(x, y, c)
    btex('vigil_stained_glass', g)
    e = Tex()
    for y in range(16):
        for x in range(16):
            e.set(x, y, lead if x in (0, 15) or y % 8 == 0 else hexc('#3e2470', 155))
    btex('vigil_stained_glass_pane_top', e)

    bars = Tex()
    BC = [hexc(c) for c in ['#1e1e24', '#34343c', '#4a4a54', '#62626e']]
    for y in range(16):
        for x in (1, 7, 8, 14):
            bars.set(x, y, BC[1] if x in (1, 8) else BC[2])
    for x in range(16):
        bars.set(x, 2, BC[2]); bars.set(x, 3, BC[0]); bars.set(x, 12, BC[2]); bars.set(x, 13, BC[0])
    for (x, y) in ((3, 6), (4, 5), (5, 6), (4, 7), (4, 8), (3, 9), (5, 9), (10, 6), (11, 5), (12, 6), (11, 7), (11, 8), (10, 9), (12, 9)):
        bars.set(x, y, BC[3])
    btex('wrought_iron_bars', bars)

    chain = Tex()
    for y in range(16):
        for x in range(0, 3):
            if y % 4 in (0, 3) or x != 1: chain.set(x, y, sv[2 if x == 0 else 1] if y % 4 != 3 else sv[0])
        for x in range(3, 6):
            if (y + 2) % 4 in (0, 3) or x != 4: chain.set(x, y, sv[3 if x == 3 else 1] if (y + 2) % 4 != 3 else sv[0])
    btex('silver_chain', chain)

    lan = Tex()
    LC = [hexc(c) for c in LUMEN]
    for y in range(16):
        for x in range(16):
            if x < 6 and 2 <= y < 9:
                if x in (0, 5) or y in (2, 8): lan.set(x, y, sv[0])
                else: lan.set(x, y, LC[4] if (x, y) in ((2, 4), (3, 5)) else LC[3] if (x + y) % 3 else LC[2])
            elif x < 4 and y < 2:
                lan.set(x, y, sv[1] if y == 0 else sv[0])
            elif x < 6 and 9 <= y < 15:
                lan.set(x, y, sv[0] if (x in (0, 5) or y in (9, 14)) else sv[2])
            elif 11 <= x < 13:
                lan.set(x, y, sv[1 + (y % 2)])
    btex('crystal_lantern', lan)

    btex('brazier_side', B.bricks(['#1e1e22', '#2a2a30', '#36363e', '#44444e'], '#121214', 50, bw=16, bh=4))
    emb = B.stone(['#2a0e08', '#6a1e08', '#b0400c', '#e8801e', '#ffd060'], 51, 50, 1)
    btex('brazier_embers', emb)
    btex('candelabra_metal', B.stone(['#5a4a22', '#7a6430', '#9a8040', '#bca054', '#e0c878'], 52, 30, 2))
    btex('candle_wax', B.stone(['#c8c0b0', '#d8d2c4', '#e6e1d6', '#f0ece4', '#faf8f4'], 53, 20, 2))
    btex('gargoyle_statue', B.stone(['#1c1c22', '#26262e', '#30303a', '#3c3c48', '#4a4a58'], 54, 34))
    urn = B.stone(MARBLE, 55, 20, 2)
    for x in range(16):
        urn.set(x, 4, hexc(CRIMSON[1])); urn.set(x, 5, hexc(CRIMSON[2])); urn.set(x, 10, hexc(CRIMSON[1]))
        if x % 4 == 1: urn.set(x, 7, hexc('#8d96a6')); urn.set(x + 1, 8, hexc('#8d96a6'))
    btex('funerary_urn', urn)
    tap = Tex()
    r = random.Random(56)
    for y in range(16):
        for x in range(16):
            c = hexc('#33333d') if (x + y) % 2 else hexc('#2d2d36')
            if x in (0, 15) or y == 0: c = hexc(CRIMSON[1])
            elif x in (1, 14) or y == 1: c = hexc('#c9a64a')
            tap.set(x, y, c)
    B.stamp(tap, ["....aa....", "..aaRRaa..", ".aRbbbbRa.", "aRbbwwbbRa", ".aRbbbbRa.", "..aaRRaa..", "....aa...."],
            {'a': '#c9a64a', 'R': CRIMSON[1], 'b': CRIMSON[2], 'w': CRIMSON[4]}, 3, 4)
    for x in range(1, 15, 2):
        tap.set(x, 15, (0, 0, 0, 0)); tap.set(x + 1, 14, hexc('#c9a64a'))
    btex('ashen_tapestry', tap)

    btex('echo_flower', I.simple_map(["", "", "", "......p.p.......", ".....pPwPp......", "......PcP.......", ".....pPpPp......",
                                      "......p.p.......", ".......s........", "......ls........", ".....l.s........", ".......s.l......",
                                      ".......sl.......", ".......s........", ".......s........"],
                                     {'p': '#5a48c8', 'P': '#9a8cff', 'w': '#f0ecff', 'c': '#ffffff', 's': '#45523f', 'l': '#6a7a60'}, outline=False))
    btex('withered_grass', I.simple_map(["", "", "", "", "..g......G......", "..g...g..G...g..", "...G..g.g....g..", "...g...gg...G...",
                                         ".g.g...g..g.g...", ".G..g..G..g.g.g.", "..g.g.g...gg..g.", "..g..gG...g..G..", "...g.g..g.g..g..",
                                         "...gg...g.G.g...", "....g...g..gg...", "....d...d..d...."],
                                        {'g': '#8a8478', 'G': '#a8a294', 'd': '#5e5a52'}, outline=False))
    bush = [["", "", "", "", "", "", "", "", "", "......l.l.......", ".....lDl.l......", "....l.lDl.l.....", ".....lDDDl......", "......lDl.......", ".......D........"],
            ["", "", "", "", "", "......l..l......", "....l.lDl.l.....", "...lDlDDDlDl....", "..l.DDlDlDD.l...", "...lDDDDDDDl....", "....lDlDDlD.....", ".....lDDDl......", "......DDD.......", ".......D........"],
            ["", ".....l..l.l.....", "...l.lDlDlDl....", "..lDlDDDDDDl.l..", ".lDDDlDrDDDDl...", "..lDDDDDDlDDDl..", ".lDDlDDDDDrDDl..", "..lDDDrDDDDDl...", "...lDDDDDlDDl...", "..lDlDDDDDDDl...", "...lDDDDDDDl....", "....lDDlDDl.....", ".....lDDDl......", "......DDD.......", ".......D........"],
            ["", ".....l..l.l.....", "...l.lDlRlDl....", "..lDlRrDDDDl.l..", ".lDDDlDRrDRDl...", "..lDRrDDDlDRrl..", ".lDDlDDRrDDDDl..", "..lRrDDDDRrDl...", "...lDDRrDlDDl...", "..lDlDDDDRrDl...", "...lDRrDDDDl....", "....lDDlDDl.....", ".....lDDDl......", "......DDD.......", ".......D........"]]
    for i, rows in enumerate(bush):
        btex(f'ash_berry_bush_stage{i}', I.simple_map(rows, {'l': '#7a7670', 'D': '#524e4a', 'r': CRIMSON[1], 'R': CRIMSON[3]}, outline=False))

    # ---------------- Fase 2
    cs = B.stone(DEEP, 60, 20)
    r = random.Random(61)
    for _ in range(4):
        x, y = r.randrange(16), r.randrange(16)
        for _ in range(7):
            cs.set(x % 16, y % 16, hexc(CRIMSON[r.choice((1, 2, 2, 3))])); x += r.choice((-1, 0, 1)); y += r.choice((-1, 0, 1))
    btex('corrupted_stone', cs)
    btex('corrupted_lumen_block', B.crystal(CRIMSON, 62, 7))
    bud = B.crystal(CRIMSON, 63, 7)
    B.stamp(bud, ["..ww..", ".wbbw.", "wbddbw", "wbddbw", ".wbbw.", "..ww.."], {'w': CRIMSON[4], 'b': CRIMSON[3], 'd': CRIMSON[0]}, 5, 5)
    btex('budding_corrupted_lumen', bud)
    btex('corrupted_lumen_cluster', B.cluster_sprite(CRIMSON[1:], 'cluster'))
    btex('small_corrupted_lumen_bud', B.cluster_sprite(CRIMSON[1:], 'small'))
    btex('lumen_crystal_block', B.crystal(LUMEN, 64, 8))
    lamp = B.framed(B.crystal(LUMEN[1:], 65, 6), '#8d96a6')
    for (x, y) in ((7, 7), (8, 8), (7, 8), (8, 7)): lamp.set(x, y, hexc('#ffffff'))
    btex('lumen_lamp', lamp)
    btex('umbral_mushroom', I.simple_map(["", "", "", "", "....mmmmmm......", "...mMMwMMMm.....", "..mMwMMMMMMm....", "..mMMMMwMMMm....",
                                          "..dddddddddd....", ".....ss.........", ".....ss...mmm...", ".....ss..mMwMm..", ".....ss..ddddd..",
                                          "....ssss...s....", "...........s...."],
                                         {'m': '#3a2a7a', 'M': '#6a4ac8', 'w': '#c9a6ff', 'd': '#241a4a', 's': '#8a84a0'}, outline=False))
    alt_top = B.framed(B.stone(MARBLE, 66, 20, 2), '#8d96a6')
    B.stamp(alt_top, ["...ww...", "..wggw..", ".wgLLgw.", "wgLLLLgw", "wgLLLLgw", ".wgLLgw.", "..wggw..", "...ww..."],
            {'w': '#8d96a6', 'g': LUMEN[2], 'L': LUMEN[4]}, 4, 4)
    btex('vigil_altar_top', alt_top)
    alt_side = B.bricks(MARBLE, '#9a9488', 67, bw=8, bh=4)
    for x in range(16): alt_side.set(x, 0, hexc('#8d96a6')); alt_side.set(x, 15, hexc('#5d6472'))
    for (x, y) in ((7, 6), (8, 6), (7, 7), (8, 7), (6, 7), (9, 7), (7, 8), (8, 8)): alt_side.set(x, y, hexc(LUMEN[3]))
    btex('vigil_altar_side', alt_side)

    # ---------------- Fase 3
    sm_top = B.planks(PLANK, 70)
    for x in range(16):
        for y in (0, 15): sm_top.set(x, y, hexc('#2a2622'))
    B.stamp(sm_top, ["..ssss..", ".sSSSSs.", "sSSwwSSs", ".sSSSSs.", "..ssss.."], {'s': sv[0], 'S': sv[2], 'w': sv[4]}, 4, 5)
    btex('silversmith_table_top', sm_top)
    sm_side = B.planks(PLANK, 71)
    for x in range(16): sm_side.set(x, 0, hexc('#2a2622')); sm_side.set(x, 4, hexc('#2a2622'))
    for (x, y) in ((3, 8), (4, 8), (5, 9), (11, 7), (12, 8), (11, 9), (12, 10)): sm_side.set(x, y, sv[3])
    btex('silversmith_table_side', sm_side)
    btex('silversmith_table_bottom', B.planks(PLANK, 72))
    btex('summoning_pedestal', B.bricks(['#141420', '#1c1c2c', '#24243a', '#2e2e48'], '#0a0a12', 73, bw=8, bh=4))
    pt = B.framed(B.stone(['#141420', '#1c1c2c', '#24243a', '#2e2e48'], 74, 20), '#0a0a12')
    B.stamp(pt, ["..rrrr..", ".rRRRRr.", "rRbwwbRr", "rRwbbwRr", "rRwbbwRr", "rRbwwbRr", ".rRRRRr.", "..rrrr.."],
            {'r': CRIMSON[0], 'R': CRIMSON[1], 'b': CRIMSON[2], 'w': CRIMSON[4]}, 4, 4)
    btex('summoning_pedestal_top', pt)
    ub = B.bricks(['#16141c', '#201d28', '#2a2634', '#363042', '#443c52'], '#0a080e', 75, bw=16, bh=8, rows_off=[0, 0], noise=False)
    for i in range(3, 13): ub.set(i, 3, hexc(CRIMSON[2])); ub.set(i, 11, hexc(CRIMSON[2]))
    btex('umbral_block', ub)

    # ---------------- Fase 4
    vs = B.stone(VEIL, 80, 34)
    btex('veil_stone', vs)
    vm = B.stone(VEIL, 81, 20)
    r = random.Random(82)
    for y in range(16):
        for x in range(16):
            if r.random() < 0.55: vm.set(x, y, hexc(r.choice(['#5a2a6e', '#7a3a8e', '#9a4aae', '#6a2a7e'])))
    for _ in range(5): vm.set(r.randrange(16), r.randrange(16), hexc('#e0a0ff'))
    btex('veil_moss', vm)
    btex('veil_stone_bricks', B.bricks(VEIL, '#120a1e', 83, bw=8, bh=8))
    btex('eclipsium_ore', B.ore(B.stone(VEIL, 84, 34), ECLIPSIUM[1:], 85))
    eb = B.bricks(ECLIPSIUM, '#120a1e', 86, bw=16, bh=8, rows_off=[0, 0], noise=False)
    for i in range(2, 14): eb.set(i, 3, hexc(ECLIPSIUM[4])); eb.set(15 - i, 11, hexc(ECLIPSIUM[4]))
    btex('eclipsium_block', eb)


def items():
    tools = ('sword', 'pickaxe', 'axe', 'shovel', 'hoe')
    mats = {'silver': ('#b9c2cf', None, '#6c5ae0'), 'lumen': ('#9b84f0', {'a': '#3b2814', 'b': '#684a28', 'c': '#8f6a3a'}, '#c9a6ff'),
            'umbral': ('#4e4860', {'a': '#141218', 'b': '#2a2630', 'c': '#403a48'}, '#c23b5a'),
            'eclipsium': ('#a04ac0', {'a': '#141218', 'b': '#2a2630', 'c': '#403a48'}, '#ffd060')}
    for m, (base, handle, acc) in mats.items():
        import tools3 as T3
        for t in tools:
            itex(f'{m}_{t}', T3.make(m, t))
        gold, gem, curved = {'silver': ('#c9a64a', '#c23b5a', False), 'lumen': ('#e0e8ff', '#6ab0ff', False),
                             'umbral': ('#7a1a36', '#ff3a5a', True), 'eclipsium': ('#ffd060', '#ff6ae0', False)}[m]
        itex(f'{m}_sword', I.ornate_sword(base if m != 'silver' else '#c3cad6', gold, gem, curved=curved))
        for piece in ('helmet', 'chestplate', 'leggings', 'boots'):
            itex(f'{m}_{piece}', T3.armor_icon(m, piece))
    itex('raw_silver', I.material('raw', '#9aa2b0'))
    itex('silver_ingot', I.material('ingot', '#b9c2cf'))
    itex('silver_nugget', I.material('nugget', '#b9c2cf'))
    itex('corrupted_shard', I.material('shard', '#b02d4c'))
    itex('corrupted_lumen_shard', I.material('gem', '#b02d4c'))
    itex('lumen_shard', I.material('gem', '#9b84f0'))
    itex('hollow_steel', I.material('scrap', '#6a6878'))
    itex('shadow_essence', I.material('orb', '#3a2a5a'))
    itex('umbral_ingot', I.material('ingot', '#4e4860'))
    itex('raw_eclipsium', I.material('raw', '#7a3a9a'))
    itex('eclipsium_ingot', I.material('ingot', '#a04ac0'))
    itex('colossus_core', I.material('core', '#9b84f0'))
    itex('crystal_heart', I.material('core', '#c23b5a'))
    itex('echo_of_lumen', I.material('orb', '#b39cff'))
    itex('primordial_star', I.simple_map(["", ".......w........", ".......4........", "......343.......", "......343.......", ".w3443www4434w..",
                                          "...33www4w33....", "....34www43.....", "....3w434w3.....", "...3w4.3.4w3....", "..34.......43...",
                                          ".3...........3.."], {'w': '#fffbe0', '4': '#ffe070', '3': '#e0a030'}))
    itex('lumen_staff', I.staff('#9b84f0'))
    itex('ash_scythe', I.scythe('#d0c8bc'))
    itex('hammer_of_the_fallen', I.hammer('#4e4860'))
    itex('echo_dagger', I.dagger('#c9a6ff'))
    itex('vigil_bow', I.bow())
    itex('veil_key', I.simple_map(I.KEY, {'4': '#c9a6ff', 'w': '#ffffff', '3': '#7a4ac0'}))
    itex('ash_crown', I.simple_map(I.CROWN, {'4': '#d8d2c4', '3': '#9a948a', '2': '#6a645c', 'R': '#b02d4c', 'G': '#9b84f0'}))
    itex('silver_golem_core', I.simple_map(["", "", "", ".....ssssss.....", "....sSSSSSSs....", "...sSwLLLLSSs...", "...sSLLwwLLSs...",
                                            "...sSLLwwLLSs...", "...sSLLLLLLSs...", "....sSSSSSSs....", ".....ssssss....."],
                                           {'s': '#5d6472', 'S': '#b9c2cf', 'L': '#9b84f0', 'w': '#e8e0ff'}))
    itex('wisp_lantern', I.simple_map(I.LANTERN_ITEM, {'s': '#8d96a6', 'm': '#5d6472', 'M': '#b9c2cf', 'C': '#6ab0ff', 'c': '#e6f4ff'}))
    for f in ('ash_berries', 'vigil_bread', 'raw_venison', 'cooked_venison', 'ash_berry_pie', 'venison_stew', 'umbral_mushroom_stew', 'lumen_fruit'):
        itex(f, I.food(f))
    itex('echo_flower_tea', I.bottle('#8f84e0', '#d4ceff'))
    itex('ashen_wine', I.bottle('#5a0f22', '#a8324e'))
    itex('eclipse_elixir', I.bottle('#3d1f5c', '#e090ff'))
    itex('raven_feather', I.simple_map(I.FEATHER, {'F': '#14131a', '4': '#2a2836', 'f': '#5a5080'}))
    itex('ash_dust', I.simple_map(I.DUST, {'d': '#6e6862', 'D': '#a8a29a', 'w': '#d8d2c8'}))
    itex('deer_antler', I.simple_map(I.ANTLER, {'a': '#d8cdb8', 'A': '#8a7f6c'}))
    itex('silver_chain', I.simple_map(["", "", ".......X........", "......X.X.......", ".......X........", ".......Y........", "......Y.Y.......",
                                       ".......Y........", ".......X........", "......X.X.......", ".......X........", ".......Y........", "......Y.Y.......", ".......Y........"],
                                      {'X': '#d4dbe5', 'Y': '#9aa3b2'}))
    itex('crystal_lantern', I.simple_map(I.LANTERN_ITEM, {'s': '#9aa3b2', 'm': '#5d6472', 'M': '#b9c2cf', 'C': '#b39cff', 'c': '#f0e8ff'}))
    itex('ash_door', I.simple_map(["....dddddddd....", "....dPPPPPPd....", "....dP.PP.Pd....", "....dP.PP.Pd....", "....dPPPPPPd....",
                                   "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPsd....", "....dPPPPPPd....",
                                   "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPPd....", "....dddddddd...."],
                                  {'d': '#3a3530', 'P': PLANK[3], 's': '#d4dbe5'}, outline=False))

    # capas de armadura 64x32 para cada material
    for m, (base, _, acc) in mats.items():
        for layer in (1, 2):
            armor_layer(m, base, acc, layer)


def armor_layer(name, base, acc, layer):
    t = Tex(64, 32)
    P = ramp(base, 5, spread=0.6)
    A = ramp(acc, 3)
    r = random.Random(sum(map(ord, name)) + layer)
    def rect(x0, y0, w, h, d):
        # caja de UV: (x0,y0) con dimensiones w,h,d (formato box-uv)
        faces = [(x0 + d, y0, w, d, 3), (x0 + d + w, y0, w, d, 1), (x0, y0 + d, d, h, 1), (x0 + d, y0 + d, w, h, 2),
                 (x0 + d + w, y0 + d, d, h, 1), (x0 + 2 * d + w, y0 + d, w, h, 1)]
        for fx, fy, fw, fh, tone in faces:
            for yy in range(fh):
                for xx in range(fw):
                    c = P[tone + (1 if yy == 0 else 0) - (1 if yy == fh - 1 or xx == fw - 1 else 0)]
                    if r.random() < 0.08: c = P[max(0, tone - 1)]
                    t.set(fx + xx, fy + yy, c)
    if layer == 1:
        rect(0, 0, 8, 8, 8)       # casco
        for x in range(10, 14): t.set(x, 12, A[0]); t.set(x, 13, A[0])  # visor
        t.set(12, 9, A[2]); t.set(11, 9, A[1])
        rect(16, 16, 8, 12, 4)    # torso
        for y in range(22, 27): t.set(23, y, A[1]); t.set(24, y, A[2])
        rect(40, 16, 4, 12, 4)    # brazo
        rect(0, 16, 4, 12, 4)     # botas
        for x in range(0, 16): t.set(x, 31, P[0])
    else:
        rect(16, 16, 8, 12, 4)    # cinturon/piernas
        rect(0, 16, 4, 12, 4)
        for x in range(16, 40): t.set(x, 20, A[1])
    t.save(f'{G.A}/textures/models/armor/{name}_layer_{layer}.png')


if __name__ == '__main__':
    blocks()
    items()
    print('textures v2 ok')
