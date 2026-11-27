"""Bloques decorativos con mas volumen y detalle 3D (elementos con rotacion)."""
from gen_assets import bm, T

def el(frm, to, tex, faces='nsewud', rot=None, uv=None):
    names = {'n': 'north', 's': 'south', 'e': 'east', 'w': 'west', 'u': 'up', 'd': 'down'}
    e = {'from': frm, 'to': to, 'faces': {names[c]: dict({'texture': tex}, **({'uv': uv} if uv else {})) for c in faces}}
    if rot:
        e['rotation'] = {'origin': rot[0], 'axis': rot[1], 'angle': rot[2]}
    return e

def main():
    s, e, c = '#side', '#embers', '#chain'
    bm('brazier', {'parent': 'minecraft:block/block', 'textures': {'side': T('brazier_side'), 'embers': T('brazier_embers'),
                                                                   'chain': T('silver_chain'), 'particle': T('brazier_side')},
                   'elements': [
                       el([2, 0, 2], [5, 1, 5], s), el([11, 0, 2], [14, 1, 5], s), el([2, 0, 11], [5, 1, 14], s), el([11, 0, 11], [14, 1, 14], s),
                       el([3, 1, 3], [4.5, 5, 4.5], s), el([11.5, 1, 3], [13, 5, 4.5], s), el([3, 1, 11.5], [4.5, 5, 13], s), el([11.5, 1, 11.5], [13, 5, 13], s),
                       el([2, 5, 2], [14, 7, 14], s),
                       el([1, 7, 1], [15, 11, 2], s), el([1, 7, 14], [15, 11, 15], s), el([1, 7, 2], [2, 11, 14], s), el([14, 7, 2], [15, 11, 14], s),
                       el([0.5, 10.5, 0.5], [15.5, 11.5, 15.5], s, 'nsewu'),
                       el([2, 7, 2], [14, 10, 14], e, 'u'),
                       el([6, 9, 6], [10, 12, 10], e, 'nsewu', rot=([8, 10, 8], 'y', 45)),
                   ]})
    m_, w_, f_ = '#metal', '#wax', '#flame'
    bm('candelabra', {'parent': 'minecraft:block/block', 'render_type': 'minecraft:cutout',
                      'textures': {'metal': T('candelabra_metal'), 'wax': T('candle_wax'), 'particle': T('candelabra_metal')},
                      'elements': [
                          el([5, 0, 5], [11, 1, 11], m_), el([6, 1, 6], [10, 2, 10], m_), el([7.5, 2, 7.5], [8.5, 9, 8.5], m_),
                          el([7, 5, 7], [9, 6, 9], m_),
                          el([3.5, 8, 7.5], [12.5, 9, 8.5], m_), el([3.5, 9, 7.5], [4.5, 10, 8.5], m_), el([11.5, 9, 7.5], [12.5, 10, 8.5], m_),
                          el([3, 10, 7], [5, 14, 9], w_), el([7, 9, 7], [9, 15, 9], w_), el([11, 10, 7], [13, 13, 9], w_),
                          el([4.6, 11, 6.6], [5.2, 13, 7.2], w_), el([8.6, 11, 6.6], [9.2, 12.5, 7.2], w_),
                          el([3.75, 14, 7.75], [4.25, 15, 8.25], m_), el([7.75, 15, 7.75], [8.25, 16, 8.25], m_), el([11.75, 13, 7.75], [12.25, 14, 8.25], m_),
                      ]})
    L, sv = '#l', '#s'
    def lantern(dy, hanging):
        els = [
            el([5, 0 + dy, 5], [11, 1 + dy, 11], sv), el([5, 7 + dy, 5], [11, 8 + dy, 11], sv),
            el([6, 1 + dy, 6], [10, 7 + dy, 10], L, uv=[0, 2, 4, 8]),
            el([5, 1 + dy, 5], [6, 7 + dy, 6], sv), el([10, 1 + dy, 5], [11, 7 + dy, 6], sv), el([5, 1 + dy, 10], [6, 7 + dy, 11], sv), el([10, 1 + dy, 10], [11, 7 + dy, 11], sv),
            el([6.5, 8 + dy, 6.5], [9.5, 9 + dy, 9.5], sv),
            el([7, 2 + dy, 7], [9, 5 + dy, 9], L, rot=([8, 4 + dy, 8], 'y', 45), uv=[2, 4, 4, 6]),
        ]
        if hanging:
            els.append(el([7.5, 9 + dy, 7.5], [8.5, 16, 8.5], sv))
        else:
            els.append(el([7.5, 9, 7.5], [8.5, 11, 8.5], sv, 'nsew'))
            els.append(el([6.5, 10.5, 7.5], [9.5, 11.5, 8.5], sv))
        return els
    for name, dy, hg in (('crystal_lantern', 0, False), ('crystal_lantern_hanging', 1, True)):
        bm(name, {'parent': 'minecraft:block/block', 'render_type': 'minecraft:cutout', 'ambientocclusion': False,
                  'textures': {'l': T('lumen_crystal_block'), 's': T('silver_block'), 'particle': T('crystal_lantern')}, 'elements': lantern(dy, hg)})
    a, sd, cr = '#top', '#side', '#crystal'
    bm('vigil_altar', {'parent': 'minecraft:block/block', 'render_type': 'minecraft:cutout',
                       'textures': {'top': T('vigil_altar_top'), 'side': T('vigil_altar_side'), 'crystal': T('lumen_crystal_block'),
                                    'wax': T('candle_wax'), 'particle': T('vigil_altar_side')},
                       'elements': [
                           el([0, 0, 0], [16, 2, 16], sd), el([1, 2, 1], [15, 3, 15], sd), el([3, 3, 3], [13, 10, 13], sd),
                           el([2, 10, 2], [14, 11, 14], sd), el([1, 11, 1], [15, 13, 15], sd, 'nsewd'), el([1, 11, 1], [15, 13, 15], a, 'u'),
                           el([6, 14, 6], [10, 18, 10], cr, rot=([8, 16, 8], 'y', 45)),
                           el([7, 18, 7], [9, 20, 9], cr, rot=([8, 19, 8], 'y', 45)),
                           el([1.5, 13, 1.5], [3, 16, 3], '#wax'), el([13, 13, 13], [14.5, 15, 14.5], '#wax'),
                       ]})
    ps, pt, pc = '#side', '#top', '#crystal'
    bm('summoning_pedestal', {'parent': 'minecraft:block/block', 'render_type': 'minecraft:cutout',
                              'textures': {'side': T('summoning_pedestal'), 'top': T('summoning_pedestal_top'), 'crystal': T('corrupted_lumen_block'),
                                           'particle': T('summoning_pedestal')},
                              'elements': [
                                  el([0, 0, 0], [16, 3, 16], ps), el([2, 3, 2], [14, 5, 14], ps), el([4, 5, 4], [12, 11, 12], ps),
                                  el([2, 11, 2], [14, 13, 14], ps), el([1, 13, 1], [15, 15, 15], ps, 'nsewd'), el([1, 13, 1], [15, 15, 15], pt, 'u'),
                                  el([0, 13, 0], [2, 18, 2], ps), el([14, 13, 0], [16, 18, 2], ps), el([0, 13, 14], [2, 18, 16], ps), el([14, 13, 14], [16, 18, 16], ps),
                                  el([0.5, 18, 0.5], [1.5, 20, 1.5], pc), el([14.5, 18, 0.5], [15.5, 20, 1.5], pc), el([0.5, 18, 14.5], [1.5, 20, 15.5], pc),
                                  el([14.5, 18, 14.5], [15.5, 20, 15.5], pc),
                              ]})
    g = '#g'
    bm('gargoyle_statue', {'parent': 'minecraft:block/block', 'textures': {'g': T('gargoyle_statue'), 'h': T('pale_marble'), 'particle': T('gargoyle_statue')},
                           'elements': [
                               el([2, 0, 2], [14, 2, 14], g), el([4, 2, 6], [12, 6, 12], g), el([4, 2, 3], [6, 4, 6], g), el([10, 2, 3], [12, 4, 6], g),
                               el([5, 6, 6], [11, 12, 11], g, rot=([8, 6, 8], 'x', -22.5)),
                               el([5.5, 10, 2.5], [10.5, 15, 7.5], g), el([6.5, 10, 0.5], [9.5, 12.5, 2.5], g),
                               el([5.5, 15, 4], [6.5, 17, 5], '#h', rot=([6, 15, 4.5], 'z', 22.5)), el([9.5, 15, 4], [10.5, 17, 5], '#h', rot=([10, 15, 4.5], 'z', -22.5)),
                               el([0, 6, 9], [5, 15, 10], g, rot=([5, 10, 9], 'y', -22.5)), el([11, 6, 9], [16, 15, 10], g, rot=([11, 10, 9], 'y', 22.5)),
                               el([7, 2, 12], [9, 3, 16], g),
                           ]})
    u = '#u'
    bm('funerary_urn', {'parent': 'minecraft:block/block', 'textures': {'u': T('funerary_urn'), 'm': T('silver_block'), 'particle': T('funerary_urn')},
                        'elements': [el([4, 0, 4], [12, 1, 12], u), el([5, 1, 5], [11, 2, 11], u), el([3, 2, 3], [13, 10, 13], u), el([4, 10, 4], [12, 11, 12], u),
                                     el([5, 11, 5], [11, 13, 11], u), el([4, 13, 4], [12, 14, 12], u), el([7, 14, 7], [9, 15.5, 9], '#m'),
                                     el([1.5, 5, 7], [3, 9, 9], '#m'), el([13, 5, 7], [14.5, 9, 9], '#m')]})
    b = '#b'
    bm('stone_bench', {'parent': 'minecraft:block/block', 'textures': {'b': T('shadow_slate_bricks'), 'w': T('ash_planks'), 'particle': T('shadow_slate_bricks')},
                       'elements': [el([0, 6, 3], [16, 7, 13], b), el([0.5, 7, 3.5], [15.5, 8, 12.5], '#w'),
                                    el([1, 0, 4], [4, 6, 12], b), el([12, 0, 4], [15, 6, 12], b), el([0, 0, 3], [5, 1, 13], b), el([11, 0, 3], [16, 1, 13], b),
                                    el([0, 8, 3], [2, 11, 13], b), el([14, 8, 3], [16, 11, 13], b)]})
    print('models v3 ok')

if __name__ == '__main__':
    main()
