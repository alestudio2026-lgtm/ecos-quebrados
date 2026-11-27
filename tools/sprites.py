"""Sprites de objetos (16x16) a partir de mapas ASCII con sombreado automatico."""
import random
from tex import Tex, hexc, shade, pad

def shaped(rows, pal, seed=0, handle=None, accent=None, outline=0.55):
    """rows: mapa con X (material), h (mango), G (guarda/acento oscuro), A (acento).
    pal: [oscuro, medio, claro, brillo] del material."""
    rows = pad(rows)
    r = random.Random(seed)
    P = [hexc(p) for p in pal]
    H = [hexc(p) for p in (handle or ['#3b2a1f', '#5c4330', '#7a5a40'])]
    AC = hexc(accent) if accent else P[0]
    t = Tex()
    def filled(x, y):
        return 0 <= x < 16 and 0 <= y < 16 and rows[y][x] not in '. '
    for y in range(16):
        for x in range(16):
            ch = rows[y][x]
            if ch in '. ':
                continue
            if ch == 'h':
                c = H[1] if (x + y) % 2 == 0 else H[2]
                if not filled(x + 1, y + 1) or not filled(x + 1, y):
                    c = H[0]
            elif ch == 'G':
                c = shade(P[0], 0.9)
            elif ch == 'A':
                c = AC
            else:
                c = P[1]
                if not filled(x - 1, y) or not filled(x, y - 1):
                    c = P[2]
                if not filled(x + 1, y) or not filled(x, y + 1):
                    c = P[0]
                if r.random() < 0.06:
                    c = P[3]
            t.set(x, y, c)
    # contorno interior oscuro
    out = t.copy()
    for y in range(16):
        for x in range(16):
            if t.get(x, y)[3] == 0:
                continue
            edge = any(not filled(x + dx, y + dy) for dx, dy in ((1, 0), (0, 1)))
            if edge and rows[y][x] != 'h':
                out.set(x, y, shade(t.get(x, y), outline + 0.25))
    return out

def multi(rows, colors):
    """Mapa con varios colores; letras -> hex."""
    rows = pad(rows)
    t = Tex()
    for y in range(16):
        for x in range(16):
            ch = rows[y][x]
            if ch in '. ':
                continue
            t.set(x, y, hexc(colors[ch]))
    return t

SWORD = [
    "..............XX",
    ".............XXX",
    "............XXX.",
    "...........XXX..",
    "..........XXX...",
    ".........XXX....",
    "........XXX.....",
    ".......XXX......",
    "..G...XXX.......",
    "..GG.XXX........",
    "...GGXX.........",
    "....GG..........",
    "...hhGG.........",
    "..hh..GG........",
    ".hh.............",
    "hh..............",
]
PICKAXE = [
    "................",
    "................",
    ".....XXXXX......",
    "....XXXXXXXX....",
    "...XX...hhXXX...",
    "..X....hh..XXX..",
    "......hh....XX..",
    ".....hh.....XX..",
    "....hh.......X..",
    "...hh...........",
    "..hh............",
    ".hh.............",
    "hh..............",
]
AXE = [
    "................",
    "......XX........",
    ".....XXXX.......",
    "....XXXXXhh.....",
    "....XXXXhh......",
    ".....XXhh.......",
    "......hh........",
    ".....hh.........",
    "....hh..........",
    "...hh...........",
    "..hh............",
    ".hh.............",
    "hh..............",
]
SHOVEL = [
    "................",
    "...........XXX..",
    "..........XXXXX.",
    "..........XXXXX.",
    ".........hXXXX..",
    "........hh.XX...",
    ".......hh.......",
    "......hh........",
    ".....hh.........",
    "....hh..........",
    "...hh...........",
    "..hh............",
    ".hh.............",
    "hh..............",
]
HOE = [
    "................",
    ".........XXXX...",
    "........XXXXXX..",
    "........XX.hh...",
    "..........hh....",
    ".........hh.....",
    "........hh......",
    ".......hh.......",
    "......hh........",
    ".....hh.........",
    "....hh..........",
    "...hh...........",
    "..hh............",
    ".hh.............",
    "hh..............",
]
HELMET = [
    "", "", "",
    "....XXXXXXXX....",
    "...XXXXXXXXXX...",
    "...XXXXXXXXXX...",
    "...XXXAAAAXXX...",
    "...XXX....XXX...",
    "...XX......XX...",
]
CHESTPLATE = [
    "", "",
    "...XXX....XXX...",
    "..XXXXX..XXXXX..",
    "..XXXXXXXXXXXX..",
    "..XXXXXAAXXXXX..",
    "..XX.XXAAXXX.XX.",
    "..XX.XXXXXXX.XX.",
    ".....XXXXXX.....",
    ".....XXXXXX.....",
    ".....XXXXXX.....",
    ".....XXXXXX.....",
    ".....XXXXXX.....",
]
LEGGINGS = [
    "", "",
    "....XXXXXXXX....",
    "....XAAAAAAX....",
    "....XXXXXXXX....",
    "....XXX..XXX....",
    "....XXX..XXX....",
    "....XXX..XXX....",
    "....XXX..XXX....",
    "....XXX..XXX....",
    "....XXX..XXX....",
    "....XXX..XXX....",
    "....XXX..XXX....",
]
BOOTS = [
    "", "", "", "", "", "", "",
    "...XXX....XXX...",
    "...XXX....XXX...",
    "...XAX....XAX...",
    "..XXXX....XXXX..",
    "..XXXX....XXXX..",
]
INGOT = [
    "", "", "", "", "",
    ".......XXXX.....",
    ".....XXXXXXXX...",
    "...XXXXXXXXXXX..",
    "..XXXXXXXXXXXX..",
    "..XXXXXXXXXX....",
    "...XXXXXXX......",
    ".....XXX........",
]
NUGGET = [
    "", "", "", "", "", "",
    "......XXX.......",
    ".....XXXXX......",
    "....XXXXXXX.....",
    ".....XXXXX......",
    "......XX........",
]
RAW = [
    "", "", "", "",
    ".....XXX........",
    "....XXXXXX......",
    "...XXXXXXXXX....",
    "...XXXXXXXXXX...",
    "..XXXXXXXXXXX...",
    "..XXXXXXXXXXX...",
    "...XXXXXXXXX....",
    "....XXXXXXX.....",
    "......XXX.......",
]
SHARD = [
    "", "",
    "..........X.....",
    ".........XX.....",
    "........XXX.....",
    ".......XXXX.....",
    "......XXXXX.....",
    ".....XXXXXX.....",
    "....XXXXXX......",
    "....XXXXX.......",
    "...XXXX.........",
    "...XXX..........",
    "...XX...........",
]

BERRIES = [
    "", "",
    ".......g........",
    "......gg........",
    ".....g..g.......",
    "....RR...RR.....",
    "...RrRR.RrRR....",
    "...RRRR.RRRR....",
    "....RR.RR.RR....",
    "......RrRR......",
    "......RRRR......",
    ".......RR.......",
]
BREAD = [
    "", "", "", "",
    ".....bbbbbb.....",
    "...bBBBBBBBBb...",
    "..bBBwBBBwBBBb..",
    "..bBBBBBBBBBBb..",
    "..bBBBwBBBwBBb..",
    "..dbBBBBBBBBbd..",
    "...ddbbbbbbdd...",
    ".....dddddd.....",
]
MEAT = [
    "", "", "",
    "......mmmm......",
    "....mmMMMMm.....",
    "...mMMMMMMMm....",
    "..mMMfMMMMMMm...",
    "..mMMMMMfMMMm...",
    "..mMMMMMMMMm....",
    "...mMMMMMMm.....",
    "....mmmmmw......",
    ".........ww.....",
    "..........w.....",
]
PIE = [
    "", "", "", "", "",
    "....cccccccc....",
    "..ccCCCCCCCCcc..",
    ".cCCRCCCCRCCCCc.",
    ".cCCCCRCCCCRCCc.",
    ".dcCCCCCCCCCCcd.",
    ".ddcccccccccccd.",
    "..dddddddddddd..",
]
STEW = [
    "", "", "", "", "",
    "..oooooooooooo..",
    ".oSSsSSSmSSsSSo.",
    ".oSmSSSsSSSSmSo.",
    "..bSSSSSSSsSSb..",
    "..bbbbbbbbbbbb..",
    "...bbbbbbbbbb...",
    ".....bbbbbb.....",
]
BOTTLE = [
    "",
    "......kkkk......",
    "......cccc......",
    ".......gg.......",
    ".......gg.......",
    "......gLLg......",
    ".....gLLLLg.....",
    "....gLLLLLLg....",
    "....gLLLLlLg....",
    "....gLLLLLLg....",
    "....gLLLLLLg....",
    ".....gLLLLg.....",
    "......gggg......",
]
FEATHER = [
    "............FF..",
    "...........FFF..",
    "..........FFfF..",
    ".........FFfF...",
    "........FFfF....",
    ".......FFfF.....",
    "......FFfF......",
    ".....FFfF.......",
    "....FFfF........",
    "....FfF.........",
    "...FfF..........",
    "...fF...........",
    "..f.............",
    ".f..............",
]
DUST = [
    "", "", "", "", "", "", "",
    ".......d........",
    "......dDd.......",
    ".....dDDDd..d...",
    "....dDDdDDd.....",
    "...dDDDDDDDd....",
    "..ddddddddddd...",
]
ANTLER = [
    "", "",
    "...a.......a....",
    "...a..a....a.a..",
    "...aa.a....aaa..",
    "....aaa....aa...",
    ".....aa...aa....",
    "......aa.aa.....",
    ".......aaa......",
    ".......aa.......",
    "......AAA.......",
]
SAPLING = [
    "", "",
    "......l..l......",
    ".....lLl.lLl....",
    "....lLLlLLl.....",
    ".....lLLLl.l....",
    "...l..lLl..lL...",
    "...lL..t..lL....",
    "....ll.t.ll.....",
    "......tt........",
    ".......t........",
    ".......t........",
    ".......t........",
    ".......t........",
    ".......t........",
]
FLOWER = [
    "", "", "",
    "......p.p.......",
    ".....pPpPp......",
    "......PcP.......",
    ".....pPpPp......",
    "......p.p.......",
    ".......s........",
    "......ls........",
    ".....l.s........",
    ".......s.l......",
    ".......sl.......",
    ".......s........",
    ".......s........",
]
GRASS = [
    "", "", "", "",
    "..g......g......",
    "..g...g..g...g..",
    "...g..g.g....g..",
    "...g...gg...g...",
    ".g.g...g..g.g...",
    ".g..g..g..g.g.g.",
    "..g.g.g...gg..g.",
    "..g..gg...g..g..",
    "...g.g..g.g..g..",
    "...gg...g.g.g...",
    "....g...g..gg...",
    "....g...g..g....",
]

def bush(stage):
    leaf, dark, berry, hi = '#6e6a66', '#4e4a47', '#7a1f33', '#c9465f'
    rows = {
        0: ["", "", "", "", "", "", "", "", "",
            "......l.l.......", ".....lDl.l......", "....l.lDl.l.....", ".....lDDDl......", "......lDl.......", ".......D........"],
        1: ["", "", "", "", "",
            "......l..l......", "....l.lDl.l.....", "...lDlDDDlDl....", "..l.DDlDlDD.l...", "...lDDDDDDDl....", "....lDlDDlD.....", ".....lDDDl......", "......DDD.......", ".......D........"],
        2: ["",
            ".....l..l.l.....", "...l.lDlDlDl....", "..lDlDDDDDDl.l..", ".lDDDlDrDDDDl...", "..lDDDDDDlDDDl..", ".lDDlDDDDDrDDl..", "..lDDDrDDDDDl...", "...lDDDDDlDDl...", "..lDlDDDDDDDl...", "...lDDDDDDDl....", "....lDDlDDl.....", ".....lDDDl......", "......DDD.......", ".......D........"],
        3: ["",
            ".....l..l.l.....", "...l.lDlRlDl....", "..lDlRrDDDDl.l..", ".lDDDlDRrDRDl...", "..lDRrDDDlDRrl..", ".lDDlDDRrDDDDl..", "..lRrDDDDRrDl...", "...lDDRrDlDDl...", "..lDlDDDDRrDl...", "...lDRrDDDDl....", "....lDDlDDl.....", ".....lDDDl......", "......DDD.......", ".......D........"],
    }[stage]
    return multi(rows, {'l': leaf, 'D': dark, 'r': berry, 'R': hi})
