"""Traducciones de Ecos Quebrados (es / en)."""
import json, os

MOD = 'ecosquebrados'
A = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources', 'assets', MOD)

# id: (espanol, ingles)
BLOCKS = {
    'silver_ore': ('Mena de Plata Lunar', 'Moonsilver Ore'),
    'deepslate_silver_ore': ('Mena de Plata Lunar de Pizarra Profunda', 'Deepslate Moonsilver Ore'),
    'raw_silver_block': ('Bloque de Plata Lunar en Bruto', 'Block of Raw Moonsilver'),
    'silver_block': ('Bloque de Plata Lunar', 'Block of Moonsilver'),
    'ash_log': ('Tronco de Ceniza', 'Ash Log'),
    'ash_wood': ('Madera de Ceniza', 'Ash Wood'),
    'stripped_ash_log': ('Tronco de Ceniza Descortezado', 'Stripped Ash Log'),
    'stripped_ash_wood': ('Madera de Ceniza Descortezada', 'Stripped Ash Wood'),
    'ash_planks': ('Tablones de Ceniza', 'Ash Planks'),
    'ash_stairs': ('Escaleras de Ceniza', 'Ash Stairs'),
    'ash_slab': ('Losa de Ceniza', 'Ash Slab'),
    'ash_fence': ('Valla de Ceniza', 'Ash Fence'),
    'ash_fence_gate': ('Puerta de Valla de Ceniza', 'Ash Fence Gate'),
    'ash_door': ('Puerta de Ceniza', 'Ash Door'),
    'ash_trapdoor': ('Trampilla de Ceniza', 'Ash Trapdoor'),
    'ash_button': ('Botón de Ceniza', 'Ash Button'),
    'ash_pressure_plate': ('Placa de Presión de Ceniza', 'Ash Pressure Plate'),
    'ash_leaves': ('Hojas de Ceniza', 'Ash Leaves'),
    'ash_sapling': ('Retoño de Ceniza', 'Ash Sapling'),
    'potted_ash_sapling': ('Retoño de Ceniza en Maceta', 'Potted Ash Sapling'),
    'shadow_slate': ('Pizarra Sombría', 'Shadow Slate'),
    'shadow_slate_stairs': ('Escaleras de Pizarra Sombría', 'Shadow Slate Stairs'),
    'shadow_slate_slab': ('Losa de Pizarra Sombría', 'Shadow Slate Slab'),
    'shadow_slate_wall': ('Muro de Pizarra Sombría', 'Shadow Slate Wall'),
    'shadow_slate_bricks': ('Ladrillos de Pizarra Sombría', 'Shadow Slate Bricks'),
    'shadow_slate_brick_stairs': ('Escaleras de Ladrillos de Pizarra Sombría', 'Shadow Slate Brick Stairs'),
    'shadow_slate_brick_slab': ('Losa de Ladrillos de Pizarra Sombría', 'Shadow Slate Brick Slab'),
    'shadow_slate_brick_wall': ('Muro de Ladrillos de Pizarra Sombría', 'Shadow Slate Brick Wall'),
    'cracked_shadow_slate_bricks': ('Ladrillos de Pizarra Sombría Agrietados', 'Cracked Shadow Slate Bricks'),
    'chiseled_shadow_slate': ('Pizarra Sombría Tallada', 'Chiseled Shadow Slate'),
    'shadow_slate_pillar': ('Pilar de Pizarra Sombría', 'Shadow Slate Pillar'),
    'shadow_slate_tiles': ('Baldosas de Pizarra Sombría', 'Shadow Slate Tiles'),
    'pale_marble': ('Mármol Pálido', 'Pale Marble'),
    'pale_marble_stairs': ('Escaleras de Mármol Pálido', 'Pale Marble Stairs'),
    'pale_marble_slab': ('Losa de Mármol Pálido', 'Pale Marble Slab'),
    'pale_marble_wall': ('Muro de Mármol Pálido', 'Pale Marble Wall'),
    'pale_marble_bricks': ('Ladrillos de Mármol Pálido', 'Pale Marble Bricks'),
    'pale_marble_brick_stairs': ('Escaleras de Ladrillos de Mármol Pálido', 'Pale Marble Brick Stairs'),
    'pale_marble_brick_slab': ('Losa de Ladrillos de Mármol Pálido', 'Pale Marble Brick Slab'),
    'pale_marble_brick_wall': ('Muro de Ladrillos de Mármol Pálido', 'Pale Marble Brick Wall'),
    'chiseled_pale_marble': ('Mármol Pálido Tallado', 'Chiseled Pale Marble'),
    'pale_marble_pillar': ('Pilar de Mármol Pálido', 'Pale Marble Pillar'),
    'crystal_lantern': ('Farol de Cristal', 'Crystal Lantern'),
    'silver_chain': ('Cadena de Plata', 'Silver Chain'),
    'wrought_iron_bars': ('Rejas de Hierro Forjado', 'Wrought Iron Bars'),
    'brazier': ('Brasero de los Vigilantes', 'Warden\'s Brazier'),
    'candelabra': ('Candelabro', 'Candelabra'),
    'arcane_bookshelf': ('Estantería Arcana', 'Arcane Bookshelf'),
    'gargoyle_statue': ('Estatua de Gárgola', 'Gargoyle Statue'),
    'funerary_urn': ('Urna Funeraria', 'Funerary Urn'),
    'vigil_stained_glass': ('Vidriera de los Vigilantes', 'Vigil Stained Glass'),
    'vigil_stained_glass_pane': ('Panel de Vidriera de los Vigilantes', 'Vigil Stained Glass Pane'),
    'stone_bench': ('Banco de Piedra', 'Stone Bench'),
    'ashen_tapestry': ('Tapiz Ceniciento', 'Ashen Tapestry'),
    'echo_flower': ('Flor Eco', 'Echo Flower'),
    'potted_echo_flower': ('Flor Eco en Maceta', 'Potted Echo Flower'),
    'withered_grass': ('Hierba Marchita', 'Withered Grass'),
    'ash_berry_bush': ('Arbusto de Bayas de Ceniza', 'Ash Berry Bush'),
    'ashen_soil': ('Suelo Ceniciento', 'Ashen Soil'),
}
ITEMS = {
    'raw_silver': ('Plata Lunar en Bruto', 'Raw Moonsilver'),
    'silver_ingot': ('Lingote de Plata Lunar', 'Moonsilver Ingot'),
    'silver_nugget': ('Pepita de Plata Lunar', 'Moonsilver Nugget'),
    'ash_dust': ('Polvo de Ceniza', 'Ash Dust'),
    'raven_feather': ('Pluma de Cuervo', 'Raven Feather'),
    'corrupted_shard': ('Fragmento Corrupto', 'Corrupted Shard'),
    'deer_antler': ('Asta de Ciervo', 'Deer Antler'),
    'silver_sword': ('Espada de Plata Lunar', 'Moonsilver Sword'),
    'silver_pickaxe': ('Pico de Plata Lunar', 'Moonsilver Pickaxe'),
    'silver_axe': ('Hacha de Plata Lunar', 'Moonsilver Axe'),
    'silver_shovel': ('Pala de Plata Lunar', 'Moonsilver Shovel'),
    'silver_hoe': ('Azada de Plata Lunar', 'Moonsilver Hoe'),
    'silver_helmet': ('Yelmo de Plata Lunar', 'Moonsilver Helm'),
    'silver_chestplate': ('Coraza de Plata Lunar', 'Moonsilver Cuirass'),
    'silver_leggings': ('Grebas de Plata Lunar', 'Moonsilver Greaves'),
    'silver_boots': ('Botas de Plata Lunar', 'Moonsilver Boots'),
    'ash_berries': ('Bayas de Ceniza', 'Ash Berries'),
    'vigil_bread': ('Pan de Viaje del Vigilante', 'Warden\'s Waybread'),
    'raw_venison': ('Carne de Ciervo Cruda', 'Raw Venison'),
    'cooked_venison': ('Carne de Ciervo Asada', 'Roasted Venison'),
    'ash_berry_pie': ('Tarta de Bayas de Ceniza', 'Ash Berry Pie'),
    'venison_stew': ('Estofado de Ciervo', 'Venison Stew'),
    'echo_flower_tea': ('Té de Flor Eco', 'Echo Flower Tea'),
    'ashen_wine': ('Vino Ceniza', 'Ashen Wine'),
    'raven_spawn_egg': ('Huevo de Aparición de Cuervo', 'Raven Spawn Egg'),
    'ashen_deer_spawn_egg': ('Huevo de Aparición de Ciervo Ceniciento', 'Ashen Deer Spawn Egg'),
    'withered_spawn_egg': ('Huevo de Aparición de Marchito', 'Withered Spawn Egg'),
}
ENTITIES = {
    'raven': ('Cuervo', 'Raven'),
    'ashen_deer': ('Ciervo Ceniciento', 'Ashen Deer'),
    'withered': ('Marchito', 'Withered'),
}
OTHER = {
    'itemGroup.ecosquebrados': ('Ecos Quebrados', 'Shattered Echoes'),
    'biome.ecosquebrados.withered_forest': ('Bosque Marchito', 'Withered Forest'),
    'biome.ecosquebrados.fallen_moor': ('Páramo de los Caídos', 'Moor of the Fallen'),
    'lore.ecosquebrados.corrupted_shard': ('Aún late con un eco del Lumen quebrado...', 'It still pulses with an echo of the shattered Lumen...'),
    'subtitles.ecosquebrados.raven.caw': ('Cuervo grazna', 'Raven caws'),
    'subtitles.ecosquebrados.raven.hurt': ('Cuervo herido', 'Raven hurts'),
    'subtitles.ecosquebrados.ashen_deer.ambient': ('Ciervo bala', 'Deer bleats'),
    'subtitles.ecosquebrados.ashen_deer.hurt': ('Ciervo herido', 'Deer hurts'),
    'subtitles.ecosquebrados.withered.ambient': ('Marchito gime', 'Withered groans'),
    'subtitles.ecosquebrados.withered.hurt': ('Marchito herido', 'Withered hurts'),
    'subtitles.ecosquebrados.withered.death': ('Marchito se desmorona', 'Withered crumbles'),
    'subtitles.ecosquebrados.silver.smite': ('La plata resplandece', 'Silver flares'),
    'tooltip.ecosquebrados.silver_weapon': ('Daño extra contra criaturas corruptas y no-muertas', 'Extra damage against corrupted and undead creatures'),
    'tooltip.ecosquebrados.silver_set': ('Set completo: inmune a Debilidad y Marchitamiento', 'Full set: immune to Weakness and Wither'),
    'tooltip.ecosquebrados.purifies': ('Purifica: elimina todos los efectos', 'Purifies: removes all effects'),
}

def build(idx):
    out = {}
    for k, v in BLOCKS.items():
        out[f'block.{MOD}.{k}'] = v[idx]
    for k, v in ITEMS.items():
        out[f'item.{MOD}.{k}'] = v[idx]
    for k, v in ENTITIES.items():
        out[f'entity.{MOD}.{k}'] = v[idx]
    for k, v in OTHER.items():
        out[k] = v[idx]
    return out

if __name__ == '__main__':
    os.makedirs(f'{A}/lang', exist_ok=True)
    es = build(0)
    en = build(1)
    with open(f'{A}/lang/en_us.json', 'w', encoding='utf-8') as f:
        json.dump(en, f, indent=2, ensure_ascii=False)
    for loc in ('es_es', 'es_mx', 'es_ar', 'es_cl', 'es_ec', 'es_uy', 'es_ve'):
        with open(f'{A}/lang/{loc}.json', 'w', encoding='utf-8') as f:
            json.dump(es, f, indent=2, ensure_ascii=False)
    print('lang ok', len(es))
