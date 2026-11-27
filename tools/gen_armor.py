"""Armaduras 3D (GeckoLib) con piezas que sobresalen: hombreras, crestas, cristales, capas."""
import json, os
from geo2 import *

def base(m, head, body, arm, leg, boot, head_size=(8, 8, 8)):
    """Estructura estandar de huesos de armadura GeckoLib con materiales distintos por pieza."""
    hw, hh, hd = head_size
    m.bone('bipedHead', [0, 24, 0])
    m.bone('armorHead', [0, 24, 0], 'bipedHead').cube([-hw / 2, 24, -hd / 2], [hw, hh, hd], head, inflate=1.0)
    m.bone('bipedBody', [0, 24, 0])
    m.bone('armorBody', [0, 24, 0], 'bipedBody').cube([-4, 12, -2], [8, 12, 4], body, inflate=1.01)
    m.bone('bipedRightArm', [-4, 22, 0])
    m.bone('armorRightArm', [-4, 22, 0], 'bipedRightArm').cube([-8, 12, -2], [4, 12, 4], arm, inflate=1.0)
    m.bone('bipedLeftArm', [4, 22, 0])
    m.bone('armorLeftArm', [4, 22, 0], 'bipedLeftArm').cube([4, 12, -2], [4, 12, 4], arm, inflate=1.0)
    m.bone('bipedLeftLeg', [-1.9, 12, 0])
    m.bone('armorLeftLeg', [-1.9, 12, 0], 'bipedLeftLeg').cube([0, 0, -2], [4, 12, 4], leg, inflate=0.51)
    m.bone('armorLeftBoot', [-1.9, 12, 0], 'bipedLeftLeg').cube([0, 0, -2], [4, 4, 4], boot, inflate=1.0)
    m.bone('bipedRightLeg', [1.9, 12, 0])
    m.bone('armorRightLeg', [-2.1, 12, 0], 'bipedRightLeg').cube([-4, 0, -2], [4, 12, 4], leg, inflate=0.51)
    m.bone('armorRightBoot', [1.9, 12, 0], 'bipedRightLeg').cube([-4, 0, -2], [4, 4, 4], boot, inflate=1.0)

def arms_bones(side):
    return ('armorRightArm', -1) if side == 'r' else ('armorLeftArm', 1)

def save_armor(m, anims=None):
    ad = f'{A}/geo/item/armor'
    os.makedirs(ad, exist_ok=True)
    os.makedirs(f'{A}/animations/item/armor', exist_ok=True)
    os.makedirs(f'{A}/textures/item/armor', exist_ok=True)
    with open(f'{ad}/{m.ident}.geo.json', 'w') as f:
        json.dump(m.to_json(), f, indent=1)
    with open(f'{A}/animations/item/armor/{m.ident}.animation.json', 'w') as f:
        json.dump({'format_version': '1.8.0', 'animations': anims or {'idle': anim(2.0, {})}}, f, indent=1)
    t, g = m.paint()
    t.save(f'{A}/textures/item/armor/{m.ident}.png')
    if g is None:
        from tex import Tex
        g = Tex(m.tw, m.th)
    g.save(f'{A}/textures/item/armor/{m.ident}_glowmask.png')

def sway(names, amp=4, off=6):
    return {n: swing(None, 3.0, amp, i * 0.8, offset=off) for i, n in enumerate(names)}

# ------------------------------------------------------------------ PLATA LUNAR: caballero Vigilante
def silver():
    m = Model('silver_armor', 128, 128)
    S, D, RED, GOLD = '#c3cad6', '#8d96a6', '#8a1f36', '#c9a64a'
    base(m, plate(S, seed=1, face=Face('slit', '#14141a', eyes=((1, 3), (5, 3)), size=(2, 1), glow=False)),
         plate(S, seed=2), plate(S, seed=3), Mat('plate', '#7d8695', seed=4), plate(D, seed=5))
    h = m.bone('plume', [0, 33, 1], 'armorHead')
    for i in range(4):
        h.cube([-0.5, 33 + i * 0.5, -2 + i * 2], [1, 3 - (i == 3), 2], cloth(RED, seed=10 + i), pivot=[0, 33, 1], rotation=[25 + i * 8, 0, 0])
    h.cube([-4.6, 27, -4.8], [9, 1, 1], plate(GOLD, seed=15))
    for side in ('r', 'l'):
        bn, sg = arms_bones(side)
        p = m.bone(f'{side}_pauldron', [6 * sg, 23, 0], bn)
        x0 = 4 if sg > 0 else -10
        p.cube([x0, 22, -3.5], [6, 3, 7], plate(S, seed=16), inflate=0.3)
        p.cube([x0 + (0 if sg > 0 else 0), 20, -3.5], [6, 2, 7], plate(D, seed=17), inflate=0.3, pivot=[x0 + 3, 21, 0], rotation=[0, 0, -10 * sg])
        p.cube([x0 + (5 if sg > 0 else 0), 21, -3.5], [1, 3, 7], plate(GOLD, seed=18), inflate=0.31)
    tb = m.bone('tabard', [0, 13, -3], 'armorBody')
    tb.cube([-2.5, 2, -3.2], [5, 11, 1], cloth(RED, seed=20, ragged=True, trim=GOLD))
    tb.cube([-1, 17, -3.3], [2, 3, 1], glowing('#e6eaf0'))
    tb.cube([-4.5, 12, -3.2], [9, 2, 1], leather('#5a3e2a', accent=GOLD))
    m.bone('mail_skirt', [0, 12, 0], 'armorBody').cube([-4.5, 8, -2.6], [9, 4, 5], Mat('plate', '#9aa3b2', seed=21, ragged=True))
    for side, x in (('right', -4), ('left', 0)):
        m.bone(f'{side}_greave', [x + 2, 6, -2], f'armor{side.capitalize()}Leg').cube([x, 4, -3.2], [4, 4, 1], plate(S, seed=22))
        m.bone(f'{side}_cuff', [x + 2, 4, 0], f'armor{side.capitalize()}Boot').cube([x - 0.5, 3, -2.5], [5, 1, 5], plate(GOLD, seed=23))
    save_armor(m, {'idle': anim(3.0, sway(['plume'], 3, 0))})

# ------------------------------------------------------------------ LUMEN: cristal vivo
def lumen():
    m = Model('lumen_armor', 128, 128)
    C, C2 = '#9b84f0', '#c9b8ff'
    body = Mat('crystal', C, seed=1)
    base(m, Mat('crystal', C, seed=2, face=Face('slit', '#ffffff', eyes=((1, 3),), size=(6, 1))), body, Mat('crystal', C2, seed=3),
         Mat('crystal', C, seed=4), Mat('crystal', '#7a64d0', seed=5), head_size=(8, 9, 8))
    shards = [(-3, 33, -2, 2, 6, -20, -10), (0, 33, -1, 2, 8, 5, 0), (2, 33, 0, 1, 5, 25, 10), (-1, 32, 2, 2, 4, -10, 40)]
    h = m.bone('crown_shards', [0, 33, 0], 'armorHead')
    for i, (x, y, z, w, l, rz, rx) in enumerate(shards):
        h.cube([x, y, z], [w, l, w], crystal(C2, seed=10 + i), pivot=[x + w / 2, y, z + w / 2], rotation=[rx, 0, rz])
    for side in ('r', 'l'):
        bn, sg = arms_bones(side)
        p = m.bone(f'{side}_shard_cluster', [6 * sg, 24, 0], bn)
        xs = [(7, 0, 7, 30), (6, 2, 5, 55), (8, -2, 4, 10)] if side == 'l' else [(-9, 0, 8, -30), (-8, -2, 5, -55)]
        for i, (x, z, l, rz) in enumerate(xs):
            p.cube([x, 23, z], [2, l, 2], crystal(C2, seed=20 + i), pivot=[x + 1, 23, z + 1], rotation=[0, 0, rz * (-1 if side == 'l' else -1)])
    col = m.bone('collar', [0, 24, 0], 'armorBody')
    for i, x in enumerate((-4, -2, 0, 2)):
        col.cube([x, 23, -3], [2, 3, 1], crystal(C2, seed=30 + i), pivot=[x + 1, 24, -3], rotation=[-25, 0, 0])
    bk = m.bone('back_shards', [0, 20, 3], 'armorBody')
    bk.cube([-3, 17, 3], [2, 8, 2], crystal(C2, seed=35), pivot=[-2, 18, 4], rotation=[35, 0, -15])
    bk.cube([1, 15, 3], [2, 10, 2], crystal(C2, seed=36), pivot=[2, 16, 4], rotation=[25, 0, 20])
    m.bone('heart', [0, 19, -3], 'armorBody').cube([-1.5, 17, -3.6], [3, 4, 1], crystal('#ffffff', seed=37))
    for side, x in (('right', -4), ('left', 0)):
        m.bone(f'{side}_knee_shard', [x + 2, 7, -3], f'armor{side.capitalize()}Leg').cube([x + 1, 6, -3.5], [2, 3, 1], crystal(C2, seed=38),
                                                                                           pivot=[x + 2, 7, -3], rotation=[-30, 0, 0])
    save_armor(m)

# ------------------------------------------------------------------ HIERRO UMBRIO: acero hueco y hueso
def umbral():
    m = Model('umbral_armor', 128, 128)
    S, D, BONE, CR = '#3e3848', '#26222e', '#d8d0c0', '#c23b5a'
    base(m, bone('#cfc6b4', seed=1, face=Face('glow', CR, eyes=((1, 3), (5, 3)), size=(2, 2), mouth=(2, 6, 4, '#1a1418'))),
         plate(S, seed=2), plate(D, seed=3), plate(S, seed=4), plate(D, seed=5))
    h = m.bone('horns', [0, 30, 0], 'armorHead')
    for sg in (-1, 1):
        x = 4.5 if sg > 0 else -6.5
        h.cube([x, 29, -1], [2, 3, 2], bone(BONE, seed=10), pivot=[x + 1, 29, 0], rotation=[0, 0, 40 * sg])
        h.cube([x + 2 * sg, 31, -1], [2, 4, 2], bone(BONE, seed=11), pivot=[x + 1, 31, 0], rotation=[-20, 0, 15 * sg])
    h.cube([-4.5, 23, -5.2], [9, 2, 2], bone(BONE, seed=12, face=Face('glow', '#1a1418', eyes=((1, 0), (3, 0), (5, 0), (7, 0)), size=(1, 1), glow=False)))
    ribs = m.bone('ribs', [0, 18, -3], 'armorBody')
    for i, y in enumerate((21, 19, 17, 15)):
        ribs.cube([-3.5, y, -3.3], [7, 1, 1], bone(BONE, seed=20 + i))
    ribs.cube([-0.5, 14, -3.4], [1, 9, 1], bone(BONE, seed=24))
    ribs.cube([-1, 17.5, -3.5], [2, 2, 1], glowing(CR))
    for side in ('r', 'l'):
        bn, sg = arms_bones(side)
        p = m.bone(f'{side}_spiked_pauldron', [6 * sg, 23, 0], bn)
        x0 = 4 if sg > 0 else -11
        p.cube([x0, 20, -3.5], [7, 5, 7], plate(D, seed=25, accent=CR), inflate=0.2)
        for j, z in enumerate((-2, 1)):
            p.cube([x0 + 3, 25, z], [1, 4 - j, 1], bone(BONE, seed=26 + j), pivot=[x0 + 3.5, 25, z + 0.5], rotation=[0, 0, -20 * sg])
        cl = m.bone(f'{side}_claws', [6 * sg, 12, 0], bn)
        cx = 4.5 if sg > 0 else -7.5
        for k, z in enumerate((-1.5, 0, 1.5)):
            cl.cube([cx + k, 9, z - 0.5], [1, 3, 1], bone(BONE, seed=30 + k), pivot=[cx + k + 0.5, 12, z], rotation=[-15, 0, 0])
    cape = []
    for i, x in enumerate((-4, -2, 0, 2)):
        n = f'cape_{i}'
        m.bone(n, [x + 1, 24, 3.2], 'armorBody').cube([x, 3 + (i % 2) * 2, 3.2], [2, 21 - (i % 2) * 2, 1], cloth('#1a1720', seed=34 + i, ragged=True))
        cape.append(n)
    for side, x in (('right', -4), ('left', 0)):
        m.bone(f'{side}_spike', [x + 2, 8, -3], f'armor{side.capitalize()}Leg').cube([x + 1.5, 7, -4], [1, 1, 2], bone(BONE, seed=40))
    save_armor(m, {'idle': anim(3.0, sway(cape))})

# ------------------------------------------------------------------ ECLIPSIUM: armadura celestial
def eclipsium():
    m = Model('eclipsium_armor', 128, 128)
    S, D, G, P, V = '#2a1640', '#1a0e2a', '#ffd060', '#ff6ae0', '#a04ac0'
    base(m, plate(V, seed=1, accent=G, face=Face('slit', P, eyes=((2, 3), (5, 3)), size=(1, 2))), plate(S, seed=2, accent=G),
         plate(V, seed=3), plate(S, seed=4), plate(D, seed=5))
    ec = m.bone('eclipse_disk', [0, 31, 5], 'armorHead')
    for (x, y, w, h_) in ((-4, 27, 8, 1), (-4, 38, 8, 1), (-5, 28, 1, 10), (4, 28, 1, 10), (-3, 26, 6, 1), (-3, 39, 6, 1), (-6, 30, 1, 6), (5, 30, 1, 6)):
        ec.cube([x, y, 5], [w, h_, 1], glowing(G))
    ec.cube([-4, 28, 5.5], [8, 10, 1], flat('#05030a'))
    for i, (x, y) in enumerate(((-7, 36), (6, 29), (-6, 26))):
        ec.cube([x, y, 5], [1, 1, 1], glowing('#ffffff'))
    m.bone('brow_gem', [0, 30, -4], 'armorHead').cube([-1, 29, -5.3], [2, 2, 1], crystal(P, seed=10))
    for side in ('r', 'l'):
        bn, sg = arms_bones(side)
        p = m.bone(f'{side}_wing_pauldron', [6 * sg, 23, 0], bn)
        x0 = 4 if sg > 0 else -10
        p.cube([x0, 21, -3.5], [6, 3, 7], plate(V, seed=11, accent=G), inflate=0.2)
        for j in range(3):
            p.cube([x0 + (3 if sg > 0 else 1), 22 + j * 2, 1 + j], [2, 4, 1], plate(G, seed=12 + j), pivot=[x0 + 3, 23, 1], rotation=[30 + j * 10, 0, -25 * sg])
    st = m.bone('stars', [0, 18, -3], 'armorBody')
    for (x, y) in ((-3, 21), (2, 15), (-1, 18), (3, 20)):
        st.cube([x, y, -3.3], [1, 1, 1], glowing('#ffffff'))
    st.cube([-1.5, 16.5, -3.4], [3, 3, 1], crystal(P, seed=16))
    sk = []
    for i, x in enumerate((-4.5, -2.5, -0.5, 1.5, 3.5)):
        n = f'tasset_{i}'
        m.bone(n, [x + 1, 12, -2.8], 'armorBody').cube([x, 3, -2.8], [2, 9, 1], plate(V if i % 2 else S, seed=20 + i, trim=G))
        sk.append(n)
    for i, x in enumerate((-4, -1, 2)):
        n = f'cape_{i}'
        m.bone(n, [x + 1.5, 24, 3.2], 'armorBody').cube([x, 2, 3.2], [3, 22, 1], cloth('#1a0e2a', seed=30 + i, ragged=True, trim=G))
        sk.append(n)
    save_armor(m, {'idle': anim(3.0, dict(sway(sk, 3, 4), eclipse_disk={'rotation': kf(0, [0, 0, 0], 1.5, [0, 0, 8], 3.0, [0, 0, 0])}))})

if __name__ == '__main__':
    for f in (silver, lumen, umbral, eclipsium):
        f()
    print('armor 3d ok')
