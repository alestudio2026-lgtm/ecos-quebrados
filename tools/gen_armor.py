"""Armaduras 3D (GeckoLib) con piezas que sobresalen: hombreras, crestas, cristales, capas."""
import json, os
from geo2 import *

def base(m, S, D, trim, glow_gem):
    """Estructura estandar de huesos de armadura GeckoLib."""
    m.bone('bipedHead', [0, 24, 0])
    m.bone('armorHead', [0, 24, 0], 'bipedHead').cube([-4, 24, -4], [8, 8, 8], plate(S, seed=1, accent=trim), inflate=1.0)
    m.bone('bipedBody', [0, 24, 0])
    m.bone('armorBody', [0, 24, 0], 'bipedBody').cube([-4, 12, -2], [8, 12, 4], plate(S, seed=2, accent=trim), inflate=1.01)
    m.bone('bipedRightArm', [-4, 22, 0])
    m.bone('armorRightArm', [-4, 22, 0], 'bipedRightArm').cube([-8, 12, -2], [4, 12, 4], plate(S, seed=3), inflate=1.0)
    m.bone('bipedLeftArm', [4, 22, 0])
    m.bone('armorLeftArm', [4, 22, 0], 'bipedLeftArm').cube([4, 12, -2], [4, 12, 4], plate(S, seed=4), inflate=1.0)
    m.bone('bipedLeftLeg', [-1.9, 12, 0])
    m.bone('armorLeftLeg', [-1.9, 12, 0], 'bipedLeftLeg').cube([0, 0, -2], [4, 12, 4], plate(D, seed=5), inflate=0.51)
    m.bone('armorLeftBoot', [-1.9, 12, 0], 'bipedLeftLeg').cube([0, 0, -2], [4, 4, 4], plate(S, seed=6), inflate=1.0)
    m.bone('bipedRightLeg', [1.9, 12, 0])
    m.bone('armorRightLeg', [-2.1, 12, 0], 'bipedRightLeg').cube([-4, 0, -2], [4, 12, 4], plate(D, seed=7), inflate=0.51)
    m.bone('armorRightBoot', [1.9, 12, 0], 'bipedRightLeg').cube([-4, 0, -2], [4, 4, 4], plate(S, seed=8), inflate=1.0)

def pauldrons(m, mat, h=4, w=6, extra=None):
    m.bone('right_pauldron', [-6, 23, 0], 'armorRightArm').cube([-10, 21, -3.5], [w, h, 7], mat, inflate=0.3)
    m.bone('left_pauldron', [6, 23, 0], 'armorLeftArm').cube([4, 21, -3.5], [w, h, 7], mat, inflate=0.3)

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
    gm = f'{A}/textures/item/armor/{m.ident}_glowmask.png'
    if g is None:
        from tex import Tex
        g = Tex(m.tw, m.th)
    g.save(gm)

def cape_anims(names):
    return {'idle': anim(3.0, {n: swing(None, 3.0, 4, i * 0.8, offset=6) for i, n in enumerate(names)})}

def silver():
    m = Model('silver_armor', 128, 64)
    S, D, T = '#b9c2cf', '#8d96a6', '#6c5ae0'
    base(m, S, D, T, True)
    h = m.bone('helm_crest', [0, 33, 0], 'armorHead')
    h.cube([-0.5, 32, -5], [1, 3, 10], plate(D, seed=10))
    h.cube([-5.5, 26, -2], [1, 4, 3], plate(D, seed=11), pivot=[-5, 28, 0], rotation=[0, 0, 20])
    h.cube([4.5, 26, -2], [1, 4, 3], plate(D, seed=12), pivot=[5, 28, 0], rotation=[0, 0, -20])
    h.cube([-3, 27.5, -5.2], [6, 1, 1], glowing('#9b84f0'))
    pauldrons(m, plate(S, seed=13, accent=T))
    c = m.bone('chest_gem', [0, 20, -3], 'armorBody')
    c.cube([-1.5, 18, -3.5], [3, 3, 1], crystal('#9b84f0', seed=14))
    c.cube([-4.5, 12, -3.2], [9, 2, 1], leather('#5a3e2a', accent='#d4dbe5'))
    m.bone('right_knee', [-2, 6, 0], 'armorRightLeg').cube([-4, 5, -3.2], [4, 3, 1], plate(S, seed=15))
    m.bone('left_knee', [2, 6, 0], 'armorLeftLeg').cube([0, 5, -3.2], [4, 3, 1], plate(S, seed=16))
    save_armor(m)

def lumen():
    m = Model('lumen_armor', 128, 64)
    S, D, C = '#b8a8f0', '#8a78d0', '#b39cff'
    base(m, S, D, C, True)
    h = m.bone('crown', [0, 33, 0], 'armorHead')
    for i, (x, s, rz) in enumerate(((-4, 3, -20), (-1.5, 5, -5), (1, 5, 5), (3.5, 3, 20))):
        h.cube([x, 32, -4.5], [1, s, 1], crystal(C, seed=20 + i), pivot=[x + 0.5, 32, -4], rotation=[-10, 0, rz])
    h.cube([-3, 27.5, -5.2], [6, 1, 1], glowing('#e8e0ff'))
    pauldrons(m, plate(S, seed=24))
    for side, x, rz in (('r', -9, 25), ('l', 7, -25)):
        p = m.bone(f'{side}_spikes', [x + 1, 25, 0], 'armorRightArm' if side == 'r' else 'armorLeftArm')
        p.cube([x, 24, -2], [2, 5, 2], crystal(C, seed=25), pivot=[x + 1, 24, -1], rotation=[0, 0, rz])
        p.cube([x + (1 if side == 'r' else -1), 24, 1], [2, 4, 2], crystal(C, seed=26), pivot=[x + 1, 24, 2], rotation=[20, 0, rz])
    m.bone('chest_crystal', [0, 20, -3], 'armorBody').cube([-2, 17, -3.6], [4, 5, 1], crystal(C, seed=27))
    m.bone('back_crystal', [0, 20, 3], 'armorBody').cube([-1, 18, 2.8], [2, 6, 2], crystal(C, seed=28), pivot=[0, 20, 3.5], rotation=[25, 0, 0])
    save_armor(m)

def umbral():
    m = Model('umbral_armor', 128, 128)
    S, D, CR = '#4e4860', '#36303f', '#c23b5a'
    base(m, S, D, CR, True)
    h = m.bone('horns', [0, 30, 0], 'armorHead')
    h.cube([-6.5, 29, -2], [2, 6, 2], bone('#d8d0c0', seed=30), pivot=[-5, 30, -1], rotation=[-15, 0, -30])
    h.cube([4.5, 29, -2], [2, 6, 2], bone('#d8d0c0', seed=31), pivot=[5, 30, -1], rotation=[-15, 0, 30])
    h.cube([-3, 27.5, -5.2], [6, 1, 1], glowing(CR))
    pauldrons(m, plate(D, seed=32, accent=CR), h=5, w=7)
    for side, x in (('r', -9), ('l', 7)):
        p = m.bone(f'{side}_spike', [x + 1, 26, 0], 'armorRightArm' if side == 'r' else 'armorLeftArm')
        p.cube([x, 25, -1], [2, 4, 2], plate('#7a7484', seed=33))
        p.cube([x + 0.5, 29, -0.5], [1, 2, 1], glowing(CR))
    cape = []
    for i, x in enumerate((-4, -2, 0, 2)):
        n = f'cape_{i}'
        m.bone(n, [x + 1, 24, 3.2], 'armorBody').cube([x, 4 + (i % 2), 3.2], [2, 20 - (i % 2), 1], cloth('#24202c', seed=34 + i, ragged=True))
        cape.append(n)
    m.bone('belt', [0, 13, 0], 'armorBody').cube([-4.5, 12, -3.1], [9, 2, 1], leather('#2a1f18', accent=CR))
    save_armor(m, cape_anims(cape))

def eclipsium():
    m = Model('eclipsium_armor', 128, 128)
    S, D, G, P = '#a04ac0', '#6a2f8c', '#ffd060', '#ff6ae0'
    base(m, S, D, G, True)
    h = m.bone('halo', [0, 34, 2], 'armorHead')
    h.cube([-5, 35, 3], [10, 1, 1], glowing(G))
    h.cube([-5, 35, 3], [1, 5, 1], glowing(G))
    h.cube([4, 35, 3], [1, 5, 1], glowing(G))
    h.cube([-5, 40, 3], [10, 1, 1], glowing(G))
    h.cube([-1, 32, -5.2], [2, 3, 1], crystal(P, seed=40))
    h.cube([-3, 27.5, -5.2], [6, 1, 1], glowing(P))
    pauldrons(m, plate(D, seed=41, accent=G), h=5, w=7)
    for side, x in (('r', -11), ('l', 9)):
        m.bone(f'{side}_wing', [x + 1, 26, 0], 'armorRightArm' if side == 'r' else 'armorLeftArm').cube(
            [x, 24, -3], [2, 3, 6], plate(G, seed=42), pivot=[x + 1, 25, 0], rotation=[0, 0, 15 if side == 'r' else -15])
    m.bone('chest_gem', [0, 20, -3], 'armorBody').cube([-1.5, 18, -3.6], [3, 3, 1], crystal(P, seed=43))
    cape = []
    for i, x in enumerate((-4, -1, 2)):
        n = f'cape_{i}'
        m.bone(n, [x + 1.5, 24, 3.2], 'armorBody').cube([x, 2, 3.2], [3, 22, 1], cloth('#3d1f5c', seed=44 + i, ragged=True, trim=G))
        cape.append(n)
    save_armor(m, cape_anims(cape))

if __name__ == '__main__':
    for f in (silver, lumen, umbral, eclipsium):
        f()
    print('armor 3d ok')
