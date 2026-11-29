"""Isometric 2.5D snow kit (ISO_MAP_TH.md §9–10, owner 2026-11-26): the owner's 13 kit pictures → the game's folders.

  python3 -I tools/iso_art.py sheet <code> <sheet.png>    S3…S9 / P1…P3 piece sheet (3×2 on green, S3 / S7 on magenta), B1…B3 town buildings
                                                          (2×2, ISO_MAP_TH.md §14–15): keyed with the boss
                                                          keyer (tools/wboss_arenas.py key_sheet), split by the grid (a loose bit belongs
                                                          to the cell its centre is in) → maps/iso/<name>.webp; the sheet is kept as
                                                          assets/iso/sheets/<code>.webp (for re-cuts)
  python3 -I tools/iso_art.py recut [<code> …]            cut again from the kept sheets
  python3 -I tools/iso_art.py tex <code> <picture.png>    T1…T8 ground texture → tools/seamless_tex.py → maps/iso/<name>.webp (1024²);
                                                          the picture is kept as assets/iso/sheets/<code>.webp
  python3 -I tools/iso_art.py cat                          write maps/iso-cat.js = VK_CAT entries of every cut piece + the textures
  python3 -I tools/iso_art.py preview <out.jpg> [code …]  every piece at its in-game size ×1.5: red dot = anchor, yellow = collision

P below: in-game size in map px — h = height (upright pieces; the width follows the picture) or w = width (flat / long pieces) —
heroes stand 38–64 px tall (HERO_SIZE), the 2.5D wolf ~57; type (tree / prop / big / flat); fd = depth of the piece's footprint on the
screen (map px): the anchor (sort point) is the middle of the footprint = fd/2 above the lowest painted pixel, so a hero standing in front
of either visible wall of an iso house is drawn in front of it; collision (centred on the anchor, ec:1 in fieldmap.js mk()): cr = circle
(radius × w × .9, trees), cw = ellipse half-width × w (its half-depth = fd × .42), diag = the piece lies along a diagonal (fences, logs,
snow banks): its two lowest ends are found in the picture, the anchor is their middle and 4 circles of radius diag × w run between them;
no cr / cw / diag = walk through. cap = repetition (common / mid / semi / unique), sw = sway, fill = may repeat side by side in a forest
mass (fieldmap.js pickFill). Every piece is lit from the upper left like the 2.5D heroes, so none may be mirrored: nf:1.
Pictures keep the sheet's resolution, at most RES × their in-game width."""
import importlib.util, json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
OUT = R + 'maps/iso/'
KEEP = R + 'assets/iso/sheets/'
RES = 2.4

SHEETS = {   # code: (cols, rows, names in reading order) — the boxes of ISO_MAP_TH.md §4 / §9
 'S3': (3, 2, ['isoPineL', 'isoPineM', 'isoPineS', 'isoPineClump', 'isoBirch', 'isoPineDead']),
 'S4': (3, 2, ['isoBoulder', 'isoRocks', 'isoRunestone', 'isoIceCrystal', 'isoSled', 'isoFirewood']),
 'S5': (3, 2, ['isoLonghouse', 'isoWatchtower', 'isoTent', 'isoCampfire', 'isoFenceA', 'isoFenceB']),
 'S6': (3, 2, ['isoCliffW', 'isoCliffN', 'isoSpire', 'isoMound', 'isoIcefall', 'isoCave']),
 'S7': (3, 2, ['isoSapling', 'isoBush', 'isoBerryBush', 'isoGrass', 'isoFlowerWhite', 'isoFlowerIce']),
 'S8': (3, 2, ['isoLog', 'isoStump', 'isoBranch', 'isoStepStones', 'isoPuddle', 'isoShieldAxe']),
 'S9': (3, 2, ['isoHeap', 'isoBankA', 'isoBankB', 'isoDrift', 'isoHeapRock', 'isoHeapIce']),
 # Viking town kit (ISO_MAP_TH.md §14–15, 2026-11-27): buildings 2×2, things 3×2
 'B1': (2, 2, ['isoGreatHall', 'isoChiefHouse', 'isoSmithy', 'isoTavern']),
 'B2': (2, 2, ['isoTradePost', 'isoHealer', 'isoStable', 'isoStorehouse']),
 'B3': (2, 2, ['isoHomeA', 'isoHomeB', 'isoHomeC', 'isoHomeD']),
 'P1': (3, 2, ['isoWell', 'isoWolfStatue', 'isoShrine', 'isoStallFur', 'isoStallFish', 'isoNotice']),
 'P2': (3, 2, ['isoLampPost', 'isoBrazier', 'isoBannerWolf', 'isoBannerAxe', 'isoSignpost', 'isoBench']),
 'P3': (3, 2, ['isoBarrels', 'isoCrates', 'isoCart', 'isoFishRack', 'isoHay', 'isoDummy']),
 # biome 01 Sunny Meadows (ISO_WORLD_PROMPTS_TH.md, owner 2026-11-29): every sheet 3×2 on magenta
 'G3': (3, 2, ['glOakL', 'glTreeM', 'glTreeS', 'glTreeClump', 'glBlossom', 'glPoplar']),
 'G4': (3, 2, ['glMill', 'glFarmhouse', 'glHayBarn', 'glStones', 'glShrine', 'glHives']),
 'G6': (3, 2, ['glCliffW', 'glCliffN', 'glMound', 'glFalls', 'glCave', 'glBridgeS']),
 'G7': (3, 2, ['glBush', 'glBushFlower', 'glGrassTall', 'glDaisy', 'glWildflower', 'glReeds']),
 'G8': (3, 2, ['glLog', 'glStump', 'glMushroom', 'glStepStones', 'glLily', 'glPot']),
 'G9': (3, 2, ['glMillRuin', 'glHouseRuin', 'glFenceA', 'glFenceB', 'glWell', 'glScarecrow']),
 'G10': (3, 2, ['glBoulder', 'glRocks', 'glStandStone', 'glSign', 'glHay', 'glCart']),
 'GD1': (3, 2, ['glDWallW', 'glDWallN', 'glDPillar', 'glDRubble', 'glDStairs', 'glDTempleWall']),
 'GD2': (3, 2, ['glDStalag', 'glDCrystal', 'glDPool', 'glDShrooms', 'glDAltar', 'glDStatue']),
 # extra biome-01 sheets (2026-11-29 19:23): K6 v2 height of the land, K11 waterside, K12 cave extras
 'GH6': (3, 2, ['glTerraceA', 'glTerraceB', 'glTerraceC', 'glRamp', 'glHillCave', 'glOutcropTurf']),
 # 19:59 v3 height of the land (ISO_WORLD_PROMPTS_TH.md 'ฉบับ 3'): only the earth FACE of a raised edge (the grass above and below = the map)
 'GL6': (3, 2, ['glLedgeA', 'glLedgeB', 'glLedgeC', 'glLedgeIn', 'glLedgeRamp', 'glLedgeCave']),
 'GL6B': (3, 2, ['glLedgeA0', 'glLedgeA1', 'glLedgeB0', 'glLedgeB1', 'glLedgeFalls', 'glOutcrop']),
 'G11': (3, 2, ['glJetty', 'glRowboat', 'glRiverRocks', 'glWillow', 'glFishing', 'glCattails']),
 'GD3': (3, 2, ['glDCornerIn', 'glDCornerOut', 'glDBrazier', 'glDTorch', 'glDArch', 'glDRoots']),
 # biome 02 Greatwood Forest (ISO_WORLD_PROMPTS_TH.md v3, owner 2026-11-29 20:34): every sheet 3×2 on magenta
 'F3': (3, 2, ['foOakXL', 'foOakL', 'foTreeM', 'foTreeClump', 'foBeech', 'foFir']),
 'F4': (3, 2, ['foHut', 'foHollowXL', 'foRootArch', 'foGiantLog', 'foTotem', 'foSpirit']),
 'F4b': (3, 2, ['foShroomRed', 'foShroomBrown', 'foShroomFlat', 'foShroomOrange', 'foShroomGlow', 'foShelfLog']),
 'F5': (3, 2, ['foPool', 'foFairyRing', 'foFerns', 'foLeafGlade', 'foBrook', 'foClearing']),
 'F6': (3, 2, ['foLedgeA', 'foLedgeB', 'foLedgeC', 'foLedgeIn', 'foLedgeRamp', 'foLedgeCave']),
 'F6b': (3, 2, ['foLedgeA0', 'foLedgeA1', 'foLedgeB0', 'foLedgeB1', 'foLedgeFalls', 'foOutcrop']),
 'F7': (3, 2, ['foFern', 'foBush', 'foBerryBush', 'foGrass', 'foBluebell', 'foYellowFlower']),
 'F11': (3, 2, ['foFallsBig', 'foRiverRocks', 'foIrises', 'foAlder', 'foDriftLog', 'foFishTrap']),
 'F12': (3, 2, ['foDCornerIn', 'foDCornerOut', 'foDTorch', 'foDRootArch', 'foDEggs', 'foDMound']),
 'FD1': (3, 2, ['foDWallW', 'foDWallN', 'foDRootPillar', 'foDRubble', 'foDTunnel', 'foDClawRock']),
 'FD2': (3, 2, ['foDBones', 'foDNest', 'foDShrooms', 'foDSkull', 'foDRoots', 'foDStraw']),
 # the shared long-bridge kit (BR1 deck strip = `deck`, drawn by fieldmap.js cfg.deck)
 # biome 03 Elderroot Wilds (owner 2026-11-29 22:29, ISO_WORLD_PROMPTS_TH.md 03 v3): every sheet on magenta; K6 came 2 columns × 3 rows
 'A3': (3, 2, ['anGiant', 'anTreeL', 'anMossTree', 'anGlowTree', 'anTreeClump', 'anBronzeTree']),
 'A4': (3, 2, ['anTemple', 'anPillar', 'anColonnade', 'anArch', 'anHead', 'anStatue']),
 'A4b': (3, 2, ['anRootArch', 'anHollowXL', 'anFallenGiant', 'anRootKnot', 'anBellGiant', 'anGlowShroom']),
 'A4c': (3, 2, ['anCottage', 'anCottageB', 'anStiltHut', 'anTower', 'anWell', 'anAltar']),
 'A5': (3, 2, ['anGlowPool', 'anPlaza', 'anRootCarpet', 'anBellBed', 'anOldField', 'anBrook']),
 'A6': (2, 3, ['anLedgeA', 'anLedgeB', 'anLedgeC', 'anLedgeIn', 'anLedgeRamp', 'anLedgeCave']),
 'A7': (3, 2, ['anFern', 'anBellGlow', 'anGoldBush', 'anMossShrub', 'anStarFlower', 'anSeedGrass']),
 'A8': (3, 2, ['anWallA', 'anWallB', 'anLantern', 'anCairn', 'anShards', 'anCart']),
 'A12': (3, 2, ['anDCornerIn', 'anDCornerOut', 'anDLantern', 'anDGate', 'anDHanging', 'anDStairs']),
 'AD1': (3, 2, ['anDWallW', 'anDWallN', 'anDPillar', 'anDLow', 'anDArch', 'anDWallGlow']),
 'AD2': (3, 2, ['anDPod', 'anDAltar', 'anDShrooms', 'anDTotem', 'anDPool', 'anDThorns']),
 'A6B': (3, 2, ['anLedgeA0', 'anLedgeA1', 'anLedgeB0', 'anLedgeB1', 'anLedgeFalls', 'anOutcrop']),
 'A11': (3, 2, ['anFallsBig', 'anBridgeRuin', 'anRiverRocks', 'anLilies', 'anReeds', 'anSteps']),
 'BR2': (3, 2, ['brPostA', 'brPostB', 'brPier1', 'brPier2', 'brSign', 'brCoil']),
}
TEXS = {'FT1': 'foFloor', 'FT2': 'foLeaves', 'FT3': 'foTrail', 'FT4': 'foStream', 'FT5': 'foMossStone', 'FD0': 'foDFloor',
        'GT1': 'glGrass', 'GT2': 'glMeadow', 'GT3': 'glPath', 'GT4': 'glWater', 'GT5': 'glFarm', 'GD0': 'glDFloor', 'T1': 'isoSnow', 'T2': 'isoSnowWind', 'T3': 'isoPath', 'T4': 'isoIce', 'T5': 'isoRock', 'T6': 'isoThaw', 'T7': 'isoCobble', 'T8': 'isoFlag',
        'AT1': 'anMoss', 'AT2': 'anRoots', 'AT3': 'anRoad', 'AT4': 'anWater', 'AT5': 'anGold', 'AD0': 'anDFloor'}


def p(t, h=None, w=None, fd=12, cr=None, cw=None, diag=None, cap='semi', sw=0, fill=0, dsp=0, foot=0, purple=0, turf=None, lg=None, lr=None, desp=0, fr=0,
      sl=0, gap=(), topa=(), rc=12, legs=None, mid=0, feather=0):
    """biome 02 additions: sl = a FACE piece (raised ground edge, waterfall face) cut into sl vertical slices, each sorted at the
    highest point of its own foot (so a hero walking along the foot is never drawn behind the face) with collision circles (radius
    rc game px) along the real foot line — except in the `gap` ranges (fractions of the width: the ramp's steps, the cave mouth);
    slices in a `topa` range are anchored at their top instead (steps you walk on). legs = an arch: collision circles of radius
    legs × w on its two feet only (walk under it). mid = a flat piece anchored at its middle. feather = a flat ground patch whose
    outer rim fades out over that fraction of its width (its grass tinted toward the forest floor) so it melts into the map.
    (lg / lr / desp / fr: the meadow's baked ledge faces of cfg.ledges — see the ledge notes further down.)"""
    return dict(t=t, h=h, w=w, fd=fd, cr=cr, cw=cw, diag=diag, cap=cap, sw=sw, fill=fill, dsp=dsp, foot=foot, purple=purple, turf=turf,
                lg=lg, lr=lr, desp=desp, fr=fr, sl=sl, gap=gap, topa=topa, rc=rc, legs=legs, mid=mid, feather=feather)
P = {
 # S3 trees (forest masses, lone trees, the border): anchor = trunk base
 'isoPineL': p('tree', h=270, fd=14, cr=.075, cap='common', sw=.25, fill=1), 'isoPineM': p('tree', h=205, fd=12, cr=.08, cap='common', sw=.3, fill=1),
 'isoPineS': p('tree', h=128, fd=10, cr=.09, cap='common', sw=.4, fill=1), 'isoPineClump': p('tree', h=245, fd=40, cw=.3, cap='common', sw=.25, fill=1),
 'isoBirch': p('tree', h=215, fd=12, cr=.07, cap='common', sw=.35, fill=1), 'isoPineDead': p('tree', h=165, fd=12, cr=.08, cap='mid', fill=1),
 # S4 rocks, ice, camp goods
 'isoBoulder': p('prop', h=64, fd=36, cw=.4, cap='common'), 'isoRocks': p('prop', h=44, fd=28, cw=.4, cap='common'),
 'isoRunestone': p('prop', h=100, fd=30, cw=.32, cap='mid'), 'isoIceCrystal': p('prop', h=72, fd=30, cw=.32, cap='mid'),
 'isoSled': p('prop', h=62, fd=34, cw=.42, cap='unique'), 'isoFirewood': p('prop', h=58, fd=30, cw=.42, cap='semi'),
 # S5 the hunters' camp (door ≥ the biggest hero, 64 px)
 'isoLonghouse': p('big', h=300, fd=110, cw=.42, cap='unique'), 'isoWatchtower': p('big', h=250, fd=70, cw=.38, cap='unique'),
 'isoTent': p('big', h=150, fd=70, cw=.4, cap='unique'), 'isoCampfire': p('prop', h=92, fd=46, cw=.36, cap='unique'),
 'isoFenceA': p('prop', h=62, diag=.07, cap='semi'), 'isoFenceB': p('prop', h=62, diag=.07, cap='semi'),
 # S6 rock walls, landmarks
 'isoCliffW': p('big', h=235, fd=90, cw=.46, cap='common', fill=1), 'isoCliffN': p('big', h=235, fd=80, cw=.44, cap='common', fill=1),
 'isoSpire': p('big', h=240, fd=60, cw=.32, cap='mid'), 'isoMound': p('big', h=115, fd=70, cw=.42, cap='mid'),
 'isoIcefall': p('big', h=210, fd=80, cw=.42, cap='unique'), 'isoCave': p('big', h=190, fd=90, cw=.42, cap='unique'),
 # S7 small plants (walk through: the soft decor at forest edges and in meadows)
 'isoSapling': p('prop', h=74, fd=10, cap='common', sw=.6), 'isoBush': p('prop', h=46, fd=20, cap='common', sw=.4),
 'isoBerryBush': p('prop', h=56, fd=22, cap='common', sw=.4), 'isoGrass': p('prop', h=40, fd=14, cap='common', sw=1),
 'isoFlowerWhite': p('prop', h=30, fd=10, cap='common', sw=.8), 'isoFlowerIce': p('prop', h=32, fd=10, cap='common', sw=.8),
 # S8 small things on the ground
 'isoLog': p('prop', w=124, diag=.1, cap='mid'), 'isoStump': p('prop', h=46, fd=30, cw=.3, cap='common'),
 'isoBranch': p('flat', w=92, cap='common'), 'isoStepStones': p('flat', w=118, cap='semi'),
 'isoPuddle': p('flat', w=110, cap='semi'), 'isoShieldAxe': p('prop', h=56, fd=30, cw=.36, cap='unique'),
 # S9 snow heaps (pond banks, drifts)
 'isoHeap': p('prop', w=118, fd=54, cw=.4, cap='common'), 'isoBankA': p('prop', w=178, diag=.09, cap='common'),
 'isoBankB': p('prop', w=178, diag=.09, cap='common'), 'isoDrift': p('prop', w=160, fd=40, cw=.42, cap='common'),
 'isoHeapRock': p('prop', w=118, fd=50, cw=.4, cap='mid'), 'isoHeapIce': p('prop', w=128, fd=46, cw=.4, cap='mid'),
 # B1–B3 town buildings: h from the door — every door leaf ≈ 62–70 map px (the biggest hero is 64, the 2.5D wolf 57; the longhouse's
 # is 69), the great hall's double doors ≈ 92, the stable's barn doors ≈ 87. ChatGPT drew the doors at different scales, so the
 # houses come out 245–350 tall. fd ≈ .36 × width. dsp = take the green out of the chimney smoke.
 'isoGreatHall': p('big', h=375, fd=200, cw=.44, cap='unique'), 'isoChiefHouse': p('big', h=330, fd=146, cw=.42, cap='unique'),
 'isoSmithy': p('big', h=280, fd=126, cw=.42, cap='unique', dsp=1), 'isoTavern': p('big', h=270, fd=120, cw=.42, cap='unique', dsp=1),
 'isoTradePost': p('big', h=270, fd=134, cw=.42, cap='unique'), 'isoHealer': p('big', h=250, fd=98, cw=.4, cap='unique'),
 'isoStable': p('big', h=270, fd=136, cw=.44, cap='unique'), 'isoStorehouse': p('big', h=240, fd=104, cw=.4, cap='unique'),
 'isoHomeA': p('big', h=245, fd=100, cw=.4, cap='semi'), 'isoHomeB': p('big', h=245, fd=104, cw=.4, cap='semi', dsp=1),
 'isoHomeC': p('big', h=270, fd=134, cw=.42, cap='semi'), 'isoHomeD': p('big', h=350, fd=104, cw=.38, cap='semi', dsp=1),
 # P1–P3 town things
 'isoWell': p('prop', h=110, fd=60, cw=.38, cap='unique'), 'isoWolfStatue': p('big', h=170, fd=70, cw=.36, cap='unique'),
 'isoShrine': p('prop', h=130, fd=60, cw=.4, cap='unique'), 'isoStallFur': p('prop', h=120, fd=70, cw=.42, cap='mid'),
 'isoStallFish': p('prop', h=120, fd=70, cw=.42, cap='mid'), 'isoNotice': p('prop', h=100, fd=34, cw=.4, cap='unique'),
 'isoLampPost': p('prop', h=110, fd=24, cr=.12, cap='common', foot=1), 'isoBrazier': p('prop', h=80, fd=36, cw=.3, cap='mid'),
 'isoBannerWolf': p('prop', h=120, fd=22, cr=.12, cap='mid'), 'isoBannerAxe': p('prop', h=120, fd=22, cr=.12, cap='mid'),
 'isoSignpost': p('prop', h=96, fd=26, cr=.1, cap='mid'), 'isoBench': p('prop', w=74, fd=30, cw=.4, cap='mid'),
 'isoBarrels': p('prop', h=62, fd=40, cw=.4, cap='common'), 'isoCrates': p('prop', h=62, fd=40, cw=.42, cap='common'),
 'isoCart': p('prop', w=110, fd=50, cw=.4, cap='mid'), 'isoFishRack': p('prop', h=80, fd=36, cw=.42, cap='mid'),
 'isoHay': p('prop', h=56, fd=44, cw=.42, cap='common'), 'isoDummy': p('prop', h=70, fd=26, cr=.12, cap='mid'),
 # ---- biome 01 Sunny Meadows: trees
 'glOakL': p('tree', h=265, fd=30, cr=.07, cap='common', sw=.25, fill=1), 'glTreeM': p('tree', h=195, fd=18, cr=.08, cap='common', sw=.3, fill=1),
 'glTreeS': p('tree', h=125, fd=10, cr=.09, cap='common', sw=.45, fill=1), 'glTreeClump': p('tree', h=235, fd=40, cw=.3, cap='common', sw=.25, fill=1),
 'glBlossom': p('tree', h=175, fd=16, cr=.08, cap='mid', sw=.3), 'glPoplar': p('tree', h=225, fd=12, cr=.09, cap='common', sw=.3, fill=1),
 # landmarks on their own turf (doors ≈ 65 map px)
 'glMill': p('big', h=360, fd=130, cw=.3, cap='unique', desp=1), 'glFarmhouse': p('big', h=270, fd=130, cw=.36, cap='unique'),
 'glHayBarn': p('big', h=230, fd=120, cw=.36, cap='unique'), 'glStones': p('big', h=150, fd=110, cw=.36, cap='unique'),
 'glShrine': p('big', h=170, fd=80, cw=.3, cap='unique'), 'glHives': p('prop', h=118, fd=70, cw=.36, cap='unique'),
 # raised land: cliff walls, mound, waterfall, cave, the small arched footbridge
 'glCliffW': p('big', h=200, fd=90, cw=.46, cap='common', fill=1), 'glCliffN': p('big', h=200, fd=80, cw=.44, cap='common', fill=1),
 'glMound': p('big', w=250, fd=100, cw=.38, cap='mid'), 'glFalls': p('big', h=200, fd=90, cw=.42, cap='unique'),
 'glCave': p('big', h=190, fd=90, cw=.42, cap='unique'), 'glBridgeS': p('prop', w=170, fd=60, cap='unique'),
 # small plants (walk through)
 'glBush': p('prop', h=52, fd=20, cap='common', sw=.4), 'glBushFlower': p('prop', h=52, fd=20, cap='common', sw=.4),
 'glGrassTall': p('prop', h=56, fd=14, cap='common', sw=1), 'glDaisy': p('prop', h=32, fd=10, cap='common', sw=.8),
 'glWildflower': p('prop', h=32, fd=10, cap='common', sw=.8), 'glReeds': p('prop', h=64, fd=14, cap='common', sw=.9),
 # small things on the ground
 'glLog': p('prop', w=124, diag=.1, cap='mid'), 'glStump': p('prop', h=50, fd=30, cw=.3, cap='common'),
 'glMushroom': p('prop', h=40, fd=18, cap='common'), 'glStepStones': p('flat', w=118, cap='semi'),
 'glLily': p('flat', w=96, cap='common'), 'glPot': p('prop', h=40, fd=24, cw=.3, cap='mid'),
 # the old farm
 'glMillRuin': p('big', h=330, fd=110, cw=.3, cap='unique'), 'glHouseRuin': p('big', h=250, fd=120, cw=.38, cap='unique'),
 'glFenceA': p('prop', h=62, diag=.07, cap='semi'), 'glFenceB': p('prop', h=62, diag=.07, cap='semi'),
 'glWell': p('prop', h=120, fd=60, cw=.36, cap='unique'), 'glScarecrow': p('prop', h=105, fd=24, cr=.1, cap='mid'),
 'glBoulder': p('prop', h=66, fd=36, cw=.4, cap='common'), 'glRocks': p('prop', h=46, fd=28, cw=.4, cap='common'),
 'glStandStone': p('prop', h=112, fd=30, cw=.3, cap='mid'), 'glSign': p('prop', h=96, fd=26, cr=.1, cap='mid'),
 'glHay': p('prop', h=60, fd=44, cw=.42, cap='common'), 'glCart': p('prop', w=124, fd=52, cw=.4, cap='mid'),
 # dungeon (1F Underground Cave · 1X Stone Shrine)
 'glDWallW': p('big', h=230, fd=90, cw=.46, cap='common', fill=1), 'glDWallN': p('big', h=230, fd=80, cw=.42, cap='common', fill=1),
 'glDPillar': p('big', h=235, fd=60, cw=.32, cap='mid', fill=1), 'glDRubble': p('prop', w=170, fd=44, cw=.42, cap='common'),
 'glDStairs': p('big', h=200, fd=90, cw=.42, cap='unique'), 'glDTempleWall': p('big', h=180, fd=70, cw=.44, cap='mid'),
 'glDStalag': p('big', h=150, fd=60, cw=.36, cap='common'), 'glDCrystal': p('prop', h=120, fd=50, cw=.34, cap='mid'),
 'glDPool': p('prop', w=190, fd=80, cw=.42, cap='mid'), 'glDShrooms': p('prop', h=110, fd=44, cw=.3, cap='mid'),
 'glDAltar': p('big', h=230, fd=140, cw=.42, cap='unique'), 'glDStatue': p('big', h=180, fd=70, cw=.36, cap='unique'),
 # height of the land (GH6): long earth banks (diagonal pieces → collision along their front foot), the ramp is walkable
 'glTerraceA': p('big', w=250, diag=.07, cap='common'), 'glTerraceB': p('big', w=250, diag=.07, cap='common'),
 'glTerraceC': p('big', w=200, fd=80, cw=.42, cap='common'), 'glRamp': p('big', w=190, fd=70, cap='mid'),
 'glHillCave': p('big', w=280, fd=110, cw=.42, cap='unique', turf=(.5, .6, .5, .34, 1)), 'glOutcropTurf': p('big', w=200, fd=80, cw=.4, cap='mid', turf=(.56, .62, .40, .2)),
 # v3 ledge faces (GL6 / GL6B): placeholders until measured
 # v3 ledge FACES (GL6 / GL6B, 2026-11-29): never placed as pieces — fieldmap.js cfg.ledges tiles them along a run's foot line, so w only
 # sets the cut resolution. lg = kind (A face rising to the right / B falling / C convex corner / I concave corner / R ramp / V cave /
 # F waterfall / s start cap / e end cap), lr = the special's range across the picture (ramp steps, cave mouth, falling water),
 # fr = the top grass recoloured toward the ground texture glGrass. cat() measures each picture's painted foot line + face height (lg).
 'glLedgeA': p('flat', w=230, lg='A', fr=1), 'glLedgeB': p('flat', w=230, lg='B', fr=1), 'glLedgeC': p('flat', w=230, lg='C', fr=1),
 'glLedgeIn': p('flat', w=230, lg='I', fr=1), 'glLedgeRamp': p('flat', w=230, lg='R', lr=(.22, .62), fr=1),
 'glLedgeCave': p('flat', w=230, lg='V', lr=(.37, .56), fr=1), 'glLedgeA0': p('flat', w=230, lg='s', fr=1), 'glLedgeA1': p('flat', w=230, lg='e', fr=1),
 'glLedgeB0': p('flat', w=230, lg='s', fr=1), 'glLedgeB1': p('flat', w=230, lg='e', fr=1), 'glLedgeFalls': p('flat', w=230, lg='F', lr=(.42, .57), fr=1),
 'glOutcrop': p('big', w=200, fd=80, cw=.4, cap='mid'),
 # waterside (G11): rocks / reeds stand in shallow water (cut at the water line), the jetty's posts go into the water
 'glJetty': p('prop', h=118, fd=60, cw=.4, cap='unique'), 'glRowboat': p('prop', w=132, fd=50, cw=.42, cap='mid'),
 'glRiverRocks': p('prop', w=150, fd=60, cw=.42, cap='mid'), 'glWillow': p('tree', h=230, fd=30, cr=.08, cap='mid', sw=.35),
 'glFishing': p('prop', h=84, fd=40, cw=.4, cap='unique'), 'glCattails': p('prop', h=92, fd=34, cap='common', sw=.8, purple=1),
 # cave extras (GD3)
 'glDCornerIn': p('big', h=230, fd=90, cw=.44, cap='common', fill=1), 'glDCornerOut': p('big', h=230, fd=90, cw=.44, cap='common', fill=1),
 'glDBrazier': p('prop', h=92, fd=36, cw=.3, cap='mid'), 'glDTorch': p('prop', h=112, fd=24, cr=.14, cap='mid', foot=1),
 'glDArch': p('big', h=205, fd=60, cap='mid'), 'glDRoots': p('big', h=215, fd=60, cw=.32, cap='mid', fill=1),
 # ---- biome 03 Elderroot Wilds (an): giant trees, ruins of the old totem people, a village, root caves
 'anGiant': p('tree', h=340, fd=50, cr=.07, cap='mid', sw=.15, fill=1), 'anTreeL': p('tree', h=265, fd=30, cr=.07, cap='common', sw=.22, fill=1),
 'anMossTree': p('tree', h=240, fd=26, cr=.08, cap='common', sw=.3, fill=1), 'anGlowTree': p('tree', h=230, fd=26, cr=.08, cap='mid', sw=.25),
 'anTreeClump': p('tree', h=250, fd=44, cw=.3, cap='common', sw=.2, fill=1), 'anBronzeTree': p('tree', h=240, fd=26, cr=.08, cap='common', sw=.25, fill=1),
 'anTemple': p('big', h=260, fd=140, cw=.42, cap='unique'), 'anPillar': p('big', h=200, fd=50, cw=.3, cap='mid'),
 'anColonnade': p('big', h=200, fd=70, cw=.4, cap='mid'), 'anArch': p('big', h=230, fd=60, cap='unique'),
 'anHead': p('big', w=170, fd=90, cw=.4, cap='mid'), 'anStatue': p('big', h=185, fd=70, cw=.36, cap='unique'),
 'anRootArch': p('big', w=260, fd=60, cap='unique'), 'anHollowXL': p('big', h=230, fd=110, cw=.4, cap='unique'),
 'anFallenGiant': p('big', w=270, diag=.08, cap='mid'), 'anRootKnot': p('prop', w=200, fd=60, cw=.4, cap='common'),
 'anBellGiant': p('tree', h=190, fd=24, cr=.08, cap='mid', sw=.25), 'anGlowShroom': p('tree', h=200, fd=50, cr=.1, cap='mid', sw=.1),
 'anCottage': p('big', h=250, fd=120, cw=.4, cap='semi'), 'anCottageB': p('big', h=270, fd=120, cw=.4, cap='semi'),
 'anStiltHut': p('big', h=270, fd=100, cw=.36, cap='unique'), 'anTower': p('big', h=300, fd=100, cw=.36, cap='unique'),
 'anWell': p('prop', h=120, fd=60, cw=.36, cap='unique'), 'anAltar': p('prop', h=130, fd=70, cw=.4, cap='unique'),
 # ground chunks (lie flat on the ground layer, moss edges thin out into the map's own ground)
 # (2026-11-30 redo of biome 03: anchored at their middle, rims faded into the moss like the forest kit's F5 pieces; the glow pool's water blocks)
 'anGlowPool': p('flat', w=260, fd=80, cw=.3, cap='mid', mid=1, feather=(.07, 'anMoss')), 'anPlaza': p('flat', w=290, cap='unique', mid=1, feather=(.06, 'anMoss')),
 'anRootCarpet': p('flat', w=260, cap='semi', mid=1, feather=(.1, 'anMoss')),
 'anBellBed': p('flat', w=240, cap='semi', mid=1, feather=(.1, 'anMoss')), 'anOldField': p('flat', w=260, cap='mid', mid=1, feather=(.07, 'anMoss')),
 'anBrook': p('flat', w=260, cap='mid', mid=1, feather=(.08, 'anMoss')),
 # ancient terrace-wall ledge faces (cfg.ledges, like glLedge*): fr = top moss toward the anMoss ground texture
 'anLedgeA': p('flat', w=230, lg='A', fr='anMoss'), 'anLedgeB': p('flat', w=230, lg='B', fr='anMoss'), 'anLedgeC': p('flat', w=230, lg='C', fr='anMoss'),
 'anLedgeIn': p('flat', w=230, lg='I', fr='anMoss'), 'anLedgeRamp': p('flat', w=230, lg='R', lr=(.34, .62), fr='anMoss'),
 'anLedgeCave': p('flat', w=230, lg='V', lr=(.42, .57), fr='anMoss'),
 'anLedgeA0': p('flat', w=230, lg='s', fr='anMoss'), 'anLedgeA1': p('flat', w=230, lg='e', fr='anMoss'),
 'anLedgeB0': p('flat', w=230, lg='s', fr='anMoss'), 'anLedgeB1': p('flat', w=230, lg='e', fr='anMoss'),
 'anLedgeFalls': p('flat', w=230, lg='F', lr=(.37, .6), fr='anMoss'), 'anOutcrop': p('big', w=200, fd=80, cw=.4, cap='mid'),
 # waterside (A11): pieces stand in shallow water, cut at the water line
 'anFallsBig': p('big', h=230, fd=90, cw=.44, cap='unique'), 'anBridgeRuin': p('big', h=190, fd=70, cw=.36, cap='mid'),
 'anRiverRocks': p('prop', w=160, fd=60, cw=.42, cap='mid'), 'anLilies': p('flat', w=150, cap='common'),
 'anReeds': p('prop', h=100, fd=34, cap='common', sw=.8), 'anSteps': p('flat', w=150, cap='semi'),
 'anFern': p('prop', h=60, fd=20, cap='common', sw=.5), 'anBellGlow': p('prop', h=58, fd=16, cap='common', sw=.7),
 'anGoldBush': p('prop', h=56, fd=22, cap='common', sw=.4), 'anMossShrub': p('prop', h=54, fd=22, cap='common', sw=.4),
 'anStarFlower': p('prop', h=36, fd=12, cap='common', sw=.8), 'anSeedGrass': p('prop', h=60, fd=14, cap='common', sw=1),
 'anWallA': p('prop', w=150, diag=.08, cap='semi'), 'anWallB': p('prop', w=150, diag=.08, cap='semi'),
 'anLantern': p('prop', h=105, fd=30, cr=.14, cap='mid'), 'anCairn': p('prop', h=74, fd=40, cw=.38, cap='common'),
 'anShards': p('prop', w=120, fd=50, cw=.4, cap='mid'), 'anCart': p('prop', w=124, fd=52, cw=.4, cap='mid'),
 # root-maze dungeon (3F / 3X)
 'anDCornerIn': p('big', h=230, fd=90, cw=.44, cap='common', fill=1), 'anDCornerOut': p('big', h=230, fd=90, cw=.44, cap='common', fill=1),
 'anDLantern': p('prop', h=110, fd=30, cr=.14, cap='mid'), 'anDGate': p('big', h=230, fd=70, cap='unique'),
 'anDHanging': p('big', h=215, fd=60, cw=.32, cap='mid', fill=1), 'anDStairs': p('big', h=210, fd=90, cw=.42, cap='unique'),
 'anDWallW': p('big', h=230, fd=90, cw=.46, cap='common', fill=1), 'anDWallN': p('big', h=230, fd=60, cw=.36, cap='common', fill=1),
 'anDPillar': p('big', h=235, fd=60, cw=.32, cap='mid', fill=1), 'anDLow': p('prop', w=190, fd=44, cw=.44, cap='common'),
 'anDArch': p('big', h=210, fd=80, cap='unique'), 'anDWallGlow': p('big', h=230, fd=90, cw=.46, cap='mid', fill=1),
 'anDPod': p('prop', h=110, fd=50, cw=.36, cap='mid'), 'anDAltar': p('big', h=200, fd=140, cw=.42, cap='unique'),
 'anDShrooms': p('prop', h=110, fd=44, cw=.3, cap='mid'), 'anDTotem': p('big', h=190, fd=60, cw=.32, cap='mid'),
 'anDPool': p('prop', w=200, fd=80, cw=.42, cap='mid'), 'anDThorns': p('prop', w=170, fd=60, cw=.4, cap='common'),
 # bridge kit: end posts (on the banks), piles (drawn by fieldmap.js under the deck's near edge), sign, rope coil
 'brPostA': p('prop', h=72, fd=22, cr=.16, cap='semi'), 'brPostB': p('prop', h=74, fd=22, cr=.16, cap='semi', foot=1),
 'brPier1': p('prop', h=60, fd=16, cr=.2, cap='semi'), 'brPier2': p('prop', h=62, fd=20, cw=.4, cap='semi'),
 'brSign': p('prop', h=96, fd=26, cr=.1, cap='mid'), 'brCoil': p('prop', h=58, fd=40, cw=.4, cap='mid'),
 # ---- biome 02 Greatwood Forest (2A–2E fields, 2F Beast Den, 2X Forest King's Lair)
 # F3 trees (forest masses, the border, lone trees)
 'foOakXL': p('tree', h=290, fd=34, cr=.07, cap='common', sw=.2, fill=1), 'foOakL': p('tree', h=245, fd=22, cr=.075, cap='common', sw=.25, fill=1),
 'foTreeM': p('tree', h=185, fd=16, cr=.08, cap='common', sw=.3, fill=1), 'foTreeClump': p('tree', h=250, fd=40, cw=.3, cap='common', sw=.25, fill=1),
 'foBeech': p('tree', h=240, fd=14, cr=.07, cap='common', sw=.3, fill=1), 'foFir': p('tree', h=235, fd=12, cr=.08, cap='common', sw=.25, fill=1),
 # F4 landmarks (drawn bare: no ground under them) — the hut's door ≈ 65 map px
 'foHut': p('big', h=205, fd=100, cw=.4, cap='unique'), 'foHollowXL': p('big', h=265, fd=120, cw=.42, cap='unique'),
 'foRootArch': p('big', h=215, fd=60, cap='mid', legs=.12), 'foGiantLog': p('big', w=300, diag=.075, cap='mid'),
 'foTotem': p('prop', h=175, fd=30, cr=.16, cap='unique'), 'foSpirit': p('prop', h=140, fd=50, cw=.34, cap='mid'),
 # F4b giant mushrooms (mushroom groves: 'tree' so they fill a grove like trees; the flat one = a stem you walk round)
 'foShroomRed': p('tree', h=165, fd=24, cr=.1, cap='common', sw=.15, fill=1), 'foShroomBrown': p('tree', h=150, fd=30, cw=.3, cap='common', sw=.15, fill=1),
 'foShroomFlat': p('tree', h=160, fd=20, cr=.07, cap='mid', sw=.12), 'foShroomOrange': p('tree', h=130, fd=30, cw=.3, cap='common', sw=.2, fill=1),
 'foShroomGlow': p('prop', h=72, fd=24, cap='common', sw=.3), 'foShelfLog': p('prop', w=150, diag=.1, cap='mid'),
 # F5 pieces of ground (flat, in the ground layer, rims faded into the forest floor); the pool / brook water is blocked
 'foPool': p('flat', w=300, fd=88, cw=.3, cap='mid', mid=1, feather=.07), 'foFairyRing': p('flat', w=270, cap='mid', mid=1, feather=.08),
 'foFerns': p('flat', w=230, cap='common', mid=1, feather=.1), 'foLeafGlade': p('flat', w=290, cap='common', mid=1, feather=.1),
 'foBrook': p('flat', w=330, cap='mid', mid=1, feather=.07), 'foClearing': p('flat', w=300, cap='mid', mid=1, feather=.08),
 # F6 / F6b raised forest ground: FACE pieces chained into a terrace edge (fieldmap.js places the slices: ISO_FACE in maps/iso-cat.js)
 'foLedgeA': p('big', w=197, sl=6, cap='common'), 'foLedgeB': p('big', w=197, sl=6, cap='common'),
 'foLedgeC': p('big', w=165, sl=5, cap='common'), 'foLedgeIn': p('big', w=168, sl=5, cap='common'),
 'foLedgeRamp': p('big', w=172, sl=6, gap=((.3, .72),), topa=((.3, .72),), cap='mid'), 'foLedgeCave': p('big', w=144, sl=5, cap='unique'),
 'foLedgeA0': p('big', w=139, sl=4, cap='common'), 'foLedgeA1': p('big', w=136, sl=4, cap='common'),
 'foLedgeB0': p('big', w=135, sl=4, cap='common'), 'foLedgeB1': p('big', w=129, sl=4, cap='common'),
 'foLedgeFalls': p('big', w=133, sl=4, cap='unique'), 'foOutcrop': p('big', w=210, fd=80, cw=.4, cap='mid'),
 # F7 small plants (walk through)
 'foFern': p('prop', h=58, fd=16, cap='common', sw=.6), 'foBush': p('prop', h=54, fd=20, cap='common', sw=.4),
 'foBerryBush': p('prop', h=58, fd=22, cap='common', sw=.4), 'foGrass': p('prop', h=56, fd=14, cap='common', sw=1),
 'foBluebell': p('prop', h=36, fd=10, cap='common', sw=.8), 'foYellowFlower': p('prop', h=32, fd=10, cap='common', sw=.8),
 # F11 waterside: the big falls is a face (2D Forest Falls); rocks / irises / drift log / fish trap stand in the water (cut at its line)
 'foFallsBig': p('big', w=220, sl=6, cap='unique'), 'foRiverRocks': p('prop', w=150, fd=60, cw=.42, cap='mid'),
 'foIrises': p('prop', h=82, fd=30, cap='common', sw=.7), 'foAlder': p('tree', h=215, fd=30, cr=.08, cap='mid', sw=.3),
 'foDriftLog': p('prop', w=150, diag=.1, cap='mid'), 'foFishTrap': p('prop', h=84, fd=40, cw=.38, cap='unique'),
 # F12 / FD1 / FD2 the Beast Den under the forest (2F) and the Forest King's Lair (2X)
 'foDCornerIn': p('big', h=230, fd=90, cw=.44, cap='common', fill=1), 'foDCornerOut': p('big', h=230, fd=90, cw=.44, cap='common', fill=1),
 'foDTorch': p('prop', h=112, fd=24, cr=.14, cap='mid', foot=1), 'foDRootArch': p('big', h=205, fd=60, cap='mid', legs=.12),
 'foDEggs': p('prop', h=66, fd=40, cw=.4, cap='mid'), 'foDMound': p('big', h=150, fd=60, cw=.34, cap='mid', fill=1),
 'foDWallW': p('big', h=230, fd=90, cw=.46, cap='common', fill=1), 'foDWallN': p('big', h=230, fd=80, cw=.42, cap='common', fill=1),
 'foDRootPillar': p('big', h=235, fd=60, cw=.32, cap='mid', fill=1), 'foDRubble': p('prop', w=170, fd=44, cw=.42, cap='common'),
 'foDTunnel': p('big', h=200, fd=90, cw=.42, cap='unique'), 'foDClawRock': p('prop', h=110, fd=60, cw=.4, cap='mid'),
 'foDBones': p('prop', w=120, fd=40, cw=.36, cap='common'), 'foDNest': p('big', w=380, fd=170, cw=.42, cap='unique'),
 'foDShrooms': p('prop', h=100, fd=40, cw=.3, cap='mid'), 'foDSkull': p('prop', w=160, fd=60, cw=.4, cap='mid'),
 'foDRoots': p('prop', w=150, fd=50, cw=.34, cap='mid'), 'foDStraw': p('prop', w=110, fd=40, cap='common'),
}


def mod(name, path):
    spec = importlib.util.spec_from_file_location(name, R + path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def keyer(): return mod('wa', 'tools/wboss_arenas.py').key_sheet


def grid(cols, rows, w, h): return [(c * w // cols, r * h // rows, (c + 1) * w // cols, (r + 1) * h // rows) for r in range(rows) for c in range(cols)]


def bottom(a):
    """lowest painted row (alpha > 40), in picture px"""
    return int(np.nonzero((a > 40).any(1))[0][-1])


def ends(a):
    """a piece lying along a diagonal: its lowest painted point in the leftmost and the rightmost 15 % of its columns (picture px)"""
    m = a > 40; xs = np.nonzero(m.any(0))[0]; x0, x1 = xs[0], xs[-1]; k = max(2, int((x1 - x0) * .15))
    def low(c0, c1):
        best = None
        for x in range(c0, c1 + 1):
            ys = np.nonzero(m[:, x])[0]
            if len(ys) and (best is None or ys[-1] > best[1]): best = (x, ys[-1])
        return best
    return low(x0, x0 + k), low(x1 - k, x1)


def face_prof(a):
    """per painted column: top and foot (lowest painted row) of a face piece"""
    m = a > 60; has = m.any(0); xs = np.nonzero(has)[0]
    top = np.full(a.shape[1], -1); foot = np.full(a.shape[1], -1)
    top[has] = m[:, has].argmax(0); foot[has] = a.shape[0] - 1 - m[::-1, has].argmax(0)
    return xs[0], xs[-1], top, foot


def face_ends(a):
    """the two chaining points of a face piece = its foot at the left and at the right end (lowest painted pixel within the first /
    last 2.5 % of its columns): the next piece's left point goes on this piece's right point"""
    x0, x1, top, foot = face_prof(a); k = max(2, int((x1 - x0) * .025))
    def pick(c0, c1):
        best = None
        for x in range(c0, c1 + 1):
            if foot[x] >= 0 and (best is None or foot[x] > best[1]): best = (x, int(foot[x]))
        return best
    l = pick(x0, x0 + k); r = pick(x1 - k, x1); return (x0, l[1]), (x1, r[1])


def face_slices(nm, im):
    """cut a face piece into vertical slices (1 px overlap so no seam shows): each slice is sorted at the highest point of its own
    foot (a hero in front of the face is always drawn in front of it), or at its top inside a `topa` range (steps you walk on),
    and gets collision circles along the real foot line except inside the `gap` ranges. Returns (slices, L, R) in picture px."""
    d = P[nm]; a = np.asarray(im)[..., 3]; H, Wp = a.shape; gw, gh = size(nm, im); k = gw / Wp
    x0, x1, top, foot = face_prof(a); L, R2_ = face_ends(a); n = d['sl']; inr = lambda f, rs: any(r0 <= f <= r1 for r0, r1 in rs)
    out = []; bnd = [round(x0 + (x1 + 1 - x0) * i / n) for i in range(n + 1)]
    for i in range(n):
        c0, c1 = bnd[i], bnd[i + 1]; cols = [x for x in range(c0, c1) if foot[x] >= 0]
        if not cols: continue
        fr = ((c0 + c1) / 2 - x0) / (x1 - x0); e = max(5, round((x1 - x0) * .012))
        inn = [x for x in cols if x0 + e <= x <= x1 - e] or cols   # the outermost columns of a cut end can be short: not used for the sort point
        ya = min(top[x] for x in inn) + 2 if inr(fr, d['topa']) else min(foot[x] for x in inn)
        q0, q1 = max(0, c0 - 1), min(Wp, c1 + 1); r0 = max(0, min(top[x] for x in cols) - 2); r1 = min(H, max(foot[x] for x in cols) + 3)
        axp = (c0 + c1) / 2; cs = []; up = []; step = max(1, int(11 / k)); r = d['rc'] / k
        C = lambda xx, yy: [round((xx - axp) / (q1 - q0), 3), round((yy - ya) / (q1 - q0), 3), round(d['rc'] / ((q1 - q0) * k), 3)]
        for x in range(c0 + step // 2, c1, step):
            if foot[x] < 0 or inr((x - x0) / (x1 - x0), d['gap']): continue
            yy = foot[x] - r * .55; cs.append(C(x, yy))
            while yy > top[x] + r * .6:   # more rows up to the top edge: the whole face is solid
                yy = max(top[x] + r * .6, yy - r * 1.35); up.append(C(x, yy))
        out.append(dict(name='%s_s%d' % (nm, i), box=(q0, r0, q1, r1), axp=axp, ayp=ya, typ=min(top[x] for x in inn), cs=cs + up, aon=len(cs),
                        gw=(q1 - q0) * k, gh=(r1 - r0) * k))
    return out, L, R2_


def bleed_ends(c):
    """a face piece is cut straight at both ends and ChatGPT outlines those cuts: the outermost columns take the colours of the
    columns just inside, so two pieces put end to end show no dark seam"""
    a = c[..., 3]; cols = np.nonzero((a > 40).any(0))[0]; x0, x1 = cols[0], cols[-1]; n = max(3, round((x1 - x0) * .014))
    o = c.copy()
    for side, src in ((range(x0, x0 + n), x0 + n), (range(x1 - n + 1, x1 + 1), x1 - n)):
        ok = a[:, src] > 100
        for x in side: o[ok, x, :] = c[ok, src, :]   # the whole column, alpha too: the cut end is as tall as the face
    return o


def feather(c, frac, ground='foFloor'):
    """a flat ground patch: its outer rim fades out over frac × its width and the rim's grass leans toward the map's ground texture
    (feather=(frac, 'anMoss') in P picks another ground than the forest floor)"""
    H, W = c.shape[:2]; A = c[..., 3] > 20
    d = nd.distance_transform_edt(A); F = frac * W; f = np.clip(d / F, 0, 1); f = f * f * (3 - 2 * f)
    rgb = c[..., :3].astype(np.float32); tex = OUT + ground + '.webp'
    if os.path.exists(tex):
        g = np.asarray(Image.open(tex).convert('RGB'), np.float32).reshape(-1, 3).mean(0)
        grass = (rgb[..., 1] > rgb[..., 2] + 10) & (rgb[..., 1] >= rgb[..., 0] * .8)
        mix = np.where(grass, (1 - f) * .5, 0)[..., None]; rgb = rgb * (1 - mix) + g * mix
    o = c.copy(); o[..., :3] = rgb.clip(0, 255).astype(np.uint8); o[..., 3] = (c[..., 3] * f).astype(np.uint8); return o


def anchor(nm, im):
    """(ax, ay, extra catalog fields) for a piece, from its picture"""
    d = P[nm]; a = np.asarray(im)[..., 3]; H, Wp = a.shape; gw, gh = size(nm, im); k = gh / H   # game px per picture px
    if d.get('sl'):   # a face piece: placed as slices (face_slices); the whole picture only serves the preview
        L, R2_ = face_ends(a); return round(L[0] / Wp, 3), round(L[1] / H, 3), {'c': None}
    if d.get('legs'):   # an arch: two circles on its feet, walk under it
        b = bottom(a); band = a[max(0, b - int(H * .1)):b + 1] > 40; cols = np.nonzero(band.any(0))[0]
        runs = np.split(cols, np.nonzero(np.diff(cols) > 3)[0] + 1); lft, rgt = runs[0], runs[-1]
        ay = (b + 1 - d['fd'] / 2 / k) / H; ax = .5
        lb = lambda r: int(np.nonzero((a[:, r.min():r.max() + 1] > 40).any(1))[0].max())
        cs = [[round(((r.min() + r.max()) / 2 - ax * Wp) / Wp, 3), round((lb(r) - d['legs'] * Wp * .5 - ay * H) / Wp, 3), d['legs']] for r in (lft, rgt)]
        return ax, round(float(ay), 3), {'cs': cs, 'c': None}
    if d['diag']:
        (xl, yl), (xr, yr) = ends(a); mx, my = (xl + xr) / 2, (yl + yr) / 2 - 6 / k
        cs = [[round(((xl + (xr - xl) * t) - mx) / Wp, 3), round(((yl + (yr - yl) * t) - 6 / k - my) / Wp, 3), d['diag']] for t in (.14, .38, .62, .86)]
        return round(mx / Wp, 3), round(my / H, 3), {'cs': cs, 'c': None}
    ay = (bottom(a) + 1 - d['fd'] / 2 / k) / H
    c = d['cr'] if d['cr'] else [d['cw'], round(d['fd'] * .42 / gw, 3)] if d['cw'] else None
    ax = .5
    if d.get('mid'):   # flat patch: anchored at the middle of what is painted
        ys, xs = np.nonzero(a > 128); return round(float(xs.mean() / Wp), 3), round(float(ys.mean() / H), 3), {'c': c}
    if d.get('turf'):   # the island faded out: the piece stands where its real foot is
        cx, cy, rx, ry = d['turf'][:4]
        if len(d['turf']) < 5: return cx, cy, {'c': c, 'gf': round(ry, 3)}   # 5th item = keep the foot anchor (only soften the rim)
    if d['t'] == 'prop' and d.get('foot'):   # the footing is off the picture's middle (a lamp post with its lantern out to one side)
        b = bottom(a); m = a[max(0, b - int(H * .12)):b + 1] > 40; xs = np.nonzero(m.any(0))[0]; ax = round(float((xs[0] + xs[-1]) / 2 / Wp), 3)
    return ax, round(float(ay), 3), {'c': c}


def face_h(nm, im):
    """median face height (top → foot) in the middle 60 % of a face piece, in game px"""
    a = np.asarray(im)[..., 3]; x0, x1, top, foot = face_prof(a); gw, gh = size(nm, im)
    xs = [x for x in range(int(x0 + (x1 - x0) * .2), int(x0 + (x1 - x0) * .8)) if foot[x] >= 0]
    return float(np.median([foot[x] - top[x] for x in xs])) * gw / a.shape[1]


def size(nm, im):
    d = P[nm]
    if d['h']: h = d['h']; w = h * im.width / im.height
    else: w = d['w']; h = w * im.height / im.width
    return w, h


def turf(c, t):
    """2026-11-29 (owner 'ของบางชิ้นใส่ในแมพแล้วมันลอยมาก'): a landmark ChatGPT drew standing on its own little island of turf (raised
    grass with an earth side and an outline) reads as a sticker floating on the map. Keep the ground right round its real foot
    (ellipse t = cx, cy, rx, ry in picture fractions) and everything standing above it; the rest of the island fades out into the
    map's grass over ~10 % of the picture width, its grass tinted toward the ground texture as it goes."""
    H, W = c.shape[:2]; cx, cy, rx, ry = t[:4]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    keep = (((xx - cx * W) / (rx * W)) ** 2 + ((yy - cy * H) / (ry * H)) ** 2 <= 1) | (yy < (cy - ry) * H - .1 * H)
    d = nd.distance_transform_edt(~keep); F = .1 * W
    f = np.clip(d / F, 0, 1); f = f * f * (3 - 2 * f)                      # 0 at the foot / above it → 1 at the island's rim
    rgb = c[..., :3].astype(np.float32)
    g = np.asarray(Image.open(OUT + 'glGrass.webp').convert('RGB'), np.float32).reshape(-1, 3).mean(0)
    grass = (rgb[..., 1] > rgb[..., 2] + 12) & (rgb[..., 1] >= rgb[..., 0] * .82)
    mix = np.where(grass, f * .55, 0)[..., None]
    rgb = rgb * (1 - mix) + g * mix
    o = c.copy(); o[..., :3] = rgb.clip(0, 255).astype(np.uint8); o[..., 3] = (c[..., 3] * (1 - f)).astype(np.uint8)
    return o


def fringe(c, tex='glGrass'):
    """the grass fringe on top of a ledge face (and the moss at its foot) is drawn yellower than the map's ground grass: shift it to the
    ground texture's colour (a touch lighter: it is the sunlit edge), softly by how grassy each pixel is"""
    rgb = c[..., :3].astype(np.float32); A = c[..., 3]
    g = np.asarray(Image.open(OUT + tex + '.webp').convert('RGB'), np.float32).reshape(-1, 3).mean(0) * 1.06
    w = np.clip((rgb[..., 1] - np.maximum(rgb[..., 0] * .86, rgb[..., 2] + 40)) / 26, 0, 1) * (A > 0)
    if w.sum() < 50: return c
    mean = (rgb * w[..., None]).reshape(-1, 3).sum(0) / w.sum()
    out = rgb * (1 - w[..., None]) + (rgb * (g / np.maximum(mean, 1)))[...] * w[..., None]
    o = c.copy(); o[..., :3] = out.clip(0, 255).astype(np.uint8); return o


def ledge_geo(nm, im):
    """the measured shape of a ledge face picture (picture px), read by maps/fieldmap.js cfg.ledges: the foot line f and the top
    line t (values at u = 0 and u = 1, corners also at their vertex u = v), the face height hf the picture is scaled by, its
    special range r (stairs / cave mouth / falling water), and 24 samples of the smoothed top (ts) and bottom (bs) edges.
    The foot line runs under most of the painted bottom (rocks at the foot stand on it), the top line through the middle of the
    fringe's leaf tips. Caps (s = sinks at its left end, e = at its right end) are scaled as a whole: hf = the full-height end."""
    d = P[nm]; kind = d['lg']; a = np.asarray(im.convert('RGBA'))[..., 3]; H, Wp = a.shape; m = a > 128
    bot = np.full(Wp, np.nan); top = np.full(Wp, np.nan)
    for x in range(Wp):
        ys = np.nonzero(m[:, x])[0]
        if len(ys) > 3: bot[x], top[x] = ys[-1], ys[0]
    ok = ~np.isnan(bot); xs = np.arange(Wp, dtype=float)
    def smooth(v, w):
        o = v.copy(); r = max(2, int(Wp * w))
        for x in range(Wp):
            s = v[max(0, x - r):x + r + 1]; s = s[~np.isnan(s)]
            if len(s): o[x] = np.median(s)
        return o
    bs, ts = smooth(bot, .04), smooth(top, .04)
    def fit(lo, hi, v, q):
        sel = ok & (xs >= lo * Wp) & (xs <= hi * Wp)
        A = np.vstack([xs[sel], np.ones(sel.sum())]).T; (sl, ic), *_ = np.linalg.lstsq(A, v[sel], rcond=None)
        ic += np.quantile(v[sel] - (sl * xs[sel] + ic), q); return sl, ic
    val = lambda L, u: L[0] * u * Wp + L[1]
    e = {'k': kind, 'W': Wp, 'H': H}
    if kind in 'CI':
        mid = (bs + ts) / 2; lo, hi = int(Wp * .3), int(Wp * .7)
        vx = (lo + int(np.nanargmax(mid[lo:hi]))) if kind == 'C' else (lo + int(np.nanargmin(mid[lo:hi]))); v = vx / Wp
        fl, fr_ = fit(.04, v - .07, bot, .85), fit(v + .07, .96, bot, .85); tl, tr = fit(.04, v - .07, top, .5), fit(v + .07, .96, top, .5)
        e['v'] = round(v, 4)
        e['f'] = [round(val(fl, 0), 1), round((val(fl, v) + val(fr_, v)) / 2, 1), round(val(fr_, 1), 1)]
        e['t'] = [round(val(tl, 0), 1), round((val(tl, v) + val(tr, v)) / 2, 1), round(val(tr, 1), 1)]
        fu = lambda u: np.interp(u, [0, v, 1], e['f']); tu = lambda u: np.interp(u, [0, v, 1], e['t'])
    else:
        fl = fit(.04, .96, bot, .85); tl = fit(.04, .96, top, .5)
        e['f'] = [round(val(fl, 0), 1), round(val(fl, 1), 1)]; e['t'] = [round(val(tl, 0), 1), round(val(tl, 1), 1)]
        fu = lambda u: np.interp(u, [0, 1], e['f']); tu = lambda u: np.interp(u, [0, 1], e['t'])
    us = xs / Wp
    if kind in 'se':   # caps: the height of the full end
        sel = ok & ((us > .86) & (us < .97) if kind == 's' else (us > .03) & (us < .14))
        e['hf'] = round(float(np.median(fu(us[sel]) - ts[sel])), 1)
    else:
        sel = ok & (us > .08) & (us < .92); e['hf'] = round(float(np.median(fu(us[sel]) - tu(us[sel]))), 1)
    if d.get('lr'): e['r'] = list(d['lr'])
    smp = [int((i + .5) * Wp / 24) for i in range(24)]
    e['ts'] = [round(float(ts[x]), 1) if not np.isnan(ts[x]) else None for x in smp]
    e['bs'] = [round(float(bs[x]), 1) if not np.isnan(bs[x]) else None for x in smp]
    return e


def cut_sheet(code, src):
    cols, rows, names = SHEETS[code]
    os.makedirs(OUT, exist_ok=True); os.makedirs(KEEP, exist_ok=True)
    keep = KEEP + code + '.webp'
    if os.path.abspath(src) != os.path.abspath(keep): Image.open(src).convert('RGB').save(keep, quality=95, method=6)
    rgba = keyer()(src, False); h, w = rgba.shape[:2]
    boxes = grid(cols, rows, w, h)
    al = rgba[..., 3] > 15; lab, n = nd.label(al, structure=np.ones((3, 3)))
    own = {}
    for i, (cy, cx) in enumerate(nd.center_of_mass(al, lab, range(1, n + 1))):
        for bi, (x0, y0, x1, y1) in enumerate(boxes):
            if x0 <= cx < x1 and y0 <= cy < y1: own[i + 1] = bi; break
    sizes = nd.sum(al, lab, range(1, n + 1))
    for bi, nm in enumerate(names):
        ids = [k for k, v in own.items() if v == bi and sizes[k - 1] >= 12]   # specks dropped
        m = np.isin(lab, ids); ys, xs = np.nonzero(m)
        if not len(ys): print(nm, 'EMPTY CELL'); continue
        y0, y1, x0, x1 = max(0, ys.min() - 3), min(h, ys.max() + 4), max(0, xs.min() - 3), min(w, xs.max() + 4)
        c = rgba[y0:y1, x0:x1].copy(); c[..., 3] = np.where(m[y0:y1, x0:x1], c[..., 3], 0)
        if P[nm].get('dsp'):   # no green on the piece: the drawn chimney smoke keeps a green cast after keying → grey-white
            f = c[..., :3].astype(np.float32); mx = np.maximum(f[..., 0], f[..., 2]); g = f[..., 1] > mx
            f[..., 1] = np.where(g, mx, f[..., 1]); lum = f.mean(-1, keepdims=True); soft = (c[..., 3] < 235)[..., None] & g[..., None]
            f = np.where(soft, f * .45 + lum * .55, f); c[..., :3] = f.clip(0, 255).astype(np.uint8)
        if code[0] in 'GBAF' and code not in ('B1', 'B2', 'B3') and not P[nm].get('purple'):   # magenta sheets (biome kits, bridge kit): the keyed rim keeps a pink halo → rim pixels take the colour of the nearest solid pixel deeper in
            A = c[..., 3]; f = c[..., :3].astype(np.float32)
            dt = nd.distance_transform_edt(A >= 128)
            src = (A >= 250) & (dt > 9); rim = (A > 0) & (dt <= 9)
            pink = rim & (f[..., 0] > f[..., 1] + 35) & (f[..., 2] > f[..., 1] * .84)
            if src.any() and pink.any():
                _, (iy, ix) = nd.distance_transform_edt(~src, return_indices=True)
                f[pink] = f[iy[pink], ix[pink]] * .85 + f[pink] * .15
                c[..., :3] = f.clip(0, 255).astype(np.uint8); c[..., 3] = np.where(pink & (A < 128), A // 2, A)
        if P[nm].get('desp'):   # magenta seen through tears in a painted cloth (the mill's sails): those spots take the cloth colour round them
            A = c[..., 3]; f = c[..., :3].astype(np.float32)
            pink = (A > 0) & (f[..., 0] > f[..., 1] + 30) & (f[..., 2] > f[..., 1] + 18)
            src = (A >= 200) & ~nd.binary_dilation(pink, iterations=2)
            if pink.any() and src.any():
                _, (iy, ix) = nd.distance_transform_edt(~src, return_indices=True)
                f[pink] = f[iy[pink], ix[pink]]; c[..., :3] = f.clip(0, 255).astype(np.uint8)
        if P[nm].get('fr'): c = fringe(c, P[nm]['fr'] if isinstance(P[nm]['fr'], str) else 'glGrass')
        if P[nm].get('turf'): c = turf(c, P[nm]['turf'])
        if P[nm].get('feather'): fv = P[nm]['feather']; c = feather(c, *fv) if isinstance(fv, tuple) else feather(c, fv)
        if P[nm].get('sl'): c = bleed_ends(c)
        o = Image.fromarray(c, 'RGBA'); gw, gh = size(nm, o); cap = round(RES * gw)
        if o.width > cap: o = o.convert('RGBa').resize((cap, max(1, round(o.height * cap / o.width))), Image.LANCZOS).convert('RGBA')
        o.save(OUT + nm + '.webp', quality=90, method=6)
        if P[nm].get('sl'):
            for f0 in os.listdir(OUT):
                if f0.startswith(nm + '_s') and f0.endswith('.webp'): os.remove(OUT + f0)
            sls, L, R2_ = face_slices(nm, o)
            for q in sls: o.crop(q['box']).save(OUT + q['name'] + '.webp', quality=90, method=6)
            print('   %d slices · L %s R %s · face height %.0f game px' % (len(sls), L, R2_, face_h(nm, o)))
        touch = [s for s, v in (('left', x0 <= 0), ('top', y0 <= 0), ('right', x1 >= w), ('bottom', y1 >= h)) if v]
        print('%-16s %4dx%-4d game %3dx%-3d anchor %.3f,%.3f%s' % ((nm, o.width, o.height, gw, gh) + anchor(nm, o)[:2] + ((('  touches ' + ','.join(touch)) if touch else ''),)))


def cut_tex(code, src):
    os.makedirs(OUT, exist_ok=True); os.makedirs(KEEP, exist_ok=True)
    keep = KEEP + code + '.webp'
    if os.path.abspath(src) != os.path.abspath(keep): Image.open(src).convert('RGB').save(keep, quality=95, method=6)
    r = subprocess.run([sys.executable, '-I', R + 'tools/seamless_tex.py', keep, OUT + TEXS[code] + '.webp', 'size=1024', 'q=88'], capture_output=True, text=True)
    print(TEXS[code], r.stdout.strip().replace('\n', ' | '), r.stderr.strip()[-300:])


def cat():
    entries = {}
    for code, (cols, rows, names) in SHEETS.items():
        for nm in names:
            f = OUT + nm + '.webp'
            if not os.path.exists(f): continue
            im = Image.open(f); d = P[nm]; w, h = size(nm, im); ax, ay, ex = anchor(nm, im)
            e = {'w': round(w, 1), 'h': round(h, 1), 'd': 'iso', 'ax': ax, 'ay': ay, 't': d['t'], 'c': ex['c'], 'cap': d['cap'], 'nf': 1, 'ec': 1}
            if ex.get('cs'): e['cs'] = ex['cs']
            if ex.get('gf'): e['gf'] = ex['gf']
            if d['sw']: e['sw'] = d['sw']
            if d['fill']: e['fill'] = 1
            if d.get('lg'): e['lg'] = ledge_geo(nm, im)
            entries[nm] = e
    faces = {}
    for code, (cols, rows, names) in SHEETS.items():
        for nm in names:
            if not P[nm].get('sl') or not os.path.exists(OUT + nm + '.webp'): continue
            im = Image.open(OUT + nm + '.webp'); d = P[nm]; gw, gh = size(nm, im); k = gw / im.width
            sls, L, R2_ = face_slices(nm, im); S = []
            for q in sls:
                q0, r0, q1, r1 = q['box']
                entries[q['name']] = {'w': round(q['gw'], 1), 'h': round(q['gh'], 1), 'd': 'iso', 'ax': round((q['axp'] - q0) / (q1 - q0), 3),
                                      'ay': round((q['ayp'] - r0) / (r1 - r0), 3), 't': 'big', 'c': None, 'cs': q['cs'], 'aon': q['aon'], 'cap': d['cap'], 'nf': 1, 'ec': 1,
                                      'fs': 1}
                S.append([q['name'], round((q['axp'] - L[0]) * k, 1), round((q['ayp'] - L[1]) * k, 1), round((q['typ'] - L[1]) * k, 1)])
            faces[nm] = {'R': [round((R2_[0] - L[0]) * k, 1), round((R2_[1] - L[1]) * k, 1)], 'h': round(face_h(nm, im), 1), 's': S}
    for t in TEXS.values():
        if os.path.exists(OUT + t + '.webp'): entries[t] = {'t': 'tex', 'd': 'iso'}
    # the long bridge deck strip (BR1, cut by hand: planks across, 18 planks = one repeat along x; fieldmap.js cfg.bridges draws it)
    if os.path.exists(OUT + 'brDeck.webp'): entries['brDeck'] = {'t': 'tex', 'd': 'iso'}
    js = ('/* GENERATED by tools/iso_art.py cat — isometric 2.5D snow kit: map pieces + ground textures (ISO_MAP_TH.md §9–10).\n'
          '   Edit the P table in tools/iso_art.py and run it again; do not edit this file. Pictures: maps/iso/<name>.webp.\n'
          '   nf:1 = never mirrored (lit from the upper left like the 2.5D heroes) · ec:1 = collision centred on the anchor (the footprint middle)\n'
          '   · fill:1 = may stand side by side in a forest mass. */\n'
          'Object.assign(window.VK_CAT=window.VK_CAT||{},' + json.dumps(entries, separators=(',', ':')) + ');\n'
          '/* face pieces (raised ground edges): R = the right chaining point and s = the slices [name, dx, dy, ty], all from the piece\'s\n'
          '   LEFT chaining point (its foot at the left end) in map px (ty = the slice\'s top edge = where the upper ground starts); h = face\n'
          '   height. Slice entries carry fs:1 (fieldmap.js keeps props and trees off the whole face, not only its lower half) */\n'
          'window.ISO_FACE=Object.assign(window.ISO_FACE||{},' + json.dumps(faces, separators=(',', ':')) + ');\n')
    open(R + 'maps/iso-cat.js', 'w').write(js)
    print('maps/iso-cat.js:', len(entries), 'entries')


def preview(out, codes):
    """every piece at its in-game size ×1.5 on a checkerboard: red dot = anchor (sort point), yellow = collision"""
    F = ImageFont.truetype(R + 'assets/fonts/Prompt-Medium.ttf', 15)
    names = [n for c in (codes or SHEETS) for n in SHEETS[c][2] if os.path.exists(OUT + n + '.webp')]
    K = 1.5; items = []
    for n in names:
        im = Image.open(OUT + n + '.webp').convert('RGBA'); gw, gh = size(n, im); w = round(gw * K); h = round(gh * K)
        items.append((n, im.resize((w, h), Image.LANCZOS), anchor(n, im), gw, gh))
    W = 1800; x = y = 10; rowh = 0; places = []
    for it in items:
        if x + it[1].width + 10 > W: x = 10; y += rowh + 34; rowh = 0
        places.append((x, y) + it); x += it[1].width + 16; rowh = max(rowh, it[1].height)
    Hh = y + rowh + 40
    sh = Image.new('RGB', (W, Hh)); dr = ImageDraw.Draw(sh)
    for yy in range(0, Hh, 24):
        for xx in range(0, W, 24): dr.rectangle((xx, yy, xx + 23, yy + 23), fill=(205, 196, 176) if (xx // 24 + yy // 24) % 2 else (58, 64, 74))
    for x, y, n, im, (ax, ay, ex), gw, gh in places:
        if P[n].get('sl'):   # face piece: every slice's sort point (red) + its collision circles (yellow), the chaining points (green)
            sh.paste(im, (x, y), im); src = Image.open(OUT + n + '.webp').convert('RGBA'); s0 = im.width / src.width
            sls, L, R2_ = face_slices(n, src)
            for q in sls:
                q0, r0, q1, r1 = q['box']; ww = (q1 - q0) * s0; px, py = x + q['axp'] * s0, y + q['ayp'] * s0
                for cx, cy, cr in q['cs']:
                    qx, qy, rr = px + cx * ww, py + cy * ww, cr * ww; dr.ellipse((qx - rr, qy - rr, qx + rr, qy + rr), outline=(255, 220, 40), width=1)
                dr.line((x + q0 * s0, py, x + q1 * s0, py), fill=(230, 30, 30), width=1); dr.ellipse((px - 3, py - 3, px + 3, py + 3), fill=(230, 30, 30))
            for pt in (L, R2_): qx, qy = x + pt[0] * s0, y + pt[1] * s0; dr.ellipse((qx - 5, qy - 5, qx + 5, qy + 5), fill=(40, 220, 90))
            dr.text((x, y + im.height + 2), '%s %d×%d face %.0f' % (n, gw, gh, face_h(n, src)), fill=(255, 240, 170), font=F, stroke_width=2, stroke_fill=(20, 16, 12))
            continue
        sh.paste(im, (x, y), im); px, py = x + ax * im.width, y + ay * im.height; w = gw * K
        c = ex.get('c')
        if isinstance(c, (int, float)): r = c * gw * .9 * K; dr.ellipse((px - r, py - r, px + r, py + r), outline=(255, 220, 40), width=2)
        elif isinstance(c, list): rx, ry = c[0] * w, c[1] * w; dr.ellipse((px - rx, py - ry, px + rx, py + ry), outline=(255, 220, 40), width=2)
        for cx, cy, cr in ex.get('cs') or []:
            qx, qy, rr = px + cx * w, py + cy * w, cr * w; dr.ellipse((qx - rr, qy - rr, qx + rr, qy + rr), outline=(255, 220, 40), width=2)
        dr.ellipse((px - 4, py - 4, px + 4, py + 4), fill=(230, 30, 30))
        dr.text((x, y + im.height + 2), '%s %d×%d %s' % (n, gw, gh, P[n]['t']), fill=(255, 240, 170), font=F, stroke_width=2, stroke_fill=(20, 16, 12))
    sh.save(out, quality=86); print(out, sh.size)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == 'sheet': cut_sheet(a[1], a[2])
    elif a[0] == 'recut':
        for c in (a[1:] or [c for c in SHEETS if os.path.exists(KEEP + c + '.webp')]): print('==', c); cut_sheet(c, KEEP + c + '.webp')
    elif a[0] == 'tex': cut_tex(a[1], a[2])
    elif a[0] == 'cat': cat()
    elif a[0] == 'preview': preview(a[1], a[2:])
    else: sys.exit(__doc__)
