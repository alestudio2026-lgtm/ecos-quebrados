"""Genera assets (texturas, modelos, blockstates) de Ecos Quebrados."""
import json, os, random
from tex import *
import sprites as S

MOD = 'ecosquebrados'
ROOT = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources')
A = os.path.join(ROOT, 'assets', MOD)

def wj(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)

def bs(name, obj): wj(f'{A}/blockstates/{name}.json', obj)
def bm(name, obj): wj(f'{A}/models/block/{name}.json', obj)
def im(name, obj): wj(f'{A}/models/item/{name}.json', obj)
def btex(name, t): t.save(f'{A}/textures/block/{name}.png')
def itex(name, t): t.save(f'{A}/textures/item/{name}.png')
def M(n): return f'{MOD}:block/{n}'
def T(n): return f'{MOD}:block/{n}'
def IT(n): return f'{MOD}:item/{n}'

# =================================================================== PALETAS
SILVER = ['#5d6472', '#8d96a6', '#c3cad6', '#f2f5fa']
STONE = ['#6b6b6b', '#7a7a7a', '#878787', '#959595']
DEEPSLATE = ['#363639', '#45454a', '#4f4f55', '#5c5c62']
BARK = ['#2c2725', '#3d3632', '#4d443e', '#5e544c']
ASH_RING = ['#8c847b', '#a59c91', '#6d665f']
STRIPPED = ['#7d746a', '#938a7f', '#a89f93', '#b8afa3']
PLANKS = ['#4e4842', '#6b645c', '#7d766d', '#8e877d', '#9b948a']
LEAVES = ['#5f5e63', '#77767b', '#8d8c92', '#a3a2a8']
SLATE = ['#1b1b23', '#24242e', '#2e2e3a', '#393947']
SLATE_MORTAR = '#121218'
MARBLE = ['#c9c4bb', '#d8d4cc', '#e5e2dc', '#f0eee9']
MARBLE_MORTAR = '#a7a198'
CRIMSON = ['#4a0f22', '#7a1a36', '#b02d4c', '#e0607c']

# =================================================================== TEXTURAS DE BLOQUES
def gen_block_textures():
    stone = smooth_noise(STONE, 11)
    deep = smooth_noise(DEEPSLATE, 12)
    btex('silver_ore', ore(stone, ['#7d8695', '#b6becb', '#e9edf4', '#ffffff'], 21, 5))
    btex('deepslate_silver_ore', ore(deep, ['#6f7887', '#a8b1bf', '#dde3ec', '#ffffff'], 22, 5))
    rb = smooth_noise(['#646b78', '#7f8796', '#9ba3b1', '#b9c0cc'], 23)
    btex('raw_silver_block', rb)
    sb = Tex()
    r = random.Random(24)
    for y in range(16):
        for x in range(16):
            c = hexc(SILVER[2])
            if x in (0, 15) or y in (0, 15): c = hexc(SILVER[0])
            elif x == 1 or y == 1: c = hexc(SILVER[3])
            elif x == 14 or y == 14: c = hexc(SILVER[1])
            elif r.random() < 0.1: c = hexc(SILVER[1])
            sb.set(x, y, c)
    for i in range(3, 13):
        sb.set(i, 16 - i, hexc(SILVER[3]))
    btex('silver_block', sb)

    btex('ash_log', log_side(BARK, 31))
    btex('ash_log_top', log_top(BARK, ASH_RING, 32))
    btex('stripped_ash_log', log_side(STRIPPED, 33))
    btex('stripped_ash_log_top', log_top(STRIPPED, ASH_RING, 34))
    btex('ash_planks', planks(PLANKS, 35))
    btex('ash_leaves', leaves(LEAVES, '#9b2a44', 36, 0.035))
    btex('ash_sapling', S.multi(S.SAPLING, {'l': '#6f6e74', 'L': '#9a99a0', 't': '#3d3632'}))
    # puerta
    door_b = planks(PLANKS, 37)
    door_t = planks(PLANKS, 38)
    fr = hexc('#3a3530')
    for t in (door_b, door_t):
        for i in range(16):
            for (x, y) in [(0, i), (15, i), (i, 0 if t is door_t else 15)]:
                t.set(x, y, fr)
    for (x, y) in [(5, 4), (6, 4), (9, 4), (10, 4), (5, 5), (10, 5), (5, 6), (6, 6), (9, 6), (10, 6), (7, 3), (8, 3)]:
        door_t.set(x, y, (0, 0, 0, 0))
    for y in range(4, 11):
        door_t.set(4, y, hexc('#2a2622')); door_t.set(11, y, hexc('#2a2622'))
    door_b.set(12, 2, hexc(SILVER[2])); door_b.set(12, 3, hexc(SILVER[1]))
    btex('ash_door_top', door_t)
    btex('ash_door_bottom', door_b)
    trap = planks(PLANKS, 39)
    for i in range(16):
        for (x, y) in [(0, i), (15, i), (i, 0), (i, 15), (i, 7), (7, i)]:
            trap.set(x, y, fr)
    for (x, y) in [(3, 3), (4, 3), (3, 4), (11, 3), (12, 3), (12, 4), (3, 11), (3, 12), (4, 12), (12, 11), (11, 12), (12, 12)]:
        trap.set(x, y, (0, 0, 0, 0))
    btex('ash_trapdoor', trap)

    btex('shadow_slate', smooth_noise(SLATE, 41))
    btex('shadow_slate_bricks', bricks(SLATE, SLATE_MORTAR, 42))
    btex('cracked_shadow_slate_bricks', bricks(SLATE, SLATE_MORTAR, 42, cracked=True))
    btex('chiseled_shadow_slate', framed(SLATE, SLATE_MORTAR, 43, EYE_MOTIF, '#7a1a36'))
    btex('shadow_slate_pillar', pillar_side(SLATE, SLATE_MORTAR, 44))
    btex('shadow_slate_pillar_top', pillar_top(SLATE, SLATE_MORTAR, 45))
    btex('shadow_slate_tiles', tiles(SLATE, SLATE_MORTAR, 46))

    marble = smooth_noise(MARBLE, 51)
    r = random.Random(52)
    x, y = 2, 0
    while y < 16:
        marble.set(x, y, hexc('#a8a297')); y += 1; x = max(0, min(15, x + r.choice([0, 1, 1])))
    btex('pale_marble', marble)
    btex('pale_marble_bricks', bricks(MARBLE, MARBLE_MORTAR, 53))
    btex('chiseled_pale_marble', framed(MARBLE, MARBLE_MORTAR, 54, CROSS_MOTIF, '#8d96a6'))
    btex('pale_marble_pillar', pillar_side(MARBLE, MARBLE_MORTAR, 55))
    btex('pale_marble_pillar_top', pillar_top(MARBLE, MARBLE_MORTAR, 56))

    soil = smooth_noise(['#3f3b39', '#524d49', '#66605a', '#7a746d'], 61)
    r = random.Random(62)
    for _ in range(10):
        soil.set(r.randint(0, 15), r.randint(0, 15), hexc('#b8b2aa'))
    btex('ashen_soil', soil)

    # estanteria arcana
    shelf = planks(PLANKS, 71)
    books = ['#3b1d4a', '#5a2a6e', '#2a2f5c', '#6e1f3a', '#1f4a4a', '#7a6a2a']
    rr = random.Random(72)
    for row in (1, 9):
        x = 1
        while x < 15:
            w = rr.choice([1, 2])
            col = hexc(rr.choice(books))
            h = rr.randint(4, 6)
            for xx in range(x, min(15, x + w)):
                for yy in range(row + (6 - h), row + 6):
                    shelf.set(xx, yy, col if xx != x else shade(col, 1.25))
                shelf.set(xx, row + (6 - h), hexc('#c9a64a') if rr.random() < 0.3 else shade(col, 1.4))
            x += w
        for xx in range(16):
            shelf.set(xx, row + 6, hexc(PLANKS[0]))
    for (x, y) in [(3, 3), (11, 11), (7, 2)]:
        shelf.set(x, y, hexc('#c9a6ff'))
    btex('arcane_bookshelf', shelf)

    # vidriera
    g = Tex()
    glass_cols = ['#4a2a6e', '#7a1a36', '#2a3f6e', '#6e5a1a']
    lead = hexc('#1a1a20', 255)
    for y in range(16):
        for x in range(16):
            if x in (0, 15) or y in (0, 15) or x == 7 or y == 7 or (x + y) == 15 and 3 < x < 12:
                g.set(x, y, lead)
            else:
                q = (x > 7) + 2 * (y > 7)
                c = hexc(glass_cols[q], 150)
                if (x * 3 + y) % 7 == 0:
                    c = shade(c, 1.4)[:3] + (170,)
                g.set(x, y, c)
    btex('vigil_stained_glass', g)
    edge = Tex()
    for y in range(16):
        for x in range(16):
            edge.set(x, y, lead if x in (0, 15) or y % 8 == 0 else hexc('#4a2a6e', 150))
    btex('vigil_stained_glass_pane_top', edge)

    # rejas
    bars = Tex()
    for y in range(16):
        for x in (1, 7, 8, 14):
            bars.set(x, y, hexc('#2b2b31') if x in (1, 14) else hexc('#3d3d45' if x == 7 else '#55555f'))
    for x in range(16):
        bars.set(x, 2, hexc('#3d3d45')); bars.set(x, 13, hexc('#3d3d45'))
    for (x, y) in [(4, 7), (5, 6), (5, 8), (10, 7), (11, 6), (11, 8), (3, 7), (12, 7)]:
        bars.set(x, y, hexc('#55555f'))
    btex('wrought_iron_bars', bars)

    # cadena de plata (2 tiras como la vanilla)
    chain = Tex()
    for y in range(16):
        for x in range(0, 3):
            if y % 4 != 3 or x == 1:
                chain.set(x, y, hexc(SILVER[1 + (x == 1)]) if (x != 1 or y % 4 in (0, 3)) else (0, 0, 0, 0))
        for x in range(3, 6):
            if (y + 2) % 4 != 3 or x == 4:
                chain.set(x, y, hexc(SILVER[0 + (x == 4)]) if (x != 4 or (y + 2) % 4 in (0, 3)) else (0, 0, 0, 0))
    btex('silver_chain', chain)

    # farol de cristal
    lan = Tex()
    for y in range(16):
        for x in range(16):
            if x < 6 and 2 <= y < 9:  # cuerpo
                if x in (0, 5) or y in (2, 8):
                    lan.set(x, y, hexc(SILVER[0]))
                else:
                    lan.set(x, y, hexc('#b89cff' if (x + y) % 3 else '#e6dcff'))
            elif x < 4 and y < 2:  # tapa lateral
                lan.set(x, y, hexc(SILVER[1]))
            elif x < 6 and 9 <= y < 15:  # tapa superior/inferior
                lan.set(x, y, hexc(SILVER[1] if (x in (0, 5) or y in (9, 14)) else SILVER[2]))
            elif 11 <= x < 13:
                lan.set(x, y, hexc(SILVER[1 + (y % 2)]))
    btex('crystal_lantern', lan)

    # brasero
    btex('brazier_side', bricks(['#2a2a2e', '#34343a', '#3e3e46'], '#18181b', 81, bw=16, bh=4))
    embers = noise(['#3a1a10', '#7a2a0c', '#c4500e', '#f0902a', '#ffd060'], 82, [3, 3, 2, 1, 1])
    btex('brazier_embers', embers)
    # candelabro
    btex('candelabra_metal', noise(['#6b5a2e', '#8a7438', '#a88f48', '#c9ad5a'], 83))
    btex('candle_wax', noise(['#d8d2c4', '#e6e1d6', '#efebe2'], 84))
    btex('gargoyle_statue', smooth_noise(['#232329', '#2d2d35', '#383842', '#44444f'], 85))
    urn = smooth_noise(MARBLE, 86)
    for x in range(16):
        urn.set(x, 5, hexc('#7a1a36')); urn.set(x, 9, hexc('#7a1a36'))
        if x % 3 == 0: urn.set(x, 7, hexc('#8d96a6'))
    btex('funerary_urn', urn)
    tap = Tex()
    r = random.Random(87)
    for y in range(16):
        for x in range(16):
            c = hexc('#3a3a44')
            if x in (0, 15) or y in (0, 15): c = hexc('#7a1a36')
            elif x in (1, 14) or y in (1, 14): c = hexc('#c9a64a')
            elif r.random() < 0.08: c = hexc('#33333c')
            tap.set(x, y, c)
    for (x, y) in EYE_MOTIF:
        tap.set(x, y + 1, hexc('#c9a64a'))
    for y in range(12, 15, 2):
        for x in range(2, 14, 2):
            tap.set(x, y + 1, (0, 0, 0, 0)) if y == 14 else None
    btex('ashen_tapestry', tap)

    btex('echo_flower', S.multi(S.FLOWER, {'p': '#6c5ae0', 'P': '#a99cff', 'c': '#f0ecff', 's': '#4d5a4a', 'l': '#6a7a66'}))
    btex('withered_grass', S.multi(S.GRASS, {'g': '#8a8478'}))
    for i in range(4):
        btex(f'ash_berry_bush_stage{i}', S.bush(i))


# =================================================================== MODELOS + BLOCKSTATES
def simple(name, tex=None, render=None):
    m = {'parent': 'minecraft:block/cube_all', 'textures': {'all': T(tex or name)}}
    if render: m['render_type'] = render
    bm(name, m)
    bs(name, {'variants': {'': {'model': M(name)}}})
    im(name, {'parent': M(name)})

def pillar(name, side, end):
    bm(name, {'parent': 'minecraft:block/cube_column', 'textures': {'side': T(side), 'end': T(end)}})
    bm(name + '_horizontal', {'parent': 'minecraft:block/cube_column_horizontal', 'textures': {'side': T(side), 'end': T(end)}})
    bs(name, {'variants': {
        'axis=y': {'model': M(name)},
        'axis=z': {'model': M(name + '_horizontal'), 'x': 90},
        'axis=x': {'model': M(name + '_horizontal'), 'x': 90, 'y': 90}}})
    im(name, {'parent': M(name)})

def stairs(name, tex):
    for suf, parent in [('', 'stairs'), ('_inner', 'inner_stairs'), ('_outer', 'outer_stairs')]:
        bm(name + suf, {'parent': f'minecraft:block/{parent}', 'textures': {'bottom': T(tex), 'top': T(tex), 'side': T(tex)}})
    base = {'east': 0, 'south': 90, 'west': 180, 'north': 270}
    v = {}
    for f, by in base.items():
        for half in ('bottom', 'top'):
            for shape in ('straight', 'inner_left', 'inner_right', 'outer_left', 'outer_right'):
                model = name + ('' if shape == 'straight' else ('_inner' if shape.startswith('inner') else '_outer'))
                y = by
                if half == 'bottom' and shape.endswith('left'): y = by - 90
                if half == 'top' and shape.endswith('right'): y = by + 90
                y %= 360
                e = {'model': M(model)}
                if half == 'top': e['x'] = 180
                if y: e['y'] = y
                if half == 'top' or y: e['uvlock'] = True
                v[f'facing={f},half={half},shape={shape}'] = e
    bs(name, {'variants': v})
    im(name, {'parent': M(name)})

def slab(name, tex, full_model):
    bm(name, {'parent': 'minecraft:block/slab', 'textures': {'bottom': T(tex), 'top': T(tex), 'side': T(tex)}})
    bm(name + '_top', {'parent': 'minecraft:block/slab_top', 'textures': {'bottom': T(tex), 'top': T(tex), 'side': T(tex)}})
    bs(name, {'variants': {
        'type=bottom': {'model': M(name)}, 'type=top': {'model': M(name + '_top')}, 'type=double': {'model': M(full_model)}}})
    im(name, {'parent': M(name)})

def wall(name, tex):
    bm(name + '_post', {'parent': 'minecraft:block/template_wall_post', 'textures': {'wall': T(tex)}})
    bm(name + '_side', {'parent': 'minecraft:block/template_wall_side', 'textures': {'wall': T(tex)}})
    bm(name + '_side_tall', {'parent': 'minecraft:block/template_wall_side_tall', 'textures': {'wall': T(tex)}})
    bm(name + '_inventory', {'parent': 'minecraft:block/wall_inventory', 'textures': {'wall': T(tex)}})
    parts = [{'when': {'up': 'true'}, 'apply': {'model': M(name + '_post')}}]
    for d, y in (('north', 0), ('east', 90), ('south', 180), ('west', 270)):
        for h, suf in (('low', '_side'), ('tall', '_side_tall')):
            a = {'model': M(name + suf), 'uvlock': True}
            if y: a['y'] = y
            parts.append({'when': {d: h}, 'apply': a})
    bs(name, {'multipart': parts})
    im(name, {'parent': M(name + '_inventory')})

def fence(name, tex):
    bm(name + '_post', {'parent': 'minecraft:block/fence_post', 'textures': {'texture': T(tex)}})
    bm(name + '_side', {'parent': 'minecraft:block/fence_side', 'textures': {'texture': T(tex)}})
    bm(name + '_inventory', {'parent': 'minecraft:block/fence_inventory', 'textures': {'texture': T(tex)}})
    parts = [{'apply': {'model': M(name + '_post')}}]
    for d, y in (('north', 0), ('east', 90), ('south', 180), ('west', 270)):
        a = {'model': M(name + '_side'), 'uvlock': True}
        if y: a['y'] = y
        parts.append({'when': {d: 'true'}, 'apply': a})
    bs(name, {'multipart': parts})
    im(name, {'parent': M(name + '_inventory')})

def fence_gate(name, tex):
    for suf, p in (('', 'template_fence_gate'), ('_open', 'template_fence_gate_open'), ('_wall', 'template_fence_gate_wall'), ('_wall_open', 'template_fence_gate_wall_open')):
        bm(name + suf, {'parent': f'minecraft:block/{p}', 'textures': {'texture': T(tex)}})
    v = {}
    for f, y in (('south', 0), ('west', 90), ('north', 180), ('east', 270)):
        for wall_ in ('false', 'true'):
            for op in ('false', 'true'):
                suf = ('_wall' if wall_ == 'true' else '') + ('_open' if op == 'true' else '')
                e = {'model': M(name + suf), 'uvlock': True}
                if y: e['y'] = y
                v[f'facing={f},in_wall={wall_},open={op}'] = e
    bs(name, {'variants': v})
    im(name, {'parent': M(name)})

def door(name):
    parts = ['bottom_left', 'bottom_left_open', 'bottom_right', 'bottom_right_open', 'top_left', 'top_left_open', 'top_right', 'top_right_open']
    for p in parts:
        bm(f'{name}_{p}', {'parent': f'minecraft:block/template_door_{p}', 'render_type': 'minecraft:cutout',
                           'textures': {'top': T(name + '_top'), 'bottom': T(name + '_bottom')}})
    base = {'east': 0, 'south': 90, 'west': 180, 'north': 270}
    v = {}
    for f, by in base.items():
        for half, hp in (('lower', 'bottom'), ('upper', 'top')):
            for hinge in ('left', 'right'):
                for op in ('false', 'true'):
                    y = by
                    if op == 'true':
                        y = by + (90 if hinge == 'left' else 270)
                    y %= 360
                    e = {'model': M(f'{name}_{hp}_{hinge}' + ('_open' if op == 'true' else ''))}
                    if y: e['y'] = y
                    v[f'facing={f},half={half},hinge={hinge},open={op}'] = e
    bs(name, {'variants': v})
    im(name, {'parent': 'minecraft:item/generated', 'textures': {'layer0': IT(name)}})

def trapdoor(name):
    for suf, p in (('_bottom', 'template_orientable_trapdoor_bottom'), ('_top', 'template_orientable_trapdoor_top'), ('_open', 'template_orientable_trapdoor_open')):
        bm(name + suf, {'parent': f'minecraft:block/{p}', 'render_type': 'minecraft:cutout', 'textures': {'texture': T(name)}})
    v = {}
    ys = {'north': 0, 'east': 90, 'south': 180, 'west': 270}
    for f, y in ys.items():
        for half in ('bottom', 'top'):
            for op in ('false', 'true'):
                if op == 'false':
                    e = {'model': M(f'{name}_{half}')}
                    if y: e['y'] = y
                else:
                    e = {'model': M(f'{name}_open')}
                    yy = y if half == 'bottom' else (y + 180) % 360
                    if half == 'top': e['x'] = 180
                    if yy: e['y'] = yy
                v[f'facing={f},half={half},open={op}'] = e
    bs(name, {'variants': v})
    im(name, {'parent': M(name + '_bottom')})

def button(name, tex):
    bm(name, {'parent': 'minecraft:block/button', 'textures': {'texture': T(tex)}})
    bm(name + '_pressed', {'parent': 'minecraft:block/button_pressed', 'textures': {'texture': T(tex)}})
    bm(name + '_inventory', {'parent': 'minecraft:block/button_inventory', 'textures': {'texture': T(tex)}})
    v = {}
    fy = {'east': 90, 'north': 0, 'south': 180, 'west': 270}
    cy = {'east': 270, 'north': 180, 'south': 0, 'west': 90}
    for face in ('floor', 'wall', 'ceiling'):
        for f in fy:
            for p in ('false', 'true'):
                e = {'model': M(name + ('_pressed' if p == 'true' else ''))}
                if face == 'floor':
                    y = fy[f]
                elif face == 'wall':
                    y = fy[f]; e['x'] = 90; e['uvlock'] = True
                else:
                    y = cy[f]; e['x'] = 180
                if y: e['y'] = y
                v[f'face={face},facing={f},powered={p}'] = e
    bs(name, {'variants': v})
    im(name, {'parent': M(name + '_inventory')})

def pressure_plate(name, tex):
    bm(name, {'parent': 'minecraft:block/pressure_plate_up', 'textures': {'texture': T(tex)}})
    bm(name + '_down', {'parent': 'minecraft:block/pressure_plate_down', 'textures': {'texture': T(tex)}})
    bs(name, {'variants': {'powered=false': {'model': M(name)}, 'powered=true': {'model': M(name + '_down')}}})
    im(name, {'parent': M(name)})

def cross(name, tex=None, item_tex=None):
    bm(name, {'parent': 'minecraft:block/cross', 'render_type': 'minecraft:cutout', 'textures': {'cross': T(tex or name)}})
    bs(name, {'variants': {'': {'model': M(name)}}})
    im(name, {'parent': 'minecraft:item/generated', 'textures': {'layer0': T(item_tex or tex or name)}})

def potted(name, plant_tex):
    bm(name, {'parent': 'minecraft:block/flower_pot_cross', 'render_type': 'minecraft:cutout', 'textures': {'plant': T(plant_tex)}})
    bs(name, {'variants': {'': {'model': M(name)}}})

def horizontal(name, model=None):
    model = model or name
    v = {}
    for f, y in (('north', 0), ('east', 90), ('south', 180), ('west', 270)):
        e = {'model': M(model)}
        if y: e['y'] = y
        v[f'facing={f}'] = e
    bs(name, {'variants': v})
    im(name, {'parent': M(model)})

def box(frm, to, tex, faces='nsewud', uv=None):
    """Elemento simple; uv auto por posicion."""
    f = {}
    names = {'n': 'north', 's': 'south', 'e': 'east', 'w': 'west', 'u': 'up', 'd': 'down'}
    for c in faces:
        face = {'texture': tex}
        if uv and c in uv: face['uv'] = uv[c]
        f[names[c]] = face
    return {'from': frm, 'to': to, 'faces': f}

def gen_models():
    for n in ['silver_ore', 'deepslate_silver_ore', 'raw_silver_block', 'silver_block', 'ash_planks', 'shadow_slate',
              'shadow_slate_bricks', 'cracked_shadow_slate_bricks', 'chiseled_shadow_slate', 'shadow_slate_tiles',
              'pale_marble', 'pale_marble_bricks', 'chiseled_pale_marble', 'ashen_soil']:
        simple(n)
    simple('vigil_stained_glass', render='minecraft:translucent')
    bm('arcane_bookshelf', {'parent': 'minecraft:block/cube_column', 'textures': {'side': T('arcane_bookshelf'), 'end': T('ash_planks')}})
    bs('arcane_bookshelf', {'variants': {'': {'model': M('arcane_bookshelf')}}})
    im('arcane_bookshelf', {'parent': M('arcane_bookshelf')})
    bm('ash_leaves', {'parent': 'minecraft:block/leaves', 'render_type': 'minecraft:cutout_mipped', 'textures': {'all': T('ash_leaves')}})
    bs('ash_leaves', {'variants': {'': {'model': M('ash_leaves')}}})
    im('ash_leaves', {'parent': M('ash_leaves')})

    pillar('ash_log', 'ash_log', 'ash_log_top')
    pillar('ash_wood', 'ash_log', 'ash_log')
    pillar('stripped_ash_log', 'stripped_ash_log', 'stripped_ash_log_top')
    pillar('stripped_ash_wood', 'stripped_ash_log', 'stripped_ash_log')
    pillar('shadow_slate_pillar', 'shadow_slate_pillar', 'shadow_slate_pillar_top')
    pillar('pale_marble_pillar', 'pale_marble_pillar', 'pale_marble_pillar_top')

    for pre, tex in [('ash', 'ash_planks'), ('shadow_slate', 'shadow_slate'), ('shadow_slate_brick', 'shadow_slate_bricks'),
                     ('pale_marble', 'pale_marble'), ('pale_marble_brick', 'pale_marble_bricks')]:
        stairs(pre + '_stairs', tex)
        slab(pre + '_slab', tex, tex)
        if pre != 'ash':
            wall(pre + '_wall', tex)
    fence('ash_fence', 'ash_planks')
    fence_gate('ash_fence_gate', 'ash_planks')
    door('ash_door')
    trapdoor('ash_trapdoor')
    button('ash_button', 'ash_planks')
    pressure_plate('ash_pressure_plate', 'ash_planks')

    cross('ash_sapling')
    potted('potted_ash_sapling', 'ash_sapling')
    cross('echo_flower')
    potted('potted_echo_flower', 'echo_flower')
    cross('withered_grass')
    for i in range(4):
        bm(f'ash_berry_bush_stage{i}', {'parent': 'minecraft:block/cross', 'render_type': 'minecraft:cutout', 'textures': {'cross': T(f'ash_berry_bush_stage{i}')}})
    bs('ash_berry_bush', {'variants': {f'age={i}': {'model': M(f'ash_berry_bush_stage{i}')} for i in range(4)}})

    # vidriera (panel)
    pane_models = {'post': 'template_glass_pane_post', 'side': 'template_glass_pane_side', 'side_alt': 'template_glass_pane_side_alt',
                   'noside': 'template_glass_pane_noside', 'noside_alt': 'template_glass_pane_noside_alt'}
    pn = 'vigil_stained_glass_pane'
    for k, p in pane_models.items():
        bm(f'{pn}_{k}', {'parent': f'minecraft:block/{p}', 'render_type': 'minecraft:translucent',
                         'textures': {'pane': T('vigil_stained_glass'), 'edge': T('vigil_stained_glass_pane_top')}})
    bs(pn, {'multipart': [
        {'apply': {'model': M(pn + '_post')}},
        {'when': {'north': 'true'}, 'apply': {'model': M(pn + '_side')}},
        {'when': {'east': 'true'}, 'apply': {'model': M(pn + '_side'), 'y': 90}},
        {'when': {'south': 'true'}, 'apply': {'model': M(pn + '_side_alt')}},
        {'when': {'west': 'true'}, 'apply': {'model': M(pn + '_side_alt'), 'y': 90}},
        {'when': {'north': 'false'}, 'apply': {'model': M(pn + '_noside')}},
        {'when': {'east': 'false'}, 'apply': {'model': M(pn + '_noside_alt')}},
        {'when': {'south': 'false'}, 'apply': {'model': M(pn + '_noside_alt'), 'y': 90}},
        {'when': {'west': 'false'}, 'apply': {'model': M(pn + '_noside'), 'y': 270}}]})
    im(pn, {'parent': 'minecraft:item/generated', 'textures': {'layer0': T('vigil_stained_glass')}})

    # rejas de hierro forjado
    bn = 'wrought_iron_bars'
    for k in ('post_ends', 'post', 'cap', 'cap_alt', 'side', 'side_alt'):
        bm(f'{bn}_{k}', {'parent': f'minecraft:block/iron_bars_{k}', 'render_type': 'minecraft:cutout_mipped',
                         'textures': {'particle': T(bn), 'bars': T(bn), 'edge': T(bn)}})
    F, Tt = 'false', 'true'
    bs(bn, {'multipart': [
        {'apply': {'model': M(bn + '_post_ends')}},
        {'when': {'north': F, 'east': F, 'south': F, 'west': F}, 'apply': {'model': M(bn + '_post')}},
        {'when': {'north': Tt, 'east': F, 'south': F, 'west': F}, 'apply': {'model': M(bn + '_cap')}},
        {'when': {'north': F, 'east': Tt, 'south': F, 'west': F}, 'apply': {'model': M(bn + '_cap'), 'y': 90}},
        {'when': {'north': F, 'east': F, 'south': Tt, 'west': F}, 'apply': {'model': M(bn + '_cap_alt')}},
        {'when': {'north': F, 'east': F, 'south': F, 'west': Tt}, 'apply': {'model': M(bn + '_cap_alt'), 'y': 90}},
        {'when': {'north': Tt}, 'apply': {'model': M(bn + '_side')}},
        {'when': {'east': Tt}, 'apply': {'model': M(bn + '_side'), 'y': 90}},
        {'when': {'south': Tt}, 'apply': {'model': M(bn + '_side_alt')}},
        {'when': {'west': Tt}, 'apply': {'model': M(bn + '_side_alt'), 'y': 90}}]})
    im(bn, {'parent': 'minecraft:item/generated', 'textures': {'layer0': T(bn)}})

    # cadena
    bm('silver_chain', {'parent': 'minecraft:block/chain', 'render_type': 'minecraft:cutout_mipped',
                        'textures': {'particle': T('silver_chain'), 'all': T('silver_chain')}})
    bs('silver_chain', {'variants': {'axis=x': {'model': M('silver_chain'), 'x': 90, 'y': 90},
                                     'axis=y': {'model': M('silver_chain')},
                                     'axis=z': {'model': M('silver_chain'), 'x': 90}}})
    im('silver_chain', {'parent': 'minecraft:item/generated', 'textures': {'layer0': IT('silver_chain')}})

    # farol
    L = '#l'
    def lantern_elems(dy):
        return [
            {'from': [5, 0 + dy, 5], 'to': [11, 7 + dy, 11], 'faces': {
                'north': {'uv': [0, 2, 6, 9], 'texture': L}, 'south': {'uv': [0, 2, 6, 9], 'texture': L},
                'east': {'uv': [0, 2, 6, 9], 'texture': L}, 'west': {'uv': [0, 2, 6, 9], 'texture': L},
                'up': {'uv': [0, 9, 6, 15], 'texture': L}, 'down': {'uv': [0, 9, 6, 15], 'texture': L}}},
            {'from': [6, 7 + dy, 6], 'to': [10, 9 + dy, 10], 'faces': {
                'north': {'uv': [0, 0, 4, 2], 'texture': L}, 'south': {'uv': [0, 0, 4, 2], 'texture': L},
                'east': {'uv': [0, 0, 4, 2], 'texture': L}, 'west': {'uv': [0, 0, 4, 2], 'texture': L},
                'up': {'uv': [0, 10, 4, 14], 'texture': L}}},
        ]
    bm('crystal_lantern', {'parent': 'minecraft:block/block', 'render_type': 'minecraft:cutout', 'ambientocclusion': False,
                           'textures': {'l': T('crystal_lantern'), 'particle': T('crystal_lantern')},
                           'elements': lantern_elems(0) + [
                               {'from': [7.5, 9, 7.5], 'to': [8.5, 11, 8.5], 'faces': {k: {'uv': [11, 0, 12, 2], 'texture': L} for k in ('north', 'south', 'east', 'west')}}]})
    bm('crystal_lantern_hanging', {'parent': 'minecraft:block/block', 'render_type': 'minecraft:cutout', 'ambientocclusion': False,
                                   'textures': {'l': T('crystal_lantern'), 'particle': T('crystal_lantern')},
                                   'elements': lantern_elems(1) + [
                                       {'from': [7.5, 10, 7.5], 'to': [8.5, 16, 8.5], 'faces': {k: {'uv': [11, 0, 12, 6], 'texture': L} for k in ('north', 'south', 'east', 'west')}}]})
    bs('crystal_lantern', {'variants': {'hanging=false': {'model': M('crystal_lantern')}, 'hanging=true': {'model': M('crystal_lantern_hanging')}}})
    im('crystal_lantern', {'parent': 'minecraft:item/generated', 'textures': {'layer0': IT('crystal_lantern')}})

    # brasero
    s, e = '#side', '#embers'
    bm('brazier', {'parent': 'minecraft:block/block', 'textures': {'side': T('brazier_side'), 'embers': T('brazier_embers'), 'particle': T('brazier_side')},
                   'elements': [
                       box([3, 0, 3], [5, 4, 5], s), box([11, 0, 3], [13, 4, 5], s), box([3, 0, 11], [5, 4, 13], s), box([11, 0, 11], [13, 4, 13], s),
                       box([2, 4, 2], [14, 6, 14], s),
                       box([2, 6, 2], [14, 11, 3], s), box([2, 6, 13], [14, 11, 14], s),
                       box([2, 6, 3], [3, 11, 13], s), box([13, 6, 3], [14, 11, 13], s),
                       box([3, 6, 3], [13, 9, 13], e, 'u'),
                   ]})
    bs('brazier', {'variants': {'': {'model': M('brazier')}}})
    im('brazier', {'parent': M('brazier')})

    # candelabro
    m_, c_ = '#metal', '#wax'
    bm('candelabra', {'parent': 'minecraft:block/block', 'render_type': 'minecraft:cutout',
                      'textures': {'metal': T('candelabra_metal'), 'wax': T('candle_wax'), 'particle': T('candelabra_metal')},
                      'elements': [
                          box([5, 0, 6], [11, 1, 10], m_), box([7.5, 1, 7.5], [8.5, 8, 8.5], m_),
                          box([3.5, 8, 7.5], [12.5, 9, 8.5], m_),
                          box([3.5, 9, 7], [5.5, 14, 9], c_), box([7, 9, 7], [9, 15, 9], c_), box([10.5, 9, 7], [12.5, 14, 9], c_),
                      ]})
    horizontal_none = {'variants': {'': {'model': M('candelabra')}}}
    bs('candelabra', horizontal_none)
    im('candelabra', {'parent': M('candelabra')})

    g_ = '#g'
    bm('gargoyle_statue', {'parent': 'minecraft:block/block', 'textures': {'g': T('gargoyle_statue'), 'particle': T('gargoyle_statue')},
                           'elements': [
                               box([3, 0, 3], [13, 2, 13], g_),
                               box([4, 2, 5], [12, 6, 12], g_),
                               box([5, 6, 6], [11, 12, 11], g_),
                               box([5.5, 11, 3], [10.5, 15, 8], g_),
                               box([2, 7, 8], [5, 15, 10], g_), box([11, 7, 8], [14, 15, 10], g_),
                               box([6, 15, 4], [7, 16.5, 5], g_), box([9, 15, 4], [10, 16.5, 5], g_),
                               box([4, 2, 3], [6, 4, 5], g_), box([10, 2, 3], [12, 4, 5], g_),
                           ]})
    horizontal('gargoyle_statue')
    b_ = '#b'
    bm('stone_bench', {'parent': 'minecraft:block/block', 'textures': {'b': T('shadow_slate_bricks'), 'particle': T('shadow_slate_bricks')},
                       'elements': [box([0, 6, 3], [16, 8, 13], b_), box([1, 0, 4], [4, 6, 12], b_), box([12, 0, 4], [15, 6, 12], b_)]})
    horizontal('stone_bench')
    t_ = '#t'
    bm('ashen_tapestry', {'parent': 'minecraft:block/block', 'render_type': 'minecraft:cutout',
                          'textures': {'t': T('ashen_tapestry'), 'particle': T('ashen_tapestry')},
                          'elements': [{'from': [1, 0, 15], 'to': [15, 16, 15.8], 'faces': {
                              'north': {'uv': [1, 0, 15, 16], 'texture': t_}, 'south': {'uv': [1, 0, 15, 16], 'texture': t_},
                              'east': {'uv': [0, 0, 1, 16], 'texture': t_}, 'west': {'uv': [0, 0, 1, 16], 'texture': t_},
                              'up': {'uv': [1, 0, 15, 1], 'texture': t_}, 'down': {'uv': [1, 15, 15, 16], 'texture': t_}}}]})
    horizontal('ashen_tapestry')
    im('ashen_tapestry', {'parent': 'minecraft:item/generated', 'textures': {'layer0': T('ashen_tapestry')}})
    u_ = '#u'
    bm('funerary_urn', {'parent': 'minecraft:block/block', 'textures': {'u': T('funerary_urn'), 'particle': T('funerary_urn')},
                        'elements': [box([4, 0, 4], [12, 2, 12], u_), box([3, 2, 3], [13, 11, 13], u_), box([5, 11, 5], [11, 14, 11], u_),
                                     box([4, 13, 4], [12, 15, 12], u_)]})
    bs('funerary_urn', {'variants': {'': {'model': M('funerary_urn')}}})
    im('funerary_urn', {'parent': M('funerary_urn')})


# =================================================================== ITEMS
def gen_items():
    hs = ['#2e211a', '#4a3527', '#664a36']
    for tool, rows in (('sword', S.SWORD), ('pickaxe', S.PICKAXE), ('axe', S.AXE), ('shovel', S.SHOVEL), ('hoe', S.HOE)):
        itex(f'silver_{tool}', S.shaped(rows, SILVER, 100, hs))
        im(f'silver_{tool}', {'parent': 'minecraft:item/handheld', 'textures': {'layer0': IT(f'silver_{tool}')}})
    for piece, rows in (('helmet', S.HELMET), ('chestplate', S.CHESTPLATE), ('leggings', S.LEGGINGS), ('boots', S.BOOTS)):
        itex(f'silver_{piece}', S.shaped(rows, SILVER, 110, accent='#5b4b9a'))
    flat = {
        'raw_silver': S.shaped(S.RAW, ['#5a606c', '#7f8796', '#a9b1bf', '#d2d8e2'], 120),
        'silver_ingot': S.shaped(S.INGOT, SILVER, 121),
        'silver_nugget': S.shaped(S.NUGGET, SILVER, 122),
        'corrupted_shard': S.shaped(S.SHARD, CRIMSON, 123),
        'ash_dust': S.multi(S.DUST, {'d': '#7a746d', 'D': '#b8b2aa'}),
        'raven_feather': S.multi(S.FEATHER, {'F': '#1d1c24', 'f': '#4a4466'}),
        'deer_antler': S.multi(S.ANTLER, {'a': '#d8cdb8', 'A': '#8a7f6c'}),
        'ash_berries': S.multi(S.BERRIES, {'g': '#5a5650', 'R': '#7a1f33', 'r': '#d2516b'}),
        'vigil_bread': S.multi(S.BREAD, {'b': '#7a5a2e', 'B': '#b48a4a', 'w': '#e0c68e', 'd': '#5a3f1e'}),
        'raw_venison': S.multi(S.MEAT, {'m': '#7a2a2e', 'M': '#b8484a', 'f': '#e8c8c0', 'w': '#e6e0d6'}),
        'cooked_venison': S.multi(S.MEAT, {'m': '#4a2a1a', 'M': '#8a5232', 'f': '#b88a5a', 'w': '#e6e0d6'}),
        'ash_berry_pie': S.multi(S.PIE, {'c': '#a87a3e', 'C': '#d8a85a', 'R': '#7a1f33', 'd': '#6e4a22'}),
        'venison_stew': S.multi(S.STEW, {'o': '#3d2a1a', 'S': '#8a5232', 's': '#c9864a', 'm': '#b8484a', 'b': '#5c4330'}),
        'echo_flower_tea': S.multi(S.BOTTLE, {'k': '#6b4a2e', 'c': '#a88f6e', 'g': '#c8d8e8', 'L': '#8f84e0', 'l': '#d4ceff'}),
        'ashen_wine': S.multi(S.BOTTLE, {'k': '#6b4a2e', 'c': '#a88f6e', 'g': '#4a4a52', 'L': '#5a0f22', 'l': '#a8324e'}),
        'silver_chain': S.multi(["", "", ".......X........", "......X.X.......", ".......X........", ".......Y........", "......Y.Y.......",
                                 ".......Y........", ".......X........", "......X.X.......", ".......X........", ".......Y........", "......Y.Y.......", ".......Y........"],
                                {'X': SILVER[2], 'Y': SILVER[1]}),
        'crystal_lantern': S.multi(["", "", ".......s........", "......s.s.......", ".......s........", ".....mmmmm......", "....mMMMMMm.....",
                                    "....mCCcCCm.....", "....mCcCCCm.....", "....mCCCcCm.....", "....mCcCCCm.....", "....mCCCCCm.....", "....mMMMMMm.....", ".....mmmmm......"],
                                   {'s': SILVER[1], 'm': SILVER[0], 'M': SILVER[2], 'C': '#b89cff', 'c': '#f0e8ff'}),
        'ash_door': S.multi(["....dddddddd....", "....dPPPPPPd....", "....dP.PP.Pd....", "....dP.PP.Pd....", "....dPPPPPPd....",
                             "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPsd....", "....dPPPPPPd....",
                             "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPPd....", "....dPPPPPPd....", "....dddddddd...."],
                            {'d': '#3a3530', 'P': PLANKS[2], 's': SILVER[2]}),
    }
    for n, t in flat.items():
        itex(n, t)
    for n in ['silver_helmet', 'silver_chestplate', 'silver_leggings', 'silver_boots', 'raw_silver', 'silver_ingot', 'silver_nugget',
              'corrupted_shard', 'ash_dust', 'raven_feather', 'deer_antler', 'ash_berries', 'vigil_bread', 'raw_venison',
              'cooked_venison', 'ash_berry_pie', 'venison_stew', 'echo_flower_tea', 'ashen_wine']:
        im(n, {'parent': 'minecraft:item/generated', 'textures': {'layer0': IT(n)}})
    for egg in ('raven', 'ashen_deer', 'withered'):
        im(f'{egg}_spawn_egg', {'parent': 'minecraft:item/template_spawn_egg'})

    # capas de armadura (64x32, formato humanoide)
    def armor_layer(path, layer2=False):
        t = Tex(64, 32)
        r = random.Random(130 + layer2)
        P = [hexc(c) for c in SILVER]
        def rect(x0, y0, w, h):
            for y in range(y0, y0 + h):
                for x in range(x0, x0 + w):
                    c = P[1] if r.random() > 0.15 else P[2]
                    if y == y0 or x == x0: c = P[2]
                    if y == y0 + h - 1 or x == x0 + w - 1: c = P[0]
                    t.set(x, y, c)
        if not layer2:
            rect(0, 0, 32, 16)    # casco
            rect(16, 16, 24, 16)  # torso
            rect(40, 16, 16, 16)  # brazos
            rect(0, 16, 16, 16)   # botas
            for x in range(8, 16): t.set(x, 12, hexc('#2a2440'))  # visor
            for y in range(20, 32): t.set(20 + 4, y, hexc('#5b4b9a')) if y % 3 == 0 else None
        else:
            rect(16, 16, 24, 16)
            rect(0, 16, 16, 16)
        t.save(path)
    armor_layer(f'{A}/textures/models/armor/silver_layer_1.png')
    armor_layer(f'{A}/textures/models/armor/silver_layer_2.png', True)


if __name__ == '__main__':
    gen_block_textures()
    gen_models()
    gen_items()
    print('assets ok')
