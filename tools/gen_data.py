"""Genera data (recetas, loot, tags, worldgen) de Ecos Quebrados."""
import json, os

MOD = 'ecosquebrados'
ROOT = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources')
D = os.path.join(ROOT, 'data', MOD)
DM = os.path.join(ROOT, 'data', 'minecraft')
DC = os.path.join(ROOT, 'data', 'c')

def wj(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)

def m(n): return n if ':' in n else f'{MOD}:{n}'

# =================================================================== LOOT DE BLOQUES
SELF_DROP = [
    'raw_silver_block', 'silver_block', 'ash_log', 'ash_wood', 'stripped_ash_log', 'stripped_ash_wood', 'ash_planks',
    'ash_stairs', 'ash_fence', 'ash_fence_gate', 'ash_trapdoor', 'ash_button', 'ash_pressure_plate', 'ash_sapling',
    'shadow_slate', 'shadow_slate_stairs', 'shadow_slate_wall', 'shadow_slate_bricks', 'shadow_slate_brick_stairs',
    'shadow_slate_brick_wall', 'cracked_shadow_slate_bricks', 'chiseled_shadow_slate', 'shadow_slate_pillar', 'shadow_slate_tiles',
    'pale_marble', 'pale_marble_stairs', 'pale_marble_wall', 'pale_marble_bricks', 'pale_marble_brick_stairs', 'pale_marble_brick_wall',
    'chiseled_pale_marble', 'pale_marble_pillar', 'crystal_lantern', 'silver_chain', 'wrought_iron_bars', 'brazier', 'candelabra',
    'gargoyle_statue', 'funerary_urn', 'stone_bench', 'ashen_tapestry', 'echo_flower', 'ashen_soil',
]
SLABS = ['ash_slab', 'shadow_slate_slab', 'shadow_slate_brick_slab', 'pale_marble_slab', 'pale_marble_brick_slab']

SILK = {'condition': 'minecraft:match_tool', 'predicate': {'predicates': {'minecraft:enchantments': [
    {'enchantments': 'minecraft:silk_touch', 'levels': {'min': 1}}]}}}
SHEARS = {'condition': 'minecraft:match_tool', 'predicate': {'items': 'minecraft:shears'}}
SURVIVES = {'condition': 'minecraft:survives_explosion'}

def block_loot(name, pools):
    wj(f'{D}/loot_table/blocks/{name}.json', {'type': 'minecraft:block', 'random_sequence': f'{MOD}:blocks/{name}', 'pools': pools})

def gen_block_loot():
    for b in SELF_DROP:
        block_loot(b, [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m(b)}], 'conditions': [SURVIVES]}])
    for s in SLABS:
        block_loot(s, [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m(s), 'functions': [
            {'function': 'minecraft:set_count', 'count': 2, 'add': False,
             'conditions': [{'condition': 'minecraft:block_state_property', 'block': m(s), 'properties': {'type': 'double'}}]},
            {'function': 'minecraft:explosion_decay'}]}]}])
    block_loot('ash_door', [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m('ash_door'), 'conditions': [
        {'condition': 'minecraft:block_state_property', 'block': m('ash_door'), 'properties': {'half': 'lower'}}]}], 'conditions': [SURVIVES]}])
    for ore in ('silver_ore', 'deepslate_silver_ore'):
        block_loot(ore, [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:alternatives', 'children': [
            {'type': 'minecraft:item', 'name': m(ore), 'conditions': [SILK]},
            {'type': 'minecraft:item', 'name': m('raw_silver'), 'functions': [
                {'function': 'minecraft:apply_bonus', 'enchantment': 'minecraft:fortune', 'formula': 'minecraft:ore_drops'},
                {'function': 'minecraft:explosion_decay'}]}]}]}])
    block_loot('ash_leaves', [
        {'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:alternatives', 'children': [
            {'type': 'minecraft:item', 'name': m('ash_leaves'), 'conditions': [{'condition': 'minecraft:any_of', 'terms': [SHEARS, SILK]}]},
            {'type': 'minecraft:item', 'name': m('ash_sapling'), 'conditions': [SURVIVES, {'condition': 'minecraft:table_bonus',
                'enchantment': 'minecraft:fortune', 'chances': [0.05, 0.0625, 0.083333336, 0.1]}]}]}]},
        {'rolls': 1, 'bonus_rolls': 0, 'conditions': [{'condition': 'minecraft:inverted', 'term': {'condition': 'minecraft:any_of', 'terms': [SHEARS, SILK]}}],
         'entries': [{'type': 'minecraft:item', 'name': 'minecraft:stick', 'functions': [
             {'function': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': 1, 'max': 2}, 'add': False},
             {'function': 'minecraft:explosion_decay'}], 'conditions': [{'condition': 'minecraft:table_bonus',
                'enchantment': 'minecraft:fortune', 'chances': [0.02, 0.022222223, 0.025, 0.033333335, 0.1]}]},
         ]},
        {'rolls': 1, 'bonus_rolls': 0, 'conditions': [{'condition': 'minecraft:inverted', 'term': {'condition': 'minecraft:any_of', 'terms': [SHEARS, SILK]}}],
         'entries': [{'type': 'minecraft:item', 'name': m('ash_berries'), 'conditions': [{'condition': 'minecraft:table_bonus',
                'enchantment': 'minecraft:fortune', 'chances': [0.01, 0.015, 0.02, 0.03, 0.05]}]}]},
    ])
    block_loot('withered_grass', [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:alternatives', 'children': [
        {'type': 'minecraft:item', 'name': m('withered_grass'), 'conditions': [SHEARS]},
        {'type': 'minecraft:item', 'name': m('ash_dust'), 'conditions': [{'condition': 'minecraft:random_chance', 'chance': 0.1}]}]}]}])
    block_loot('ash_berry_bush', [
        {'rolls': 1, 'bonus_rolls': 0, 'conditions': [{'condition': 'minecraft:block_state_property', 'block': m('ash_berry_bush'), 'properties': {'age': '3'}}],
         'entries': [{'type': 'minecraft:item', 'name': m('ash_berries')}],
         'functions': [{'function': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': 2, 'max': 3}, 'add': False},
                       {'function': 'minecraft:apply_bonus', 'enchantment': 'minecraft:fortune', 'formula': 'minecraft:uniform_bonus_count', 'parameters': {'bonusMultiplier': 1}}]},
        {'rolls': 1, 'bonus_rolls': 0, 'conditions': [{'condition': 'minecraft:block_state_property', 'block': m('ash_berry_bush'), 'properties': {'age': '2'}}],
         'entries': [{'type': 'minecraft:item', 'name': m('ash_berries')}],
         'functions': [{'function': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': 1, 'max': 2}, 'add': False}]},
    ])
    for pot, plant in (('potted_ash_sapling', 'ash_sapling'), ('potted_echo_flower', 'echo_flower')):
        block_loot(pot, [
            {'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': 'minecraft:flower_pot'}], 'conditions': [SURVIVES]},
            {'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m(plant)}], 'conditions': [SURVIVES]}])
    block_loot('arcane_bookshelf', [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:alternatives', 'children': [
        {'type': 'minecraft:item', 'name': m('arcane_bookshelf'), 'conditions': [SILK]},
        {'type': 'minecraft:item', 'name': 'minecraft:book', 'functions': [{'function': 'minecraft:set_count', 'count': 3, 'add': False},
                                                                           {'function': 'minecraft:explosion_decay'}]}]}]}])
    for g in ('vigil_stained_glass', 'vigil_stained_glass_pane'):
        block_loot(g, [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m(g)}], 'conditions': [SILK]}])

# =================================================================== LOOT DE ENTIDADES
def looting(mn=0, mx=1):
    return {'function': 'minecraft:enchanted_count_increase', 'enchantment': 'minecraft:looting',
            'count': {'type': 'minecraft:uniform', 'min': mn, 'max': mx}}

def count(mn, mx):
    return {'function': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': mn, 'max': mx}, 'add': False}

KILLED_BY_PLAYER = {'condition': 'minecraft:killed_by_player'}
ON_FIRE = {'function': 'minecraft:furnace_smelt', 'conditions': [{'condition': 'minecraft:entity_properties', 'entity': 'this',
                                                                   'predicate': {'flags': {'is_on_fire': True}}}]}

def entity_loot(name, pools):
    wj(f'{D}/loot_table/entities/{name}.json', {'type': 'minecraft:entity', 'random_sequence': f'{MOD}:entities/{name}', 'pools': pools})

def gen_entity_loot():
    entity_loot('raven', [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m('raven_feather'),
                                                                     'functions': [count(0, 2), looting()]}]}])
    entity_loot('ashen_deer', [
        {'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m('raw_venison'), 'functions': [count(1, 3), ON_FIRE, looting()]}]},
        {'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': 'minecraft:leather', 'functions': [count(0, 2), looting()]}]},
        {'rolls': 1, 'bonus_rolls': 0, 'conditions': [KILLED_BY_PLAYER, {'condition': 'minecraft:random_chance', 'chance': 0.2}],
         'entries': [{'type': 'minecraft:item', 'name': m('deer_antler')}]},
    ])
    entity_loot('withered', [
        {'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': 'minecraft:rotten_flesh', 'functions': [count(0, 2), looting()]}]},
        {'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m('ash_dust'), 'functions': [count(0, 2), looting()]}]},
        {'rolls': 1, 'bonus_rolls': 0, 'conditions': [KILLED_BY_PLAYER, {'condition': 'minecraft:random_chance_with_enchanted_bonus',
            'enchantment': 'minecraft:looting', 'unenchanted_chance': 0.08, 'enchanted_chance': {'type': 'minecraft:linear', 'base': 0.11, 'per_level_above_first': 0.03}}],
         'entries': [{'type': 'minecraft:item', 'name': m('corrupted_shard')}]},
        {'rolls': 1, 'bonus_rolls': 0, 'conditions': [KILLED_BY_PLAYER, {'condition': 'minecraft:random_chance', 'chance': 0.03}],
         'entries': [{'type': 'minecraft:item', 'name': m('silver_nugget'), 'functions': [count(1, 3)]}]},
    ])

# =================================================================== RECETAS
def I(n): return {'tag': n[1:]} if n.startswith('#') else {'item': m(n) if ':' not in n and not n.startswith('minecraft') else n}

def VAN(n): return 'minecraft:' + n

def shaped(name, pattern, key, result, cnt=1, cat='misc'):
    wj(f'{D}/recipe/{name}.json', {'type': 'minecraft:crafting_shaped', 'category': cat, 'pattern': pattern,
                                   'key': {k: I(v) for k, v in key.items()}, 'result': {'id': m(result), 'count': cnt}})

def shapeless(name, ings, result, cnt=1, cat='misc'):
    wj(f'{D}/recipe/{name}.json', {'type': 'minecraft:crafting_shapeless', 'category': cat,
                                   'ingredients': [I(i) for i in ings], 'result': {'id': m(result), 'count': cnt}})

def cook(name, ing, result, xp=0.1, time=200, kinds=('smelting',)):
    for k in kinds:
        t = {'smelting': time, 'blasting': time // 2, 'smoking': time // 2, 'campfire_cooking': time * 3}[k]
        wj(f'{D}/recipe/{name}_from_{k}.json', {'type': f'minecraft:{k}', 'category': 'misc', 'ingredient': I(ing),
                                                'result': {'id': m(result)}, 'experience': xp, 'cookingtime': t})

def cut(name, ing, result, cnt=1):
    wj(f'{D}/recipe/{name}.json', {'type': 'minecraft:stonecutting', 'ingredient': I(ing), 'result': {'id': m(result), 'count': cnt}})

def gen_recipes():
    # plata
    cook('silver_ingot_raw', 'raw_silver', 'silver_ingot', 0.7, 200, ('smelting', 'blasting'))
    cook('silver_ingot_ore', 'silver_ore', 'silver_ingot', 0.7, 200, ('smelting', 'blasting'))
    cook('silver_ingot_deepslate_ore', 'deepslate_silver_ore', 'silver_ingot', 0.7, 200, ('smelting', 'blasting'))
    shaped('silver_block', ['###', '###', '###'], {'#': 'silver_ingot'}, 'silver_block', cat='building')
    shapeless('silver_ingot_from_block', ['silver_block'], 'silver_ingot', 9)
    shaped('silver_ingot_from_nuggets', ['###', '###', '###'], {'#': 'silver_nugget'}, 'silver_ingot')
    shapeless('silver_nugget', ['silver_ingot'], 'silver_nugget', 9)
    shaped('raw_silver_block', ['###', '###', '###'], {'#': 'raw_silver'}, 'raw_silver_block', cat='building')
    shapeless('raw_silver_from_block', ['raw_silver_block'], 'raw_silver', 9)
    S, ST = 'silver_ingot', 'minecraft:stick'
    shaped('silver_sword', ['#', '#', '/'], {'#': S, '/': ST}, 'silver_sword', cat='equipment')
    shaped('silver_pickaxe', ['###', ' / ', ' / '], {'#': S, '/': ST}, 'silver_pickaxe', cat='equipment')
    shaped('silver_axe', ['##', '#/', ' /'], {'#': S, '/': ST}, 'silver_axe', cat='equipment')
    shaped('silver_shovel', ['#', '/', '/'], {'#': S, '/': ST}, 'silver_shovel', cat='equipment')
    shaped('silver_hoe', ['##', ' /', ' /'], {'#': S, '/': ST}, 'silver_hoe', cat='equipment')
    shaped('silver_helmet', ['###', '# #'], {'#': S}, 'silver_helmet', cat='equipment')
    shaped('silver_chestplate', ['# #', '###', '###'], {'#': S}, 'silver_chestplate', cat='equipment')
    shaped('silver_leggings', ['###', '# #', '# #'], {'#': S}, 'silver_leggings', cat='equipment')
    shaped('silver_boots', ['# #', '# #'], {'#': S}, 'silver_boots', cat='equipment')
    for t in ('sword', 'pickaxe', 'axe', 'shovel', 'hoe', 'helmet', 'chestplate', 'leggings', 'boots'):
        cook(f'silver_nugget_from_{t}', f'silver_{t}', 'silver_nugget', 0.1, 200, ('smelting', 'blasting'))

    # madera de ceniza
    shapeless('ash_planks', ['#ecosquebrados:ash_logs'], 'ash_planks', 4, 'building')
    shaped('ash_wood', ['##', '##'], {'#': 'ash_log'}, 'ash_wood', 3, 'building')
    shaped('stripped_ash_wood', ['##', '##'], {'#': 'stripped_ash_log'}, 'stripped_ash_wood', 3, 'building')
    P = 'ash_planks'
    shaped('ash_stairs', ['#  ', '## ', '###'], {'#': P}, 'ash_stairs', 4, 'building')
    shaped('ash_slab', ['###'], {'#': P}, 'ash_slab', 6, 'building')
    shaped('ash_fence', ['#/#', '#/#'], {'#': P, '/': ST}, 'ash_fence', 3)
    shaped('ash_fence_gate', ['/#/', '/#/'], {'#': P, '/': ST}, 'ash_fence_gate', 1, 'redstone')
    shaped('ash_door', ['##', '##', '##'], {'#': P}, 'ash_door', 3, 'redstone')
    shaped('ash_trapdoor', ['###', '###'], {'#': P}, 'ash_trapdoor', 2, 'redstone')
    shapeless('ash_button', [P], 'ash_button', 1, 'redstone')
    shaped('ash_pressure_plate', ['##'], {'#': P}, 'ash_pressure_plate', 1, 'redstone')

    # pizarra sombria y marmol
    shaped('shadow_slate', ['###', '#d#', '###'], {'#': 'minecraft:cobbled_deepslate', 'd': 'ash_dust'}, 'shadow_slate', 8, 'building')
    shaped('pale_marble', ['cq', 'qc'], {'c': 'minecraft:calcite', 'q': 'minecraft:quartz'}, 'pale_marble', 4, 'building')
    for base, pre in (('shadow_slate', 'shadow_slate'), ('pale_marble', 'pale_marble')):
        bricks = f'{pre}_bricks'
        brick = 'shadow_slate_brick' if pre == 'shadow_slate' else 'pale_marble_brick'
        shaped(bricks, ['##', '##'], {'#': base}, bricks, 4, 'building')
        shaped(f'{pre}_stairs', ['#  ', '## ', '###'], {'#': base}, f'{pre}_stairs', 4, 'building')
        shaped(f'{pre}_slab', ['###'], {'#': base}, f'{pre}_slab', 6, 'building')
        shaped(f'{pre}_wall', ['###', '###'], {'#': base}, f'{pre}_wall', 6, 'building')
        shaped(f'{brick}_stairs', ['#  ', '## ', '###'], {'#': bricks}, f'{brick}_stairs', 4, 'building')
        shaped(f'{brick}_slab', ['###'], {'#': bricks}, f'{brick}_slab', 6, 'building')
        shaped(f'{brick}_wall', ['###', '###'], {'#': bricks}, f'{brick}_wall', 6, 'building')
        shaped(f'chiseled_{pre}', ['#', '#'], {'#': f'{pre}_slab'}, f'chiseled_{pre}', 1, 'building')
        shaped(f'{pre}_pillar', ['#', '#'], {'#': base}, f'{pre}_pillar', 2, 'building')
        for out, n in ((bricks, 1), (f'{pre}_stairs', 1), (f'{pre}_slab', 2), (f'{pre}_wall', 1), (f'{brick}_stairs', 1),
                       (f'{brick}_slab', 2), (f'{brick}_wall', 1), (f'chiseled_{pre}', 1), (f'{pre}_pillar', 1)):
            cut(f'{out}_stonecutting', base, out, n)
        for out, n in ((f'{brick}_stairs', 1), (f'{brick}_slab', 2), (f'{brick}_wall', 1)):
            cut(f'{out}_from_bricks_stonecutting', bricks, out, n)
    cook('cracked_shadow_slate_bricks', 'shadow_slate_bricks', 'cracked_shadow_slate_bricks', 0.1)
    shaped('shadow_slate_tiles', ['##', '##'], {'#': 'shadow_slate_bricks'}, 'shadow_slate_tiles', 4, 'building')
    cut('shadow_slate_tiles_stonecutting', 'shadow_slate', 'shadow_slate_tiles', 1)

    # decoracion
    shaped('crystal_lantern', ['nnn', 'nfn', 'nnn'], {'n': 'silver_nugget', 'f': 'echo_flower'}, 'crystal_lantern', 1, 'building')
    shaped('silver_chain', ['n', 'i', 'n'], {'n': 'silver_nugget', 'i': 'silver_ingot'}, 'silver_chain', 1, 'building')
    shaped('wrought_iron_bars', ['nin', 'nin'], {'n': 'minecraft:iron_nugget', 'i': 'minecraft:iron_ingot'}, 'wrought_iron_bars', 8, 'building')
    shaped('brazier', ['i i', 'ici', 'sss'], {'i': 'minecraft:iron_ingot', 'c': '#minecraft:coals', 's': 'shadow_slate'}, 'brazier', 1, 'building')
    shaped('candelabra', ['ccc', ' i ', 'nnn'], {'c': 'minecraft:candle', 'i': 'silver_ingot', 'n': 'silver_nugget'}, 'candelabra', 1, 'building')
    shaped('arcane_bookshelf', ['ppp', 'bab', 'ppp'], {'p': 'ash_planks', 'b': 'minecraft:book', 'a': 'minecraft:amethyst_shard'}, 'arcane_bookshelf', 1, 'building')
    shaped('gargoyle_statue', ['sds', 'sss', 's s'], {'s': 'shadow_slate', 'd': 'ash_dust'}, 'gargoyle_statue', 1, 'building')
    shaped('funerary_urn', ['m m', 'mbm', ' m '], {'m': 'pale_marble', 'b': 'minecraft:bone'}, 'funerary_urn', 1, 'building')
    shaped('vigil_stained_glass', ['ggg', 'gfg', 'ggg'], {'g': 'minecraft:glass', 'f': 'echo_flower'}, 'vigil_stained_glass', 8, 'building')
    shaped('vigil_stained_glass_pane', ['ggg', 'ggg'], {'g': 'vigil_stained_glass'}, 'vigil_stained_glass_pane', 16, 'building')
    shaped('stone_bench', ['sss', 'b b'], {'s': 'shadow_slate_brick_slab', 'b': 'shadow_slate_bricks'}, 'stone_bench', 2, 'building')
    shaped('ashen_tapestry', ['///', 'www', 'wdw'], {'/': ST, 'w': 'minecraft:gray_wool', 'd': 'ash_dust'}, 'ashen_tapestry', 2, 'building')
    shapeless('ash_dust', ['minecraft:charcoal', 'minecraft:bone_meal'], 'ash_dust', 2)
    shapeless('ashen_soil', ['minecraft:coarse_dirt', 'ash_dust'], 'ashen_soil', 1, 'building')

    # comida
    shaped('vigil_bread', ['wbw'], {'w': 'minecraft:wheat', 'b': 'ash_berries'}, 'vigil_bread', 1, 'misc')
    cook('cooked_venison', 'raw_venison', 'cooked_venison', 0.35, 200, ('smelting', 'smoking', 'campfire_cooking'))
    shapeless('ash_berry_pie', ['ash_berries', 'ash_berries', 'ash_berries', 'minecraft:sugar', '#c:eggs'], 'ash_berry_pie')
    shapeless('venison_stew', ['minecraft:bowl', 'cooked_venison', 'minecraft:brown_mushroom', 'minecraft:carrot', 'minecraft:potato'], 'venison_stew')
    shapeless('echo_flower_tea', ['minecraft:glass_bottle', 'echo_flower', 'minecraft:sugar'], 'echo_flower_tea')
    shapeless('ashen_wine', ['minecraft:glass_bottle', 'ash_berries', 'ash_berries', 'ash_berries', 'minecraft:sugar'], 'ashen_wine')
    shapeless('purple_dye_from_echo_flower', ['echo_flower'], 'minecraft:purple_dye')

# =================================================================== TAGS
def tag(kind, ns, name, values):
    base = {'minecraft': DM, 'c': DC, MOD: D}[ns]
    wj(f'{base}/tags/{kind}/{name}.json', {'replace': False, 'values': [m(v) if not v.startswith('#') else v for v in values]})

ASH_WOOD = ['ash_planks', 'ash_stairs', 'ash_slab', 'ash_fence', 'ash_fence_gate', 'ash_door', 'ash_trapdoor', 'ash_button', 'ash_pressure_plate']
LOGS = ['ash_log', 'ash_wood', 'stripped_ash_log', 'stripped_ash_wood']
SLATE = ['shadow_slate', 'shadow_slate_stairs', 'shadow_slate_slab', 'shadow_slate_wall', 'shadow_slate_bricks', 'shadow_slate_brick_stairs',
         'shadow_slate_brick_slab', 'shadow_slate_brick_wall', 'cracked_shadow_slate_bricks', 'chiseled_shadow_slate', 'shadow_slate_pillar', 'shadow_slate_tiles']
MARBLE = ['pale_marble', 'pale_marble_stairs', 'pale_marble_slab', 'pale_marble_wall', 'pale_marble_bricks', 'pale_marble_brick_stairs',
          'pale_marble_brick_slab', 'pale_marble_brick_wall', 'chiseled_pale_marble', 'pale_marble_pillar']
STAIRS = ['shadow_slate_stairs', 'shadow_slate_brick_stairs', 'pale_marble_stairs', 'pale_marble_brick_stairs']
SLABS_STONE = ['shadow_slate_slab', 'shadow_slate_brick_slab', 'pale_marble_slab', 'pale_marble_brick_slab']
WALLS = ['shadow_slate_wall', 'shadow_slate_brick_wall', 'pale_marble_wall', 'pale_marble_brick_wall']

def gen_tags():
    pick = ['silver_ore', 'deepslate_silver_ore', 'raw_silver_block', 'silver_block'] + SLATE + MARBLE + [
        'crystal_lantern', 'silver_chain', 'wrought_iron_bars', 'brazier', 'candelabra', 'gargoyle_statue', 'funerary_urn', 'stone_bench']
    tag('block', 'minecraft', 'mineable/pickaxe', pick)
    tag('block', 'minecraft', 'mineable/axe', LOGS + ASH_WOOD + ['arcane_bookshelf'])
    tag('block', 'minecraft', 'mineable/shovel', ['ashen_soil'])
    tag('block', 'minecraft', 'mineable/hoe', ['ash_leaves'])
    tag('block', 'minecraft', 'needs_stone_tool', ['silver_ore', 'deepslate_silver_ore', 'raw_silver_block', 'silver_block'])
    tag('block', MOD, 'ash_logs', LOGS)
    tag('item', MOD, 'ash_logs', LOGS)
    for kind in ('block', 'item'):
        tag(kind, 'minecraft', 'logs_that_burn', ['#ecosquebrados:ash_logs'])
        tag(kind, 'minecraft', 'planks', ['ash_planks'])
        tag(kind, 'minecraft', 'wooden_stairs', ['ash_stairs'])
        tag(kind, 'minecraft', 'wooden_slabs', ['ash_slab'])
        tag(kind, 'minecraft', 'wooden_fences', ['ash_fence'])
        tag(kind, 'minecraft', 'fence_gates', ['ash_fence_gate'])
        tag(kind, 'minecraft', 'wooden_doors', ['ash_door'])
        tag(kind, 'minecraft', 'wooden_trapdoors', ['ash_trapdoor'])
        tag(kind, 'minecraft', 'wooden_buttons', ['ash_button'])
        tag(kind, 'minecraft', 'wooden_pressure_plates', ['ash_pressure_plate'])
        tag(kind, 'minecraft', 'leaves', ['ash_leaves'])
        tag(kind, 'minecraft', 'saplings', ['ash_sapling'])
        tag(kind, 'minecraft', 'small_flowers', ['echo_flower'])
        tag(kind, 'minecraft', 'stairs', STAIRS)
        tag(kind, 'minecraft', 'slabs', SLABS_STONE)
        tag(kind, 'minecraft', 'walls', WALLS)
        tag(kind, 'minecraft', 'dirt', ['ashen_soil'])
        tag(kind, 'c', 'ores', ['silver_ore', 'deepslate_silver_ore'])
        tag(kind, 'c', 'ores/silver', ['silver_ore', 'deepslate_silver_ore'])
        tag(kind, 'c', 'storage_blocks/silver', ['silver_block'])
        tag(kind, 'c', 'storage_blocks/raw_silver', ['raw_silver_block'])
        tag(kind, 'c', 'glass_blocks', ['vigil_stained_glass'])
        tag(kind, 'c', 'glass_panes', ['vigil_stained_glass_pane'])
        tag(kind, 'minecraft', 'enchantment_power_provider', ['arcane_bookshelf']) if kind == 'block' else None
    tag('block', 'minecraft', 'flower_pots', ['potted_ash_sapling', 'potted_echo_flower'])
    tag('block', 'minecraft', 'animals_spawnable_on', ['ashen_soil'])
    tag('block', 'minecraft', 'replaceable_by_trees', ['withered_grass'])
    tag('block', 'minecraft', 'replaceable', ['withered_grass'])
    tag('block', 'minecraft', 'sword_efficient', ['withered_grass', 'ash_berry_bush'])
    tag('block', 'minecraft', 'enchantment_power_transmitter', ['withered_grass'])
    tag('block', 'minecraft', 'bee_growables', ['ash_berry_bush'])

    tag('item', 'minecraft', 'swords', ['silver_sword'])
    tag('item', 'minecraft', 'pickaxes', ['silver_pickaxe'])
    tag('item', 'minecraft', 'axes', ['silver_axe'])
    tag('item', 'minecraft', 'shovels', ['silver_shovel'])
    tag('item', 'minecraft', 'hoes', ['silver_hoe'])
    tag('item', 'minecraft', 'head_armor', ['silver_helmet'])
    tag('item', 'minecraft', 'chest_armor', ['silver_chestplate'])
    tag('item', 'minecraft', 'leg_armor', ['silver_leggings'])
    tag('item', 'minecraft', 'foot_armor', ['silver_boots'])
    tag('item', 'minecraft', 'trimmable_armor', ['silver_helmet', 'silver_chestplate', 'silver_leggings', 'silver_boots'])
    tag('item', 'minecraft', 'beacon_payment_items', ['silver_ingot'])
    tag('item', 'c', 'ingots', ['silver_ingot'])
    tag('item', 'c', 'ingots/silver', ['silver_ingot'])
    tag('item', 'c', 'nuggets', ['silver_nugget'])
    tag('item', 'c', 'nuggets/silver', ['silver_nugget'])
    tag('item', 'c', 'raw_materials', ['raw_silver'])
    tag('item', 'c', 'raw_materials/silver', ['raw_silver'])
    tag('item', 'c', 'foods/berry', ['ash_berries'])
    tag('item', 'c', 'foods/raw_meat', ['raw_venison'])
    tag('item', 'c', 'foods/cooked_meat', ['cooked_venison'])
    tag('item', MOD, 'silver_weapons', ['silver_sword', 'silver_axe'])
    tag('item', 'minecraft', 'meat', ['raw_venison', 'cooked_venison'])

    tag('entity_type', MOD, 'corrupted', ['withered', '#minecraft:undead'])
    tag('entity_type', 'minecraft', 'undead', ['withered'])

    # biomas
    BIOMES = ['withered_forest', 'fallen_moor']
    tag('worldgen/biome', 'minecraft', 'is_overworld', BIOMES)
    tag('worldgen/biome', 'minecraft', 'is_forest', ['withered_forest'])
    tag('worldgen/biome', 'c', 'is_overworld', BIOMES)
    tag('worldgen/biome', 'c', 'is_spooky', BIOMES)
    tag('worldgen/biome', 'c', 'is_dead', BIOMES)
    tag('worldgen/biome', MOD, 'is_withered', BIOMES)
    tag('worldgen/biome', 'minecraft', 'has_structure/mineshaft', BIOMES)
    tag('worldgen/biome', 'minecraft', 'has_structure/ruined_portal_standard', BIOMES)
    tag('worldgen/biome', 'minecraft', 'has_structure/woodland_mansion', ['withered_forest'])
    tag('worldgen/biome', 'minecraft', 'has_structure/pillager_outpost', ['fallen_moor'])
    tag('worldgen/biome', 'minecraft', 'stronghold_biased_to', BIOMES)
    tag('worldgen/biome', 'minecraft', 'has_structure/trail_ruins', ['withered_forest'])

# =================================================================== WORLDGEN
def state(name, props=None):
    s = {'Name': m(name)}
    if props: s['Properties'] = props
    return s

def cf(name, obj): wj(f'{D}/worldgen/configured_feature/{name}.json', obj)
def pf(name, feature, placement): wj(f'{D}/worldgen/placed_feature/{name}.json', {'feature': feature, 'placement': placement})

LEAF = state('ash_leaves', {'distance': '7', 'persistent': 'false', 'waterlogged': 'false'})
LOG = state('ash_log', {'axis': 'y'})

def survive(block): return {'type': 'minecraft:block_predicate_filter', 'predicate': {'type': 'minecraft:would_survive', 'state': state(block, {'stage': '0'})}}

def gen_worldgen():
    base_tree = lambda trunk, foliage, size: {'type': 'minecraft:tree', 'config': {
        'ignore_vines': True, 'force_dirt': False,
        'minimum_size': size,
        'dirt_provider': {'type': 'minecraft:simple_state_provider', 'state': {'Name': 'minecraft:dirt'}},
        'trunk_provider': {'type': 'minecraft:simple_state_provider', 'state': LOG},
        'foliage_provider': {'type': 'minecraft:simple_state_provider', 'state': LEAF},
        'trunk_placer': trunk, 'foliage_placer': foliage, 'decorators': []}}
    two = {'type': 'minecraft:two_layers_feature_size', 'limit': 1, 'lower_size': 0, 'upper_size': 2}
    cf('ash_tree', base_tree({'type': 'minecraft:forking_trunk_placer', 'base_height': 5, 'height_rand_a': 2, 'height_rand_b': 2},
                             {'type': 'minecraft:acacia_foliage_placer', 'radius': 2, 'offset': 0}, two))
    cf('ash_tree_dead', base_tree({'type': 'minecraft:bending_trunk_placer', 'base_height': 5, 'height_rand_a': 2, 'height_rand_b': 1,
                                   'min_height_for_leaves': 4, 'bend_length': {'type': 'minecraft:uniform', 'min_inclusive': 1, 'max_inclusive': 2}},
                                  {'type': 'minecraft:random_spread_foliage_placer', 'radius': 2, 'offset': 0,
                                   'foliage_height': 2, 'leaf_placement_attempts': 18}, two))
    cf('ash_tree_tall', base_tree({'type': 'minecraft:straight_trunk_placer', 'base_height': 8, 'height_rand_a': 3, 'height_rand_b': 2},
                                  {'type': 'minecraft:spruce_foliage_placer', 'radius': {'type': 'minecraft:uniform', 'min_inclusive': 1, 'max_inclusive': 2},
                                   'offset': {'type': 'minecraft:uniform', 'min_inclusive': 0, 'max_inclusive': 1},
                                   'trunk_height': {'type': 'minecraft:uniform', 'min_inclusive': 2, 'max_inclusive': 4}}, two))
    for t in ('ash_tree', 'ash_tree_dead', 'ash_tree_tall'):
        pf(f'{t}_checked', m(t), [survive('ash_sapling')])
    cf('withered_forest_trees', {'type': 'minecraft:random_selector', 'config': {
        'features': [{'chance': 0.25, 'feature': m('ash_tree_dead_checked')}, {'chance': 0.2, 'feature': m('ash_tree_tall_checked')}],
        'default': m('ash_tree_checked')}})
    tree_place = lambda c: [{'type': 'minecraft:count', 'count': c}, {'type': 'minecraft:in_square'},
                            {'type': 'minecraft:surface_water_depth_filter', 'max_water_depth': 0},
                            {'type': 'minecraft:heightmap', 'heightmap': 'OCEAN_FLOOR'}, {'type': 'minecraft:biome'}]
    pf('withered_forest_trees', m('withered_forest_trees'), tree_place(
        {'type': 'minecraft:weighted_list', 'distribution': [{'data': 7, 'weight': 9}, {'data': 10, 'weight': 1}]}))
    pf('moor_trees', m('withered_forest_trees'), [
        {'type': 'minecraft:rarity_filter', 'chance': 3}, {'type': 'minecraft:in_square'},
        {'type': 'minecraft:surface_water_depth_filter', 'max_water_depth': 0},
        {'type': 'minecraft:heightmap', 'heightmap': 'OCEAN_FLOOR'}, {'type': 'minecraft:biome'}])

    # plata
    targets = [{'target': {'predicate_type': 'minecraft:tag_match', 'tag': 'minecraft:stone_ore_replaceables'}, 'state': state('silver_ore')},
               {'target': {'predicate_type': 'minecraft:tag_match', 'tag': 'minecraft:deepslate_ore_replaceables'}, 'state': state('deepslate_silver_ore')}]
    cf('ore_silver', {'type': 'minecraft:ore', 'config': {'size': 8, 'discard_chance_on_air_exposure': 0.0, 'targets': targets}})
    cf('ore_silver_small', {'type': 'minecraft:ore', 'config': {'size': 4, 'discard_chance_on_air_exposure': 0.3, 'targets': targets}})
    pf('ore_silver', m('ore_silver'), [{'type': 'minecraft:count', 'count': 6}, {'type': 'minecraft:in_square'},
        {'type': 'minecraft:height_range', 'height': {'type': 'minecraft:trapezoid', 'min_inclusive': {'absolute': -48}, 'max_inclusive': {'absolute': 48}}},
        {'type': 'minecraft:biome'}])
    pf('ore_silver_extra', m('ore_silver_small'), [{'type': 'minecraft:count', 'count': 8}, {'type': 'minecraft:in_square'},
        {'type': 'minecraft:height_range', 'height': {'type': 'minecraft:uniform', 'min_inclusive': {'absolute': 0}, 'max_inclusive': {'absolute': 96}}},
        {'type': 'minecraft:biome'}])
    wj(f'{D}/neoforge/biome_modifier/add_silver_ore.json', {'type': 'neoforge:add_features', 'biomes': '#minecraft:is_overworld',
                                                             'features': m('ore_silver'), 'step': 'underground_ores'})

    # vegetacion
    def patch(name, block_state, tries=32, xz=7):
        cf(name, {'type': 'minecraft:random_patch', 'config': {'tries': tries, 'xz_spread': xz, 'y_spread': 3, 'feature': {
            'feature': {'type': 'minecraft:simple_block', 'config': {'to_place': {'type': 'minecraft:simple_state_provider', 'state': block_state}}},
            'placement': [{'type': 'minecraft:block_predicate_filter', 'predicate': {'type': 'minecraft:matching_blocks', 'blocks': 'minecraft:air'}}]}}})
    patch('patch_withered_grass', state('withered_grass'))
    patch('patch_echo_flower', state('echo_flower'), 24, 6)
    patch('patch_ash_berry_bush', state('ash_berry_bush', {'age': '3'}), 16, 4)
    surface = [{'type': 'minecraft:in_square'}, {'type': 'minecraft:heightmap', 'heightmap': 'WORLD_SURFACE_WLD'}, {'type': 'minecraft:biome'}]
    pf('patch_withered_grass', m('patch_withered_grass'), [{'type': 'minecraft:count', 'count': 5}] + surface)
    pf('patch_withered_grass_dense', m('patch_withered_grass'), [{'type': 'minecraft:count', 'count': 10}] + surface)
    pf('patch_echo_flower', m('patch_echo_flower'), [{'type': 'minecraft:rarity_filter', 'chance': 3}] + surface)
    pf('patch_ash_berry_bush', m('patch_ash_berry_bush'), [{'type': 'minecraft:rarity_filter', 'chance': 10}] + surface)
    cf('moor_boulder', {'type': 'minecraft:forest_rock', 'config': {'state': state('shadow_slate')}})
    pf('moor_boulder', m('moor_boulder'), [{'type': 'minecraft:rarity_filter', 'chance': 4}, {'type': 'minecraft:in_square'},
                                           {'type': 'minecraft:heightmap', 'heightmap': 'MOTION_BLOCKING'}, {'type': 'minecraft:biome'}])

    # ---------------------------------------------------------------- biomas
    ores = ['minecraft:ore_dirt', 'minecraft:ore_gravel', 'minecraft:ore_granite_upper', 'minecraft:ore_granite_lower',
            'minecraft:ore_diorite_upper', 'minecraft:ore_diorite_lower', 'minecraft:ore_andesite_upper', 'minecraft:ore_andesite_lower',
            'minecraft:ore_tuff', 'minecraft:ore_coal_upper', 'minecraft:ore_coal_lower', 'minecraft:ore_iron_upper', 'minecraft:ore_iron_middle',
            'minecraft:ore_iron_small', 'minecraft:ore_gold', 'minecraft:ore_gold_lower', 'minecraft:ore_redstone', 'minecraft:ore_redstone_lower',
            'minecraft:ore_diamond', 'minecraft:ore_diamond_medium', 'minecraft:ore_diamond_large', 'minecraft:ore_diamond_buried',
            'minecraft:ore_lapis', 'minecraft:ore_lapis_buried', 'minecraft:ore_copper', 'minecraft:underwater_magma',
            'minecraft:disk_sand', 'minecraft:disk_clay', 'minecraft:disk_gravel', m('ore_silver_extra')]
    monsters = [
        {'type': 'minecraft:spider', 'weight': 100, 'minCount': 4, 'maxCount': 4},
        {'type': 'minecraft:zombie', 'weight': 80, 'minCount': 4, 'maxCount': 4},
        {'type': 'minecraft:zombie_villager', 'weight': 5, 'minCount': 1, 'maxCount': 1},
        {'type': 'minecraft:skeleton', 'weight': 100, 'minCount': 4, 'maxCount': 4},
        {'type': 'minecraft:creeper', 'weight': 100, 'minCount': 4, 'maxCount': 4},
        {'type': 'minecraft:slime', 'weight': 100, 'minCount': 4, 'maxCount': 4},
        {'type': 'minecraft:enderman', 'weight': 10, 'minCount': 1, 'maxCount': 4},
        {'type': 'minecraft:witch', 'weight': 5, 'minCount': 1, 'maxCount': 1},
    ]
    empty_spawns = {k: [] for k in ('ambient', 'axolotls', 'misc', 'underground_water_creature', 'water_ambient', 'water_creature')}

    def biome(name, temp, downfall, fx, creatures, extra_monsters, step2, veg):
        spawners = dict(empty_spawns)
        spawners['creature'] = creatures
        spawners['monster'] = monsters + extra_monsters
        spawners['ambient'] = [{'type': 'minecraft:bat', 'weight': 10, 'minCount': 8, 'maxCount': 8}]
        features = [
            [],
            ['minecraft:lake_lava_underground', 'minecraft:lake_lava_surface'],
            ['minecraft:amethyst_geode'] + step2,
            ['minecraft:monster_room', 'minecraft:monster_room_deep'],
            [], [],
            ores,
            [],
            ['minecraft:spring_water', 'minecraft:spring_lava'],
            veg + ['minecraft:brown_mushroom_normal', 'minecraft:red_mushroom_normal'],
            ['minecraft:freeze_top_layer'],
        ]
        wj(f'{D}/worldgen/biome/{name}.json', {
            'has_precipitation': True, 'temperature': temp, 'downfall': downfall,
            'effects': fx, 'spawners': spawners, 'spawn_costs': {},
            'carvers': {'air': ['minecraft:cave', 'minecraft:cave_extra_underground', 'minecraft:canyon']},
            'features': features})

    music = {'sound': m('music.withered_forest'), 'min_delay': 12000, 'max_delay': 24000, 'replace_current_music': False}
    mood = {'sound': m('ambient.withered_forest.mood'), 'tick_delay': 6000, 'block_search_extent': 8, 'offset': 2.0}
    biome('withered_forest', 0.55, 0.6, {
        'sky_color': 0x878c99, 'fog_color': 0x8f8f99, 'water_color': 0x3d4a5c, 'water_fog_color': 0x1e2530,
        'grass_color': 0x7d7a6e, 'foliage_color': 0x86827c,
        'mood_sound': mood, 'music': music,
        'particle': {'options': {'type': 'minecraft:white_ash'}, 'probability': 0.004}},
        [{'type': m('ashen_deer'), 'weight': 8, 'minCount': 2, 'maxCount': 4},
         {'type': m('raven'), 'weight': 10, 'minCount': 2, 'maxCount': 5},
         {'type': 'minecraft:fox', 'weight': 4, 'minCount': 2, 'maxCount': 3}],
        [{'type': m('withered'), 'weight': 70, 'minCount': 1, 'maxCount': 3}],
        [],
        [m('withered_forest_trees'), m('patch_withered_grass_dense'), m('patch_echo_flower'), m('patch_ash_berry_bush')])
    biome('fallen_moor', 0.4, 0.5, {
        'sky_color': 0x9aa2b0, 'fog_color': 0xaeb2ba, 'water_color': 0x45556b, 'water_fog_color': 0x202a38,
        'grass_color': 0x8c8b70, 'foliage_color': 0x8a8a72,
        'mood_sound': mood, 'music': music,
        'particle': {'options': {'type': 'minecraft:white_ash'}, 'probability': 0.0015}},
        [{'type': m('raven'), 'weight': 12, 'minCount': 3, 'maxCount': 6},
         {'type': m('ashen_deer'), 'weight': 5, 'minCount': 2, 'maxCount': 3},
         {'type': 'minecraft:sheep', 'weight': 6, 'minCount': 2, 'maxCount': 4},
         {'type': 'minecraft:rabbit', 'weight': 4, 'minCount': 2, 'maxCount': 3}],
        [{'type': m('withered'), 'weight': 90, 'minCount': 2, 'maxCount': 4}],
        [m('moor_boulder')],
        [m('moor_trees'), m('patch_withered_grass'), m('patch_echo_flower')])


if __name__ == '__main__':
    gen_block_loot()
    gen_entity_loot()
    gen_recipes()
    gen_tags()
    gen_worldgen()
    print('data ok')
