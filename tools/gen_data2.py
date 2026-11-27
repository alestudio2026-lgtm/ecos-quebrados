"""Datos de las fases 2-4: loot, recetas, tags, biomas, dimension, estructuras y logros."""
import json, os, random
import gen_data as D0
from gen_data import wj, m, block_loot, entity_loot, shaped, shapeless, cook, cut, tag, count, looting, KILLED_BY_PLAYER, SILK, SURVIVES, cf, pf, state
from nbt import Structure, Byte

D = D0.D
DM = D0.DM
MOD = 'ecosquebrados'

def simple_drop(b):
    block_loot(b, [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m(b)}], 'conditions': [SURVIVES]}])

def pool(item, mn=1, mx=1, loot=True, conds=None, extra=None):
    fns = [count(mn, mx)] + ([looting()] if loot else []) + (extra or [])
    p = {'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m(item), 'functions': fns}]}
    if conds: p['conditions'] = conds
    return p

def chance(c): return {'condition': 'minecraft:random_chance', 'chance': c}

# =================================================================== LOOT
def loot():
    for b in ('corrupted_lumen_block', 'lumen_crystal_block', 'lumen_lamp', 'umbral_mushroom', 'vigil_altar', 'silversmith_table',
              'summoning_pedestal', 'umbral_block', 'veil_stone', 'veil_stone_bricks', 'eclipsium_block'):
        simple_drop(b)
    block_loot('veil_moss', [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:alternatives', 'children': [
        {'type': 'minecraft:item', 'name': m('veil_moss'), 'conditions': [SILK]}, {'type': 'minecraft:item', 'name': m('veil_stone')}]}]}])
    block_loot('corrupted_stone', [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:alternatives', 'children': [
        {'type': 'minecraft:item', 'name': m('corrupted_stone'), 'conditions': [SILK]},
        {'type': 'minecraft:item', 'name': 'minecraft:cobbled_deepslate'}]}]}])
    block_loot('budding_corrupted_lumen', [])
    block_loot('small_corrupted_lumen_bud', [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:item', 'name': m('small_corrupted_lumen_bud')}], 'conditions': [SILK]}])
    block_loot('corrupted_lumen_cluster', [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:alternatives', 'children': [
        {'type': 'minecraft:item', 'name': m('corrupted_lumen_cluster'), 'conditions': [SILK]},
        {'type': 'minecraft:item', 'name': m('corrupted_lumen_shard'), 'functions': [
            {'function': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': 2, 'max': 4}, 'add': False},
            {'function': 'minecraft:apply_bonus', 'enchantment': 'minecraft:fortune', 'formula': 'minecraft:ore_drops'}]}]}]}])
    block_loot('eclipsium_ore', [{'rolls': 1, 'bonus_rolls': 0, 'entries': [{'type': 'minecraft:alternatives', 'children': [
        {'type': 'minecraft:item', 'name': m('eclipsium_ore'), 'conditions': [SILK]},
        {'type': 'minecraft:item', 'name': m('raw_eclipsium'), 'functions': [
            {'function': 'minecraft:apply_bonus', 'enchantment': 'minecraft:fortune', 'formula': 'minecraft:ore_drops'},
            {'function': 'minecraft:explosion_decay'}]}]}]}])

    KP = [KILLED_BY_PLAYER]
    entity_loot('crystal_fox', [])
    entity_loot('wisp', [])
    entity_loot('crystal_stalker', [pool('corrupted_lumen_shard', 1, 3)])
    entity_loot('quartz_spider', [pool('minecraft:string', 0, 2), pool('minecraft:quartz', 0, 2),
                                  pool('corrupted_shard', 1, 1, False, KP + [chance(0.1)])])
    entity_loot('hollow_knight', [pool('hollow_steel', 1, 2), pool('minecraft:iron_nugget', 1, 4),
                                  pool('silver_sword', 1, 1, False, KP + [chance(0.04)])])
    entity_loot('gargoyle', [pool('shadow_slate', 1, 3), pool('corrupted_shard', 1, 1, False, KP + [chance(0.2)])])
    entity_loot('shadow_wanderer', [pool('shadow_essence', 0, 1)])
    entity_loot('eclipse_herald', [pool('shadow_essence', 2, 4), pool('minecraft:emerald', 2, 5), pool('lumen_fruit', 1, 1, False, KP + [chance(0.5)])])
    entity_loot('fractured_colossus', [pool('colossus_core', 1, 2, False), pool('lumen_shard', 6, 10), pool('corrupted_lumen_shard', 4, 8),
                                       pool('lumen_crystal_block', 1, 3, False)])
    entity_loot('ash_queen', [pool('veil_key', 1, 1, False), pool('umbral_ingot', 3, 6), pool('ash_dust', 8, 16), pool('ash_scythe', 1, 1, False, [chance(0.35)])])
    entity_loot('first_echo', [pool('primordial_star', 1, 1, False), pool('eclipsium_ingot', 4, 7), pool('shadow_essence', 8, 14), pool('minecraft:nether_star', 1, 1, False)])
    entity_loot('silver_golem', [pool('silver_ingot', 2, 4, False)])
    entity_loot('hermit', [])

    # cofres de estructuras
    def chest(name, items):
        entries = []
        for it, w, mn, mx in items:
            e = {'type': 'minecraft:item', 'name': m(it), 'weight': w}
            if mx > 1: e['functions'] = [count(mn, mx)]
            entries.append(e)
        wj(f'{D}/loot_table/chests/{name}.json', {'type': 'minecraft:chest', 'random_sequence': f'{MOD}:chests/{name}', 'pools': [
            {'rolls': {'type': 'minecraft:uniform', 'min': 4, 'max': 7}, 'bonus_rolls': 0, 'entries': entries},
            {'rolls': 1, 'bonus_rolls': 0, 'entries': JOURNAL + [{'type': 'minecraft:empty', 'weight': 6}]}]})
    chest('watchtower', [('silver_ingot', 10, 1, 4), ('silver_nugget', 12, 3, 9), ('hollow_steel', 8, 1, 3), ('vigil_bread', 10, 1, 3),
                         ('ash_berries', 8, 2, 6), ('minecraft:arrow', 8, 4, 12), ('silver_sword', 3, 1, 1), ('silver_helmet', 3, 1, 1),
                         ('crystal_lantern', 4, 1, 2), ('corrupted_shard', 6, 1, 3), ('minecraft:emerald', 6, 1, 4)])
    chest('lumen_shrine', [('lumen_shard', 8, 1, 3), ('corrupted_lumen_shard', 10, 2, 5), ('echo_flower_tea', 8, 1, 2), ('lumen_fruit', 6, 1, 2),
                           ('silver_nugget', 10, 3, 8), ('minecraft:amethyst_shard', 8, 2, 6), ('wisp_lantern', 2, 1, 1), ('minecraft:experience_bottle', 6, 1, 4)])
    chest('fallen_citadel', [('crystal_heart', 3, 1, 1), ('umbral_ingot', 4, 1, 2), ('hollow_steel', 10, 2, 5), ('shadow_essence', 8, 1, 3),
                             ('silver_ingot', 10, 2, 6), ('lumen_shard', 8, 1, 3), ('minecraft:diamond', 5, 1, 2), ('silver_golem_core', 3, 1, 1),
                             ('ashen_wine', 6, 1, 3), ('minecraft:golden_apple', 4, 1, 2)])

JOURNAL_TEXTS = [
    ('Diario del Vigilante I', ['Dia 1. La gran gema Lumen ha vuelto a vibrar. Los mas viejos dicen que es solo el frio. Yo no lo creo.',
                                'Esta noche la luna tenia un borde rojo. Los cuervos no dejaron de graznar hasta el amanecer.']),
    ('Diario del Vigilante II', ['El Lumen se ha quebrado. Vi los fragmentos caer como estrellas hacia la tierra.',
                                 'Donde caen, la piedra se vuelve carmesi y los arboles se secan hasta la ceniza.']),
    ('Diario del Vigilante III', ['La plata lunar quema a los corrompidos. Hemos forjado espadas con lo poco que queda.',
                                  'Si encuentras esto: un altar de los Vigilantes puede purificar el cristal. Necesitara plata.']),
    ('Diario del Vigilante IV', ['El Coloso que custodiaba la gema ya no nos reconoce. Su corazon de cristal late con odio.',
                                 'Solo un Corazon de Cristal ofrecido en el pedestal lo despertara para el combate final.']),
    ('Diario del Vigilante V', ['Nuestra reina ha cambiado. La ceniza la viste ahora. Sus caballeros vacios aun la obedecen.',
                                'Dicen que guarda la Llave del Velo, la puerta hacia donde la Umbra espera.']),
    ('Diario del Vigilante VI', ['Mas alla del Velo esta el Primer Eco: la oscuridad que el Lumen contenia.',
                                 'Si lees esto, termina lo que empezamos. Que la plata te guie. - El ultimo Vigilante']),
]
JOURNAL = [{'type': 'minecraft:item', 'name': 'minecraft:written_book', 'weight': 1, 'functions': [
    {'function': 'minecraft:set_book_cover', 'title': {'raw': t}, 'author': 'Vigilante desconocido', 'generation': 2},
    {'function': 'minecraft:set_written_book_pages', 'pages': pages, 'mode': 'replace_all'}]} for t, pages in JOURNAL_TEXTS]

# =================================================================== RECETAS
TOOL_PATTERNS = {
    'sword': ['#', '#', '/'], 'pickaxe': ['###', ' / ', ' / '], 'axe': ['##', '#/', ' /'], 'shovel': ['#', '/', '/'], 'hoe': ['##', ' /', ' /'],
    'helmet': ['###', '# #'], 'chestplate': ['# #', '###', '###'], 'leggings': ['###', '# #', '# #'], 'boots': ['# #', '# #']}

def recipes():
    for mat, ing in (('lumen', 'lumen_shard'), ('umbral', 'umbral_ingot'), ('eclipsium', 'eclipsium_ingot')):
        for piece, pat in TOOL_PATTERNS.items():
            key = {'#': ing}
            if '/' in ''.join(pat): key['/'] = 'minecraft:stick'
            shaped(f'{mat}_{piece}', pat, key, f'{mat}_{piece}', 1, 'equipment')
    shapeless('umbral_ingot', ['hollow_steel'] * 4 + ['shadow_essence', 'shadow_essence', 'lumen_shard'], 'umbral_ingot')
    shaped('umbral_block', ['###', '###', '###'], {'#': 'umbral_ingot'}, 'umbral_block', 1, 'building')
    shapeless('umbral_ingot_from_block', ['umbral_block'], 'umbral_ingot', 9)
    cook('eclipsium_ingot', 'raw_eclipsium', 'eclipsium_ingot', 2.0, 400, ('smelting', 'blasting'))
    cook('eclipsium_ingot_ore', 'eclipsium_ore', 'eclipsium_ingot', 2.0, 400, ('smelting', 'blasting'))
    shaped('eclipsium_block', ['###', '###', '###'], {'#': 'eclipsium_ingot'}, 'eclipsium_block', 1, 'building')
    shapeless('eclipsium_ingot_from_block', ['eclipsium_block'], 'eclipsium_ingot', 9)
    shaped('lumen_crystal_block', ['##', '##'], {'#': 'lumen_shard'}, 'lumen_crystal_block', 1, 'building')
    shaped('corrupted_lumen_block', ['##', '##'], {'#': 'corrupted_lumen_shard'}, 'corrupted_lumen_block', 1, 'building')
    shaped('lumen_lamp', ['nln', 'lgl', 'nln'], {'n': 'silver_nugget', 'l': 'lumen_shard', 'g': 'minecraft:glowstone'}, 'lumen_lamp', 2, 'building')
    shaped('veil_stone_bricks', ['##', '##'], {'#': 'veil_stone'}, 'veil_stone_bricks', 4, 'building')
    shaped('vigil_altar', ['ifi', 'bMb', 'bbb'], {'i': 'silver_ingot', 'f': 'echo_flower', 'M': 'chiseled_pale_marble', 'b': 'pale_marble_bricks'}, 'vigil_altar', 1, 'misc')
    shaped('summoning_pedestal', ['ili', 'bSb', 'bbb'], {'i': 'silver_ingot', 'l': 'lumen_shard', 'S': 'chiseled_shadow_slate', 'b': 'shadow_slate_bricks'}, 'summoning_pedestal', 1, 'misc')
    shaped('silversmith_table', ['ii', 'pp', 'pp'], {'i': 'silver_ingot', 'p': 'ash_planks'}, 'silversmith_table', 1, 'misc')
    shaped('crystal_heart', ['lcl', 'csc', 'lcl'], {'l': 'lumen_shard', 'c': 'corrupted_lumen_shard', 's': 'silver_block'}, 'crystal_heart', 1, 'misc')
    shaped('ash_crown', ['uau', 'uCu'], {'u': 'umbral_ingot', 'a': 'ash_dust', 'C': 'colossus_core'}, 'ash_crown', 1, 'misc')
    shaped('echo_of_lumen', ['ele', 'lsl', 'ele'], {'e': 'eclipsium_ingot', 'l': 'lumen_crystal_block', 's': 'shadow_essence'}, 'echo_of_lumen', 1, 'misc')
    shaped('lumen_staff', ['  l', ' s ', 's  '], {'l': 'lumen_crystal_block', 's': 'silver_ingot'}, 'lumen_staff', 1, 'equipment')
    shaped('ash_scythe', ['uuu', '  s', ' s '], {'u': 'umbral_ingot', 's': 'minecraft:stick'}, 'ash_scythe', 1, 'equipment')
    shaped('vigil_bow', [' is', 'l s', ' is'], {'i': 'silver_ingot', 's': 'minecraft:string', 'l': 'lumen_shard'}, 'vigil_bow', 1, 'equipment')
    shaped('hammer_of_the_fallen', ['uCu', 'usu', ' s '], {'u': 'umbral_ingot', 'C': 'colossus_core', 's': 'minecraft:stick'}, 'hammer_of_the_fallen', 1, 'equipment')
    shaped('echo_dagger', ['  e', ' l ', 's  '], {'e': 'eclipsium_ingot', 'l': 'lumen_shard', 's': 'shadow_essence'}, 'echo_dagger', 1, 'equipment')
    shaped('silver_golem_core', ['nln', 'lsl', 'nln'], {'n': 'silver_nugget', 'l': 'lumen_shard', 's': 'silver_ingot'}, 'silver_golem_core', 1, 'misc')
    shaped('wisp_lantern', [' l ', 'lCl', ' f '], {'l': 'lumen_shard', 'C': 'crystal_lantern', 'f': 'echo_flower'}, 'wisp_lantern', 1, 'misc')
    shapeless('lumen_fruit', ['ash_berries', 'lumen_shard', 'minecraft:apple'], 'lumen_fruit', 2)
    shapeless('umbral_mushroom_stew', ['minecraft:bowl', 'umbral_mushroom', 'umbral_mushroom', 'minecraft:brown_mushroom'], 'umbral_mushroom_stew')
    shapeless('eclipse_elixir', ['minecraft:glass_bottle', 'raw_eclipsium', 'umbral_mushroom', 'lumen_fruit'], 'eclipse_elixir')
    shapeless('lumen_shard_from_block', ['lumen_crystal_block'], 'lumen_shard', 4)

# =================================================================== TAGS
def tags():
    tag('block', 'minecraft', 'mineable/pickaxe', ['corrupted_stone', 'corrupted_lumen_block', 'budding_corrupted_lumen', 'small_corrupted_lumen_bud',
                                                   'corrupted_lumen_cluster', 'lumen_crystal_block', 'lumen_lamp', 'vigil_altar', 'summoning_pedestal',
                                                   'umbral_block', 'veil_stone', 'veil_moss', 'veil_stone_bricks', 'eclipsium_ore', 'eclipsium_block'])
    tag('block', 'minecraft', 'mineable/axe', ['silversmith_table'])
    tag('block', 'minecraft', 'needs_iron_tool', ['lumen_crystal_block'])
    tag('block', 'minecraft', 'needs_diamond_tool', ['eclipsium_ore', 'eclipsium_block', 'umbral_block'])
    tag('block', 'minecraft', 'crystal_sound_blocks', ['corrupted_lumen_block', 'budding_corrupted_lumen', 'lumen_crystal_block'])
    tag('block', 'minecraft', 'base_stone_overworld', ['corrupted_stone'])
    tag('block', 'minecraft', 'dragon_immune', ['summoning_pedestal'])
    tag('block', 'minecraft', 'wither_immune', ['summoning_pedestal'])
    tags_tools = {'swords': [], 'pickaxes': [], 'axes': [], 'shovels': [], 'hoes': []}
    armor_tags = {'head_armor': 'helmet', 'chest_armor': 'chestplate', 'leg_armor': 'leggings', 'foot_armor': 'boots'}
    for mat in ('lumen', 'umbral', 'eclipsium'):
        for t in ('sword', 'pickaxe', 'axe', 'shovel', 'hoe'):
            tags_tools[t + ('s' if not t.endswith('e') or t == 'pickaxe' or t == 'axe' or t == 'hoe' else 's')].append(f'{mat}_{t}') if False else None
    for t, key in (('sword', 'swords'), ('pickaxe', 'pickaxes'), ('axe', 'axes'), ('shovel', 'shovels'), ('hoe', 'hoes')):
        tag('item', 'minecraft', key, [f'{mat}_{t}' for mat in ('lumen', 'umbral', 'eclipsium')] +
            (['ash_scythe', 'hammer_of_the_fallen', 'echo_dagger'] if t == 'sword' else []))
    for key, piece in armor_tags.items():
        tag('item', 'minecraft', key, [f'{mat}_{piece}' for mat in ('lumen', 'umbral', 'eclipsium')])
    tag('item', 'minecraft', 'trimmable_armor', [f'{mat}_{p}' for mat in ('lumen', 'umbral', 'eclipsium') for p in ('helmet', 'chestplate', 'leggings', 'boots')])
    tag('item', 'minecraft', 'enchantable/bow', ['vigil_bow'])
    tag('item', 'minecraft', 'enchantable/durability', ['vigil_bow', 'lumen_staff'])
    tag('item', 'minecraft', 'enchantable/vanishing', ['vigil_bow', 'lumen_staff'])
    tag('item', MOD, 'silver_weapons', ['ash_scythe'])
    tag('item', MOD, 'purifiers', ['silver_sword', 'silver_pickaxe', 'silver_axe', 'silver_shovel', 'silver_hoe', 'lumen_shard',
                                   'lumen_sword', 'lumen_pickaxe', 'lumen_axe', 'lumen_shovel', 'lumen_hoe'])
    tag('item', 'minecraft', 'beacon_payment_items', ['eclipsium_ingot', 'umbral_ingot'])
    tag('item', 'c', 'ingots', ['umbral_ingot', 'eclipsium_ingot'])
    tag('item', 'c', 'gems', ['lumen_shard'])
    tag('item', 'c', 'foods/soup', ['umbral_mushroom_stew', 'venison_stew'])
    tag('entity_type', MOD, 'corrupted', ['crystal_stalker', 'quartz_spider', 'hollow_knight', 'gargoyle', 'shadow_wanderer', 'eclipse_herald',
                                          'fractured_colossus', 'ash_queen', 'first_echo'])
    tag('entity_type', 'minecraft', 'undead', ['hollow_knight', 'shadow_wanderer'])
    tag('entity_type', 'minecraft', 'arthropod', ['quartz_spider'])
    wj(f'{DM}/tags/point_of_interest_type/acquirable_job_site.json', {'replace': False, 'values': [f'{MOD}:silversmith']})
    tag('worldgen/biome', 'minecraft', 'is_overworld', ['crystal_hollows'])
    tag('worldgen/biome', MOD, 'has_structure/watchtower', ['withered_forest', 'fallen_moor'])
    tag('worldgen/biome', MOD, 'has_structure/lumen_shrine', ['withered_forest', 'fallen_moor'])
    tag('worldgen/biome', MOD, 'has_structure/fallen_citadel', ['fallen_moor', 'withered_forest'])

# =================================================================== MUNDO
def worldgen():
    # Grietas Cristalinas
    rep = [{'target': {'predicate_type': 'minecraft:tag_match', 'tag': 'minecraft:base_stone_overworld'}, 'state': state('corrupted_stone')}]
    cf('corrupted_stone_blob', {'type': 'minecraft:ore', 'config': {'size': 40, 'discard_chance_on_air_exposure': 0.0, 'targets': rep}})
    cf('corrupted_lumen_vein', {'type': 'minecraft:ore', 'config': {'size': 14, 'discard_chance_on_air_exposure': 0.0, 'targets': [
        {'target': {'predicate_type': 'minecraft:tag_match', 'tag': 'minecraft:base_stone_overworld'}, 'state': state('corrupted_lumen_block')}]}})
    cf('budding_lumen_vein', {'type': 'minecraft:ore', 'config': {'size': 4, 'discard_chance_on_air_exposure': 0.0, 'targets': [
        {'target': {'predicate_type': 'minecraft:tag_match', 'tag': 'minecraft:base_stone_overworld'}, 'state': state('budding_corrupted_lumen')}]}})
    underground = lambda n: [{'type': 'minecraft:count', 'count': n}, {'type': 'minecraft:in_square'},
                             {'type': 'minecraft:height_range', 'height': {'type': 'minecraft:uniform', 'min_inclusive': {'above_bottom': 8}, 'max_inclusive': {'absolute': 60}}},
                             {'type': 'minecraft:biome'}]
    pf('corrupted_stone_blob', m('corrupted_stone_blob'), underground(10))
    pf('corrupted_lumen_vein', m('corrupted_lumen_vein'), underground(8))
    pf('budding_lumen_vein', m('budding_lumen_vein'), underground(6))
    floor_scan = [{'type': 'minecraft:in_square'},
                  {'type': 'minecraft:height_range', 'height': {'type': 'minecraft:uniform', 'min_inclusive': {'above_bottom': 8}, 'max_inclusive': {'absolute': 60}}},
                  {'type': 'minecraft:environment_scan', 'direction_of_search': 'down', 'max_steps': 12,
                   'target_condition': {'type': 'minecraft:solid'}, 'allowed_search_condition': {'type': 'minecraft:matching_blocks', 'blocks': 'minecraft:air'}},
                  {'type': 'minecraft:random_offset', 'xz_spread': 0, 'y_spread': 1}, {'type': 'minecraft:biome'}]
    D0.patch = None
    def patch(name, st, tries=24, xz=5):
        cf(name, {'type': 'minecraft:random_patch', 'config': {'tries': tries, 'xz_spread': xz, 'y_spread': 2, 'feature': {
            'feature': {'type': 'minecraft:simple_block', 'config': {'to_place': {'type': 'minecraft:simple_state_provider', 'state': st}}},
            'placement': [{'type': 'minecraft:block_predicate_filter', 'predicate': {'type': 'minecraft:matching_blocks', 'blocks': 'minecraft:air'}}]}}})
    patch('patch_umbral_mushroom', state('umbral_mushroom'))
    patch('patch_lumen_clusters', state('corrupted_lumen_cluster', {'facing': 'up', 'waterlogged': 'false'}), 16, 4)
    pf('patch_umbral_mushroom', m('patch_umbral_mushroom'), [{'type': 'minecraft:count', 'count': 30}] + floor_scan)
    pf('patch_lumen_clusters', m('patch_lumen_clusters'), [{'type': 'minecraft:count', 'count': 40}] + floor_scan)
    pf('patch_umbral_mushroom_veil', m('patch_umbral_mushroom'), [{'type': 'minecraft:count', 'count': 3}, {'type': 'minecraft:in_square'},
                                                                  {'type': 'minecraft:heightmap', 'heightmap': 'WORLD_SURFACE_WG'}, {'type': 'minecraft:biome'}])
    cf('ore_eclipsium', {'type': 'minecraft:ore', 'config': {'size': 5, 'discard_chance_on_air_exposure': 0.5, 'targets': [
        {'target': {'predicate_type': 'minecraft:block_match', 'block': m('veil_stone')}, 'state': state('eclipsium_ore')}]}})
    pf('ore_eclipsium', m('ore_eclipsium'), [{'type': 'minecraft:count', 'count': 14}, {'type': 'minecraft:in_square'},
                                             {'type': 'minecraft:height_range', 'height': {'type': 'minecraft:uniform', 'min_inclusive': {'absolute': 0}, 'max_inclusive': {'absolute': 80}}},
                                             {'type': 'minecraft:biome'}])
    pf('veil_lumen_clusters', m('patch_lumen_clusters'), [{'type': 'minecraft:count', 'count': 4}, {'type': 'minecraft:in_square'},
                                                          {'type': 'minecraft:heightmap', 'heightmap': 'WORLD_SURFACE_WG'}, {'type': 'minecraft:biome'}])

    vanilla_monsters = [
        {'type': 'minecraft:spider', 'weight': 100, 'minCount': 4, 'maxCount': 4}, {'type': 'minecraft:zombie', 'weight': 80, 'minCount': 4, 'maxCount': 4},
        {'type': 'minecraft:skeleton', 'weight': 100, 'minCount': 4, 'maxCount': 4}, {'type': 'minecraft:creeper', 'weight': 100, 'minCount': 4, 'maxCount': 4},
        {'type': 'minecraft:enderman', 'weight': 10, 'minCount': 1, 'maxCount': 4}, {'type': 'minecraft:witch', 'weight': 5, 'minCount': 1, 'maxCount': 1}]
    ores = ['minecraft:ore_dirt', 'minecraft:ore_gravel', 'minecraft:ore_granite_upper', 'minecraft:ore_granite_lower',
            'minecraft:ore_diorite_upper', 'minecraft:ore_diorite_lower', 'minecraft:ore_andesite_upper', 'minecraft:ore_andesite_lower',
            'minecraft:ore_tuff', 'minecraft:ore_coal_upper', 'minecraft:ore_coal_lower', 'minecraft:ore_iron_upper', 'minecraft:ore_iron_middle',
            'minecraft:ore_iron_small', 'minecraft:ore_gold', 'minecraft:ore_gold_lower', 'minecraft:ore_redstone', 'minecraft:ore_redstone_lower',
            'minecraft:ore_diamond', 'minecraft:ore_diamond_medium', 'minecraft:ore_diamond_large', 'minecraft:ore_diamond_buried',
            'minecraft:ore_lapis', 'minecraft:ore_lapis_buried', 'minecraft:ore_copper', 'minecraft:underwater_magma',
            'minecraft:disk_sand', 'minecraft:disk_clay', 'minecraft:disk_gravel', m('ore_silver_extra'),
            m('corrupted_stone_blob'), m('corrupted_lumen_vein'), m('budding_lumen_vein')]
    empty = {k: [] for k in ('axolotls', 'misc', 'underground_water_creature', 'water_ambient', 'water_creature')}
    music = {'sound': m('music.withered_forest'), 'min_delay': 12000, 'max_delay': 24000, 'replace_current_music': False}
    wj(f'{D}/worldgen/biome/crystal_hollows.json', {
        'has_precipitation': True, 'temperature': 0.6, 'downfall': 0.4,
        'effects': {'sky_color': 0x6a5a8a, 'fog_color': 0x3a2048, 'water_color': 0x5a3a7a, 'water_fog_color': 0x1a0a2a,
                    'grass_color': 0x7d7a6e, 'foliage_color': 0x86827c,
                    'mood_sound': {'sound': m('ambient.withered_forest.mood'), 'tick_delay': 4000, 'block_search_extent': 8, 'offset': 2.0},
                    'music': music, 'particle': {'options': {'type': 'minecraft:crimson_spore'}, 'probability': 0.006}},
        'spawners': dict(empty, creature=[], ambient=[{'type': 'minecraft:bat', 'weight': 10, 'minCount': 8, 'maxCount': 8}],
                         monster=vanilla_monsters + [{'type': m('crystal_stalker'), 'weight': 50, 'minCount': 1, 'maxCount': 2},
                                                     {'type': m('quartz_spider'), 'weight': 60, 'minCount': 1, 'maxCount': 3},
                                                     {'type': m('withered'), 'weight': 40, 'minCount': 1, 'maxCount': 3}]),
        'spawn_costs': {}, 'carvers': {'air': ['minecraft:cave', 'minecraft:cave_extra_underground', 'minecraft:canyon']},
        'features': [[], ['minecraft:lake_lava_underground', 'minecraft:lake_lava_surface'], ['minecraft:amethyst_geode'],
                     ['minecraft:monster_room', 'minecraft:monster_room_deep'], [], [], ores,
                     [m('patch_lumen_clusters'), m('patch_umbral_mushroom')],
                     ['minecraft:spring_water', 'minecraft:spring_lava'],
                     ['minecraft:glow_lichen', 'minecraft:brown_mushroom_normal', 'minecraft:red_mushroom_normal'], ['minecraft:freeze_top_layer']]})

    # El Velo Quebrado
    wj(f'{D}/worldgen/biome/shattered_veil.json', {
        'has_precipitation': False, 'temperature': 0.5, 'downfall': 0.0,
        'effects': {'sky_color': 0x0a0612, 'fog_color': 0x1a0f2a, 'water_color': 0x3d1f5c, 'water_fog_color': 0x120a1e,
                    'mood_sound': {'sound': m('ambient.withered_forest.mood'), 'tick_delay': 3000, 'block_search_extent': 8, 'offset': 2.0},
                    'music': music, 'particle': {'options': {'type': 'minecraft:reverse_portal'}, 'probability': 0.01}},
        'spawners': dict(empty, creature=[], ambient=[],
                         monster=[{'type': m('shadow_wanderer'), 'weight': 60, 'minCount': 1, 'maxCount': 3},
                                  {'type': m('hollow_knight'), 'weight': 30, 'minCount': 1, 'maxCount': 2},
                                  {'type': m('crystal_stalker'), 'weight': 20, 'minCount': 1, 'maxCount': 2},
                                  {'type': m('eclipse_herald'), 'weight': 4, 'minCount': 1, 'maxCount': 1}]),
        'spawn_costs': {}, 'carvers': {},
        'features': [[], [], [], [], [], [], [m('ore_eclipsium')], [], [], [m('veil_lumen_clusters'), m('patch_umbral_mushroom_veil')]]})
    end = json.load(open('/home/claude/ref/vdata/data/minecraft/worldgen/noise_settings/end.json'))
    end['default_block'] = {'Name': m('veil_stone')}
    end['surface_rule'] = {'type': 'minecraft:sequence', 'sequence': [
        {'type': 'minecraft:condition', 'if_true': {'type': 'minecraft:stone_depth', 'offset': 0, 'add_surface_depth': False,
                                                    'secondary_depth_range': 0, 'surface_type': 'floor'},
         'then_run': {'type': 'minecraft:block', 'result_state': {'Name': m('veil_moss')}}},
        {'type': 'minecraft:block', 'result_state': {'Name': m('veil_stone')}}]}
    end['disable_mob_generation'] = False
    wj(f'{D}/worldgen/noise_settings/veil.json', end)
    wj(f'{D}/dimension_type/veil.json', {'ambient_light': 0.08, 'bed_works': False, 'coordinate_scale': 1.0, 'effects': 'minecraft:the_end',
                                         'fixed_time': 18000, 'has_ceiling': False, 'has_raids': False, 'has_skylight': False, 'height': 256,
                                         'infiniburn': '#minecraft:infiniburn_end', 'logical_height': 256, 'min_y': 0, 'monster_spawn_block_light_limit': 0,
                                         'monster_spawn_light_level': {'type': 'minecraft:uniform', 'min_inclusive': 0, 'max_inclusive': 7},
                                         'natural': False, 'piglin_safe': False, 'respawn_anchor_works': False, 'ultrawarm': False})
    wj(f'{D}/dimension/veil.json', {'type': m('veil'), 'generator': {'type': 'minecraft:noise', 'settings': m('veil'),
                                                                    'biome_source': {'type': 'minecraft:fixed', 'biome': m('shattered_veil')}}})

    # Biomas de superficie: anadir criaturas nuevas
    for b, extra_m, extra_c in (('withered_forest',
                                 [{'type': m('gargoyle'), 'weight': 8, 'minCount': 1, 'maxCount': 1}, {'type': m('shadow_wanderer'), 'weight': 25, 'minCount': 1, 'maxCount': 2}],
                                 [{'type': m('crystal_fox'), 'weight': 3, 'minCount': 1, 'maxCount': 2}]),
                                ('fallen_moor',
                                 [{'type': m('hollow_knight'), 'weight': 25, 'minCount': 1, 'maxCount': 2}, {'type': m('shadow_wanderer'), 'weight': 25, 'minCount': 1, 'maxCount': 2},
                                  {'type': m('gargoyle'), 'weight': 6, 'minCount': 1, 'maxCount': 1}],
                                 [{'type': m('hermit'), 'weight': 1, 'minCount': 1, 'maxCount': 1}])):
        p = f'{D}/worldgen/biome/{b}.json'
        j = json.load(open(p))
        j['spawners']['monster'] += extra_m
        j['spawners']['creature'] += extra_c
        j['features'][9] = ['minecraft:glow_lichen'] + j['features'][9]
        wj(p, j)

# =================================================================== ESTRUCTURAS
def structures():
    sd = f'{D}/structure'
    os.makedirs(sd, exist_ok=True)
    r = random.Random(5)
    B = lambda n: f'{MOD}:{n}'

    # --- Atalaya en ruinas (9x16x9)
    s = Structure(9, 16, 9)
    s.fill(0, 0, 0, 8, 0, 8, B('shadow_slate_bricks'))
    for y in range(1, 15):
        for x in range(9):
            for z in range(9):
                edge = x in (0, 8) or z in (0, 8)
                corner = x in (0, 8) and z in (0, 8)
                if corner: continue
                if edge:
                    broken = y > 9 + r.randint(0, 4) or (y > 3 and r.random() < 0.08)
                    if broken: continue
                    blk = r.choice([B('shadow_slate_bricks')] * 4 + [B('cracked_shadow_slate_bricks'), 'minecraft:cobbled_deepslate'])
                    if y in (4, 5) and (x == 4 or z == 4): blk = B('wrought_iron_bars')
                    s.set(x, y, z, blk)
                else:
                    s.set(x, y, z, 'minecraft:air')
    for (x, z) in ((0, 0), (8, 0), (0, 8), (8, 8)):
        for y in range(1, 12 + r.randint(0, 3)):
            s.set(x, y, z, B('shadow_slate_pillar'), {'axis': 'y'})
    s.set(4, 1, 0, 'minecraft:air'); s.set(4, 2, 0, 'minecraft:air')
    s.fill(1, 6, 1, 7, 6, 7, B('ash_planks'))
    for (x, z) in ((3, 3), (6, 5), (2, 6)):
        s.set(x, 6, z, 'minecraft:air')
    for y in range(1, 7):
        s.set(7, y, 4, 'minecraft:ladder', {'facing': 'west', 'waterlogged': 'false'})
    s.set(2, 1, 6, 'minecraft:chest', {'facing': 'east', 'type': 'single', 'waterlogged': 'false'}, {'id': 'minecraft:chest', 'LootTable': f'{MOD}:chests/watchtower'})
    s.set(5, 7, 2, 'minecraft:chest', {'facing': 'south', 'type': 'single', 'waterlogged': 'false'}, {'id': 'minecraft:chest', 'LootTable': f'{MOD}:chests/watchtower'})
    s.set(2, 1, 2, B('brazier'))
    s.set(6, 7, 6, B('candelabra'))
    s.entity(4, 1, 4, B('hollow_knight'))
    s.entity(3, 7, 4, B('hollow_knight'))
    s.save(f'{sd}/watchtower.nbt')

    # --- Santuario del Lumen (9x7x9)
    s = Structure(9, 7, 9)
    s.fill(0, 0, 0, 8, 0, 8, B('pale_marble_bricks'))
    s.fill(1, 1, 1, 7, 6, 7, 'minecraft:air')
    for (x, z) in ((1, 1), (7, 1), (1, 7), (7, 7)):
        for y in range(1, 5 + r.randint(0, 1)):
            s.set(x, y, z, B('pale_marble_pillar'), {'axis': 'y'})
        s.set(x, 5, z, B('crystal_lantern'), {'hanging': 'false', 'waterlogged': 'false'})
    s.fill(3, 0, 3, 5, 0, 5, B('chiseled_pale_marble'))
    s.set(4, 1, 4, B('vigil_altar'))
    s.set(4, 1, 6, 'minecraft:chest', {'facing': 'north', 'type': 'single', 'waterlogged': 'false'}, {'id': 'minecraft:chest', 'LootTable': f'{MOD}:chests/lumen_shrine'})
    for (x, z) in ((0, 3), (0, 5), (8, 3), (8, 5), (3, 0), (5, 0), (3, 8), (5, 8)):
        s.set(x, 1, z, B('echo_flower'))
    s.set(2, 1, 4, B('funerary_urn')); s.set(6, 1, 4, B('funerary_urn'))
    s.save(f'{sd}/lumen_shrine.nbt')

    # --- Ciudadela Caida (17x10x17) con pedestal de invocacion
    s = Structure(17, 10, 17)
    s.fill(0, 0, 0, 16, 0, 16, B('shadow_slate_tiles'))
    s.fill(1, 1, 1, 15, 9, 15, 'minecraft:air')
    for x in range(17):
        for z in range(17):
            if x in (0, 16) or z in (0, 16):
                h = r.randint(1, 6) if r.random() > 0.15 else 0
                for y in range(1, h + 1):
                    s.set(x, y, z, r.choice([B('shadow_slate_bricks'), B('cracked_shadow_slate_bricks'), B('pale_marble_bricks')]))
    for (x, z) in ((4, 4), (12, 4), (4, 12), (12, 12)):
        for y in range(1, 7):
            s.set(x, y, z, B('pale_marble_pillar'), {'axis': 'y'})
        s.set(x, 7, z, B('brazier'))
    s.fill(6, 0, 6, 10, 0, 10, B('chiseled_shadow_slate'))
    s.set(8, 1, 8, B('summoning_pedestal'))
    s.set(8, 1, 13, 'minecraft:chest', {'facing': 'north', 'type': 'single', 'waterlogged': 'false'}, {'id': 'minecraft:chest', 'LootTable': f'{MOD}:chests/fallen_citadel'})
    s.set(2, 1, 8, B('gargoyle_statue'), {'facing': 'east'})
    s.set(14, 1, 8, B('gargoyle_statue'), {'facing': 'west'})
    s.entity(8, 1, 3, B('gargoyle'), {'Dormant': Byte(1)})
    s.entity(3, 1, 13, B('gargoyle'), {'Dormant': Byte(1)})
    s.entity(13, 1, 13, B('hollow_knight'))
    s.save(f'{sd}/fallen_citadel.nbt')

    for name, spacing, sep, salt, adapt in (('watchtower', 26, 9, 71839201, 'beard_thin'), ('lumen_shrine', 18, 6, 52819374, 'beard_thin'),
                                            ('fallen_citadel', 28, 10, 91827364, 'beard_box')):
        wj(f'{D}/worldgen/template_pool/{name}/start.json', {'fallback': 'minecraft:empty', 'elements': [{'weight': 1, 'element': {
            'element_type': 'minecraft:single_pool_element', 'location': m(name), 'processors': 'minecraft:empty', 'projection': 'rigid'}}]})
        wj(f'{D}/worldgen/structure/{name}.json', {'type': 'minecraft:jigsaw', 'biomes': f'#{MOD}:has_structure/{name}', 'step': 'surface_structures',
                                                   'spawn_overrides': {}, 'terrain_adaptation': adapt, 'start_pool': m(f'{name}/start'), 'size': 1,
                                                   'start_height': {'absolute': 0}, 'project_start_to_heightmap': 'WORLD_SURFACE_WG',
                                                   'max_distance_from_center': 80, 'use_expansion_hack': False})
        wj(f'{D}/worldgen/structure_set/{name}.json', {'structures': [{'structure': m(name), 'weight': 1}],
                                                       'placement': {'type': 'minecraft:random_spread', 'spacing': spacing, 'separation': sep, 'salt': salt}})

# =================================================================== LOGROS
def advancements():
    def adv(name, parent, icon, criteria, frame='task', hidden=False, bg=None):
        disp = {'icon': {'id': m(icon) if ':' not in icon else icon}, 'title': {'translate': f'advancement.{MOD}.{name}'},
                'description': {'translate': f'advancement.{MOD}.{name}.desc'}, 'frame': frame,
                'show_toast': True, 'announce_to_chat': True, 'hidden': hidden}
        if bg: disp['background'] = bg
        j = {'display': disp, 'criteria': criteria}
        if parent: j['parent'] = m(parent)
        wj(f'{D}/advancement/{name}.json', j)
    has = lambda *items: {'has': {'trigger': 'minecraft:inventory_changed', 'conditions': {'items': [{'items': m(i) if ':' not in i else i} for i in items]}}}
    kill = lambda e: {'kill': {'trigger': 'minecraft:player_killed_entity', 'conditions': {'entity': [{'condition': 'minecraft:entity_properties', 'entity': 'this', 'predicate': {'type': m(e)}}]}}}
    adv('root', None, 'silver_sword', has('raw_silver'), bg='ecosquebrados:textures/block/shadow_slate_bricks.png')
    adv('silver_ingot', 'root', 'silver_ingot', has('silver_ingot'))
    adv('silver_armor', 'silver_ingot', 'silver_chestplate', {k: has(f'silver_{k}')['has'] for k in ('helmet', 'chestplate', 'leggings', 'boots')})
    adv('kill_withered', 'silver_ingot', 'corrupted_shard', kill('withered'))
    adv('withered_forest', 'root', 'ash_sapling', {'b': {'trigger': 'minecraft:location', 'conditions': {'player': [{'condition': 'minecraft:location_check', 'predicate': {'biome': m('withered_forest')}}]}}})
    adv('tame_fox', 'withered_forest', 'ash_berries', {'t': {'trigger': 'minecraft:tame_animal', 'conditions': {'entity': [{'condition': 'minecraft:entity_properties', 'entity': 'this', 'predicate': {'type': m('crystal_fox')}}]}}})
    adv('lumen_shard', 'root', 'lumen_shard', has('lumen_shard'))
    adv('lumen_armor', 'lumen_shard', 'lumen_chestplate', {k: has(f'lumen_{k}')['has'] for k in ('helmet', 'chestplate', 'leggings', 'boots')})
    adv('journal', 'root', 'minecraft:written_book', has('minecraft:written_book'), hidden=True)
    adv('kill_colossus', 'lumen_shard', 'colossus_core', kill('fractured_colossus'), 'challenge')
    adv('umbral_ingot', 'kill_colossus', 'umbral_ingot', has('umbral_ingot'))
    adv('kill_herald', 'root', 'shadow_essence', kill('eclipse_herald'), 'goal')
    adv('kill_queen', 'umbral_ingot', 'ash_crown', kill('ash_queen'), 'challenge')
    adv('enter_veil', 'kill_queen', 'veil_key', {'d': {'trigger': 'minecraft:changed_dimension', 'conditions': {'to': m('veil')}}})
    adv('eclipsium', 'enter_veil', 'eclipsium_ingot', has('eclipsium_ingot'))
    adv('kill_echo', 'eclipsium', 'primordial_star', kill('first_echo'), 'challenge')
    adv('golem', 'silver_ingot', 'silver_golem_core', has('silver_golem_core'))


if __name__ == '__main__':
    D0.gen_block_loot(); D0.gen_entity_loot(); D0.gen_recipes(); D0.gen_tags(); D0.gen_worldgen()
    loot(); recipes(); tags(); worldgen(); structures(); advancements()
    print('data v2 ok')
