"""Parte 2 del texture pack: criaturas, capas de armadura, cielo (sol y luna) e interfaz."""
import json, math, os, random, shutil
from PIL import Image
import hd
from tex import Tex, hexc, shade
from geo2 import Mat, Face, style_pixel, draw_face, cloth, plate, fur, skin, bone, flat, glowing, stone, leather
from px import ramp

OUT = '/home/claude/pack/EcosQuebrados_VigiliaOscura/assets/minecraft/textures'
VAN = hd.VAN

def paint_boxes(w, h, scale, boxes, glow_out=None):
    """boxes: (u, v, bw, bh, bd, Mat). Pinta cada caja en formato box-UV a 'scale' veces la resolucion."""
    t = Tex(w * scale, h * scale)
    g = Tex(w * scale, h * scale)
    for i, (u, v, bw, bh, bd, m) in enumerate(boxes):
        r = random.Random(m.seed + i * 17)
        P = ramp(m.base, 5, spread=0.55)
        faces = {'up': (u + bd, v, bw, bd), 'down': (u + bd + bw, v, bw, bd), 'east': (u, v + bd, bd, bh),
                 'north': (u + bd, v + bd, bw, bh), 'west': (u + bd + bw, v + bd, bd, bh), 'south': (u + 2 * bd + bw, v + bd, bw, bh)}
        for fname, (fx, fy, fw, fh) in faces.items():
            FX, FY, FW, FH = fx * scale, fy * scale, fw * scale, fh * scale
            for yy in range(FH):
                for xx in range(FW):
                    c = style_pixel(m, P, fname, xx, yy, FW, FH, r)
                    if c is None: continue
                    if m.ragged and fname not in ('up', 'down') and yy >= FH - 3 and r.random() < 0.35:
                        continue
                    t.set(FX + xx, FY + yy, c)
                    if m.glow: g.set(FX + xx, FY + yy, c)
            if fname == 'north' and m.face:
                f = m.face
                sf = Face(f.kind, f.color, tuple((ex * scale, ey * scale) for ex, ey in f.eyes), (f.size[0] * scale, f.size[1] * scale),
                          f.glow, f.blush, (f.mouth[0] * scale, f.mouth[1] * scale, f.mouth[2] * scale, f.mouth[3]) if f.mouth else None, f.highlight)
                draw_face(t, g, sf, FX, FY, FW, FH)
                if f.mouth:
                    for k in range(1, scale):
                        mx, my, mw, mc = sf.mouth
                        for dx in range(mw): t.set(FX + mx + dx, FY + my + k, hexc(mc))
    return t, g

def save(t, rel):
    p = f'{OUT}/{rel}'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    t.img.save(p)

# ================================================================== CRIATURAS
def humanoid(head, body, arm, leg, wide=True, layout64=True):
    aw = 4 if wide else 2
    b = [(0, 0, 8, 8, 8, head), (16, 16, 8, 12, 4, body), (40, 16, aw, 12, aw, arm), (0, 16, aw, 12, aw, leg)]
    if layout64:
        b += [(32, 48, aw, 12, aw, arm), (16, 48, aw, 12, aw, leg)]
    return b

def entities():
    S = 2
    EYE_G = '#ffb040'
    # Zombi: piel podrida, harapos, ojos ambar y heridas
    z = humanoid(skin('#5e6e58', seed=1, face=Face('glow', EYE_G, eyes=((1, 3), (5, 3)), size=(2, 1), mouth=(2, 6, 4, '#2a1418'))),
                 cloth('#3a3448', seed=2, ragged=True), skin('#5e6e58', seed=3), cloth('#2a2630', seed=4, ragged=True))
    t, _ = paint_boxes(64, 64, S, z); save(t, 'entity/zombie/zombie.png')
    hu = humanoid(skin('#8a7458', seed=5, face=Face('glow', '#ff7a30', eyes=((1, 3), (5, 3)), size=(2, 1), mouth=(2, 6, 4, '#2a1a10'))),
                  cloth('#6a5638', seed=6, ragged=True), cloth('#a89068', seed=7), cloth('#5a4630', seed=8))
    t, _ = paint_boxes(64, 64, S, hu); save(t, 'entity/zombie/husk.png')
    # Esqueletos
    for name, base, eye, rag in (('skeleton', '#a89e8c', '#7ad8ff', None), ('stray', '#7e94a2', '#c0f0ff', None), ('wither_skeleton', '#2e2a30', '#ff5a20', None)):
        sk = humanoid(bone(base, seed=10, face=Face('glow', eye, eyes=((1, 3), (5, 3)), size=(2, 2), mouth=(2, 6, 4, '#120e14'))),
                      bone(base, seed=11), bone(base, seed=12), bone(base, seed=13), wide=False, layout64=False)
        t, _ = paint_boxes(64, 32, S, sk)
        save(t, f'entity/skeleton/{name}.png')
    # Creeper: musgo ennegrecido con vetas de sculk
    cr = [(0, 0, 8, 8, 8, fur('#2e4a30', seed=20, face=Face('glow', '#0a0e0a', eyes=((1, 2), (5, 2)), size=(2, 2), glow=False, mouth=(3, 4, 2, '#0a0e0a')))),
          (16, 16, 8, 12, 4, fur('#2a4030', seed=21)), (0, 16, 4, 6, 4, fur('#22362a', seed=22))]
    t, _ = paint_boxes(64, 32, S, cr)
    rr = random.Random(5)
    for _ in range(14):
        x, y = rr.randrange(128), rr.randrange(64)
        for _ in range(6):
            if t.get(x % 128, y % 64)[3] > 0: t.set(x % 128, y % 64, (60, 220, 210, 255))
            x += rr.choice((-1, 0, 1)); y += rr.choice((0, 1))
    m_ = [(8 * S + x, 8 * S + y) for y in range(4 * S, 8 * S) for x in range(3 * S, 5 * S)]
    save(t, 'entity/creeper/creeper.png')
    # Aranas (+ ojos emisivos)
    for name, base, eye in (('spider', '#2a2430', '#ff2a4a'), ('cave_spider', '#1e3a3a', '#5affd0')):
        sp = [(0, 0, 6, 6, 6, fur(base, seed=30)), (0, 12, 10, 8, 12, fur(base, seed=31, accent='#7a1a36')),
              (32, 4, 8, 8, 8, fur(base, seed=32, face=Face('glow', eye, eyes=((1, 2), (5, 2), (2, 4), (4, 4), (0, 4), (6, 4)), size=(1, 1)))),
              (18, 0, 16, 2, 2, plate('#%02x%02x%02x' % shade(hexc(base), 1.3)[:3], seed=33))]
        t, g = paint_boxes(64, 32, S, sp)
        save(t, f'entity/spider/{name}.png')
        if name == 'spider':
            save(g, 'entity/spider_eyes.png')
    # Enderman (+ ojos emisivos)
    en = [(0, 0, 8, 8, 8, skin('#120e18', seed=40, face=Face('glow', '#d06aff', eyes=((0, 4), (5, 4)), size=(3, 1)))),
          (0, 16, 8, 8, 8, flat('#000000', seed=41)), (32, 16, 8, 12, 4, skin('#16121e', seed=42)), (56, 0, 2, 30, 2, skin('#120e18', seed=43))]
    t, g = paint_boxes(64, 32, S, en)
    for y in range(16 * S, 32 * S):
        for x in range(0, 32 * S): t.set(x, y, (0, 0, 0, 0))
    save(t, 'entity/enderman/enderman.png'); save(g, 'entity/enderman/enderman_eyes.png')
    # Animales
    cow = [(0, 0, 8, 8, 6, fur('#2a2428', seed=50, face=Face('cute', '#1a1414', eyes=((1, 3), (6, 3)), size=(1, 1)))),
           (22, 0, 1, 3, 1, bone('#d8d0c0', seed=51)), (18, 4, 12, 18, 10, fur('#2e2830', seed=52)), (0, 16, 4, 12, 4, fur('#221e24', seed=53)),
           (52, 0, 4, 6, 1, skin('#8a6a70', seed=54))]
    t, _ = paint_boxes(64, 32, S, cow)
    rr = random.Random(9)
    for _ in range(6):
        cx, cy = rr.randrange(18 * S, 58 * S), rr.randrange(14 * S, 32 * S)
        for dy in range(-5, 6):
            for dx in range(-7, 8):
                if dx * dx / 49 + dy * dy / 25 < 1 and t.get(cx + dx, cy + dy)[3] > 0:
                    t.set(cx + dx, cy + dy, (150, 144, 138, 255))
    save(t, 'entity/cow/cow.png')
    pig = [(0, 0, 8, 8, 8, fur('#5a3e32', seed=60, face=Face('glow', '#ff7a30', eyes=((1, 3), (5, 3)), size=(1, 1)))),
           (16, 16, 4, 3, 1, skin('#7a5450', seed=61)), (28, 8, 10, 16, 8, fur('#4e3628', seed=62)), (0, 16, 4, 6, 4, fur('#3e2a22', seed=63))]
    t, _ = paint_boxes(64, 32, S, pig); save(t, 'entity/pig/pig.png')
    ch = [(0, 0, 4, 6, 3, fur('#6a6670', seed=70, face=Face('glow', '#ff3a3a', eyes=((0, 2), (3, 2)), size=(1, 1)))),
          (14, 0, 4, 2, 2, bone('#c09040', seed=71)), (14, 4, 2, 2, 2, skin('#8a1a2a', seed=72)), (0, 9, 6, 8, 6, fur('#5a5660', seed=73)),
          (26, 0, 3, 5, 3, bone('#c09040', seed=74)), (24, 13, 1, 4, 6, fur('#4a4650', seed=75))]
    t, _ = paint_boxes(64, 32, S, ch); save(t, 'entity/chicken.png')
    sh = [(0, 0, 6, 6, 8, skin('#2a2428', seed=80, face=Face('cute', '#d8a030', eyes=((0, 2), (5, 2)), size=(1, 1)))),
          (28, 8, 8, 16, 6, fur('#3a3438', seed=81)), (0, 16, 4, 12, 4, skin('#2a2428', seed=82))]
    t, _ = paint_boxes(64, 32, S, sh); save(t, 'entity/sheep/sheep.png')

# ================================================================== ARMADURAS PUESTAS
def armor_layers():
    S = 2
    mats = {'iron': ('#949aa6', '#7a1a36'), 'gold': ('#c09030', '#c23b5a'), 'diamond': ('#2e8e96', '#e0b040'),
            'netherite': ('#3e3a44', '#e8d8a8'), 'chainmail': ('#8a8e98', '#5a5e68')}
    for m, (base, trim) in mats.items():
        st = 'cloth' if m == 'chainmail' else 'plate'
        mk = lambda sd, face=None: Mat(st, base, accent=trim, seed=sd, face=face)
        l1 = [(0, 0, 8, 8, 8, mk(1, Face('glow', '#0a0810', eyes=((1, 3),), size=(6, 1), glow=False))), (16, 16, 8, 12, 4, mk(2)),
              (40, 16, 4, 12, 4, mk(3)), (0, 16, 4, 12, 4, mk(4))]
        t, _ = paint_boxes(64, 32, S, l1)
        tc = hexc(trim)
        for x in range(16 * S + 4 * S, 16 * S + 12 * S):
            t.set(x, 20 * S, tc); t.set(x, 20 * S + 1, shade(tc, 0.7))
        for y in range(20 * S + 3, 28 * S, 3):
            t.set(24 * S, y, tc)
        save(t, f'models/armor/{m}_layer_1.png')
        l2 = [(16, 16, 8, 12, 4, mk(5)), (0, 16, 4, 12, 4, mk(6))]
        t, _ = paint_boxes(64, 32, S, l2)
        for x in range(16 * S, 40 * S): t.set(x, 20 * S, tc)
        save(t, f'models/armor/{m}_layer_2.png')

# ================================================================== CIELO
def sky():
    s = Tex(64, 64)
    for y in range(64):
        for x in range(64):
            d = math.hypot(x - 31.5, y - 31.5)
            if d < 14: s.set(x, y, (232, 226, 214, 255) if d < 11 else (200, 190, 180, 255))
            elif d < 30: s.set(x, y, (180, 160, 170, int(180 * (1 - (d - 14) / 16) ** 2)))
    save(s, 'environment/sun.png')
    m = Tex(256, 128)
    for ph in range(8):
        ox, oy = (ph % 4) * 64, (ph // 4) * 64
        shift = [0, 0.25, 0.5, 0.75, 1, -0.75, -0.5, -0.25][ph]
        for y in range(64):
            for x in range(64):
                dx, dy = x - 31.5, y - 31.5
                d = math.hypot(dx, dy)
                if d > 20: continue
                lit = True
                if shift != 0:
                    tx = dx / 20
                    edge = math.cos(shift * math.pi) * math.sqrt(max(0, 1 - (dy / 20) ** 2))
                    lit = tx > -edge if shift > 0 else tx < edge
                    if abs(shift) == 1: lit = False
                crater = (math.sin(x * 0.9) * math.cos(y * 0.7) + math.sin(x * 0.31 + y * 0.43)) > 1.1
                c = (186, 40, 58, 255) if not crater else (140, 26, 44, 255)
                if d > 18: c = (220, 70, 80, 255)
                if not lit: c = (34, 10, 18, 255)
                m.set(ox + x, oy + y, c)
    save(m, 'environment/moon_phases.png')

# ================================================================== INTERFAZ
SLATE = [(22, 18, 28), (34, 28, 42), (48, 40, 58), (66, 56, 78), (92, 80, 104)]
GOLD = (200, 160, 80)

def theme_color(c, y, x):
    r, g, b, a = c
    if a == 0: return c
    h, l, s = hd._hls(c)
    if s < 0.12:   # grises de la interfaz
        if l > 0.95: return GOLD + (a,)
        if l > 0.70: k = 3 if (x * 7 + y * 3) % 23 else 4
        elif l > 0.45: k = 1
        elif l > 0.2: k = 0
        else: return (8, 6, 10, a)
        return SLATE[k] + (a,)
    return hd.grade(c, 0.8, 0.9)[:3] + (a,)

def gui():
    n = 0
    for root, _, files in os.walk(f'{VAN}/gui'):
        for f in files:
            src = os.path.join(root, f)
            rel = os.path.relpath(src, VAN)
            dst = f'{OUT}/{rel}'
            if f.endswith('.mcmeta'):
                if os.path.exists(src[:-7]):
                    os.makedirs(os.path.dirname(dst), exist_ok=True)
                    shutil.copy(src, dst)
                continue
            if not f.endswith('.png'): continue
            if 'title' in rel or 'realms' in rel or 'presets' in rel or 'social' in rel or 'icon' in f: continue
            im = Image.open(src).convert('RGBA')
            px = im.load()
            out = Image.new('RGBA', im.size)
            op = out.load()
            for y in range(im.size[1]):
                for x in range(im.size[0]):
                    op[x, y] = theme_color(px[x, y], y, x)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            out.save(dst); n += 1
    bg = hd.bricks([hd._rgb(0.75, l, 0.18) for l in (0.06, 0.09, 0.12, 0.15, 0.19)], 3, 16, 8)
    save(bg, 'gui/menu_background.png')
    save(bg, 'gui/menu_list_background.png')
    return n

if __name__ == '__main__':
    entities(); armor_layers(); sky()
    print('gui:', gui())
