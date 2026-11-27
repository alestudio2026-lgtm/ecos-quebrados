"""Construye el texture pack 'Ecos Quebrados: Vigilia Oscura' (32x, dark fantasy)."""
import json, os, re, shutil, sys, random
from PIL import Image
import hd
from hd import N, VAN, palette_from, accent_from, ramp_from, gray, grade, mix, shade, save

OUT = '/home/claude/pack/EcosQuebrados_VigiliaOscura'
BT = f'{OUT}/assets/minecraft/textures/block'
IT = f'{OUT}/assets/minecraft/textures/item'

COLORS = ['white', 'orange', 'magenta', 'light_blue', 'yellow', 'lime', 'pink', 'gray', 'light_gray', 'cyan', 'purple', 'blue', 'brown', 'green', 'red', 'black']
SCULK = (60, 220, 210, 255)
EMBER = (255, 140, 40, 255)
CRIMSON = (200, 40, 70, 255)
MOSS = [hd._rgb(0.30, 0.13, 0.30), hd._rgb(0.29, 0.17, 0.28), hd._rgb(0.28, 0.21, 0.26)]

def seed_of(name):
    return sum(ord(c) * (i + 1) for i, c in enumerate(name)) % 100000

def vpal(path, n=5, glow=False):
    return palette_from(path, n, glow)

def is_animated(folder, name):
    return os.path.exists(f'{VAN}/{folder}/{name}.png.mcmeta')

def has_alpha(path):
    im = Image.open(path).convert('RGBA')
    return any(p[3] < 200 for p in im.getdata())

TINTED = {'grass_block_top', 'short_grass', 'tall_grass_top', 'tall_grass_bottom', 'fern', 'large_fern_top', 'large_fern_bottom',
          'oak_leaves', 'spruce_leaves', 'birch_leaves', 'jungle_leaves', 'acacia_leaves', 'dark_oak_leaves', 'mangrove_leaves',
          'vine', 'grass_block_side_overlay', 'sugar_cane', 'lily_pad'}

def block(name, path):
    """Devuelve la textura generada o None si no se cubre."""
    s = seed_of(name)
    P = vpal(path)
    if name.startswith('mossy_'):
        basefile = f"{VAN}/block/{name.replace('mossy_', '')}.png"
        if os.path.exists(basefile): P = vpal(basefile)
    if P is None:
        return None
    alpha = has_alpha(path)
    if name in TINTED:
        G = gray(P)
        if 'leaves' in name: return hd.leaves(G, s)
        if name == 'grass_block_top':
            t = hd.granular(G, s); return t
        if name in ('short_grass', 'tall_grass_bottom', 'tall_grass_top', 'fern', 'large_fern_top', 'large_fern_bottom'):
            return hd.plant(G, s, 'grass')
        return None
    # ---- maderas
    m = re.match(r'(.+)_(planks)$', name)
    if m: return hd.planks(P, s)
    if re.match(r'.+_(log|stem)$', name) and not alpha:
        glow = SCULK if 'warped' in name else (EMBER if 'crimson' in name else None)
        return hd.log_side(P, s, glow)
    if re.match(r'.+_(log|stem)_top$', name):
        side = path.replace('_top.png', '.png')
        bark = vpal(side) if os.path.exists(side) else P
        return hd.log_top(bark, [P[1], P[2], P[3]], s)
    if name.endswith('_leaves'):
        acc = (230, 120, 160, 255) if 'cherry' in name else None
        return hd.leaves(P, s, accent=acc, accent_chance=0.04)
    if name.endswith('_door_top') and 'copper' not in name and 'iron' not in name: return hd.door(P, s, True)
    if name.endswith('_door_bottom') and 'copper' not in name and 'iron' not in name: return hd.door(P, s, False)
    if name.endswith('_trapdoor') and 'iron' not in name and 'copper' not in name: return hd.trapdoor(P, s)
    # ---- colores
    for col in COLORS:
        if name == f'{col}_wool': return hd.wool(P, s)
        if name == f'{col}_concrete': return hd.smooth(P, s, bevel=False)
        if name == f'{col}_concrete_powder': return hd.granular(P, s)
        if name == f'{col}_terracotta': return hd.stone(P, s, cracks=1)
        if name == f'{col}_glazed_terracotta': return hd.glazed(P, grade(accent_from(path)), s)
        if name == f'{col}_stained_glass': return hd.glass(P[3], s)
        if name == f'{col}_stained_glass_pane_top':
            t = hd.Tex(N, N)
            for y in range(N):
                for x in range(N):
                    t.set(x, y, (30, 28, 36, 255) if x in (0, N - 1) else P[3][:3] + (110,))
            return t
    if name == 'terracotta': return hd.stone(P, s, cracks=1)
    if name == 'glass': return hd.glass((170, 190, 200, 255), s, 60)
    if name == 'glass_pane_top':
        t = hd.Tex(N, N)
        for y in range(N):
            for x in range(N): t.set(x, y, (30, 28, 36, 255) if x in (0, N - 1) else (170, 190, 200, 60))
        return t
    if alpha:
        # plantas originales
        if name.endswith(('_tulip', 'poppy', 'dandelion', 'allium', 'azure_bluet', 'oxeye_daisy', 'cornflower', 'lily_of_the_valley',
                          'blue_orchid', 'wither_rose', 'torchflower')):
            return hd.plant(P, s, 'flower', petal=grade(accent_from(path)))
        if name.endswith('_sapling') or name == 'mangrove_propagule': return hd.plant(P, s, 'sapling')
        if name in ('red_mushroom', 'brown_mushroom', 'crimson_fungus', 'warped_fungus'):
            return hd.plant(P, s, 'mushroom', petal=grade(accent_from(path)))
        m = re.match(r'(wheat|carrots|potatoes|beetroots)_stage(\d)', name)
        if m:
            maxs = 7 if m.group(1) == 'wheat' else 3
            fruit = {'carrots': (220, 120, 40, 255), 'potatoes': (190, 160, 90, 255), 'beetroots': (140, 30, 50, 255)}.get(m.group(1))
            return hd.crop(P, int(m.group(2)), maxs, s, fruit)
        if name in ('dead_bush',): return hd.plant(P, s, 'grass')
        return None
    # ---- menas
    if name.endswith('_ore'):
        if name.startswith('deepslate_'): base = hd.stone(vpal(f'{VAN}/block/deepslate.png'), seed_of('deepslate'), veins=1, glow=SCULK)
        elif name.startswith('nether_'): base = hd.stone(vpal(f'{VAN}/block/netherrack.png'), seed_of('netherrack'))
        else: base = hd.stone(vpal(f'{VAN}/block/stone.png'), seed_of('stone'))
        acc = accent_from(path)
        O = ramp_from(grade(acc, keep_glow=True), 5, 0.55)
        return hd.ore(base, O, s, 6, glow_halo=name in ('diamond_ore', 'deepslate_diamond_ore', 'emerald_ore', 'deepslate_emerald_ore',
                                                          'redstone_ore', 'deepslate_redstone_ore', 'lapis_ore', 'deepslate_lapis_ore'))
    if name == 'ancient_debris_side' or name == 'ancient_debris_top': return hd.stone(P, s, cracks=4, veins=2, glow=EMBER)
    # ---- bloques de material
    if re.match(r'^(iron|gold|copper|exposed_copper|weathered_copper|oxidized_copper|netherite)_block$', name) or name in ('copper_block', 'exposed_copper', 'weathered_copper', 'oxidized_copper'):
        return hd.metal_block(P, s, accent=CRIMSON if name.startswith('netherite') else None)
    if re.match(r'^(diamond|emerald|lapis|redstone|amethyst)_block$', name): return hd.metal_block([hd.grade(c, 0.72, 0.8) for c in P], s, style='gem')
    if re.match(r'^raw_.+_block$', name) or name == 'coal_block': return hd.metal_block(P, s, style='raw')
    if 'cut_copper' in name: return hd.bricks(P, s, 16, 16, offset=False)
    # ---- ladrillos y tallados
    if name.startswith('chiseled_'):
        acc = SCULK if 'deepslate' in name or 'tuff' in name else (EMBER if 'nether' in name or 'blackstone' in name else
              ((230, 200, 90, 255) if 'sandstone' in name or 'quartz' in name else None))
        return hd.chiseled(P, s, 'rune' if 'deepslate' in name or 'tuff' in name else ('eye' if 'stone' in name else 'square'), acc)
    if 'tiles' in name: return hd.bricks(P, s, 8, 8, offset=False, crack='cracked' in name, glow=SCULK if 'deepslate' in name else None)
    if 'bricks' in name or name in ('bricks',):
        if name == 'bricks': return hd.bricks(P, s, 8, 4)
        mossy = MOSS if 'mossy' in name else None
        glow = SCULK if 'deepslate' in name else (EMBER if 'nether' in name or 'blackstone' in name else None)
        bh = 4 if ('deepslate' in name or 'nether' in name or 'mud' in name) else 8
        return hd.bricks(P, s, 16 if bh == 8 else 8, bh, crack='cracked' in name, moss=mossy, glow=glow)
    if name.startswith('polished_') or name.startswith('smooth_') or name in ('quartz_block_side', 'quartz_block_top', 'quartz_block_bottom', 'purpur_block'):
        return hd.smooth(P, s, panels=2 if 'quartz' not in name else 1)
    if name.endswith('_pillar') or name.endswith('pillar_top') or name.startswith('quartz_pillar'):
        t = hd.smooth(P, s, bevel=False)
        for y in range(N):
            for x in (5, 6, 15, 16, 25, 26): t.set(x, y, P[0] if x % 2 else P[-1])
        return t
    # ---- piedras y suelos
    if name in ('cobblestone', 'cobbled_deepslate', 'mossy_cobblestone', 'blackstone', 'gilded_blackstone'):
        moss = MOSS if 'mossy' in name else None
        t = hd.cobble(P, s, moss=moss)
        if name == 'gilded_blackstone':
            t = hd.ore(t, ramp_from((220, 170, 60, 255), 5, 0.5), s, 5)
        return t
    if name in ('stone', 'andesite', 'diorite', 'granite', 'tuff', 'calcite', 'end_stone', 'dripstone_block', 'basalt_side', 'basalt_top',
                'smooth_basalt', 'deepslate', 'deepslate_top', 'netherrack', 'bedrock', 'obsidian', 'crying_obsidian', 'sandstone', 'sandstone_top',
                'sandstone_bottom', 'red_sandstone', 'red_sandstone_top', 'red_sandstone_bottom', 'cut_sandstone', 'cut_red_sandstone',
                'mud', 'packed_mud', 'clay', 'moss_block', 'snow', 'ice', 'packed_ice', 'blue_ice', 'soul_soil', 'soul_sand', 'magma',
                'prismarine_bricks', 'dark_prismarine', 'sponge', 'wet_sponge', 'mycelium_top', 'podzol_top', 'crimson_nylium', 'warped_nylium',
                'dirt_path_top', 'farmland', 'farmland_moist', 'rooted_dirt', 'coarse_dirt', 'dirt', 'sand', 'red_sand', 'gravel', 'suspicious_sand_0',
                'suspicious_gravel_0', 'hay_block_side', 'hay_block_top', 'bone_block_side', 'bone_block_top', 'nether_wart_block', 'warped_wart_block',
                'shroomlight', 'honeycomb_block', 'muddy_mangrove_roots_side', 'muddy_mangrove_roots_top', 'mushroom_stem', 'red_mushroom_block',
                'brown_mushroom_block', 'mushroom_block_inside', 'stripped_bamboo_block', 'bamboo_block'):
        if name in ('dirt', 'sand', 'red_sand', 'gravel', 'clay', 'mud', 'soul_sand', 'soul_soil', 'snow', 'coarse_dirt', 'rooted_dirt',
                    'farmland', 'farmland_moist', 'dirt_path_top', 'podzol_top', 'mycelium_top', 'suspicious_sand_0', 'suspicious_gravel_0'):
            return hd.granular(P, s, pebbles=name in ('gravel', 'coarse_dirt', 'suspicious_gravel_0'))
        if name in ('crimson_nylium', 'warped_nylium', 'moss_block', 'nether_wart_block', 'warped_wart_block'):
            return hd.granular(P, s, specks=EMBER if 'crimson' in name else (SCULK if 'warped' in name else None))
        if name in ('ice', 'packed_ice', 'blue_ice'): return hd.smooth(P, s, panels=1)
        glow = None; veins = 0; cracks = 2
        if name in ('deepslate', 'deepslate_top'): glow, veins = SCULK, 1
        if name in ('netherrack', 'magma', 'crying_obsidian'): glow, veins = (EMBER if name != 'crying_obsidian' else (160, 60, 255, 255)), 3
        if name == 'obsidian': glow, veins = (90, 40, 140, 255), 1
        if 'sandstone' in name: return hd.bricks(P, s, 32, 8, offset=False) if 'cut' in name else hd.stone(P, s, 1)
        return hd.stone(P, s, cracks=cracks, veins=veins, glow=glow, moss=MOSS if name in ('mossy_stone',) else None)
    if name.startswith('stripped_') and name.endswith(('_log', '_stem')): return hd.log_side(P, s)
    if name in ('bookshelf',):
        t = hd.planks(P, s)
        r = random.Random(s)
        cols = [hd._rgb(0.75, 0.22, 0.35), hd._rgb(0.0, 0.25, 0.4), hd._rgb(0.6, 0.2, 0.35), hd._rgb(0.33, 0.2, 0.3), hd._rgb(0.1, 0.3, 0.4)]
        for row in (2, 18):
            x = 2
            while x < N - 2:
                w = r.choice((2, 3)); c = r.choice(cols); h = r.randint(9, 12)
                for xx in range(x, min(N - 2, x + w)):
                    for yy in range(row + 12 - h, row + 12):
                        t.set(xx, yy, shade(c, 1.25) if xx == x else c)
                    t.set(xx, row + 12 - h + 2, (200, 170, 80, 255))
                x += w
        return t
    return None

def extra(name, path):
    s = seed_of(name)
    P = vpal(path)
    if P is None: return None
    stoneP = vpal(f'{VAN}/block/cobblestone.png')
    plankP = vpal(f'{VAN}/block/oak_planks.png')
    if name == 'crafting_table_top':
        t = hd.frame(hd.planks(plankP, s), plankP, 2)
        return hd.stamp(t, ["..........", ".SSSS..HH.", ".S..S..HH.", ".SSSS..ww.", "...ww..ww.", "...ww..ww.", "...ww....."], {'S': (150, 150, 160, 255), 'H': (110, 110, 120, 255), 'w': plankP[0]}, 11, 11)
    if name in ('crafting_table_side', 'crafting_table_front'):
        t = hd.planks(plankP, s)
        for x in range(N): t.set(x, 0, plankP[0]); t.set(x, 1, plankP[-1]); t.set(x, N - 1, plankP[0])
        if name.endswith('front'):
            hd.stamp(t, ["SSS.", "SSS.", ".w..", ".w..", ".w.."], {'S': (130, 130, 140, 255), 'w': plankP[0]}, 6, 8)
            hd.stamp(t, [".HHH", "..w.", "..w.", "..w."], {'H': (120, 100, 80, 255), 'w': plankP[0]}, 20, 8)
        return t
    if re.match(r'(furnace|smoker|blast_furnace)_front(_on)?$', name):
        base = vpal(f'{VAN}/block/{name.split("_front")[0]}_side.png') or stoneP
        return hd.face_opening(base, s, name.endswith('_on'), (120, 200, 255, 255) if 'blast' in name else (255, 140, 40, 255))
    if re.match(r'(furnace|smoker|blast_furnace)_(side|top|bottom)$', name):
        return hd.bricks(P, s, 16, 8)
    if name in ('barrel_side', 'barrel_top', 'barrel_bottom', 'barrel_top_open'):
        t = hd.planks(P, s) if name == 'barrel_side' else hd.frame(hd.planks(P, s), P, 3)
        if name == 'barrel_side':
            for x in range(N):
                for y in (4, 5, 26, 27): t.set(x, y, (60, 58, 64, 255) if y in (4, 26) else (90, 88, 96, 255))
        if name == 'barrel_top_open':
            for y in range(4, N - 4):
                for x in range(4, N - 4): t.set(x, y, (16, 12, 14, 255))
        return t
    if name in ('pumpkin_side', 'pumpkin_top', 'melon_side', 'melon_top'):
        return hd.pumpkin_side(P, s)
    if name == 'carved_pumpkin': return hd.carved(vpal(f'{VAN}/block/pumpkin_side.png'), s)
    if name == 'jack_o_lantern': return hd.carved(vpal(f'{VAN}/block/pumpkin_side.png'), s, (255, 160, 40, 255))
    if name in ('tnt_side', 'tnt_top', 'tnt_bottom'):
        t = hd.bricks(P, s, 8, 32, offset=False)
        if name == 'tnt_side':
            for y in range(12, 20):
                for x in range(N): t.set(x, y, (200, 190, 170, 255) if y not in (12, 19) else (40, 30, 30, 255))
            hd.stamp(t, ["XXX.X..X.XXX", ".X..XX.X..X.", ".X..X.XX..X.", ".X..X..X..X."], {'X': (30, 20, 20, 255)}, 10, 14)
        return t
    if name in ('cactus_side', 'cactus_top', 'cactus_bottom'):
        t = hd.stone(P, s, cracks=0)
        for y in range(2, N, 6):
            for x in range(3, N, 8): t.set(x, y, (220, 210, 170, 255))
        return t
    if name in ('torch', 'wall_torch'): return hd.torch_sprite((255, 150, 50, 255))
    if name in ('soul_torch', 'soul_wall_torch'): return hd.torch_sprite((80, 220, 230, 255))
    if name in ('redstone_torch', 'redstone_wall_torch'): return hd.torch_sprite((230, 40, 50, 255))
    if name == 'redstone_torch_off': return hd.torch_sprite((90, 30, 34, 255))
    for col in COLORS:
        if name == f'{col}_shulker_box': return hd.metal_block(P, s)
    if name == 'shulker_box': return hd.metal_block(P, s)
    if name in ('redstone_lamp', 'redstone_lamp_on'):
        t = hd.frame(hd.smooth(P, s, False), P, 3)
        for y in range(8, 24):
            for x in range(8, 24):
                if (x + y) % 4 == 0: t.set(x, y, (255, 180, 80, 255) if name.endswith('_on') else (60, 40, 30, 255))
        return t
    if name in ('reinforced_deepslate_side', 'reinforced_deepslate_top', 'reinforced_deepslate_bottom'):
        return hd.chiseled(vpal(f'{VAN}/block/deepslate.png'), s, 'rune', SCULK)
    if name in ('lodestone_side', 'lodestone_top'): return hd.chiseled(P, s, 'square', (200, 60, 80, 255))
    if name in ('target_side', 'target_top', 'honey_block_side', 'honey_block_top', 'slime_block', 'dried_kelp_side', 'dried_kelp_top', 'dried_kelp_bottom'):
        return hd.smooth(P, s, panels=1)
    if name in ('anvil', 'anvil_top', 'chipped_anvil_top', 'damaged_anvil_top'): return hd.metal_block(P, s)
    return None

# ------------------------------------------------------------------ objetos (32x)
import items2 as I2
import tools3 as T3
from px import ramp, draw, metal, pal_join

def geom32(fn):
    rows = []
    for Y in range(N):
        row = ''
        for X in range(N):
            x = (X + 0.5) / 2 - 0.5; y = (Y + 0.5) / 2 - 0.5
            px_, py_ = x + 0.5, y + 0.5
            dx, dy = px_ - 1.0, py_ - 15.0
            a = (dx - dy) / 1.41421356; p = (dx + dy) / 1.41421356
            row += fn(a, p, x, y) or '.'
        rows.append(row)
    return rows

def draw32(rows, pal):
    t = hd.Tex(N, N)
    def filled(x, y): return 0 <= x < N and 0 <= y < N and rows[y][x] != '.'
    col = {k: (hexc_(v)) for k, v in pal.items()}
    for y in range(N):
        for x in range(N):
            ch = rows[y][x]
            if ch == '.': continue
            c = col[ch]
            # sombreado extra a 32x: luz arriba-izquierda
            if not filled(x - 1, y - 1): c = shade(c, 1.12)
            if not filled(x + 1, y + 1): c = shade(c, 0.82)
            t.set(x, y, c)
    out = t.copy()
    for y in range(N):
        for x in range(N):
            if rows[y][x] != '.': continue
            if any(filled(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out.set(x, y, (16, 12, 20, 255))
    return out

def hexc_(v):
    return hd.hexc(v) if isinstance(v, str) else v

VANILLA_MATS = {'wooden': '#8a6a42', 'stone': '#7a7a80', 'iron': '#c8ccd4', 'golden': '#e8c050', 'diamond': '#4ad8d0', 'netherite': '#4a4250'}

def tool32(mat_hex, kind, handle=None, accent='#c9a64a', mod_mat=None):
    if mod_mat:
        base_fn = T3.make.__wrapped__ if hasattr(T3.make, '__wrapped__') else None
    old = I2._geom
    captured = {}
    def fake(fn):
        captured['fn'] = fn
        return old(fn)
    I2._geom = fake
    T3._geom = fake
    try:
        if mod_mat:
            T3.make(mod_mat, kind)
            pal = pal_join(metal(T3.BASE[mod_mat]), T3.HANDLES[mod_mat], {'g': ramp(T3.ACC[mod_mat], 3)[2], 'G': ramp(T3.ACC[mod_mat], 3)[0], 'R': ramp('#c23b5a', 3)[1]})
        else:
            if kind == 'sword':
                I2.tool('sword', mat_hex, handle, accent)
            else:
                I2.tool(kind, mat_hex, handle, accent)
            acc = ramp(accent, 3)
            pal = pal_join(metal(mat_hex), handle or I2.WOOD_HANDLE, {'g': acc[1], 'G': acc[2], 'h': acc[0], 'R': acc[1]})
    finally:
        I2._geom = old
        T3._geom = old
    return draw32(geom32(captured['fn']), pal)

def upscale_detail(t16, seed, outline=True, sat=1.2):
    """Para arte PROPIO: duplica, satura, anade luz/sombra por pixel y contorno oscuro fuerte."""
    t = _upscale(t16, seed, sat)
    if not outline:
        return t
    out = t.copy()
    for y in range(N):
        for x in range(N):
            if t.get(x, y)[3] > 0: continue
            if any(0 <= x + dx < N and 0 <= y + dy < N and t.get(x + dx, y + dy)[3] > 0 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out.set(x, y, (14, 10, 18, 255))
    return out

def _saturate(c, k):
    h, l, s_ = hd._hls(c)
    return hd._rgb(h, l, min(1, s_ * k), c[3])

def _upscale(t16, seed, sat):
    r = random.Random(seed)
    t = hd.Tex(N, N)
    for y in range(16):
        for x in range(16):
            c = t16.get(x, y)
            if c[3] == 0: continue
            for dy in range(2):
                for dx in range(2):
                    k = 1.0
                    if dx == 0 and dy == 0: k = 1.07
                    if dx == 1 and dy == 1: k = 0.93
                    k += (r.random() - 0.5) * 0.04
                    t.set(2 * x + dx, 2 * y + dy, _saturate(shade(c, k)[:3] + (c[3],), sat))
    return t

def items():
    count = 0
    WOOD = {'a': '#2e1e10', 'b': '#5a3e22', 'c': '#7e5a34'}
    for mat, base in VANILLA_MATS.items():
        acc = {'wooden': '#5a3e22', 'stone': '#4a4a52', 'iron': '#8a1f36', 'golden': '#c23b5a', 'diamond': '#ffd060', 'netherite': '#ff7a2a'}[mat]
        for k in ('sword', 'pickaxe', 'axe', 'shovel', 'hoe'):
            import ornate32 as O32
            save(O32.make(k, mat, seed=count), f'{IT}/{mat}_{k}.png'); count += 1
        if mat != 'wooden' and mat != 'stone':
            for piece in ('helmet', 'chestplate', 'leggings', 'boots'):
                name = f'{"golden" if mat == "golden" else mat}_{piece}'
                rows = {'helmet': I2.HELMET, 'chestplate': I2.CHEST, 'leggings': I2.LEGS, 'boots': I2.BOOTS}[piece]
                t16 = I2.auto_tone(rows, pal_join(metal(base), {'A': ramp(acc, 3)[1]}))
                save(upscale_detail(t16, count), f'{IT}/{name}.png'); count += 1
    mats = {'iron_ingot': ('ingot', '#c8ccd4'), 'gold_ingot': ('ingot', '#e8c050'), 'copper_ingot': ('ingot', '#d07a4a'),
            'netherite_ingot': ('ingot', '#4a4250'), 'iron_nugget': ('nugget', '#c8ccd4'), 'gold_nugget': ('nugget', '#e8c050'),
            'diamond': ('gem', '#4ad8d0'), 'emerald': ('gem', '#3ad06a'), 'amethyst_shard': ('shard', '#a070e0'), 'quartz': ('shard', '#e8e0d8'),
            'raw_iron': ('raw', '#c8a080'), 'raw_gold': ('raw', '#e8c050'), 'raw_copper': ('raw', '#c87a4a'), 'netherite_scrap': ('scrap', '#5a4a48'),
            'coal': ('raw', '#2a2830'), 'charcoal': ('raw', '#3a2e28'), 'lapis_lazuli': ('gem', '#3a5ad0'), 'echo_shard': ('shard', '#1a6a70'),
            'prismarine_shard': ('shard', '#5aa8a0'), 'flint': ('scrap', '#3a3a40')}
    for n, (kind, col) in mats.items():
        save(upscale_detail(I2.material(kind, col), count), f'{IT}/{n}.png'); count += 1
    food = {'apple': 'lumen_fruit', 'bread': 'vigil_bread', 'beef': 'raw_venison', 'cooked_beef': 'cooked_venison', 'porkchop': 'raw_venison',
            'cooked_porkchop': 'cooked_venison', 'mutton': 'raw_venison', 'cooked_mutton': 'cooked_venison', 'pumpkin_pie': 'ash_berry_pie',
            'sweet_berries': 'ash_berries', 'mushroom_stew': 'venison_stew', 'rabbit_stew': 'venison_stew', 'beetroot_soup': 'umbral_mushroom_stew'}
    for n, src in food.items():
        if src == 'lumen_fruit':
            t16 = I2.simple_map(["", "", ".......l........", "......lL........", ".....RRRRR......", "....RwwRRRR.....", "...RwRRRRRRr....",
                                 "...RRRRRRRRr....", "...RRRRRRRrr....", "....RRRRRrr.....", ".....rrrrr......"],
                                {'l': '#3a5a2a', 'L': '#6a8a4a', 'R': '#9a1a2a', 'w': '#f08a8a', 'r': '#5a0a14'})
        else:
            t16 = I2.food(src)
        save(upscale_detail(t16, count), f'{IT}/{n}.png'); count += 1
    misc = {'stick': (["", "", "", "", "", "", "", "", "", "", "............ab..", "...........ab...", "..........ab....", ".........ab.....",
                       "........ab......", ".......ab......."][::-1][::-1], {'a': '#3a2814', 'b': '#7a5634'}),
            'bone': (["", "", "..ww..........", "..wWw.........", "...wWw........", "....wWw.......", ".....wWw......", "......wWw.....",
                      ".......wWw....", "........wWww..", ".........wWW..", "..........ww.."], {'w': '#d8d0c0', 'W': '#f4ece0'}),
            'string': (["", "", "....s...........", ".....s..........", "......ss........", "........s.......", ".........s......", "..........ss....",
                        "............s...", ".............s.."], {'s': '#d8d4cc'}),
            'feather': (I2.FEATHER, {'F': '#d8d4cc', '4': '#a8a49c', 'f': '#8a7a6a'})}
    for n, (rows, pal) in misc.items():
        save(upscale_detail(I2.simple_map(rows, pal), count), f'{IT}/{n}.png'); count += 1
    return count

def mod_assets():
    """Texturas 32x del mod Ecos Quebrados."""
    src = '/home/claude/ecos-quebrados/src/main/resources/assets/ecosquebrados/textures'
    dst = f'{OUT}/assets/ecosquebrados/textures'
    n = 0
    tools = {f'{m}_{k}' for m in ('silver', 'lumen', 'umbral', 'eclipsium') for k in ('pickaxe', 'axe', 'shovel', 'hoe')}
    for folder in ('block', 'item'):
        for f in sorted(os.listdir(f'{src}/{folder}')):
            if not f.endswith('.png'): continue
            name = f[:-4]
            im = Image.open(f'{src}/{folder}/{f}').convert('RGBA')
            if im.size != (16, 16): continue
            if name in tools or name in {f'{m}_sword' for m in ('silver', 'lumen', 'umbral', 'eclipsium')}:
                import ornate32 as O32
                mat, kind = name.split('_', 1)
                t = O32.make(kind, mat, seed=seed_of(name))
            elif name == 'lumen_staff':
                import ornate32 as O32
                t = O32.make('staff', 'lumen', seed=3)
            else:
                t16 = hd.Tex(16, 16); t16.img = im; t16.px = im.load()
                opaque = not any(p[3] < 255 for p in im.getdata())
                t = upscale_detail(t16, seed_of(name), outline=(folder == 'item' and not opaque))
                if folder == 'block' and not any(p[3] < 255 for p in im.getdata()):
                    # textura de bloque opaca: anade relieve 32x (vetas y desgaste)
                    r = random.Random(seed_of(name))
                    for _ in range(3):
                        x, y = r.randrange(N), r.randrange(N)
                        for _ in range(r.randint(4, 9)):
                            t.set(x % N, y % N, shade(t.get(x % N, y % N), 0.72)); x += r.choice((-1, 0, 1)); y += 1
            save(t, f'{dst}/{folder}/{f}'); n += 1
    return n

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    nb = 0; skipped = []
    for f in sorted(os.listdir(f'{VAN}/block')):
        if not f.endswith('.png'): continue
        name = f[:-4]
        if is_animated('block', name): continue
        im = Image.open(f'{VAN}/block/{f}')
        if im.size != (16, 16): continue
        try:
            t = block(name, f'{VAN}/block/{f}') or extra(name, f'{VAN}/block/{f}')
        except Exception as e:
            print('ERR', name, e); t = None
        if t is None:
            skipped.append(name); continue
        save(t, f'{BT}/{f}'); nb += 1
    # overlay del cesped (escala de grises para el tinte del bioma)
    ov = hd.Tex(N, N)
    r = random.Random(7)
    for x in range(N):
        h = 5 + r.randint(0, 4)
        for y in range(h): ov.set(x, y, (150 + r.randint(0, 40),) * 3 + (255,))
    save(ov, f'{BT}/grass_block_side_overlay.png')
    dirt = vpal(f'{VAN}/block/dirt.png')
    gs = hd.granular(dirt, 11)
    for x in range(N):
        for y in range(5 + random.Random(x).randint(0, 4)): gs.set(x, y, (0, 0, 0, 0) if False else hd._rgb(0.25, 0.22, 0.25))
    save(gs, f'{BT}/grass_block_side.png')
    ni = items()
    nm = mod_assets()
    with open(f'{OUT}/pack.mcmeta', 'w') as fp:
        json.dump({'pack': {'pack_format': 34, 'supported_formats': [34, 34],
                            'description': '§5Ecos Quebrados §8- §7Vigilia Oscura §8(32x dark fantasy)'}}, fp, indent=2)
    print(f'bloques: {nb}, objetos vanilla: {ni}, mod: {nm}, sin cubrir: {len(skipped)}')
    with open('/home/claude/pack/skipped.txt', 'w') as fp:
        fp.write('\n'.join(skipped))

if __name__ == '__main__':
    main()
