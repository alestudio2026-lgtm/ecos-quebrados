"""Ashen Hollow III: toma Ashen Hollow V02 como base, mejora cada textura, redibuja los
objetos que compartian silueta, agrega objetos nuevos y rellena el resto con Vigilia Oscura."""
import glob
import json
import os
import shutil
import sys
import zipfile
import zlib

import numpy as np
from scipy import ndimage as ndi

import ashen_fx as fx
import items64
import items64b
import sprite64 as sp

AH = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/ashen_src/x'
VO = '/home/claude/pack/EcosQuebrados_VigiliaOscura'
OUT = '/home/claude/pack/AshenHollow_III'
T = 'assets/minecraft/textures'


def seed(n):
    return zlib.crc32(n.encode())


def armor_icon(a, mat, piece):
    """Cada material recibe un acabado propio sobre la silueta de Ashen Hollow."""
    op = a[..., 3] > 0.5
    d = ndi.distance_transform_edt(op)
    inner = d >= 3
    rgb = a[..., :3]
    yy, xx = np.mgrid[0:64, 0:64]
    if mat == 'chainmail':
        mesh = inner & (((xx + yy) % 4 == 0) | ((xx - yy) % 4 == 0))
        rgb[mesh] *= 0.62
        hi = inner & (((xx + yy) % 4 == 1) & ((xx - yy) % 4 == 1))
        rgb[hi] = np.minimum(1, rgb[hi] * 1.3)
    elif mat == 'iron':
        rv = (d >= 3) & (d < 4) & ((xx + yy) % 7 == 0)
        for y, x in zip(*np.nonzero(rv)):
            rgb[y, x] = [0.92, 0.93, 0.96]
            if y + 1 < 64 and x + 1 < 64:
                rgb[y + 1, x + 1] *= 0.55
    elif mat == 'golden':
        fil = inner & (np.abs(np.sin(xx * 0.45) * 4 + 30 - yy % 12 * 2.4 - 18) < 0.9) & (d >= 4)
        rgb[fil] = np.minimum(1, rgb[fil] * 1.35 + 0.05)
    elif mat == 'diamond':
        for cy in range(8, 60, 12):
            for cx in range(8 + (cy // 12 % 2) * 6, 60, 12):
                if d[cy, cx] >= 5:
                    for dy in range(-2, 3):
                        for dx in range(-2 + abs(dy), 3 - abs(dy)):
                            rgb[cy + dy, cx + dx] = [0.45, 0.92, 0.92] if dy + dx < 0 else [0.2, 0.62, 0.68]
                    rgb[cy - 1, cx] = [1, 1, 1]
    elif mat == 'netherite':
        r = np.random.default_rng(seed(piece))
        for _ in range(3):
            ys, xs = np.nonzero(d >= 5)
            if not len(ys):
                break
            i = r.integers(0, len(ys))
            y, x = ys[i], xs[i]
            for _ in range(r.integers(6, 12)):
                if 0 <= y < 64 and 0 <= x < 64 and d[y, x] >= 3:
                    rgb[y, x] = [0.92, 0.45, 0.9]
                y += r.choice([-1, 0, 1]); x += r.choice([-1, 1])
    return a


def hotbar(p):
    """Barra de Ashen Hollow con remaches dorados entre casillas y sombra interior."""
    a = fx.load(p)
    h, w = a.shape[:2]
    k = w // 182
    gold, dark = np.array([0.86, 0.68, 0.38]), np.array([0.36, 0.26, 0.14])
    for i in range(10):
        cx = (1 + 20 * i) * k
        for cy in (k, h - k - 1):
            for dy in range(-2, 3):
                for dx in range(-2 + abs(dy), 3 - abs(dy)):
                    y, x = cy + dy, cx + dx
                    if 0 <= y < h and 0 <= x < w:
                        a[y, x, :3] = gold if dx + dy < 1 else dark
                        a[y, x, 3] = 1
    for i in range(9):
        x0 = (1 + 20 * i) * k + 3 * k
        a[3 * k:3 * k + 2, x0:x0 + 14 * k, :3] *= 0.7
        a[3 * k:h - 3 * k, x0:x0 + 2, :3] *= 0.75
    fx.save(a, p)


def icon():
    s = sp.Spr()
    s.add(sp.rect(0, 0, 64, 64), '#1a1824', mode='flat', sep=False)
    s.add(sp.ring(32, 32, 26, 28) | (sp.rect(2, 2, 62, 4) | sp.rect(2, 60, 62, 62) | sp.rect(2, 2, 4, 62) | sp.rect(60, 2, 62, 62)), '#c8a060', depth=1.5, n=5)
    s.add(sp.ell(32, 32, 22, 22), '#8a1a2a', depth=10)
    s.add(sp.poly([(32, 8), (52, 32), (32, 56), (12, 32)]), '#e8d8b0', depth=3, n=5)
    s.add(sp.poly([(32, 14), (46, 32), (32, 50), (18, 32)]), '#2a1e34', mode='flat')
    s.add(sp.poly([(32, 20), (40, 32), (32, 44), (24, 32)]), '#e46ae0', depth=4)
    sp.sparkle(s, 29, 26, 3)
    a = s.render(outline=False)
    return sp.to_img(a).resize((256, 256), 0)


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(VO, OUT)
    for f in ('pack.png', 'pack.mcmeta'):
        if os.path.exists(f'{OUT}/{f}'):
            os.remove(f'{OUT}/{f}')
    n = dict(blocks=0, items=0, redrawn=0, new=0, armor=0, entities=0)

    # 1) bloques de Ashen Hollow mejorados
    for f in sorted(glob.glob(f'{AH}/{T}/block/*.png')):
        name = os.path.basename(f)[:-4]
        fx.save(fx.block(fx.load(f), name, seed(name)), f'{OUT}/{T}/block/{name}.png')
        n['blocks'] += 1

    # 2) objetos de Ashen Hollow: los de silueta compartida se redibujan, el resto se mejora
    for f in sorted(glob.glob(f'{AH}/{T}/item/*.png')):
        name = os.path.basename(f)[:-4]
        if name in items64b.ITEMS:
            continue
        a = fx.item(fx.load(f), seed(name))
        for mat in ('chainmail', 'iron', 'golden', 'diamond', 'netherite'):
            for piece in ('helmet', 'chestplate', 'leggings', 'boots'):
                if name == f'{mat}_{piece}':
                    a = armor_icon(a, mat, piece)
        fx.save(a, f'{OUT}/{T}/item/{name}.png')
        n['items'] += 1
    for name, fn in items64b.ITEMS.items():
        fx.save(fn(), f'{OUT}/{T}/item/{name}.png')
        n['redrawn'] += 1
    for name, fn in items64.ITEMS.items():
        fx.save(fn(), f'{OUT}/{T}/item/{name}.png')
        n['new'] += 1

    # 3) armaduras puestas y criaturas que Vigilia Oscura no tenia
    for f in sorted(glob.glob(f'{AH}/{T}/models/armor/*.png')):
        name = os.path.basename(f)
        a = fx.entity(fx.load(f), seed(name))
        fx.save(a, f'{OUT}/{T}/models/armor/{name}')
        n['armor'] += 1
    for f in sorted(glob.glob(f'{AH}/{T}/entity/**/*.png', recursive=True)):
        rel = os.path.relpath(f, f'{AH}/{T}')
        if os.path.exists(f'{VO}/{T}/{rel}'):
            continue   # la version de Vigilia Oscura es mas detallada
        os.makedirs(os.path.dirname(f'{OUT}/{T}/{rel}'), exist_ok=True)
        fx.save(fx.entity(fx.load(f), seed(rel)), f'{OUT}/{T}/{rel}')
        n['entities'] += 1

    # 4) interfaz, mapas de color y modelos de espada tal cual vienen en Ashen Hollow
    for sub in ('gui/sprites/hud', 'colormap'):
        for f in glob.glob(f'{AH}/{T}/{sub}/*.png'):
            os.makedirs(f'{OUT}/{T}/{sub}', exist_ok=True)
            shutil.copy(f, f'{OUT}/{T}/{sub}/')
    hotbar(f'{OUT}/{T}/gui/sprites/hud/hotbar.png')
    os.makedirs(f'{OUT}/assets/minecraft/models/item', exist_ok=True)
    for f in glob.glob(f'{AH}/assets/minecraft/models/item/*.json'):
        shutil.copy(f, f'{OUT}/assets/minecraft/models/item/')

    with open(f'{OUT}/pack.mcmeta', 'w') as fp:
        json.dump({'pack': {'pack_format': 34, 'description': '§6ASHEN HOLLOW III §8| §dVigilia Oscura • Dark Fantasy'}}, fp, ensure_ascii=False, indent=2)
    icon().save(f'{OUT}/pack.png')
    with open(f'{OUT}/LEEME.txt', 'w', encoding='utf-8') as fp:
        fp.write(LEEME)

    z = f'{OUT}.zip'
    if os.path.exists(z):
        os.remove(z)
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(OUT):
            for f in files:
                p = os.path.join(root, f)
                zf.write(p, os.path.relpath(p, OUT))
    total = sum(1 for _ in glob.glob(f'{OUT}/**/*.png', recursive=True))
    print(n, 'png totales:', total)


LEEME = """ASHEN HOLLOW III · Vigilia Oscura
Minecraft Java 1.21.1 | pack_format 34

Basado en Ashen Hollow V02, mejorado y unido con Vigilia Oscura.

INSTALACION
1. No descomprimas el ZIP.
2. Opciones > Paquetes de recursos > Abrir carpeta de paquetes, copia el ZIP y activalo.
3. Desactiva Ashen Hollow V02 y Vigilia Oscura: este paquete ya incluye ambos.
Funciona sin mods. Si tienes Ecos Quebrados instalado, tambien cambia sus texturas.

QUE CAMBIA RESPECTO A ASHEN HOLLOW V02
- Bloques: relieve, grano, tono propio para cada ladrillo/tabla, grietas, musgo,
  gemas talladas con brillo y minerales engastados en la piedra.
- Objetos: contorno limpio, volumen y brillos. Los que compartian la misma forma
  (minerales, lingotes, carnes, frutas, polvos, perla de ender, estrella, etc.)
  tienen ahora cada uno su propio dibujo a 64x.
- Armaduras: cada material con su acabado (malla, remaches, filigrana, gemas, grietas).
- 54 objetos nuevos: pociones, cubos, libros, flechas, tijeras, guisos, semillas...
- Todo lo que Ashen Hollow no cubria viene de Vigilia Oscura: criaturas, cielo,
  interfaz, cientos de bloques y las texturas del mod Ecos Quebrados.
"""

if __name__ == '__main__':
    main()
