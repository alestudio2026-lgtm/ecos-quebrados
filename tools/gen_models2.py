"""Modelos y blockstates de todos los bloques + modelos de items (v2)."""
import gen_assets as G
from gen_assets import bm, bs, im, M, T, IT, box, simple, horizontal

TOOLS = ('sword', 'pickaxe', 'axe', 'shovel', 'hoe')
ARMOR = ('helmet', 'chestplate', 'leggings', 'boots')

def cluster(name):
    bm(name, {'parent': 'minecraft:block/cross', 'render_type': 'minecraft:cutout', 'textures': {'cross': T(name)}})
    rot = {'up': {}, 'down': {'x': 180}, 'north': {'x': 90}, 'east': {'x': 90, 'y': 90}, 'south': {'x': 90, 'y': 180}, 'west': {'x': 90, 'y': 270}}
    v = {}
    for f, r in rot.items():
        for w in ('false', 'true'):
            v[f'facing={f},waterlogged={w}'] = dict({'model': M(name)}, **r)
    bs(name, {'variants': v})
    im(name, {'parent': 'minecraft:item/generated', 'textures': {'layer0': T(name)}})

def main():
    G.gen_models()
    for n in ('corrupted_stone', 'corrupted_lumen_block', 'budding_corrupted_lumen', 'lumen_crystal_block', 'lumen_lamp',
              'umbral_block', 'veil_stone', 'veil_stone_bricks', 'eclipsium_ore', 'eclipsium_block'):
        simple(n)
    bm('veil_moss', {'parent': 'minecraft:block/cube_bottom_top', 'textures': {'top': T('veil_moss'), 'side': T('veil_stone'), 'bottom': T('veil_stone')}})
    bs('veil_moss', {'variants': {'': {'model': M('veil_moss')}}})
    im('veil_moss', {'parent': M('veil_moss')})
    cluster('corrupted_lumen_cluster')
    cluster('small_corrupted_lumen_bud')
    G.cross('umbral_mushroom')
    bm('silversmith_table', {'parent': 'minecraft:block/cube', 'textures': {
        'particle': T('silversmith_table_side'), 'north': T('silversmith_table_side'), 'south': T('silversmith_table_side'),
        'east': T('silversmith_table_side'), 'west': T('silversmith_table_side'), 'up': T('silversmith_table_top'), 'down': T('silversmith_table_bottom')}})
    bs('silversmith_table', {'variants': {'': {'model': M('silversmith_table')}}})
    im('silversmith_table', {'parent': M('silversmith_table')})
    a, s_ = '#top', '#side'
    bm('vigil_altar', {'parent': 'minecraft:block/block', 'textures': {'top': T('vigil_altar_top'), 'side': T('vigil_altar_side'), 'particle': T('vigil_altar_side')},
                       'elements': [box([1, 0, 1], [15, 3, 15], s_, 'nsewd'), {'from': [1, 0, 1], 'to': [15, 3, 15], 'faces': {'up': {'texture': s_}}},
                                    box([3, 3, 3], [13, 11, 13], s_, 'nsew'),
                                    {'from': [1, 11, 1], 'to': [15, 14, 15], 'faces': {'north': {'texture': s_}, 'south': {'texture': s_}, 'east': {'texture': s_},
                                                                                     'west': {'texture': s_}, 'down': {'texture': s_}, 'up': {'texture': a}}}]})
    bs('vigil_altar', {'variants': {'': {'model': M('vigil_altar')}}})
    im('vigil_altar', {'parent': M('vigil_altar')})
    p_, pt_ = '#side', '#top'
    bm('summoning_pedestal', {'parent': 'minecraft:block/block', 'textures': {'side': T('summoning_pedestal'), 'top': T('summoning_pedestal_top'), 'particle': T('summoning_pedestal')},
                              'elements': [box([0, 0, 0], [16, 4, 16], p_), box([3, 4, 3], [13, 12, 13], p_, 'nsew'),
                                           {'from': [1, 12, 1], 'to': [15, 16, 15], 'faces': {'north': {'texture': p_}, 'south': {'texture': p_}, 'east': {'texture': p_},
                                                                                            'west': {'texture': p_}, 'down': {'texture': p_}, 'up': {'texture': pt_}}}]})
    bs('summoning_pedestal', {'variants': {'': {'model': M('summoning_pedestal')}}})
    im('summoning_pedestal', {'parent': M('summoning_pedestal')})

    flat = ['raw_silver', 'silver_ingot', 'silver_nugget', 'corrupted_shard', 'ash_dust', 'raven_feather', 'deer_antler', 'ash_berries',
            'vigil_bread', 'raw_venison', 'cooked_venison', 'ash_berry_pie', 'venison_stew', 'echo_flower_tea', 'ashen_wine',
            'corrupted_lumen_shard', 'lumen_shard', 'lumen_fruit', 'umbral_mushroom_stew', 'hollow_steel', 'shadow_essence', 'umbral_ingot',
            'colossus_core', 'crystal_heart', 'silver_golem_core', 'wisp_lantern', 'ash_crown', 'veil_key', 'raw_eclipsium', 'eclipsium_ingot',
            'eclipse_elixir', 'echo_of_lumen', 'primordial_star']
    for m in ('silver', 'lumen', 'umbral', 'eclipsium'):
        flat += [f'{m}_{p}' for p in ARMOR]
        for t in TOOLS:
            im(f'{m}_{t}', {'parent': 'minecraft:item/handheld', 'textures': {'layer0': IT(f'{m}_{t}')}})
    for n in flat:
        im(n, {'parent': 'minecraft:item/generated', 'textures': {'layer0': IT(n)}})
    for n in ('lumen_staff', 'ash_scythe', 'hammer_of_the_fallen', 'echo_dagger'):
        im(n, {'parent': 'minecraft:item/handheld', 'textures': {'layer0': IT(n)}})
    im('vigil_bow', {'parent': 'minecraft:item/bow', 'textures': {'layer0': IT('vigil_bow')}})
    eggs = ['raven', 'ashen_deer', 'withered', 'crystal_fox', 'crystal_stalker', 'quartz_spider', 'hollow_knight', 'gargoyle', 'shadow_wanderer',
            'eclipse_herald', 'fractured_colossus', 'silver_golem', 'wisp', 'hermit', 'ash_queen', 'first_echo']
    for e in eggs:
        im(f'{e}_spawn_egg', {'parent': 'minecraft:item/template_spawn_egg'})
    print('models v2 ok')

if __name__ == '__main__':
    main()
