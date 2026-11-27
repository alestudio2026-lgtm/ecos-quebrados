"""Mobs de Ecos Quebrados: modelos, animaciones y texturas GeckoLib."""
import os
from geo import *

A = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources', 'assets', 'ecosquebrados')

# ================================================================== CUERVO
def raven():
    m = Model('raven', 64, 32)
    BLK, BLK2, BEAK, LEG = '#18171d', '#23212b', '#2e2c33', '#3a3530'
    body = m.bone('body', [0, 4, 0])
    body.cube([-2, 2, -3], [4, 4, 6], BLK2, speckle('#3b3456', 0.08, 1))
    head = m.bone('head', [0, 6, -3], 'body')
    head.cube([-1.5, 5, -6], [3, 3, 3], BLK, eyes('#c23b5a', [(0, 1), (2, 1)]))
    head.cube([-0.5, 5.5, -8], [1, 1, 2], BEAK)
    tail = m.bone('tail', [0, 5, 3], 'body')
    tail.cube([-1.5, 4, 3], [3, 1, 4], BLK)
    lw = m.bone('left_wing', [2, 6, -2], 'body')
    lw.cube([2, 3, -2.5], [1, 3, 6], BLK, speckle('#3b3456', 0.1, 2))
    rw = m.bone('right_wing', [-2, 6, -2], 'body')
    rw.cube([-3, 3, -2.5], [1, 3, 6], BLK, speckle('#3b3456', 0.1, 3))
    ll = m.bone('left_leg', [1, 2, 0])
    ll.cube([0.5, 0, -0.5], [1, 2, 1], LEG)
    rl = m.bone('right_leg', [-1, 2, 0])
    rl.cube([-1.5, 0, -0.5], [1, 2, 1], LEG)

    anims = {
        'idle': anim(3.0, {
            'head': {'rotation': kf(0, [0, 0, 0], 0.6, [12, 0, 0], 0.9, [0, 0, 0], 1.8, [0, 25, 0], 2.4, [0, -15, 0], 3.0, [0, 0, 0])},
            'tail': {'rotation': kf(0, [0, 0, 0], 1.5, [8, 0, 0], 3.0, [0, 0, 0])},
        }),
        'walk': anim(0.5, {
            'body': {'position': kf(0, [0, 0, 0], 0.15, [0, 1, 0], 0.3, [0, 0, 0], 0.5, [0, 0, 0])},
            'left_wing': {'rotation': kf(0, [0, 0, 0], 0.15, [0, 0, -15], 0.3, [0, 0, 0])},
            'right_wing': {'rotation': kf(0, [0, 0, 0], 0.15, [0, 0, 15], 0.3, [0, 0, 0])},
        }),
        'fly': anim(0.4, {
            'body': {'rotation': kf(0, [-10, 0, 0], 0.4, [-10, 0, 0])},
            'left_wing': {'rotation': kf(0, [0, 0, -70], 0.2, [0, 0, 25], 0.4, [0, 0, -70])},
            'right_wing': {'rotation': kf(0, [0, 0, 70], 0.2, [0, 0, -25], 0.4, [0, 0, 70])},
            'left_leg': {'rotation': kf(0, [60, 0, 0], 0.4, [60, 0, 0])},
            'right_leg': {'rotation': kf(0, [60, 0, 0], 0.4, [60, 0, 0])},
            'tail': {'rotation': kf(0, [5, 0, 0], 0.2, [-5, 0, 0], 0.4, [5, 0, 0])},
        }),
    }
    save_model(m, anims, None, A, 'raven')

# ================================================================== CIERVO CENICIENTO
def ashen_deer():
    m = Model('ashen_deer', 128, 64)
    FUR, FUR_D, BELLY, HOOF, ANT, NOSE = '#8a8580', '#6e6a66', '#c9c2b6', '#2e2a28', '#d8cdb8', '#2a2626'
    body = m.bone('body', [0, 13, 0])
    body.cube([-4, 10, -8], [8, 7, 16], FUR, speckle('#d8d2c6', 0.05, 11))
    neck = m.bone('neck', [0, 16, -7], 'body', rotation=[-15, 0, 0])
    neck.cube([-2, 15, -10], [4, 8, 4], FUR)
    head = m.bone('head', [0, 23, -8], 'neck')
    head.cube([-2.5, 21, -13], [5, 5, 6], FUR, eyes('#121014', [(0, 1), (4, 1)]))
    head.cube([-1.5, 21, -16], [3, 3, 3], FUR_D, eyes(NOSE, [(1, 0), (0, 0), (2, 0)]))
    head.cube([-4.5, 25, -10], [2, 1, 1], FUR_D)
    head.cube([2.5, 25, -10], [2, 1, 1], FUR_D)
    antlers = m.bone('antlers', [0, 26, -9], 'head')
    antlers.cube([-2.5, 26, -10], [1, 5, 1], ANT)
    antlers.cube([-5.5, 29, -10], [3, 1, 1], ANT)
    antlers.cube([-5.5, 30, -10], [1, 3, 1], ANT)
    antlers.cube([-3.5, 31, -11], [1, 2, 1], ANT)
    antlers.cube([1.5, 26, -10], [1, 5, 1], ANT)
    antlers.cube([2.5, 29, -10], [3, 1, 1], ANT)
    antlers.cube([4.5, 30, -10], [1, 3, 1], ANT)
    antlers.cube([2.5, 31, -11], [1, 2, 1], ANT)
    tail = m.bone('tail', [0, 16, 8], 'body')
    tail.cube([-1, 14, 8], [2, 3, 2], BELLY)
    for name, x, z in (('front_left_leg', 3, -6), ('front_right_leg', -3, -6), ('back_left_leg', 3, 6), ('back_right_leg', -3, 6)):
        leg = m.bone(name, [x, 10, z])
        leg.cube([x - 1.5, 0, z - 1.5], [3, 10, 3], FUR_D, None)
        leg.cube([x - 1.5, 0, z - 1.5], [3, 2, 3], HOOF, inflate=0.05)

    walk = lambda sp, amp: {
        'front_left_leg': {'rotation': kf(0, [amp, 0, 0], sp / 2, [-amp, 0, 0], sp, [amp, 0, 0])},
        'back_right_leg': {'rotation': kf(0, [amp, 0, 0], sp / 2, [-amp, 0, 0], sp, [amp, 0, 0])},
        'front_right_leg': {'rotation': kf(0, [-amp, 0, 0], sp / 2, [amp, 0, 0], sp, [-amp, 0, 0])},
        'back_left_leg': {'rotation': kf(0, [-amp, 0, 0], sp / 2, [amp, 0, 0], sp, [-amp, 0, 0])},
    }
    w = walk(1.0, 22)
    w['neck'] = {'rotation': kf(0, [0, 0, 0], 0.5, [4, 0, 0], 1.0, [0, 0, 0])}
    r = walk(0.5, 45)
    r['body'] = {'rotation': kf(0, [3, 0, 0], 0.25, [-3, 0, 0], 0.5, [3, 0, 0]), 'position': kf(0, [0, 0, 0], 0.25, [0, 1.5, 0], 0.5, [0, 0, 0])}
    r['neck'] = {'rotation': kf(0, [-10, 0, 0], 0.5, [-10, 0, 0])}
    r['tail'] = {'rotation': kf(0, [-40, 0, 0], 0.5, [-40, 0, 0])}
    anims = {
        'idle': anim(8.0, {
            'neck': {'rotation': kf(0, [0, 0, 0], 2.0, [0, 0, 0], 2.8, [55, 0, 0], 5.2, [55, 0, 0], 6.0, [0, 0, 0], 8.0, [0, 0, 0])},
            'head': {'rotation': kf(0, [0, 0, 0], 3.2, [6, 0, 0], 3.6, [0, 0, 0], 4.0, [6, 0, 0], 4.4, [0, 0, 0], 7.0, [0, 20, 0], 8.0, [0, 0, 0])},
            'tail': {'rotation': kf(0, [0, 0, 0], 1.0, [-30, 0, 0], 1.2, [0, 0, 0], 6.5, [0, 0, 0], 6.7, [-30, 0, 0], 6.9, [0, 0, 0])},
        }),
        'walk': anim(1.0, w),
        'run': anim(0.5, r),
    }
    save_model(m, anims, None, A, 'ashen_deer')

# ================================================================== MARCHITO
def withered():
    m = Model('withered', 64, 64)
    SKIN, CLOTH, CLOTH_D, CRYS = '#6e6878', '#2f2b36', '#24212a', '#c23b5a'
    glowc = '#e0607c'
    body = m.bone('body', [0, 24, 0])
    body.cube([-4, 12, -2], [8, 12, 4], CLOTH, speckle('#3f3a48', 0.12, 21))
    crys = m.bone('back_crystals', [0, 20, 2], 'body')
    crys.cube([-3, 19, 2], [2, 4, 2], CRYS, all_glow(CRYS))
    crys.cube([1, 16, 2], [1, 3, 1], CRYS, all_glow(CRYS))
    crys.cube([0, 22, 1], [2, 2, 2], CRYS, all_glow(CRYS))
    head = m.bone('head', [0, 24, 0], 'body')
    head.cube([-4, 24, -4], [8, 8, 8], SKIN, combine(speckle('#5a5464', 0.1, 22),
                                                      eyes('#f08aa0', [(2, 3), (5, 3)], glowc)))
    head.cube([1, 31, -2], [2, 3, 2], CRYS, all_glow(CRYS))
    la = m.bone('left_arm', [5, 22, 0], 'body')
    la.cube([4, 12, -2], [4, 12, 4], SKIN, speckle('#5a5464', 0.1, 23))
    la.cube([5, 18, 1], [2, 2, 2], CRYS, all_glow(CRYS))
    ra = m.bone('right_arm', [-5, 22, 0], 'body')
    ra.cube([-8, 12, -2], [4, 12, 4], SKIN, speckle('#5a5464', 0.1, 24))
    ll = m.bone('left_leg', [2, 12, 0])
    ll.cube([0, 0, -2], [4, 12, 4], CLOTH_D)
    rl = m.bone('right_leg', [-2, 12, 0])
    rl.cube([-4, 0, -2], [4, 12, 4], CLOTH_D)

    anims = {
        'idle': anim(3.0, {
            'body': {'rotation': kf(0, [8, 0, 0], 1.5, [10, 0, 2], 3.0, [8, 0, 0])},
            'head': {'rotation': kf(0, [0, 0, 8], 1.5, [5, 0, -6], 3.0, [0, 0, 8])},
            'left_arm': {'rotation': kf(0, [-70, 0, 0], 1.5, [-62, 0, -4], 3.0, [-70, 0, 0])},
            'right_arm': {'rotation': kf(0, [-75, 0, 0], 1.5, [-68, 0, 4], 3.0, [-75, 0, 0])},
        }),
        'walk': anim(1.2, {
            'body': {'rotation': kf(0, [10, 0, 4], 0.6, [10, 0, -4], 1.2, [10, 0, 4])},
            'head': {'rotation': kf(0, [0, 0, -6], 0.6, [0, 0, 6], 1.2, [0, 0, -6])},
            'left_leg': {'rotation': kf(0, [28, 0, 0], 0.6, [-28, 0, 0], 1.2, [28, 0, 0])},
            'right_leg': {'rotation': kf(0, [-28, 0, 0], 0.6, [28, 0, 0], 1.2, [-28, 0, 0])},
            'left_arm': {'rotation': kf(0, [-85, 0, 0], 0.6, [-70, 0, 0], 1.2, [-85, 0, 0])},
            'right_arm': {'rotation': kf(0, [-70, 0, 0], 0.6, [-85, 0, 0], 1.2, [-70, 0, 0])},
        }),
        'attack': anim(0.5, {
            'left_arm': {'rotation': kf(0, [-80, 0, 0], 0.15, [-150, 0, 0], 0.3, [-40, 0, 0], 0.5, [-80, 0, 0])},
            'right_arm': {'rotation': kf(0, [-80, 0, 0], 0.15, [-150, 0, 0], 0.3, [-40, 0, 0], 0.5, [-80, 0, 0])},
            'body': {'rotation': kf(0, [10, 0, 0], 0.15, [-5, 0, 0], 0.3, [25, 0, 0], 0.5, [10, 0, 0])},
        }, loop=False),
    }
    save_model(m, anims, None, A, 'withered', glow=True)


if __name__ == '__main__':
    raven()
    ashen_deer()
    withered()
    print('entities ok')
