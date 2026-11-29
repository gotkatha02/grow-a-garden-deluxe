"""Builds maps/world-v1-data.js (window.WORLD_V1) from WORLD_MAP_V1_TH.md + the table below.
Owner 2026-11-29: the 75-slot world of WORLD_MAP_V1_TH.md becomes the real world (cap 99 in patch 1), boss rooms that had no
way in are entered from the deepest floor of the dungeon next to them, monster levels per map = Claude's call.
What comes from the doc: grid position, slot type, Thai name, level band, exits N/E/S/W.
What comes from here: the current map(s) that play each slot (placeholders until the owner remakes the art), English names,
the dungeon -> boss gates, level gates (a link that climbs 15+ levels opens at the destination's lowest level), the closed 10X.
usage: python3 tools/world/build_v1.py            (writes maps/world-v1-data.js and prints a summary)"""
import re, json, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(ROOT, 'WORLD_MAP_V1_TH.md'), encoding='utf-8').read()

g = src.split('```text')[1].split('```')[0].strip().splitlines()
cols = g[0].split(); pos = {}
for line in g[1:]:
    p = line.split(); r = int(p[0])
    for c, v in zip(cols, p[1:]):
        if v != '.': pos[v] = (cols.index(c), r - 1)
rows = {}
for line in src.splitlines():
    m = re.match(r'\|\s*(T?\d+[A-FX]|T\d)\s*\|', line)
    if not m: continue
    c = [x.strip() for x in line.strip().strip('|').split('|')]
    if c[0].startswith('T') and len(c) == 6: code, coord, N, E, S, W = c; name = ''; lv = ''
    elif len(c) == 8: code, name, coord, lv, N, E, S, W = c
    else: continue
    rows[code] = dict(name=name, lv=lv, ex={d: v for d, v in zip('NESW', (N, E, S, W)) if v not in ('—', '-', '')})

# slot -> current map(s) (several = dungeon floors, first = the floor the slot's exits use) + English name
MAP = {
 '1A': (['cE'], 'Starting Meadow'), '1B': (['cW'], 'Flower Field'), '1C': (['cSW'], 'Riverside'), '1D': (['cNE'], 'Abandoned Farm'),
 '1E': (['cS'], 'Green Hills'), '1F': (['cata1'], 'Underground Cave'), '1X': (['cata2'], 'Stone Shrine'),
 '2A': (['aztF3'], 'Forest Edge'), '2B': (['aztF1'], 'Oak Forest'), '2C': (['aztF6'], 'Mushroom Forest'), '2D': (['aztF2'], 'Forest Falls'),
 '2E': (['aztH1'], 'Deep Forest'), '2F': (['aztD1a'], 'Beast Den'), '2X': (['aztD1b'], "Forest King's Lair"),
 '3A': (['jpnF3'], 'Giant Tree Forest'), '3B': (['jpnF5'], 'Root Path'), '3C': (['jpnH1'], 'Glowing Forest'), '3D': (['jpnF2'], 'Ruined Village'),
 '3E': (['jpnE2'], 'Temple Ruins'), '3F': (['jpnD1a'], 'Root Labyrinth'), '3X': (['jpnD1b'], 'Grove Temple'),
 '4A': (['snowpine'], 'Snowy Woodland Edge'), '4B': (['vikH1'], 'Winter Pines'), '4C': (['vikF4'], 'Frozen Lake'), '4D': (['vikF5'], 'Deserted Village'),
 '4E': (['vikF2'], 'Snow Valley'), '4F': (['vikD2a', 'vikD2b'], 'Ice Cave'), '4X': (['vikD2c'], 'Winter Throne'),
 '5A': (['egyF6'], 'Desert Edge'), '5B': (['egyF3'], 'Sand Dunes'), '5C': (['egyF1'], 'Oasis'), '5D': (['egyH1'], 'Buried City'),
 '5E': (['egyF5'], 'Tomb Valley'), '5F': (['egyD1a', 'egyD1b'], 'Underground Tomb'), '5X': (['egyH2'], 'Great Sand Temple'),
 '6A': (['egyF2'], 'Swamp Edge'), '6B': (['aztF4'], 'Poison Bog'), '6C': (['grkH1'], 'Misty Woods'), '6D': (['egyE1'], 'Drowned Graveyard'),
 '6E': (['vikE1'], 'Spirit Marsh'), '6F': (['jpnD2a', 'jpnD2b'], 'Cave Under the Bog'), '6X': (['jpnD2c'], 'Cursed Temple'),
 '7A': (['grkF1'], 'Foothills'), '7B': (['egyF4'], 'Red Rock Canyon'), '7C': (['grkF2'], 'High Cliffs'), '7D': (['grkF3'], 'Abandoned Mine'),
 '7E': (['grkE2'], 'Mountain Peak'), '7F': (['vikD1a', 'vikD1b'], 'Deep Mine'), '7X': (['grkD1b'], 'Stone Giant Fortress'),
 '8A': (['egyE2'], 'Ash Fields'), '8B': (['jpnF4'], 'Black Stone Forest'), '8C': (['aztE2'], 'Lava River'), '8D': (['jpnE1'], 'Ruined Forge'),
 '8E': (['aztH2'], 'Volcano Crater'), '8F': (['aztD2a', 'aztD2b'], 'Magma Cave'), '8X': (['aztD2c'], 'Fire Temple'),
 '9A': (['grkH2'], 'Wasteland Plains'), '9B': (['vikH2'], 'Crystal Forest'), '9C': (['aztE1'], 'Ancient City'), '9D': (['grkF4'], 'Fallen Tower'),
 '9E': (['grkF5'], 'Arcane Abyss'), '9F': (['egyD2a', 'egyD2b'], 'Royal Crypt'), '9X': (['egyD2c'], 'Ruined Palace'),
 '10A': (['grkF6'], 'Frontier Road'), '10B': (['jpnF6'], 'Abandoned Fort'), '10C': (['jpnH2'], 'Old Battlefield'), '10D': (['vikF6'], 'Continental Wall'),
 '10E': (['grkE1'], "World's End Valley"), '10F': (['grkD2a', 'grkD2b', 'grkD2c'], 'Underground Bastion'), '10X': (['rift1'], 'Gate to the New Land'),
 'T1': (['capT'], ''), 'T2': (['aztT'], ''), 'T3': (['egyT'], ''), 'T4': (['grkT'], ''), 'T5': (['jpnT'], ''),
}
# owner 2026-11-29 '1ก': boss rooms the doc left without a way in are entered from the deepest floor of the dungeon next to them
GATE = {'1X': '1F', '2X': '2F', '4X': '4F', '6X': '6F', '9X': '9F'}
CLOSED = {'10X': 'เปิดในแพตช์หน้า'}
JUMP = 15
BIOME = {1: ('ทุ่งหญ้า', 'Grassland', '#8fcf6a'), 2: ('ป่าใหญ่', 'Great Forest', '#3f9a4a'), 3: ('ป่าโบราณ', 'Ancient Forest', '#2f7f6a'),
         4: ('หิมะ', 'Snowlands', '#a9c8e6'), 5: ('ทะเลทราย', 'Desert', '#e0b45c'), 6: ('บึงต้องสาป', 'Cursed Swamp', '#6f6a8a'),
         7: ('หุบเขาหิน', 'Rocky Valley', '#a2826a'), 8: ('ภูเขาไฟ', 'Volcano', '#d0563a'), 9: ('ดินแดนที่ถูกลืม', 'Forgotten Land', '#8c7aa8'),
         10: ('ชายแดน', 'Frontier', '#5f6f8c')}
TOWN_EN = {'T1': ('เมืองโทเท็ม', 'Totem City'), 'T2': ('กรีนวูด', 'Greenwood'), 'T3': ('แซนด์พอร์ต', 'Sandport'), 'T4': ('สโตนฮิลล์', 'Stonehill'), 'T5': ('เมืองชายแดน', 'Frontier City')}

def lvr(s):
    s = s.replace('–', '-').strip()
    if not s: return None
    a = [int(x) for x in s.split('-')]; return [a[0], a[-1]]

assert set(MAP) == set(pos) == set(rows), (set(pos) ^ set(MAP), set(rows) ^ set(MAP))
used = [m for v in MAP.values() for m in v[0]]
assert len(used) == len(set(used)), 'map used twice'
slots = {}
for code, (maps, en) in MAP.items():
    r = rows[code]; x, y = pos[code]
    t = 'town' if code.startswith('T') else {'F': 'dun', 'X': 'boss'}.get(code[-1], 'farm')
    s = dict(gx=x, gy=y, type=t, maps=maps, ex=r['ex'])
    if t == 'town': s.update(b=0, th=TOWN_EN[code][0], en=TOWN_EN[code][1])
    else: s.update(b=int(code[:-1]), th=r['name'], en=en, lv=lvr(r['lv']))
    slots[code] = s
# level gates on the climbing side of a link
gates = []
for code, s in slots.items():
    for d, t in s['ex'].items():
        a, b = s.get('lv'), slots[t].get('lv')
        if a and b and b[0] - a[1] >= JUMP: s.setdefault('gate', {})[d] = b[0]; gates.append((code, d, t, b[0]))
for x, f in GATE.items(): slots[x]['from'] = f; slots[f]['boss'] = x
for x, why in CLOSED.items(): slots[x]['closed'] = why
# levels of every map (design scale 1-99): dungeon floors split their slot's band
zone = {}
for code, s in slots.items():
    if not s.get('lv'): continue
    a, b = s['lv']; n = len(s['maps'])
    for i, m in enumerate(s['maps']):
        lo = round(a + (b - a) * i / n); hi = max(lo, round(a + (b - a) * (i + 1) / n)) if n > 1 else b
        zone[m] = [lo, hi]
data = dict(v=1, cap=99, biomes={k: dict(th=v[0], en=v[1], c=v[2]) for k, v in BIOME.items()}, slots=slots, zone=zone,
            towns=[MAP[k][0][0] for k in ('T1', 'T2', 'T3', 'T4', 'T5')])
out = os.path.join(ROOT, 'maps', 'world-v1-data.js')
with open(out, 'w', encoding='utf-8') as f:
    f.write('/* GENERATED by tools/world/build_v1.py from WORLD_MAP_V1_TH.md — edit the tool, not this file.\n'
            '   75-slot world (owner 2026-11-29): slots, exits, levels on the 1-99 design scale, gates. Applied by maps/world.js. */\n')
    f.write('window.WORLD_V1=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('slots', len(slots), 'maps used', len(used), 'gates', len(gates))
for g_ in gates: print('  gate', *g_)
