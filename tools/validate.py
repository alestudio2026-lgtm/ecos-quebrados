"""Valida referencias de assets: blockstates->modelos->texturas, items con modelo y traduccion."""
import json, os, re, glob, sys
R = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources', 'assets', 'ecosquebrados')
J = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'java')
errors = []
def model_path(ref):
    ns, p = ref.split(':') if ':' in ref else ('minecraft', ref)
    return ns, p
def check_model(ref, seen=set()):
    ns, p = model_path(ref)
    if ns != 'ecosquebrados' or ref in seen:
        return
    seen.add(ref)
    f = f'{R}/models/{p}.json'
    if not os.path.exists(f):
        errors.append(f'modelo faltante: {ref}'); return
    m = json.load(open(f))
    if 'parent' in m: check_model(m['parent'])
    for k, t in m.get('textures', {}).items():
        if t.startswith('#'): continue
        tns, tp = model_path(t)
        if tns == 'ecosquebrados' and not os.path.exists(f'{R}/textures/{tp}.png'):
            errors.append(f'textura faltante: {t} (en {ref})')
for bsf in glob.glob(f'{R}/blockstates/*.json'):
    bs = json.load(open(bsf))
    refs = []
    for v in bs.get('variants', {}).values():
        refs += [x['model'] for x in (v if isinstance(v, list) else [v])]
    for part in bs.get('multipart', []):
        a = part['apply']; refs += [x['model'] for x in (a if isinstance(a, list) else [a])]
    for r in refs: check_model(r)
java = ''.join(open(f).read() for f in glob.glob(f'{J}/**/*.java', recursive=True))
blocks = set(re.findall(r'reg\("([a-z_]+)"', java)) | set(re.findall(r'BLOCKS\.register\("([a-z_]+)"', java))
items = set(re.findall(r'ITEMS\.register(?:SimpleItem)?\("([a-z_]+)"', java)) | set(re.findall(r'reg\("([a-z_]+)"', java))
ents = set(re.findall(r'(?:reg|bolt)\("([a-z_]+)"', open(f'{J}/com/samy/ecosquebrados/registry/ModEntities.java').read()))
items = {i for i in items if not i.startswith('entity.') and i not in ents}
blocks -= ents
for mat in ('lumen', 'umbral', 'eclipsium'):
    items |= {f'{mat}_{p}' for p in ('sword', 'pickaxe', 'axe', 'shovel', 'hoe', 'helmet', 'chestplate', 'leggings', 'boots')}
    for p in ('armor',):
        if not os.path.exists(f'{R}/geo/item/armor/{mat}_armor.geo.json'): errors.append(f'falta armadura 3d {mat}')
items |= {e + '_spawn_egg' for e in re.findall(r'egg\("([a-z_]+)"', java)}
lang = json.load(open(f'{R}/lang/es_es.json'))
for b in blocks:
    if not os.path.exists(f'{R}/blockstates/{b}.json'): errors.append(f'blockstate faltante: {b}')
    if f'block.ecosquebrados.{b}' not in lang: errors.append(f'traduccion faltante: bloque {b}')
for i in items:
    if not os.path.exists(f'{R}/models/item/{i}.json'): errors.append(f'modelo de item faltante: {i}')
    else: check_model(f'ecosquebrados:item/{i}')
    if f'item.ecosquebrados.{i}' not in lang and f'block.ecosquebrados.{i}' not in lang: errors.append(f'traduccion faltante: item {i}')
for e in ('raven', 'ashen_deer', 'withered', 'crystal_fox', 'crystal_stalker', 'quartz_spider', 'hollow_knight', 'gargoyle', 'shadow_wanderer', 'eclipse_herald', 'fractured_colossus', 'silver_golem', 'wisp', 'hermit', 'ash_queen', 'first_echo'):
    for p in (f'geo/entity/{e}.geo.json', f'animations/entity/{e}.animation.json', f'textures/entity/{e}.png'):
        if not os.path.exists(f'{R}/{p}'): errors.append(f'falta {p}')
snd = json.load(open(f'{R}/sounds.json'))
for ev, d in snd.items():
    for s in d['sounds']:
        n = s['name'] if isinstance(s, dict) else s
        if not os.path.exists(f'{R}/sounds/{n.split(":")[1]}.ogg'): errors.append(f'sonido faltante {n}')
for ev in re.findall(r'reg\("((?:entity|item|ambient|music)\.[a-z_.]+)"\)', java):
    if ev not in snd: errors.append(f'evento de sonido sin sounds.json: {ev}')
print(f'{len(blocks)} bloques, {len(items)} items revisados')
print('\n'.join(errors) if errors else 'TODO OK')
sys.exit(1 if errors else 0)
