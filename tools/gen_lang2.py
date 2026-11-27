"""Traducciones completas (fases 1-4)."""
import json, os
import gen_lang as L

L.BLOCKS.update({
    'corrupted_stone': ('Piedra Corrompida', 'Corrupted Stone'),
    'corrupted_lumen_block': ('Bloque de Lumen Corrupto', 'Block of Corrupted Lumen'),
    'budding_corrupted_lumen': ('Lumen Corrupto Germinante', 'Budding Corrupted Lumen'),
    'small_corrupted_lumen_bud': ('Brote de Lumen Corrupto', 'Corrupted Lumen Bud'),
    'corrupted_lumen_cluster': ('Racimo de Lumen Corrupto', 'Corrupted Lumen Cluster'),
    'lumen_crystal_block': ('Bloque de Cristal Lumen', 'Block of Lumen Crystal'),
    'lumen_lamp': ('Lampara de Lumen', 'Lumen Lamp'),
    'umbral_mushroom': ('Hongo Umbrio', 'Umbral Mushroom'),
    'vigil_altar': ('Altar de los Vigilantes', 'Vigil Altar'),
    'silversmith_table': ('Mesa de Orfebre', 'Silversmith Table'),
    'summoning_pedestal': ('Pedestal de Invocacion', 'Summoning Pedestal'),
    'umbral_block': ('Bloque de Hierro Umbrio', 'Block of Umbral Iron'),
    'veil_stone': ('Piedra del Velo', 'Veil Stone'),
    'veil_moss': ('Musgo del Velo', 'Veil Moss'),
    'veil_stone_bricks': ('Ladrillos de Piedra del Velo', 'Veil Stone Bricks'),
    'eclipsium_ore': ('Mena de Eclipsium', 'Eclipsium Ore'),
    'eclipsium_block': ('Bloque de Eclipsium', 'Block of Eclipsium'),
})
for mat, es, en in (('lumen', 'Lumen', 'Lumen'), ('umbral', 'Hierro Umbrio', 'Umbral'), ('eclipsium', 'Eclipsium', 'Eclipsium')):
    for p, pes, pen in (('sword', 'Espada', 'Sword'), ('pickaxe', 'Pico', 'Pickaxe'), ('axe', 'Hacha', 'Axe'), ('shovel', 'Pala', 'Shovel'),
                        ('hoe', 'Azada', 'Hoe'), ('helmet', 'Yelmo', 'Helm'), ('chestplate', 'Coraza', 'Cuirass'),
                        ('leggings', 'Grebas', 'Greaves'), ('boots', 'Botas', 'Boots')):
        L.ITEMS[f'{mat}_{p}'] = (f'{pes} de {es}', f'{en} {pen}')
L.ITEMS.update({
    'corrupted_lumen_shard': ('Fragmento de Lumen Corrupto', 'Corrupted Lumen Shard'),
    'lumen_shard': ('Fragmento de Lumen Puro', 'Pure Lumen Shard'),
    'lumen_staff': ('Baculo del Lumen', 'Lumen Staff'),
    'lumen_fruit': ('Fruta Lumen', 'Lumen Fruit'),
    'umbral_mushroom_stew': ('Estofado de Hongo Umbrio', 'Umbral Mushroom Stew'),
    'hollow_steel': ('Acero Hueco', 'Hollow Steel'),
    'shadow_essence': ('Esencia Sombria', 'Shadow Essence'),
    'umbral_ingot': ('Lingote de Hierro Umbrio', 'Umbral Ingot'),
    'colossus_core': ('Nucleo del Coloso', 'Colossus Core'),
    'crystal_heart': ('Corazon de Cristal', 'Crystal Heart'),
    'ash_scythe': ('Guadana Ceniza', 'Ash Scythe'),
    'vigil_bow': ('Arco del Vigilante', 'Vigil Bow'),
    'silver_golem_core': ('Nucleo de Golem de Plata', 'Silver Golem Core'),
    'wisp_lantern': ('Farol del Fuego Fatuo', 'Wisp Lantern'),
    'ash_crown': ('Corona de Ceniza', 'Ash Crown'),
    'veil_key': ('Llave del Velo', 'Veil Key'),
    'raw_eclipsium': ('Eclipsium en Bruto', 'Raw Eclipsium'),
    'eclipsium_ingot': ('Lingote de Eclipsium', 'Eclipsium Ingot'),
    'hammer_of_the_fallen': ('Martillo de los Caidos', 'Hammer of the Fallen'),
    'echo_dagger': ('Daga del Eco', 'Echo Dagger'),
    'eclipse_elixir': ('Elixir del Eclipse', 'Eclipse Elixir'),
    'echo_of_lumen': ('Eco del Lumen', 'Echo of Lumen'),
    'primordial_star': ('Estrella Primordial', 'Primordial Star'),
})
ENT = {
    'crystal_fox': ('Zorro de Cristal', 'Crystal Fox'), 'crystal_stalker': ('Acechador de Cristal', 'Crystal Stalker'),
    'quartz_spider': ('Arana de Cuarzo', 'Quartz Spider'), 'hollow_knight': ('Caballero Hueco', 'Hollow Knight'),
    'gargoyle': ('Gargola', 'Gargoyle'), 'shadow_wanderer': ('Sombra Errante', 'Shadow Wanderer'),
    'eclipse_herald': ('Heraldo del Eclipse', 'Eclipse Herald'), 'fractured_colossus': ('El Coloso Fracturado', 'The Fractured Colossus'),
    'silver_golem': ('Golem de Plata', 'Silver Golem'), 'wisp': ('Fuego Fatuo', 'Wisp'), 'hermit': ('El Ermitano', 'The Hermit'),
    'ash_queen': ('La Reina Ceniza', 'The Ash Queen'), 'first_echo': ('El Primer Eco', 'The First Echo'),
    'lumen_bolt': ('Rayo de Lumen', 'Lumen Bolt'), 'ash_bolt': ('Ceniza Ardiente', 'Ash Bolt'), 'shadow_orb': ('Orbe Sombrio', 'Shadow Orb'),
}
L.ENTITIES.update(ENT)
for e, (es, en) in ENT.items():
    if not e.endswith(('bolt', 'orb')):
        L.ITEMS[f'{e}_spawn_egg'] = (f'Huevo de Aparicion de {es}', f'{en} Spawn Egg')
L.OTHER.update({
    'biome.ecosquebrados.crystal_hollows': ('Grietas Cristalinas', 'Crystal Hollows'),
    'biome.ecosquebrados.shattered_veil': ('El Velo Quebrado', 'The Shattered Veil'),
    'entity.minecraft.villager.ecosquebrados.silversmith': ('Orfebre', 'Silversmith'),
    'entity.minecraft.villager.silversmith': ('Orfebre', 'Silversmith'),
    'lore.ecosquebrados.corrupted_lumen_shard': ('Purificalo en un Altar de los Vigilantes', 'Purify it at a Vigil Altar'),
    'lore.ecosquebrados.lumen_shard': ('Luz pura del cristal que contenia la Umbra', 'Pure light of the crystal that held the Umbra'),
    'lore.ecosquebrados.shadow_essence': ('Fria al tacto. Susurra.', 'Cold to the touch. It whispers.'),
    'lore.ecosquebrados.colossus_core': ('Aun late con la voluntad del Coloso', 'It still beats with the Colossus will'),
    'lore.ecosquebrados.crystal_heart': ('Ofrecelo en un Pedestal de Invocacion para despertar al Coloso', 'Offer it at a Summoning Pedestal to wake the Colossus'),
    'lore.ecosquebrados.ash_crown': ('Ofrecela en un Pedestal de Invocacion para llamar a la Reina Ceniza', 'Offer it at a Summoning Pedestal to call the Ash Queen'),
    'lore.ecosquebrados.echo_of_lumen': ('Solo en el Velo Quebrado: despierta al Primer Eco', 'Only in the Shattered Veil: awakens the First Echo'),
    'tooltip.ecosquebrados.lumen_staff': ('Dispara rayos de luz purificada', 'Shoots bolts of purified light'),
    'tooltip.ecosquebrados.ash_scythe': ('Golpe en area y robo de vida', 'Area strike and life steal'),
    'tooltip.ecosquebrados.vigil_bow': ('Flechas mas fuertes y siempre criticas', 'Stronger, always-critical arrows'),
    'tooltip.ecosquebrados.hammer': ('Clic derecho: onda sismica', 'Right click: seismic shockwave'),
    'tooltip.ecosquebrados.echo_dagger': ('Clic derecho: impulso del eco', 'Right click: echo dash'),
    'tooltip.ecosquebrados.veil_key': ('Abre el camino al Velo Quebrado... y de vuelta a casa', 'Opens the way to the Shattered Veil... and back home'),
    'tooltip.ecosquebrados.golem_core': ('Usalo sobre un Bloque de Plata Lunar', 'Use it on a Block of Moonsilver'),
    'tooltip.ecosquebrados.wisp_lantern': ('Invoca o despide a tu Fuego Fatuo', 'Summon or dismiss your Wisp'),
    'tooltip.ecosquebrados.primordial_star': ('El Lumen renace. Regeneracion y suerte mientras la lleves.', 'The Lumen is reborn. Regeneration and luck while carried.'),
    'tooltip.ecosquebrados.lumen_set': ('Set completo: refleja parte del dano', 'Full set: reflects part of the damage'),
    'tooltip.ecosquebrados.umbral_set': ('Set completo: regeneracion en la oscuridad', 'Full set: regeneration in darkness'),
    'tooltip.ecosquebrados.eclipsium_set': ('Set completo: salto potenciado y caida lenta', 'Full set: empowered jump and slow fall'),
    'message.ecosquebrados.altar_needs_silver': ('El altar pide una Pepita de Plata Lunar...', 'The altar asks for a Moonsilver Nugget...'),
    'message.ecosquebrados.fox_warning': ('Tu Zorro de Cristal brilla: hay enemigos cerca', 'Your Crystal Fox glows: enemies nearby'),
    'message.ecosquebrados.wisp_summoned': ('Un Fuego Fatuo acude a tu llamada', 'A Wisp answers your call'),
    'message.ecosquebrados.wisp_dismissed': ('El Fuego Fatuo se desvanece', 'The Wisp fades away'),
    'message.ecosquebrados.enter_veil': ('El aire se vuelve frio. Has cruzado el Velo.', 'The air turns cold. You have crossed the Veil.'),
    'message.ecosquebrados.echo_wrong_place': ('El Eco solo responde mas alla del Velo...', 'The Echo only answers beyond the Veil...'),
    'message.ecosquebrados.summon_colossus': ('El suelo tiembla. El Coloso Fracturado despierta.', 'The ground shakes. The Fractured Colossus awakens.'),
    'message.ecosquebrados.summon_queen': ('Cae ceniza del cielo. La Reina reclama su corona.', 'Ash falls from the sky. The Queen claims her crown.'),
    'message.ecosquebrados.summon_echo': ('El Velo se rasga. El Primer Eco te ha oido.', 'The Veil tears. The First Echo has heard you.'),
    'message.ecosquebrados.eclipse_start': ('La luna se tine de carmesi... comienza la Noche del Eclipse.', 'The moon turns crimson... the Night of the Eclipse begins.'),
    'message.ecosquebrados.eclipse_end': ('El eclipse se desvanece con el alba.', 'The eclipse fades with the dawn.'),
    'boss.ecosquebrados.colossus.aggro': ('"INTRUSO... EL LUMEN... ES... MIO."', '"INTRUDER... THE LUMEN... IS... MINE."'),
    'boss.ecosquebrados.colossus.phase2': ('"MI CORAZON... SE QUIEBRA... PERO NO CAERE."', '"MY HEART... SHATTERS... BUT I WILL NOT FALL."'),
    'boss.ecosquebrados.colossus.death': ('El Coloso se derrumba en mil fragmentos de luz.', 'The Colossus crumbles into a thousand shards of light.'),
    'boss.ecosquebrados.queen.aggro': ('"Arrodillate ante tu reina, mortal."', '"Kneel before your queen, mortal."'),
    'boss.ecosquebrados.queen.phase2': ('"Ardera todo. Como ardio mi reino."', '"Everything shall burn. As my kingdom burned."'),
    'boss.ecosquebrados.queen.summon': ('"Mis caballeros... levantaos."', '"My knights... rise."'),
    'boss.ecosquebrados.queen.death': ('"Al fin... el silencio..." La corona cae entre la ceniza.', '"At last... silence..." The crown falls into the ash.'),
    'boss.ecosquebrados.echo.aggro': ('"Antes del Lumen, estaba yo. Despues del Lumen, estare yo."', '"Before the Lumen, there was me. After the Lumen, there will be me."'),
    'boss.ecosquebrados.echo.phase2': ('"Tus sombras me pertenecen."', '"Your shadows belong to me."'),
    'boss.ecosquebrados.echo.phase3': ('"ESCUCHA EL ECO DEL FIN."', '"HEAR THE ECHO OF THE END."'),
    'boss.ecosquebrados.echo.death': ('El Primer Eco se apaga. El Lumen vuelve a brillar.', 'The First Echo fades. The Lumen shines again.'),
})
ADV = {
    'root': ('Ecos Quebrados', 'Shattered Echoes', 'Encuentra Plata Lunar en bruto', 'Find raw Moonsilver'),
    'silver_ingot': ('Plata para los caidos', 'Silver for the Fallen', 'Funde un Lingote de Plata Lunar', 'Smelt a Moonsilver Ingot'),
    'silver_armor': ('Vigilante novato', 'Novice Warden', 'Consigue la armadura completa de Plata Lunar', 'Get the full Moonsilver armor'),
    'kill_withered': ('Descansa en paz', 'Rest in Peace', 'Derrota a un Marchito', 'Defeat a Withered'),
    'withered_forest': ('Donde cae la ceniza', 'Where the Ash Falls', 'Entra en un Bosque Marchito', 'Enter a Withered Forest'),
    'tame_fox': ('Brillo leal', 'Loyal Glow', 'Domestica un Zorro de Cristal', 'Tame a Crystal Fox'),
    'lumen_shard': ('Luz recuperada', 'Light Reclaimed', 'Purifica un Fragmento de Lumen en el Altar', 'Purify a Lumen Shard at the Altar'),
    'lumen_armor': ('Armadura de luz', 'Armor of Light', 'Consigue la armadura completa de Lumen', 'Get the full Lumen armor'),
    'journal': ('Palabras olvidadas', 'Forgotten Words', 'Encuentra un Diario del Vigilante', 'Find a Warden journal'),
    'kill_colossus': ('El gigante cae', 'The Giant Falls', 'Derrota al Coloso Fracturado', 'Defeat the Fractured Colossus'),
    'umbral_ingot': ('Acero de las sombras', 'Steel of Shadows', 'Forja un Lingote de Hierro Umbrio', 'Forge an Umbral Ingot'),
    'kill_herald': ('Fin del Eclipse', 'End of the Eclipse', 'Derrota a un Heraldo del Eclipse', 'Defeat an Eclipse Herald'),
    'kill_queen': ('Regicidio', 'Regicide', 'Derrota a la Reina Ceniza', 'Defeat the Ash Queen'),
    'enter_veil': ('Mas alla del Velo', 'Beyond the Veil', 'Entra en el Velo Quebrado', 'Enter the Shattered Veil'),
    'eclipsium': ('Metal de las estrellas', 'Star Metal', 'Funde un Lingote de Eclipsium', 'Smelt an Eclipsium Ingot'),
    'kill_echo': ('El ultimo Vigilante', 'The Last Warden', 'Derrota al Primer Eco', 'Defeat the First Echo'),
    'golem': ('Guardian de plata', 'Silver Guardian', 'Fabrica un Nucleo de Golem de Plata', 'Craft a Silver Golem Core'),
}
for k, (tes, ten, des, den) in ADV.items():
    L.OTHER[f'advancement.ecosquebrados.{k}'] = (tes, ten)
    L.OTHER[f'advancement.ecosquebrados.{k}.desc'] = (des, den)

if __name__ == '__main__':
    os.makedirs(f'{L.A}/lang', exist_ok=True)
    es, en = L.build(0), L.build(1)
    import re
    FIX = {'Umbrio': 'Umbrío', 'Lampara': 'Lámpara', 'Baculo': 'Báculo', 'Sombria': 'Sombría', 'Sombrio': 'Sombrío', 'Corazon': 'Corazón',
           'Nucleo': 'Núcleo', 'Guadana': 'Guadaña', 'Golem': 'Gólem', 'Caidos': 'Caídos', 'Aparicion': 'Aparición', 'Invocacion': 'Invocación',
           'Arana': 'Araña', 'Gargola': 'Gárgola', 'Ermitano': 'Ermitaño', 'Purificalo': 'Purifícalo', 'Ofrecelo': 'Ofrécelo', 'Ofrecela': 'Ofrécela',
           'mas': 'más', 'Mas': 'Más', 'alla': 'allá', 'area': 'área', 'criticas': 'críticas', 'sismica': 'sísmica', 'Usalo': 'Úsalo',
           'Regeneracion': 'Regeneración', 'regeneracion': 'regeneración', 'dano': 'daño', 'caida': 'caída', 'tine': 'tiñe', 'Arrodillate': 'Arrodíllate',
           'Ardera': 'Arderá', 'ardio': 'ardió', 'Despues': 'Después', 'estare': 'estaré', 'ultimo': 'último', 'Guardian': 'Guardián', 'Mesa de Orfebre': 'Mesa de Orfebre',
           'potenciado': 'potenciado', 'Pepita': 'Pepita', 'mio': 'mío', 'MIO': 'MÍO', 'CORAZON': 'CORAZÓN', 'CAERE': 'CAERÉ', 'Fragmento': 'Fragmento',
           'Hierro': 'Hierro', 'Purifica': 'Purifica', 'Brillo': 'Brillo', 'Funde': 'Funde', 'Forja': 'Forja', 'Llave': 'Llave', 'Velo': 'Velo',
           'aun': 'aún', 'Aun': 'Aún', 'senal': 'señal', 'Fria': 'Fría', 'tacto': 'tacto', 'Fabrica': 'Fabrica', 'reclama': 'reclama'}
    for k, v in es.items():
        for a, b in FIX.items():
            v = re.sub(r'\b' + a + r'\b', b, v)
        es[k] = v
    with open(f'{L.A}/lang/en_us.json', 'w', encoding='utf-8') as f:
        json.dump(en, f, indent=2, ensure_ascii=False)
    for loc in ('es_es', 'es_mx', 'es_ar', 'es_cl', 'es_ec', 'es_uy', 'es_ve'):
        with open(f'{L.A}/lang/{loc}.json', 'w', encoding='utf-8') as f:
            json.dump(es, f, indent=2, ensure_ascii=False)
    print('lang v2 ok', len(es))
