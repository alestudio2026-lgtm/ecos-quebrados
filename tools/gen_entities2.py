"""Los 16 mobs de Ecos Quebrados con estilo detallado (capas, placas, pelaje, ojos expresivos, cristales)."""
from geo2 import *

# ================================================================== helpers humanoides
def legs(m, mat, parent=None, h=12, w=4):
    m.bone('right_leg', [-2, h, 0], parent).cube([-2 - w / 2 - 0.0, 0, -2], [w, h, 4], mat)
    m.bone('left_leg', [2, h, 0], parent).cube([2 - w / 2, 0, -2], [w, h, 4], mat)

def arms(m, mat, parent='body', top=24, h=12, w=4):
    m.bone('right_arm', [-5, top - 2, 0], parent).cube([-4 - w, top - h, -2], [w, h, 4], mat)
    m.bone('left_arm', [5, top - 2, 0], parent).cube([4, top - h, -2], [w, h, 4], mat)

def strips(m, prefix, parent, xs, z, top, length, mat, depth=1, width=2):
    names = []
    for i, x in enumerate(xs):
        n = f'{prefix}_{i}'
        m.bone(n, [x + width / 2, top, z + depth / 2], parent).cube([x, top - length + (i % 2), z], [width, length - (i % 2), depth],
                                                                    Mat(mat.style, mat.base, mat.accent, mat.glow, True, mat.seed + i))
        names.append(n)
    return names

def humanoid_anims(cloak=(), front=(), arm_rest=(0, 0), walk_len=1.0, extra=None, sword_arm=True):
    ra, la = arm_rest
    walk = {
        'right_leg': swing(None, walk_len, 30, 0)['rotation'] and swing(None, walk_len, 30, 0),
        'left_leg': swing(None, walk_len, 30, 3.14159),
        'right_arm': swing(None, walk_len, 22, 3.14159, offset=ra),
        'left_arm': swing(None, walk_len, 22, 0, offset=la),
        'body': {'position': kf(0, [0, 0, 0], walk_len / 4, [0, 0.4, 0], walk_len / 2, [0, 0, 0], walk_len * 3 / 4, [0, 0.4, 0], walk_len, [0, 0, 0])},
    }
    idle = {
        'body': {'position': kf(0, [0, 0, 0], 1.5, [0, 0.25, 0], 3.0, [0, 0, 0])},
        'head': {'rotation': kf(0, [0, 0, 0], 1.0, [3, 8, 0], 2.0, [0, -6, 0], 3.0, [0, 0, 0])},
        'right_arm': swing(None, 3.0, 3, 0, axis=2, offset=0) if ra == 0 else {'rotation': kf(0, [ra, 0, 0], 1.5, [ra + 4, 0, 0], 3.0, [ra, 0, 0])},
        'left_arm': swing(None, 3.0, 3, 3.14, axis=2, offset=0) if la == 0 else {'rotation': kf(0, [la, 0, 0], 1.5, [la + 4, 0, 0], 3.0, [la, 0, 0])},
    }
    for i, c in enumerate(cloak):
        walk[c] = swing(None, walk_len, 6, i * 0.7, offset=16)
        idle[c] = swing(None, 3.0, 3, i * 0.9, offset=3)
    for i, c in enumerate(front):
        walk[c] = swing(None, walk_len, 14, i * 1.3 + 3.14, offset=-4)
        idle[c] = swing(None, 3.0, 2, i * 0.9, offset=-1)
    anims = {'idle': anim(3.0, idle), 'walk': anim(walk_len, walk),
             'attack': anim(0.5, {'right_arm': {'rotation': kf(0, [ra, 0, 0], 0.15, [-135, 15, 0], 0.3, [10, -10, 0], 0.5, [ra, 0, 0])},
                                  'body': {'rotation': kf(0, [0, 0, 0], 0.15, [0, -12, 0], 0.3, [4, 14, 0], 0.5, [0, 0, 0])}}, loop=False)}
    if extra:
        anims.update(extra)
    return anims

CAST = anim(0.8, {'right_arm': {'rotation': kf(0, [0, 0, 0], 0.25, [-150, 0, -15], 0.6, [-150, 0, -15], 0.8, [0, 0, 0])},
                  'left_arm': {'rotation': kf(0, [0, 0, 0], 0.25, [-150, 0, 15], 0.6, [-150, 0, 15], 0.8, [0, 0, 0])},
                  'head': {'rotation': kf(0, [0, 0, 0], 0.3, [-20, 0, 0], 0.8, [0, 0, 0])}}, loop=False)
SUMMON = anim(1.2, {'right_arm': {'rotation': kf(0, [0, 0, 0], 0.3, [-170, 0, -40], 0.9, [-170, 0, -40], 1.2, [0, 0, 0])},
                    'left_arm': {'rotation': kf(0, [0, 0, 0], 0.3, [-170, 0, 40], 0.9, [-170, 0, 40], 1.2, [0, 0, 0])},
                    'body': {'rotation': kf(0, [0, 0, 0], 0.3, [-10, 0, 0], 0.9, [-10, 0, 0], 1.2, [0, 0, 0])}}, loop=False)

# ================================================================== ERMITANO (ranger encapuchado)
def hermit():
    m = Model('hermit', 128, 128)
    ROBE, STEEL, LEATH, DARK = '#7a2e2a', '#8a96aa', '#6a4a30', '#3a2a24'
    m.bone('body', [0, 24, 0]).cube([-4, 12, -2], [8, 12, 4], cloth(ROBE, seed=1), inflate=0.25)
    b = m.bone('belt', [0, 13, 0], 'body').cube([-4, 12, -2], [8, 2, 4], leather(LEATH, accent='#c9ced8'), inflate=0.5)
    m.bone('strap', [0, 20, 0], 'body').cube([-4, 14, -2], [2, 10, 4], leather(DARK), inflate=0.4, pivot=[0, 19, 0], rotation=[0, 0, 32])
    m.bone('head', [0, 24, 0], 'body').cube([-4, 24, -4], [8, 8, 8], cloth(ROBE, seed=2, face=Face('hood', '#ffcf6a', eyes=((2, 4), (5, 4)), size=(1, 1))), inflate=0.5)
    m.bone('hood_tip', [0, 31, 3], 'head').cube([-2, 28, 3], [4, 4, 3], cloth(ROBE, seed=3), inflate=0.3)
    arms(m, plate(STEEL, accent='#c9ced8'))
    m.bone('right_pauldron', [-6, 23, 0], 'right_arm').cube([-9, 21, -3], [5, 3, 6], plate(STEEL, seed=4), inflate=0.2)
    m.bone('left_pauldron', [6, 23, 0], 'left_arm').cube([4, 21, -3], [5, 3, 6], cloth(ROBE, seed=5), inflate=0.2)
    m.bone('right_bracer', [-6, 14, 0], 'right_arm').cube([-8, 12, -2], [4, 4, 4], leather(LEATH), inflate=0.3)
    lan = m.bone('lantern', [7, 12, 0], 'left_arm')
    lan.cube([5.5, 9, -1.5], [3, 1, 3], plate('#5d6472'))
    lan.cube([5.5, 4, -1.5], [3, 5, 3], glowing('#f0902a'), inflate=0.1)
    lan.cube([5.5, 3, -1.5], [3, 1, 3], plate('#5d6472'))
    lan.cube([6.5, 10, -0.5], [1, 2, 1], plate('#8d96a6'))
    legs(m, cloth(DARK, seed=6))
    m.bone('right_boot', [-2, 3, 0], 'right_leg').cube([-4, 0, -2], [4, 4, 4], plate(STEEL), inflate=0.3)
    m.bone('left_boot', [2, 3, 0], 'left_leg').cube([0, 0, -2], [4, 4, 4], plate(STEEL), inflate=0.3)
    cl = strips(m, 'cloak', 'body', [-5, -3, -1, 1, 3], 2.6, 24, 22, cloth(ROBE, seed=7))
    fr = strips(m, 'robe', 'body', [-4.5, -2.5, 0.5, 2.5], -3.0, 12, 9, cloth(ROBE, seed=8))
    q = m.bone('quiver', [2, 20, 3], 'body')
    q.cube([0, 14, 3], [3, 9, 3], leather(LEATH), pivot=[1.5, 18, 4.5], rotation=[0, 0, -25])
    for i in range(3):
        q.cube([0.5 + i * 0.8, 22, 3.8], [1, 4, 1], bone('#d8cdb8'), pivot=[1.5, 18, 4.5], rotation=[0, 0, -25])
    save(m, humanoid_anims(cl, fr))

# ================================================================== CABALLERO HUECO
def hollow_knight():
    m = Model('hollow_knight', 128, 128)
    STEEL, DSTEEL, CLOAK, LEATH = '#7a7e8a', '#4a4c58', '#34323e', '#5a3e2a'
    m.bone('body', [0, 24, 0]).cube([-4, 12, -2], [8, 12, 4], plate(STEEL, seed=1, accent='#c23b5a'), inflate=0.5)
    m.bone('belt', [0, 13, 0], 'body').cube([-4, 12, -2], [8, 2, 4], leather(LEATH, accent='#d4dbe5'), inflate=0.8)
    m.bone('head', [0, 24, 0], 'body').cube([-4, 24, -4], [8, 8, 8], plate(STEEL, seed=2, face=Face('slit', '#7ad8ff', eyes=((1, 3),), size=(6, 1))), inflate=0.3)
    m.bone('crest', [0, 32, 0], 'head').cube([-0.5, 31, -5], [1, 3, 10], cloth('#7a1a36', seed=3))
    arms(m, plate(STEEL, seed=4))
    m.bone('right_pauldron', [-6, 23, 0], 'right_arm').cube([-9.5, 20, -3], [6, 4, 6], plate(DSTEEL, seed=5, accent='#c9ced8'), inflate=0.2)
    m.bone('left_pauldron', [6, 23, 0], 'left_arm').cube([3.5, 20, -3], [6, 4, 6], plate(DSTEEL, seed=6, accent='#c9ced8'), inflate=0.2)
    sw = m.bone('sword', [-6, 12, 0], 'right_arm')
    sw.cube([-6.5, 10, -1], [1, 3, 2], leather('#2a1f18'))
    sw.cube([-7, 9.5, -3.5], [2, 1, 7], plate('#c9a64a'))
    sw.cube([-6.5, 9.5, -16.5], [1, 1, 13], plate('#c9ced8', seed=7))
    sw.cube([-6.5, 10.5, -15.5], [1, 1, 12], plate('#e6eaf0', seed=8))
    sh = m.bone('shield', [8.5, 18, 0], 'left_arm')
    sh.cube([8.2, 11, -4], [1, 11, 8], plate(DSTEEL, seed=9, face=None))
    sh.cube([9.2, 14, -1], [1, 4, 2], crystal('#c23b5a', seed=10))
    legs(m, plate(STEEL, seed=11))
    cl = strips(m, 'cloak', 'body', [-4, -2, 0, 2], 2.8, 24, 21, cloth(CLOAK, seed=12))
    ft = strips(m, 'tasset', 'body', [-4.5, -1, 2.5], -3.2, 12, 5, plate(DSTEEL, seed=13), width=2)
    extra = {'block': anim(0.6, {'left_arm': {'rotation': kf(0, [0, 0, 0], 0.15, [-80, -30, 0], 0.45, [-80, -30, 0], 0.6, [0, 0, 0])}}, loop=False)}
    save(m, humanoid_anims(cl, ft, arm_rest=(-15, 0), extra=extra))

# ================================================================== HERALDO DEL ECLIPSE (doctor de la peste)
def eclipse_herald():
    m = Model('eclipse_herald', 128, 128)
    COAT, HAT, MASK, LEATH = '#4a4458', '#2a2834', '#d8d0c0', '#5a3e2a'
    m.bone('body', [0, 24, 0]).cube([-4, 12, -2], [8, 12, 4], cloth(COAT, seed=1), inflate=0.4)
    m.bone('belt', [0, 13, 0], 'body').cube([-4, 12, -2], [8, 2, 4], leather(LEATH, accent='#c9a64a'), inflate=0.7)
    h = m.bone('head', [0, 24, 0], 'body')
    h.cube([-4, 24, -4], [8, 8, 8], skin('#2a2832', face=Face('glow', '#ff3a6a', eyes=((1, 3), (5, 3)), size=(2, 1))))
    h.cube([-1.5, 25, -9], [3, 3, 5], bone(MASK, seed=2), pivot=[0, 26, -4], rotation=[-18, 0, 0])
    m.bone('hat_brim', [0, 32, 0], 'head').cube([-6.5, 31.5, -6.5], [13, 1, 13], cloth(HAT, seed=3))
    m.bone('hat_top', [0, 33, 0], 'head').cube([-4, 32.5, -4], [8, 5, 8], cloth(HAT, seed=4, trim='#7a1a36'))
    m.bone('collar', [0, 24, 0], 'body').cube([-5, 21, -3], [10, 4, 6], cloth(HAT, seed=5), inflate=0.2)
    arms(m, cloth(COAT, seed=6))
    m.bone('right_glove', [-6, 13, 0], 'right_arm').cube([-8, 12, -2], [4, 3, 4], leather('#3a2a20'), inflate=0.3)
    m.bone('left_glove', [6, 13, 0], 'left_arm').cube([4, 12, -2], [4, 3, 4], leather('#3a2a20'), inflate=0.3)
    legs(m, cloth(HAT, seed=7))
    cl = strips(m, 'coat_back', 'body', [-5, -3, -1, 1, 3], 2.5, 24, 24, cloth(COAT, seed=8))
    fr = strips(m, 'coat_front', 'body', [-5, -3, 1, 3], -3.0, 14, 13, cloth(COAT, seed=9))
    sd = strips(m, 'coat_side', 'body', [-5.2, 4.2], -1.0, 14, 13, cloth(COAT, seed=10), depth=2, width=1)
    save(m, humanoid_anims(cl, fr + sd, arm_rest=(-45, -45), extra={'cast': CAST, 'summon': SUMMON}))

# ================================================================== SOMBRA ERRANTE
def shadow_wanderer():
    m = Model('shadow_wanderer', 128, 128)
    SH = '#15121c'
    m.bone('body', [0, 26, 0]).cube([-4, 14, -2], [8, 12, 4], cloth(SH, seed=1, ragged=True), inflate=0.3)
    m.bone('head', [0, 26, 0], 'body').cube([-4, 26, -4], [8, 9, 8], cloth(SH, seed=2, face=Face('hood', '#ff3a9a', eyes=((2, 4), (5, 4)), size=(1, 2))), inflate=0.4)
    m.bone('hood_tip', [0, 34, 3], 'head').cube([-1.5, 31, 3], [3, 4, 4], cloth(SH, seed=3), pivot=[0, 33, 4], rotation=[30, 0, 0])
    m.bone('right_arm', [-5, 24, 0], 'body').cube([-7, 8, -1.5], [3, 17, 3], cloth(SH, seed=4, ragged=True))
    m.bone('left_arm', [5, 24, 0], 'body').cube([4, 8, -1.5], [3, 17, 3], cloth(SH, seed=5, ragged=True))
    m.bone('right_claw', [-5.5, 8, 0], 'right_arm').cube([-7, 5, -1.5], [3, 3, 1], glowing('#9a3aff'))
    m.bone('left_claw', [5.5, 8, 0], 'left_arm').cube([4, 5, -1.5], [3, 3, 1], glowing('#9a3aff'))
    legs(m, void(), h=12)
    cl = strips(m, 'shroud_b', 'body', [-5, -3, -1, 1, 3], 2.3, 26, 25, cloth(SH, seed=6))
    fr = strips(m, 'shroud_f', 'body', [-5, -3, -1, 1, 3], -3.2, 15, 14, cloth(SH, seed=7))
    anims = humanoid_anims(cl, fr, arm_rest=(-20, -20), walk_len=1.6)
    anims['idle']['bones']['body'] = {'position': kf(0, [0, 0.5, 0], 1.5, [0, 1.5, 0], 3.0, [0, 0.5, 0])}
    save(m, anims)

# ================================================================== MARCHITO
def withered():
    m = Model('withered', 128, 128)
    SKIN, RAG, CR = '#6e6878', '#2f2b36', '#c23b5a'
    m.bone('body', [0, 24, 0], rotation=[10, 0, 0]).cube([-4, 12, -2], [8, 12, 4], cloth(RAG, seed=1, ragged=True))
    m.bone('head', [0, 24, 0], 'body').cube([-4, 24, -4], [8, 8, 8], skin(SKIN, seed=2, face=Face('glow', '#ff6a8a', eyes=((1, 3), (5, 3)), size=(2, 2), mouth=(2, 6, 4, '#1a1418'))))
    c = m.bone('crystals', [0, 22, 2], 'body')
    c.cube([-3, 18, 1.5], [2, 5, 2], crystal(CR, seed=3), pivot=[-2, 20, 2.5], rotation=[25, 0, -20])
    c.cube([0, 20, 1.5], [2, 6, 2], crystal(CR, seed=4), pivot=[1, 22, 2.5], rotation=[35, 0, 10])
    c.cube([2, 16, 1.5], [1, 3, 1], crystal(CR, seed=5), pivot=[2.5, 17, 2], rotation=[30, 0, 30])
    m.bone('head_crystal', [1, 31, 0], 'head').cube([1, 31, -2], [2, 4, 2], crystal(CR, seed=6), pivot=[2, 31, -1], rotation=[0, 0, 15])
    arms(m, skin(SKIN, seed=7))
    m.bone('arm_crystal', [6, 18, 2], 'left_arm').cube([5, 16, 1.5], [2, 3, 2], crystal(CR, seed=8), pivot=[6, 17, 2.5], rotation=[30, 0, 0])
    legs(m, cloth('#24212a', seed=9, ragged=True))
    rg = strips(m, 'rag', 'body', [-4, -1, 2], 2.2, 13, 6, cloth(RAG, seed=10))
    save(m, humanoid_anims(rg, (), arm_rest=(-75, -70), walk_len=1.2))

# ================================================================== REINA CENIZA (alta)
def ash_queen():
    m = Model('ash_queen', 128, 128)
    GOWN, SKIN, CR, GOLD = '#b8b2aa', '#d8d0c8', '#c23b5a', '#c9a64a'
    m.bone('body', [0, 30, 0]).cube([-4, 18, -2.5], [8, 12, 5], cloth(GOWN, seed=1, trim=CR), inflate=0.2)
    m.bone('mantle', [0, 30, 0], 'body').cube([-6, 26, -3.5], [12, 4, 7], cloth('#7a1a36', seed=2), inflate=0.2)
    h = m.bone('head', [0, 30, 0], 'body')
    h.cube([-4, 30, -4], [8, 8, 8], skin(SKIN, seed=3, face=Face('glow', '#ff4a3a', eyes=((1, 3), (5, 3)), size=(2, 1), mouth=(3, 6, 2, '#7a1a36'))))
    h.cube([-4, 30, 3], [8, 10, 2], cloth('#9a948a', seed=4, ragged=True))
    cr = m.bone('crown', [0, 38, 0], 'head')
    for i, x in enumerate((-4, -1.5, 1, 3.5)):
        cr.cube([x, 38, -4.2], [1, 3 + (i % 2) * 2, 1], crystal(CR, seed=5 + i))
    cr.cube([-4.2, 37.5, -4.2], [8, 1, 8], plate(GOLD, seed=9), inflate=0.2)
    m.bone('right_arm', [-5, 28, 0], 'body').cube([-7, 16, -1.5], [3, 13, 3], cloth(GOWN, seed=10))
    m.bone('left_arm', [5, 28, 0], 'body').cube([4, 16, -1.5], [3, 13, 3], cloth(GOWN, seed=11))
    st = m.bone('staff', [-5.5, 17, 0], 'right_arm')
    st.cube([-6, 0, -0.5], [1, 30, 1], leather('#2a1f18'))
    st.cube([-7, 29, -1.5], [3, 4, 3], crystal(CR, seed=12))
    legs(m, cloth('#9a948a', seed=13), h=18)
    gb = strips(m, 'gown_b', 'body', [-5, -3, -1, 1, 3], 2.4, 20, 20, cloth(GOWN, seed=14))
    gf = strips(m, 'gown_f', 'body', [-5, -3, -1, 1, 3], -3.6, 19, 19, cloth(GOWN, seed=15))
    tp = anim(0.6, {'body': {'rotation': kf(0, [0, 0, 0], 0.3, [0, 180, 0], 0.6, [0, 360, 0])}}, loop=False)
    save(m, humanoid_anims(gb, gf, arm_rest=(-10, 0), walk_len=1.4, extra={'cast': CAST, 'summon': SUMMON, 'teleport': tp}))

# ================================================================== GARGOLA
def gargoyle():
    m = Model('gargoyle', 128, 128)
    ST, DK, EYE = '#3c3c48', '#26262e', '#ff3a9a'
    body = m.bone('body', [0, 14, 0], rotation=[25, 0, 0])
    body.cube([-5, 10, -3], [10, 10, 7], stone(ST, seed=1))
    h = m.bone('head', [0, 20, -2], 'body')
    h.cube([-4, 19, -9], [8, 7, 7], stone(ST, seed=2, face=Face('glow', EYE, eyes=((1, 2), (5, 2)), size=(2, 1), mouth=(2, 5, 4, '#0a0a10'))))
    h.cube([-2, 19, -12], [4, 3, 3], stone(DK, seed=3))
    h.cube([-5, 24, -6], [2, 4, 2], bone('#c9c2b8', seed=4), pivot=[-4, 25, -5], rotation=[-20, 0, -25])
    h.cube([3, 24, -6], [2, 4, 2], bone('#c9c2b8', seed=5), pivot=[4, 25, -5], rotation=[-20, 0, 25])
    m.bone('right_wing', [-4, 18, 3], 'body').cube([-14, 10, 3], [10, 12, 1], stone(DK, seed=6), pivot=[-4, 18, 3], rotation=[0, -30, 0])
    m.bone('left_wing', [4, 18, 3], 'body').cube([4, 10, 3], [10, 12, 1], stone(DK, seed=7), pivot=[4, 18, 3], rotation=[0, 30, 0])
    m.bone('right_arm', [-6, 18, -1], 'body').cube([-9, 6, -3], [3, 12, 4], stone(ST, seed=8))
    m.bone('left_arm', [6, 18, -1], 'body').cube([6, 6, -3], [3, 12, 4], stone(ST, seed=9))
    m.bone('right_leg', [-3, 8, 0]).cube([-6, 0, -3], [5, 8, 6], stone(ST, seed=10))
    m.bone('left_leg', [3, 8, 0]).cube([1, 0, -3], [5, 8, 6], stone(ST, seed=11))
    m.bone('tail', [0, 11, 4], 'body').cube([-1, 4, 4], [2, 8, 2], stone(DK, seed=12), pivot=[0, 11, 5], rotation=[40, 0, 0])
    wing_flap = lambda L, a: {'right_wing': swing(None, L, a, 0, axis=1, offset=-25), 'left_wing': swing(None, L, a, 3.14159, axis=1, offset=25)}
    idle = {'head': {'rotation': kf(0, [0, 0, 0], 1.5, [0, 15, 0], 3.0, [0, 0, 0])}}
    idle.update(wing_flap(3.0, 5))
    walk = {'right_leg': swing(None, 0.8, 28, 0), 'left_leg': swing(None, 0.8, 28, 3.14), 'right_arm': swing(None, 0.8, 25, 3.14),
            'left_arm': swing(None, 0.8, 25, 0)}
    walk.update(wing_flap(0.8, 10))
    statue = anim(2.0, {'right_wing': {'rotation': kf(0, [0, 10, 0])}, 'left_wing': {'rotation': kf(0, [0, -10, 0])},
                        'right_arm': {'rotation': kf(0, [-30, 0, 0])}, 'left_arm': {'rotation': kf(0, [-30, 0, 0])}})
    awaken = anim(1.0, {'right_wing': {'rotation': kf(0, [0, 10, 0], 0.4, [0, -70, 0], 1.0, [0, -25, 0])},
                        'left_wing': {'rotation': kf(0, [0, -10, 0], 0.4, [0, 70, 0], 1.0, [0, 25, 0])},
                        'head': {'rotation': kf(0, [0, 0, 0], 0.4, [-30, 0, 0], 1.0, [0, 0, 0])}}, loop=False)
    attack = anim(0.5, {'right_arm': {'rotation': kf(0, [0, 0, 0], 0.15, [-120, 0, 0], 0.3, [20, 0, 0], 0.5, [0, 0, 0])},
                        'left_arm': {'rotation': kf(0, [0, 0, 0], 0.2, [-120, 0, 0], 0.35, [20, 0, 0], 0.5, [0, 0, 0])}}, loop=False)
    save(m, {'idle': anim(3.0, idle), 'walk': anim(0.8, walk), 'statue': statue, 'awaken': awaken, 'attack': attack})

# ================================================================== cuadrupedos
def quad_walk(L, amp, legs_=('front_left_leg', 'back_right_leg', 'front_right_leg', 'back_left_leg')):
    d = {}
    for i, n in enumerate(legs_):
        d[n] = swing(None, L, amp, 0 if i < 2 else 3.14159)
    return d

def crystal_fox():
    m = Model('crystal_fox', 128, 64)
    FUR, FUR2, CR = '#ddd4f0', '#b8a8e0', '#9b84f0'
    body = m.bone('body', [0, 7, 0])
    body.cube([-3, 4, -4], [6, 5, 8], fur(FUR, seed=1))
    body.cube([-2.5, 3.5, -4.5], [5, 3, 3], fur('#f4f0fa', seed=2))
    h = m.bone('head', [0, 8, -4], 'body')
    h.cube([-4, 5, -10], [8, 7, 6], fur(FUR, seed=3, face=Face('cute', '#6a5ac0', eyes=((1, 2), (5, 2)), size=(2, 2), blush='#f0a0c0', mouth=(3, 6, 2, '#5a4a7a'))))
    h.cube([-1.5, 5, -12], [3, 2, 2], fur('#f4f0fa', seed=4))
    h.cube([-0.5, 6.5, -12.2], [1, 1, 1], flat('#2a2236'))
    for side, x in (('l', 2), ('r', -4)):
        e = m.bone(f'ear_{side}', [x + 1, 12, -7], 'head')
        e.cube([x, 12, -8], [2, 3, 2], fur(FUR2, seed=5))
        e.cube([x + 0.5, 15, -7.5], [1, 2, 1], crystal(CR, seed=6))
    m.bone('mane', [0, 10, -4], 'head').cube([-4.5, 4, -5], [9, 6, 2], fur('#f4f0fa', seed=7, ragged=True))
    t = m.bone('tail', [0, 8, 4], 'body')
    t.cube([-2, 5, 4], [4, 4, 7], fur(FUR, seed=8), pivot=[0, 8, 4], rotation=[-25, 0, 0])
    t.cube([-1.5, 8.5, 9.5], [3, 3, 3], crystal(CR, seed=9), pivot=[0, 8, 4], rotation=[-25, 0, 0])
    for n, x, z in (('front_left_leg', 1, -2.5), ('front_right_leg', -3, -2.5), ('back_left_leg', 1, 2.5), ('back_right_leg', -3, 2.5)):
        m.bone(n, [x + 1, 4, z]).cube([x, 0, z - 1], [2, 4, 2], fur(FUR2, seed=10))
    idle = {'tail': swing(None, 2.0, 15, 0, axis=1), 'head': {'rotation': kf(0, [0, 0, 0], 1.0, [0, 0, 8], 2.0, [0, 0, 0])},
            'ear_l': swing(None, 2.0, 6, 0, axis=2), 'ear_r': swing(None, 2.0, 6, 1.5, axis=2)}
    walk = quad_walk(0.6, 30)
    walk['tail'] = swing(None, 0.6, 20, 0, axis=1)
    walk['body'] = {'position': kf(0, [0, 0, 0], 0.15, [0, 0.5, 0], 0.3, [0, 0, 0], 0.45, [0, 0.5, 0], 0.6, [0, 0, 0])}
    sit = anim(1.0, {'body': {'rotation': kf(0, [-20, 0, 0]), 'position': kf(0, [0, -1.5, 0])},
                     'back_left_leg': {'rotation': kf(0, [-70, 0, 0])}, 'back_right_leg': {'rotation': kf(0, [-70, 0, 0])},
                     'front_left_leg': {'rotation': kf(0, [20, 0, 0])}, 'front_right_leg': {'rotation': kf(0, [20, 0, 0])},
                     'head': {'rotation': kf(0, [20, 0, 0])}, 'tail': swing(None, 1.0, 10, 0, axis=1)})
    save(m, {'idle': anim(2.0, idle), 'walk': anim(0.6, walk), 'sit': sit})

def crystal_stalker():
    m = Model('crystal_stalker', 128, 128)
    FUR, CR, DK = '#3a2a32', '#c23b5a', '#241a20'
    body = m.bone('body', [0, 14, 0])
    body.cube([-5, 9, -9], [10, 9, 18], fur(FUR, seed=1))
    body.cube([-5.5, 8, -10], [11, 10, 6], fur(DK, seed=2, ragged=True))
    for i, (x, z, rx, rz, s) in enumerate(((-2, -6, -20, -15, 6), (1, -3, -25, 15, 7), (-1, 0, -30, -10, 8), (2, 3, -35, 20, 6), (-2, 6, -40, -15, 5))):
        body.cube([x, 17, z], [2, s, 2], crystal(CR, seed=3 + i), pivot=[x + 1, 17, z + 1], rotation=[rx, 0, rz])
    h = m.bone('head', [0, 15, -9], 'body')
    h.cube([-4, 11, -16], [8, 7, 7], fur(FUR, seed=10, face=Face('glow', '#ff3a6a', eyes=((1, 2), (5, 2)), size=(2, 1))))
    h.cube([-2.5, 11, -20], [5, 4, 4], fur(DK, seed=11, face=Face('glow', '#e6e0d6', eyes=((0, 3), (4, 3)), size=(1, 1), glow=False)))
    h.cube([-4, 17, -12], [2, 4, 2], crystal(CR, seed=12), pivot=[-3, 18, -11], rotation=[-20, 0, -20])
    h.cube([2, 17, -12], [2, 4, 2], crystal(CR, seed=13), pivot=[3, 18, -11], rotation=[-20, 0, 20])
    m.bone('tail', [0, 16, 9], 'body').cube([-1.5, 10, 9], [3, 7, 3], crystal(CR, seed=14), pivot=[0, 16, 10], rotation=[45, 0, 0])
    for n, x, z in (('front_left_leg', 2, -6), ('front_right_leg', -4.5, -6), ('back_left_leg', 2, 6), ('back_right_leg', -4.5, 6)):
        m.bone(n, [x + 1.25, 10, z]).cube([x, 0, z - 1.5], [3, 10, 3], fur(DK, seed=15))
    idle = {'tail': swing(None, 3.0, 8, 0, axis=1), 'head': {'rotation': kf(0, [0, 0, 0], 1.5, [5, 10, 0], 3.0, [0, 0, 0])},
            'body': {'position': kf(0, [0, 0, 0], 1.5, [0, -0.3, 0], 3.0, [0, 0, 0])}}
    walk = quad_walk(0.8, 28)
    walk['head'] = swing(None, 0.8, 4, 0)
    attack = anim(0.5, {'head': {'rotation': kf(0, [0, 0, 0], 0.15, [-25, 0, 0], 0.3, [20, 0, 0], 0.5, [0, 0, 0])},
                        'body': {'position': kf(0, [0, 0, 0], 0.15, [0, 0, -2], 0.5, [0, 0, 0])}}, loop=False)
    charge = anim(0.75, dict(quad_walk(0.25, 50), body={'rotation': kf(0, [8, 0, 0], 0.75, [8, 0, 0])}), loop=False)
    save(m, {'idle': anim(3.0, idle), 'walk': anim(0.8, walk), 'attack': attack, 'charge': charge})

def quartz_spider():
    m = Model('quartz_spider', 128, 64)
    Q, DK, CR = '#e6e0d6', '#8a847a', '#c23b5a'
    body = m.bone('body', [0, 6, 0])
    body.cube([-3, 4, -4], [6, 5, 7], plate(Q, seed=1))
    ab = m.bone('abdomen', [0, 7, 3], 'body')
    ab.cube([-5, 3, 3], [10, 8, 10], plate(Q, seed=2, accent=CR))
    ab.cube([-1, 10.5, 5], [2, 1, 6], crystal(CR, seed=3))
    ab.cube([-3, 11, 7], [2, 3, 2], crystal('#b39cff', seed=4), pivot=[-2, 11, 8], rotation=[20, 0, -20])
    ab.cube([1, 11, 6], [2, 4, 2], crystal('#b39cff', seed=5), pivot=[2, 11, 7], rotation=[15, 0, 20])
    m.bone('head', [0, 6, -4], 'body').cube([-3, 3, -8], [6, 5, 4], plate(DK, seed=6, face=Face('glow', CR, eyes=((1, 1), (4, 1), (0, 2), (5, 2), (2, 3), (3, 3)), size=(1, 1))))
    legs_names = []
    for i in range(4):
        for side, sgn in (('l', 1), ('r', -1)):
            n = f'leg_{side}{i}'
            z = -3 + i * 2
            angle_y = (-35 + i * 23) * sgn
            leg = m.bone(n, [3 * sgn, 6, z], 'body', rotation=[0, angle_y, -35 * sgn])
            x0 = 3 if sgn > 0 else -15
            leg.cube([x0, 5, z - 0.5], [12, 1, 1], plate(DK, seed=7 + i))
            legs_names.append(n)
    walk = {}
    for i, n in enumerate(legs_names):
        walk[n] = swing(None, 0.5, 18, (i % 2) * 3.14159 + (i // 2) * 0.8, axis=1, offset=0)
    idle = {'abdomen': {'rotation': kf(0, [0, 0, 0], 1.5, [4, 0, 0], 3.0, [0, 0, 0])}}
    attack = anim(0.4, {'head': {'rotation': kf(0, [0, 0, 0], 0.15, [20, 0, 0], 0.4, [0, 0, 0])},
                        'body': {'position': kf(0, [0, 0, 0], 0.15, [0, 0, -2], 0.4, [0, 0, 0])}}, loop=False)
    save(m, {'idle': anim(3.0, idle), 'walk': anim(0.5, walk), 'attack': attack})

# ================================================================== CUERVO / CIERVO
def raven():
    m = Model('raven', 64, 64)
    BLK, BLK2, BEAK = '#16151b', '#24222c', '#3a3640'
    body = m.bone('body', [0, 4, 0])
    body.cube([-2, 2, -3], [4, 4, 6], fur(BLK2, seed=1))
    body.cube([-1.5, 2, -3.5], [3, 2, 2], fur('#2e2a3a', seed=2))
    h = m.bone('head', [0, 6, -3], 'body')
    h.cube([-1.5, 5, -6], [3, 3, 3], fur(BLK, seed=3, face=Face('glow', '#d83a5a', eyes=((0, 1), (2, 1)), size=(1, 1))))
    h.cube([-0.5, 5.5, -8], [1, 1, 2], bone(BEAK, seed=4))
    h.cube([-1, 8, -5], [2, 1, 2], fur(BLK, seed=5, ragged=True))
    m.bone('tail', [0, 5, 3], 'body').cube([-1.5, 4, 3], [3, 1, 4], fur(BLK, seed=6, ragged=True))
    m.bone('left_wing', [2, 6, -2], 'body').cube([2, 2, -2.5], [1, 4, 6], fur(BLK, seed=7, ragged=True))
    m.bone('right_wing', [-2, 6, -2], 'body').cube([-3, 2, -2.5], [1, 4, 6], fur(BLK, seed=8, ragged=True))
    m.bone('left_leg', [1, 2, 0]).cube([0.5, 0, -0.5], [1, 2, 1], bone(BEAK))
    m.bone('right_leg', [-1, 2, 0]).cube([-1.5, 0, -0.5], [1, 2, 1], bone(BEAK))
    anims = {
        'idle': anim(3.0, {'head': {'rotation': kf(0, [0, 0, 0], 0.6, [12, 0, 0], 0.9, [0, 0, 0], 1.8, [0, 25, 0], 2.4, [0, -15, 0], 3.0, [0, 0, 0])},
                           'tail': swing(None, 3.0, 6, 0)}),
        'walk': anim(0.5, {'body': {'position': kf(0, [0, 0, 0], 0.15, [0, 1, 0], 0.3, [0, 0, 0], 0.5, [0, 0, 0])}}),
        'fly': anim(0.4, {'body': {'rotation': kf(0, [-10, 0, 0], 0.4, [-10, 0, 0])},
                          'left_wing': {'rotation': kf(0, [0, 0, -70], 0.2, [0, 0, 25], 0.4, [0, 0, -70])},
                          'right_wing': {'rotation': kf(0, [0, 0, 70], 0.2, [0, 0, -25], 0.4, [0, 0, 70])},
                          'left_leg': {'rotation': kf(0, [60, 0, 0])}, 'right_leg': {'rotation': kf(0, [60, 0, 0])}}),
    }
    save(m, anims)

def ashen_deer():
    m = Model('ashen_deer', 128, 64)
    FUR, FUR_D, BELLY, ANT = '#8a8580', '#6a6662', '#d8d2c6', '#e0d6c2'
    body = m.bone('body', [0, 13, 0])
    body.cube([-4, 10, -8], [8, 7, 16], fur(FUR, seed=1))
    body.cube([-3.5, 9.5, -8.5], [7, 6, 4], fur(BELLY, seed=2, ragged=True))
    neck = m.bone('neck', [0, 16, -7], 'body', rotation=[-15, 0, 0])
    neck.cube([-2, 15, -10], [4, 8, 4], fur(FUR, seed=3))
    neck.cube([-2.5, 14, -10.5], [5, 5, 2], fur(BELLY, seed=4, ragged=True))
    h = m.bone('head', [0, 23, -8], 'neck')
    h.cube([-2.5, 21, -13], [5, 5, 6], fur(FUR, seed=5, face=Face('cute', '#2a2626', eyes=((0, 1), (4, 1)), size=(1, 2))))
    h.cube([-1.5, 21, -16], [3, 3, 3], fur(FUR_D, seed=6, face=Face('glow', '#1a1414', eyes=((1, 0),), size=(1, 1), glow=False)))
    h.cube([-4.5, 25, -10], [2, 1, 1], fur(FUR_D, seed=7))
    h.cube([2.5, 25, -10], [2, 1, 1], fur(FUR_D, seed=8))
    a = m.bone('antlers', [0, 26, -9], 'head')
    for c in ([-2.5, 26, -10, 1, 5, 1], [-5.5, 29, -10, 3, 1, 1], [-5.5, 30, -10, 1, 3, 1], [-3.5, 31, -11, 1, 2, 1],
              [1.5, 26, -10, 1, 5, 1], [2.5, 29, -10, 3, 1, 1], [4.5, 30, -10, 1, 3, 1], [2.5, 31, -11, 1, 2, 1]):
        a.cube(c[:3], c[3:], bone(ANT, seed=9))
    a.cube([-5.5, 33, -10], [1, 1, 1], crystal('#9b84f0', seed=10))
    a.cube([4.5, 33, -10], [1, 1, 1], crystal('#9b84f0', seed=11))
    m.bone('tail', [0, 16, 8], 'body').cube([-1, 14, 8], [2, 3, 2], fur(BELLY, seed=12))
    for n, x, z in (('front_left_leg', 3, -6), ('front_right_leg', -3, -6), ('back_left_leg', 3, 6), ('back_right_leg', -3, 6)):
        leg = m.bone(n, [x, 10, z])
        leg.cube([x - 1.5, 2, z - 1.5], [3, 8, 3], fur(FUR_D, seed=13))
        leg.cube([x - 1.5, 0, z - 1.5], [3, 2, 3], flat('#2e2a28'), inflate=0.05)
    w = quad_walk(1.0, 22)
    w['neck'] = swing(None, 1.0, 4, 0)
    r = quad_walk(0.5, 45)
    r['body'] = {'position': kf(0, [0, 0, 0], 0.25, [0, 1.5, 0], 0.5, [0, 0, 0])}
    r['tail'] = {'rotation': kf(0, [-40, 0, 0])}
    idle = {'neck': {'rotation': kf(0, [0, 0, 0], 2.0, [0, 0, 0], 2.8, [55, 0, 0], 5.2, [55, 0, 0], 6.0, [0, 0, 0], 8.0, [0, 0, 0])},
            'head': {'rotation': kf(0, [0, 0, 0], 3.2, [6, 0, 0], 3.6, [0, 0, 0], 4.0, [6, 0, 0], 4.4, [0, 0, 0], 7.0, [0, 20, 0], 8.0, [0, 0, 0])},
            'tail': {'rotation': kf(0, [0, 0, 0], 1.0, [-30, 0, 0], 1.2, [0, 0, 0], 6.5, [0, 0, 0], 6.7, [-30, 0, 0], 6.9, [0, 0, 0])}}
    save(m, {'idle': anim(8.0, idle), 'walk': anim(1.0, w), 'run': anim(0.5, r)})

# ================================================================== GOLEM DE PLATA / FUEGO FATUO
def silver_golem():
    m = Model('silver_golem', 128, 128)
    S, DS, CORE = '#b9c2cf', '#7d8695', '#9b84f0'
    body = m.bone('body', [0, 26, 0])
    body.cube([-7, 14, -4], [14, 12, 8], plate(S, seed=1, accent='#5b4b9a'))
    body.cube([-5, 12, -3], [10, 3, 6], plate(DS, seed=2))
    body.cube([-2, 19, -5], [4, 4, 1], crystal(CORE, seed=3))
    m.bone('head', [0, 26, -1], 'body').cube([-3, 26, -5], [6, 6, 6], plate(S, seed=4, face=Face('glow', '#c9a6ff', eyes=((1, 2), (4, 2)), size=(1, 1))))
    m.bone('right_arm', [-8, 25, 0], 'body').cube([-12, 6, -3], [5, 19, 6], plate(S, seed=5))
    m.bone('left_arm', [8, 25, 0], 'body').cube([7, 6, -3], [5, 19, 6], plate(S, seed=6))
    m.bone('right_shoulder', [-9, 26, 0], 'right_arm').cube([-13, 23, -4], [7, 3, 8], plate(DS, seed=7))
    m.bone('left_shoulder', [9, 26, 0], 'left_arm').cube([6, 23, -4], [7, 3, 8], plate(DS, seed=8))
    m.bone('right_leg', [-3, 12, 0]).cube([-6, 0, -3], [5, 12, 6], plate(DS, seed=9))
    m.bone('left_leg', [3, 12, 0]).cube([1, 0, -3], [5, 12, 6], plate(DS, seed=10))
    idle = {'right_arm': swing(None, 3.0, 3, 0, axis=0), 'left_arm': swing(None, 3.0, 3, 3.14, axis=0),
            'body': {'position': kf(0, [0, 0, 0], 1.5, [0, 0.3, 0], 3.0, [0, 0, 0])}}
    walk = {'right_leg': swing(None, 1.2, 25, 0), 'left_leg': swing(None, 1.2, 25, 3.14), 'right_arm': swing(None, 1.2, 18, 3.14), 'left_arm': swing(None, 1.2, 18, 0)}
    attack = anim(0.6, {'right_arm': {'rotation': kf(0, [0, 0, 0], 0.2, [-110, 0, 0], 0.35, [10, 0, 0], 0.6, [0, 0, 0])},
                        'left_arm': {'rotation': kf(0, [0, 0, 0], 0.2, [-110, 0, 0], 0.35, [10, 0, 0], 0.6, [0, 0, 0])}}, loop=False)
    sit = anim(1.0, {'body': {'position': kf(0, [0, -6, 0])}, 'right_leg': {'rotation': kf(0, [-80, 20, 0])}, 'left_leg': {'rotation': kf(0, [-80, -20, 0])}})
    save(m, {'idle': anim(3.0, idle), 'walk': anim(1.2, walk), 'attack': attack, 'sit': sit})

def wisp():
    m = Model('wisp', 64, 64)
    C = '#6ab0ff'
    core = m.bone('core', [0, 4, 0])
    core.cube([-2, 2, -2], [4, 4, 4], glowing(C, face=Face('cute', '#3a6ad0', eyes=((0, 1), (3, 1)), size=(1, 1))))
    core.cube([-1, 6, -1], [2, 2, 2], glowing('#bfe0ff'))
    core.cube([-0.5, 8, -0.5], [1, 1, 1], glowing('#e6f4ff'))
    orb = m.bone('orbit', [0, 4, 0], 'core')
    for i, (x, z) in enumerate(((3, 0), (-4, 0), (0, 3), (0, -4))):
        orb.cube([x, 3 + (i % 2), z], [1, 1, 1], glowing('#bfe0ff'))
    m.bone('tail', [0, 2, 0], 'core').cube([-1, -1, -1], [2, 3, 2], glowing('#3a80e0'))
    idle = {'core': {'position': kf(0, [0, 0, 0], 1.0, [0, 1, 0], 2.0, [0, 0, 0])},
            'orbit': {'rotation': kf(0, [0, 0, 0], 1.0, [0, 180, 0], 2.0, [0, 360, 0])},
            'tail': swing(None, 2.0, 15, 0, axis=2)}
    save(m, {'idle': anim(2.0, idle)})

# ================================================================== JEFES
def fractured_colossus():
    m = Model('fractured_colossus', 256, 256)
    ST, DK, CR = '#6e6878', '#4a4656', '#b39cff'
    body = m.bone('body', [0, 40, 0])
    body.cube([-14, 34, -8], [28, 26, 16], stone(ST, seed=1, accent=CR))
    body.cube([-10, 26, -6], [20, 9, 12], stone(DK, seed=2))
    body.cube([-4, 44, -9], [8, 8, 2], crystal(CR, seed=3))
    for i, (x, y, z, s, rx, rz) in enumerate(((-12, 58, -4, 10, -10, -25), (-6, 59, 2, 13, 20, -8), (2, 58, -2, 11, 10, 15), (9, 57, 3, 9, 25, 30), (-2, 50, 7, 8, 50, 0))):
        body.cube([x, y, z], [4, s, 4], crystal(CR, seed=4 + i), pivot=[x + 2, y, z + 2], rotation=[rx, 0, rz])
    h = m.bone('head', [0, 60, -3], 'body')
    h.cube([-6, 58, -12], [12, 10, 11], stone(ST, seed=10, face=Face('glow', '#e6dcff', eyes=((2, 4), (8, 4)), size=(2, 2), mouth=(3, 8, 6, '#1a1620'))))
    h.cube([-4, 68, -9], [3, 5, 3], crystal(CR, seed=11), pivot=[-2.5, 68, -7.5], rotation=[0, 0, -20])
    h.cube([1, 68, -9], [3, 6, 3], crystal(CR, seed=12), pivot=[2.5, 68, -7.5], rotation=[0, 0, 20])
    ra = m.bone('right_arm', [-16, 56, 0], 'body')
    ra.cube([-26, 16, -6], [11, 42, 12], stone(ST, seed=13))
    ra.cube([-27, 10, -7], [13, 8, 14], stone(DK, seed=14))
    ra.cube([-24, 52, -3], [4, 12, 4], crystal(CR, seed=15), pivot=[-22, 56, -1], rotation=[0, 0, 30])
    la = m.bone('left_arm', [16, 56, 0], 'body')
    la.cube([15, 16, -6], [11, 42, 12], stone(ST, seed=16))
    la.cube([14, 10, -7], [13, 8, 14], stone(DK, seed=17))
    la.cube([20, 52, -3], [4, 12, 4], crystal(CR, seed=18), pivot=[22, 56, -1], rotation=[0, 0, -30])
    m.bone('right_leg', [-7, 26, 0]).cube([-13, 0, -6], [11, 26, 12], stone(DK, seed=19))
    m.bone('left_leg', [7, 26, 0]).cube([2, 0, -6], [11, 26, 12], stone(DK, seed=20))
    idle = {'body': {'position': kf(0, [0, 0, 0], 2.0, [0, 0.8, 0], 4.0, [0, 0, 0])},
            'right_arm': swing(None, 4.0, 3, 0, axis=2), 'left_arm': swing(None, 4.0, 3, 3.14, axis=2),
            'head': {'rotation': kf(0, [0, 0, 0], 2.0, [5, 10, 0], 4.0, [0, 0, 0])}}
    walk = {'right_leg': swing(None, 1.6, 22, 0), 'left_leg': swing(None, 1.6, 22, 3.14), 'right_arm': swing(None, 1.6, 14, 3.14),
            'left_arm': swing(None, 1.6, 14, 0), 'body': {'rotation': swing(None, 1.6, 4, 0, axis=2)['rotation']}}
    attack = anim(0.7, {'right_arm': {'rotation': kf(0, [0, 0, 0], 0.25, [-120, 0, 0], 0.45, [15, 0, 0], 0.7, [0, 0, 0])}}, loop=False)
    slam = anim(1.0, {'right_arm': {'rotation': kf(0, [0, 0, 0], 0.5, [-170, 0, 0], 0.7, [-20, 0, 0], 1.0, [0, 0, 0])},
                      'left_arm': {'rotation': kf(0, [0, 0, 0], 0.5, [-170, 0, 0], 0.7, [-20, 0, 0], 1.0, [0, 0, 0])},
                      'body': {'rotation': kf(0, [0, 0, 0], 0.5, [-12, 0, 0], 0.7, [18, 0, 0], 1.0, [0, 0, 0])}}, loop=False)
    volley = anim(0.8, {'right_arm': {'rotation': kf(0, [0, 0, 0], 0.3, [-90, 0, -20], 0.6, [-90, 0, -20], 0.8, [0, 0, 0])},
                        'left_arm': {'rotation': kf(0, [0, 0, 0], 0.3, [-90, 0, 20], 0.6, [-90, 0, 20], 0.8, [0, 0, 0])}}, loop=False)
    roar = anim(1.5, {'head': {'rotation': kf(0, [0, 0, 0], 0.4, [-35, 0, 0], 1.1, [-35, 0, 0], 1.5, [0, 0, 0])},
                      'right_arm': {'rotation': kf(0, [0, 0, 0], 0.4, [-40, 0, 50], 1.1, [-40, 0, 50], 1.5, [0, 0, 0])},
                      'left_arm': {'rotation': kf(0, [0, 0, 0], 0.4, [-40, 0, -50], 1.1, [-40, 0, -50], 1.5, [0, 0, 0])}}, loop=False)
    save(m, {'idle': anim(4.0, idle), 'walk': anim(1.6, walk), 'attack': attack, 'slam': slam, 'volley': volley, 'roar': roar})

def first_echo():
    m = Model('first_echo', 256, 256)
    SH, CR, EYE = '#140f20', '#b39cff', '#ff6ae0'
    body = m.bone('body', [0, 30, 0])
    body.cube([-10, 18, -6], [20, 20, 12], cloth(SH, seed=1, trim='#5a3a9a'), inflate=0.5)
    body.cube([-3, 26, -7], [6, 6, 1], crystal(EYE, seed=2))
    h = m.bone('head', [0, 38, 0], 'body')
    h.cube([-7, 38, -7], [14, 13, 14], cloth(SH, seed=3, face=Face('hood', EYE, eyes=((3, 5), (8, 5)), size=(3, 2))), inflate=0.5)
    h.cube([-3, 47, 4], [6, 6, 5], cloth(SH, seed=4), pivot=[0, 49, 6], rotation=[35, 0, 0])
    cr = m.bone('horn_crown', [0, 51, 0], 'head')
    for i, (x, rz, s) in enumerate(((-7, -35, 9), (-3, -12, 12), (1, 12, 12), (5, 35, 9))):
        cr.cube([x, 50, -2], [2, s, 2], crystal(CR, seed=5 + i), pivot=[x + 1, 50, -1], rotation=[-10, 0, rz])
    m.bone('right_arm', [-11, 36, 0], 'body').cube([-15, 14, -3], [5, 23, 6], cloth(SH, seed=10, ragged=True))
    m.bone('left_arm', [11, 36, 0], 'body').cube([10, 14, -3], [5, 23, 6], cloth(SH, seed=11, ragged=True))
    m.bone('right_hand', [-12.5, 14, 0], 'right_arm').cube([-15, 10, -3], [5, 4, 6], crystal(CR, seed=12))
    m.bone('left_hand', [12.5, 14, 0], 'left_arm').cube([10, 10, -3], [5, 4, 6], crystal(CR, seed=13))
    tails = strips(m, 'veil', 'body', [-10, -6, -2, 2, 6], -5.0, 18, 18, cloth(SH, seed=14), depth=11, width=4)
    orb = m.bone('orbit', [0, 30, 0])
    for i, (x, z) in enumerate(((22, 0), (-24, 0), (0, 22), (0, -24))):
        orb.cube([x, 28 + (i % 2) * 4, z], [3, 6, 3], crystal(CR, seed=20 + i), pivot=[x + 1.5, 31, z + 1.5], rotation=[0, 45, 20])
    idle = {'body': {'position': kf(0, [0, 0, 0], 2.0, [0, 2, 0], 4.0, [0, 0, 0])},
            'orbit': {'rotation': kf(0, [0, 0, 0], 2.0, [0, 180, 0], 4.0, [0, 360, 0]), 'position': kf(0, [0, 0, 0], 2.0, [0, 2, 0], 4.0, [0, 0, 0])},
            'right_arm': swing(None, 4.0, 6, 0, axis=2, offset=8), 'left_arm': swing(None, 4.0, 6, 3.14, axis=2, offset=-8)}
    for i, t in enumerate(tails):
        idle[t] = swing(None, 4.0, 8, i * 0.8, offset=4)
    pulse = anim(1.2, {'right_arm': {'rotation': kf(0, [0, 0, 0], 0.4, [-60, 0, 70], 0.9, [-60, 0, 70], 1.2, [0, 0, 0])},
                       'left_arm': {'rotation': kf(0, [0, 0, 0], 0.4, [-60, 0, -70], 0.9, [-60, 0, -70], 1.2, [0, 0, 0])},
                       'head': {'rotation': kf(0, [0, 0, 0], 0.4, [-25, 0, 0], 0.9, [-25, 0, 0], 1.2, [0, 0, 0])}}, loop=False)
    save(m, {'idle': anim(4.0, idle), 'walk': anim(4.0, idle), 'attack': CAST, 'cast': CAST, 'summon': SUMMON, 'pulse': pulse})


ALL = [hermit, hollow_knight, eclipse_herald, shadow_wanderer, withered, ash_queen, gargoyle, crystal_fox, crystal_stalker,
       quartz_spider, raven, ashen_deer, silver_golem, wisp, fractured_colossus, first_echo]

if __name__ == '__main__':
    for f in ALL:
        f()
    print('entities v2 ok')
