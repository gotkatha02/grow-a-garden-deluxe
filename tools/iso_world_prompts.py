"""ChatGPT prompts for the isometric 2.5D map kits of the new world (WORLD_MAP_V1_TH.md: 10 biomes), in the look of the iso snow
kit (ISO_MAP_TH.md §8–11, the isoField map). Owner 2026-11-29 'ทำแมพใหม่ได้ไหม อาร์ทสไตล์แบบแมพหิมะที่ทำใหม่ ทำให้เนียนๆสวยๆ ขอพร้อมเจนรูป'.

  python3 tools/iso_world_prompts.py                  write ISO_WORLD_PROMPTS_TH.md (every biome)
  python3 tools/iso_world_prompts.py single 01 [S,T1,K3,…]   print the boxes of one biome as Markdown (write nothing)

One ChatGPT chat per biome: box S (look-test scene) first, then the textures T1–T5, the piece sheets K3–K8 and the dungeon
D0–D2 in the SAME chat (they say 'like the map picture earlier in this chat'). Every box is self-contained (CLAUDE.md).
Attach to box S: tools/ref/iso_style_ref.jpg (in-game shots of isoField) + tools/ref/iso_camera_guide.jpg + tools/ref/iso_kit_ref.jpg
(single snow-kit pieces at their in-game sizes, our own art; made by /home/claude/work/isow/refs.py).
Piece names (prefix per biome) are the names tools/iso_art.py will cut them into (maps/iso/<name>.webp)."""
import sys, os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'

STYLE = ('a stylized 3D game look painted by hand — solid rounded volume, soft toon shading in 2–3 tones, one warm golden light '
         'from the upper left with soft cool shadow sides, thin clean dark-brown hand-drawn outlines, matte painted textures, warm '
         'slightly retro storybook colours. Not photorealistic, not flat 2D, not pixel art.')
SEAM = ('SEAMLESS: it must tile perfectly — what leaves the right edge comes back on the left edge and what leaves the bottom comes '
        'back at the top, with no visible seam or border, and the same brightness and colour all over (no vignette, no darker corner, '
        'no sunlight gradient across the picture).')
TLOOK = ('LOOK: a hand-painted stylized game texture exactly like that map picture — soft painted shading in 2–3 tones, clean and '
         'readable, matte; not photorealistic, not blurry, not pixel art, no outlines.')
TFMT = 'FORMAT: 1024×1024 square, the texture fills it edge to edge. No text, no letters, no logo, no frame.'
BG = {'g': ('green (#00FF00)', 'green'), 'm': ('magenta (#FF00FF)', 'magenta, pink or purple')}

# ---------------------------------------------------------------------------------------------------------------------------
# data: one dict per biome. scene = [name, setting, colours, bullets…]; tex = (code, name, th, title, desc);
# kit = (code, th, bg, kind, view, foot, ban, [(name, desc)×6]); dun = dict(name, th, boss, tex(desc), walls[…], props[…], bg)
# ---------------------------------------------------------------------------------------------------------------------------
B = []

B.append(dict(id='01', th='ทุ่งหญ้า', en='Sunny Meadows', lv='1–10', px='gl', land='sunny meadow', edge='plain short meadow grass', v2=1,
  maps='1A ทุ่งหญ้าเริ่มต้น · 1B ทุ่งดอกไม้ · 1C ริมแม่น้ำ · 1D ฟาร์มร้าง · 1E เนินเขาเขียว · ดัน 1F ถ้ำใต้ดิน · บอส 1X วิหารศิลา',
  scene=['Sunny Meadows, the green land where every adventure starts, on a bright spring afternoon',
    'COLOURS: lush fresh greens with sunlit yellow-green tops and cool teal-green shadows, warm brown earth banks and paths, clear sky-blue water, '
    'small wildflowers in white, buttercup yellow, sky blue and a little orange, warm grey stone, honey-coloured wood.',
    'Upper left: the abandoned farm stands on a raised grassy terrace — the terrace\'s front edge is a low sloped bank of brown earth with '
    'roots and stones, and a worn earth ramp leads up it. On the terrace: an old wooden windmill on a little mound, a stone-and-timber '
    'farmhouse with a sagging thatched roof and a small walled yard, a stone well, a scarecrow.',
    'Along the top edge: rolling green hills rising in soft grassy steps with earthy edges and trees on top, closing the map (no bare rock wall).',
    'Middle: a wide open meadow of soft grass with patches of wildflowers — keep it clear and roomy, players fight here. A worn dirt path runs '
    'diagonally from the bottom-left corner to the top-right corner, with a branch up the ramp to the farm.',
    'Right: a wide gentle river running from the top edge to the right edge, set LOWER than the meadow in its own bed between sloped banks of '
    'brown earth and pebbles with reeds, the water sitting down in the bed. The path crosses it on a LONG, WIDE, HEAVY plank bridge like a '
    'real bridge for a crowd (never a flimsy little footbridge): about as wide as five people side by side, thick weathered grey-brown '
    'planks laid across it with their ends sticking out unevenly, a round log beam along each side and thick olive-tan rope lashed in a '
    'chunky criss-cross X over every plank, thick wooden piles standing in the water under both sides with ripples round them, two tall '
    'rope-wrapped posts at each end where the deck rests on the banks, and the bridge\'s shadow lying on the water below.',
    'Middle left, beside the path: a farm field of green crop rows edged by a low dry-stone wall with a gap for the path, round hay bales '
    'beside it.',
    'Around the edges: big leafy oaks alone and in clumps, an apple tree, a white-blossom tree, hedgerows, a ring of five old standing '
    'stones carved with spiral totem marks (no letters), beehives, a wooden signpost with blank boards.',
    'Lower right corner: the meadow steps down a low grassy terrace to a small pond sunk between soft banks, with lily pads and reeds.'],
  tex=[('T1', 'glGrass', 'หญ้าเขียว (พื้นหลัก)', 'LUSH GRASS',
        'short soft lush grass spread evenly over the whole square — sunlit yellow-green blade tips over deeper cool green, a few tiny clover '
        'leaves and a very few tiny white and yellow flowers. The tufts are the same size everywhere and nothing is big or eye-catching (it '
        'repeats many times across a big map): no rocks, no path, no hole, no big flowers.'),
       ('T2', 'glMeadow', 'ทุ่งดอกไม้ (หย่อมสลับ)', 'FLOWER MEADOW',
        'the same short grass full of small wildflowers — white daisies, buttercup yellow, sky-blue and a little orange — evenly mixed, each '
        'flower only a few pixels big, lit from the upper left. No pink, no purple, no big flower, no path. Even all over (the game blends it '
        'softly into the grass).'),
       ('T3', 'glPath', 'ทางดิน', 'DIRT PATH',
        'packed warm light-brown earth with small pebbles, a few footprints and a few short grass blades poking through, each pebble lit from '
        'the upper left with a cool shadow on its lower right. Even all over, because the game cuts it into the shape of each path and blends '
        'its edges softly into the grass: no grass edge, no stones in a line, no straight line across it.'),
       ('T4', 'glWater', 'น้ำแม่น้ำตื้น', 'SHALLOW RIVER WATER',
        'clear shallow water in light sky blue with a little turquoise, smooth round pebbles of the riverbed showing through, gentle ripples, '
        'a few white sun glints and short soft foam streaks. Even all over, because the game cuts it into the shape of each river and pond and '
        'draws the banks itself: no bank, no grass, no rocks sticking out, no reflections of anything.'),
       ('T5', 'glFarm', 'ดินไร่ร้าง', 'OVERGROWN FARM SOIL',
        'dark brown tilled soil in low soft furrows running diagonally from the lower left to the upper right at 45 degrees, with weeds, small '
        'green sprouts and a few dry straw stalks in the furrows. Even all over: no fence, no edge, nothing big.')],
  kit=[('K3', 'ต้นไม้ 6 ต้น', 'm', 'trees', ': we look a little down onto the leafy crowns', 'tree', 'the leaves are green, the blossom white', [
        ('glOakL', 'a big leafy oak with a broad round crown of bright green leaves in soft clumps, a thick trunk with a few roots'),
        ('glTreeM', 'a medium leafy tree with a smaller round crown'),
        ('glApple', 'an apple tree with a round crown and small red apples'),
        ('glTreeClump', 'a clump of three leafy trees growing together, one tall and two smaller'),
        ('glBlossom', 'a fruit tree covered in a cloud of white blossom with a few green leaves'),
        ('glPoplar', 'a tall slim poplar tree with an upright narrow crown')]),
       # 2026-11-29 19:44 (owner 'ของชุดแบบนี้ทำให้ลอย ให้เจนใหม่'): the first sheet gave every landmark its own round island of turf
       # with an earth side and an outline (my 'patch' wording asked for it) → it read as a sticker. Version 3 = NO ground at all ('bare').
       ('K4', 'สถานที่เด่นของทุ่ง 6 ชิ้น ฉบับไม่มีฐาน', 'm', 'landmarks', ': buildings show two walls and the roof', 'bare',
        'the wood is honey brown, the thatch straw gold', [
        ('glMill', 'an old wooden windmill with torn cloth sails on a round stone base, a wooden door in the base on the left wall'),
        ('glFarmhouse', 'a small abandoned farmhouse seen from its front corner — stone and timber walls, a wooden door on the left wall, a '
         'shuttered window on the right wall, a sagging straw-thatch roof with a hole; a low dry-stone wall round a tiny front yard (the '
         'yard\'s ground is NOT drawn), a wooden bench and an old cart wheel leaning on the wall'),
        ('glHayBarn', 'an open hay barn — a thatched roof on four thick wooden posts, round hay bales stacked under it'),
        ('glStones', 'a ring of five weathered standing stones carved with spiral totem marks (no letters), one stone leaning, nothing drawn '
         'on the ground between them'),
        ('glShrine', 'a small roadside shrine — a little stone house-shaped niche with a carved owl totem inside, two flat stone steps and a '
         'clay offering bowl at its foot'),
        ('glHives', 'three round straw beehives on low wooden stands')]),
       ('K5', 'พื้นที่เป็นผืน (บ่อ ไร่ ดอกไม้ ทางเกวียน) 6 ชิ้น', 'm', 'pieces of ground', ': we look down onto each one like a patch cut out of '
        'the map — it lies FLAT on the ground and is part of the land itself; water always sits lower than the grass, in its own bed between '
        'sloped banks of brown earth and pebbles', 'chunk', 'the grass is green, the water sky blue', [
        ('glFlowers', 'a big patch of wildflowers growing thick in the grass — white daisies, buttercup yellow, sky-blue and a little orange '
         'flowers in soft drifts, a few taller ones in the middle'),
        ('glRuts', 'an old cart track: two worn wheel ruts of brown earth with small puddles of rainwater, grass growing on the strip between '
         'them, running diagonally from the lower left to the upper right and fading out softly at both ends'),
        ('glPond', 'a small round pond sunk into the meadow between soft sloped banks of earth and grass, reeds on one side, a few lily pads '
         'with a white flower, two flat stones at the edge'),
        ('glField', 'a farm field: rows of green crops in brown soil running diagonally from the lower left to the upper right, edged on two '
         'sides by a low dry-stone wall with a gap'),
        ('glGarden', 'a vegetable patch of cabbages and orange pumpkins in dark soil with a small wooden fence corner'),
        ('glSpring', 'a little spring bubbling out between mossy rocks into a short stream in a shallow bed, the stream\'s far end fading out '
         'softly')]),
       # 2026-11-29 19:44 version 3: the first K6 drew raised grass islands (a grass top + a grass skirt + an outline) → they floated.
       # Now ONLY the front face of the raised land is drawn: the grass above and below it is the map's own ground, so the ledge melts in
       # (like the cliff faces of Ragnarok maps). Straight pieces share one face height and are cut straight at both ends to chain.
       ('K6', 'ขอบเนิน (เฉพาะหน้าผาดิน) 6 ชิ้น', 'm', 'pieces of the edge of raised ground', ': the land has gentle height like a real place — '
        'we see only the FRONT FACE of each raised edge', 'face', 'the grass fringe is green, the earth warm brown', [
        ('glLedgeA', 'a straight piece of the face running from the lower left to the upper right: a bank of brown earth with roots and a few '
         'stones, about as high as a person\'s chest, three times as long as it is high'),
        ('glLedgeB', 'the same straight face running from the upper left to the lower right'),
        ('glLedgeC', 'the front corner: the face running down from the upper left turns and runs up to the upper right, the corner pointing '
         'toward us'),
        ('glLedgeIn', 'the inner corner: the face running up from the lower left turns back and runs down to the lower right, the corner at '
         'the back like a notch'),
        ('glLedgeRamp', 'a straight face running from the lower left to the upper right with stone steps cut into its middle, going up through '
         'it'),
        ('glLedgeCave', 'a straight face running from the upper left to the lower right with a dark arched cave mouth in its middle, wide '
         'enough for two people side by side, mossy stones round the opening, a thin trickle of water coming out')]),
       ('K6b', 'ขอบเนิน ปลายลาด น้ำตก หินโผล่ 6 ชิ้น', 'm', 'pieces of the edge of raised ground', ': the land has gentle height like a real '
        'place — we see only the FRONT FACE of each raised edge', 'face', 'the grass fringe is green, the earth warm brown', [
        ('glLedgeA0', 'the LEFT end of the face running to the upper right: it starts at nothing on the ground at its left end and rises to '
         'full height at its right end'),
        ('glLedgeA1', 'the RIGHT end of the face running to the upper right: full height at its left end, sinking to nothing at its right end'),
        ('glLedgeB0', 'the LEFT end of the face running to the lower right: it starts at nothing at its left end and rises to full height at '
         'its right end'),
        ('glLedgeB1', 'the RIGHT end of the face running to the lower right: full height at its left end, sinking to nothing at its right end'),
        ('glLedgeFalls', 'a straight face running from the upper left to the lower right with a small waterfall pouring over its middle into a '
         'little splash pool at its foot (the water stops at the foot of the face)'),
        ('glOutcrop', 'not a face: grey rock slabs breaking up out of the ground — flat-topped, cracked, much wider than tall, a little moss '
         'in the cracks — drawn alone with no ground and no grass under them')]),
       ('K7', 'พุ่มไม้ ดอกไม้ 6 ชิ้น', 'm', 'small plants', ': we look a little down onto them', 'grass', 'the flowers are white, yellow, sky blue or orange', [
        ('glBush', 'a round low leafy green bush'),
        ('glBushFlower', 'a round bush with small yellow flowers'),
        ('glHedge', 'a short hedgerow of three round bushes in a row running from the lower left to the upper right'),
        ('glWheat', 'a tuft of wild wheat with golden heads'),
        ('glWildflower', 'a small cluster of white daisies, buttercup-yellow and sky-blue wildflowers'),
        ('glReeds', 'a clump of cattail reeds for a river bank')]),
       ('K8', 'ของในไร่ 6 ชิ้น', 'm', 'farm objects', '', 'grass', 'the wood is honey brown, the hay gold', [
        ('glScarecrow', 'a scarecrow on a post in a ragged straw hat and a patched shirt'),
        ('glWell', 'an old round stone well with a small wooden roof and a bucket on a rope'),
        ('glSign', 'a wooden signpost with two blank arrow-shaped boards (nothing written on them)'),
        ('glHay', 'a stack of three round golden hay bales'),
        ('glFenceA', 'a wooden rail fence of four posts and two rails, running from the lower left to the upper right, a few weeds at its posts'),
        ('glFenceB', 'the same fence running from the upper left to the lower right')]),
       # 2026-11-29 19:30 extra sheets asked after the biome-01 maps were built (owner 'ให้เจนรูปอะไรเพิ่มเติมได้ไหม'):
       # things that make the river / ponds and the cave feel lived in; every map of the biome already works without them
       ('K11', 'ของริมน้ำ 6 ชิ้น', 'm', 'waterside pieces', ': we look down onto them, the water around them is NOT drawn', 'none',
        'the wood is honey brown, the stones grey, the reeds green', [
        ('glJetty', 'a short wooden jetty on round posts, its planks running from the lower left to the upper right, a coil of rope and a '
         'small lantern post at its far end — drawn with its posts going down to where the water line would be, cut flat there'),
        ('glRowboat', 'a small wooden rowboat pulled up on a pebbly bank, two oars lying in it'),
        ('glRiverRocks', 'a cluster of three mossy grey boulders that stand in shallow water — cut flat at the water line, a thin ring of '
         'white foam drawn round their foot'),
        ('glWillow', 'a big weeping willow tree, its long hanging branches falling almost to the ground, a thick twisted trunk'),
        ('glFishing', 'a fisherman\'s spot: a wooden stool, a wicker basket and a fishing rod leaning on a forked stick'),
        ('glCattails', 'a big clump of cattail reeds and water irises standing in shallow water — cut flat at the water line')]),
       ('K12', 'ของเพิ่มในถ้ำ 6 ชิ้น', 'm', 'cave pieces', ': we see the top of each piece and its two front faces', 'rubble',
        'the moss is green, the crystals sky blue, the fire warm orange', [
        ('glDCornerIn', 'the inside corner of the cave wall, where a wall running from the lower left to the upper right meets one running '
         'from the upper left to the lower right — rough grey-brown rock with a little moss, about four times a person\'s height'),
        ('glDCornerOut', 'the outside corner of the same cave wall, sticking out towards us'),
        ('glDBrazier', 'a standing iron brazier on three legs with a warm orange fire burning in its bowl'),
        ('glDTorch', 'a wooden post with a burning torch tied to its top'),
        ('glDArch', 'a carved stone archway — two square pillars and a lintel, old and cracked, wide enough for three people, the space '
         'through it empty'),
        ('glDRoots', 'thick old tree roots hanging down from above and twisting into the floor like a pillar')])],
  dun=dict(name='the Underground Cave under the meadow (dungeon 1F) and the Stone Temple boss room (1X)', bg='m',
    ban='the moss is green, the crystals sky blue',
    tex=('CAVE FLOOR', 'damp grey-brown rock floor of flat cracked slabs with gravel between them, a few small shallow puddles and a few tiny '
         'pale mushrooms, each stone lit from the upper left with a cool shadow on its lower right. Even all over: no wall, no edge, no big rock.'),
    walls=[('glDWallW', 'a wide section of cave wall — rough grey-brown rock columns with a little moss, about four times a person\'s height, '
            'showing its top and two front faces, with roots hanging over its top'),
           ('glDWallN', 'a narrow section of the same cave wall'),
           ('glDPillar', 'a free-standing rock pillar from floor to ceiling height, as tall as the walls'),
           ('glDRubble', 'a LOW edge of broken rocks and rubble only knee-high, wide, for the front edge of a cave room (it must never hide a '
            'person standing behind it)'),
           ('glDStairs', 'rough stone stairs going down into a dark arched opening in a rock wall'),
           ('glDTempleWall', 'a wide section of an ancient temple wall of big carved grey stone blocks with a carved totem frieze (no letters), '
            'moss in the joints, about four times a person\'s height')],
    props=[('glDStalag', 'a cluster of stalagmites rising from the floor'),
           ('glDCrystal', 'a cluster of glowing sky-blue crystals growing from the floor'),
           ('glDPool', 'a small underground pool lying flat — dark blue water ringed by flat stones'),
           ('glDShrooms', 'a cluster of big glowing pale-blue mushrooms'),
           ('glDAltar', 'THE BOSS ROOM CENTREPIECE: an ancient stone altar on a round stepped stone dais, with a tall carved totem pillar '
            'behind it and two stone braziers with calm flames'),
           ('glDStatue', 'a broken stone statue of a guardian bear, one arm fallen beside it')])))

B.append(dict(id='02', th='ป่าใหญ่', en='Greatwood Forest', lv='11–20', px='fo', land='great forest', edge='soft mossy forest grass', v2=1,
  ref=dict(files='`iso_meadow_ref.jpg` · `iso_camera_guide.jpg` · `iso_kit_ref.jpg`',
           p13='picture 1 is a real screenshot of my sunny meadow map (a river sunk in its bed and a long plank bridge), picture 3 shows '
               'single pieces from my snowy map at their real sizes',
           other='the meadow and the snowy map', never='their open meadow, farm, windmill, snow, pines or Viking buildings'),
  maps='2A ชายป่า · 2B ป่าโอ๊ก · 2C ป่าเห็ด · 2D น้ำตกกลางป่า · 2E ป่าลึก · ดัน 2F ถ้ำสัตว์อสูร · บอส 2X รังราชาแห่งป่า',
  # 2026-11-29 19:47 (owner 'ขอพร้อมทำไบโอมใหม่ดีกว่า ใบโอมต่อไปจากทุ่งหญ้า'): written straight in version 3 like biome 01 —
  # landmarks + giant mushrooms 'bare', ground pieces 'chunk', height = face-only ledges, the long heavy plank bridge in the scene
  # (the bridge kit BR1 / BR2 is shared), no rope-and-plank footbridge piece.
  scene=['Greatwood Forest, a deep old forest of huge oaks and giant mushrooms, on a golden afternoon with soft sunbeams between the trees',
    'COLOURS: rich forest greens with sunlit yellow-green tops and cool deep teal shadows, soft mossy green, warm brown bark, dark brown earth '
    'banks laced with roots, autumn-orange fallen leaves on the trails, giant mushrooms in red, orange, cream and brown, clear blue-teal '
    'stream water.',
    'Upper left: a raised forest terrace — its front edge is a sloped bank of dark brown earth laced with thick tree roots and mossy stones, '
    'ferns hanging over its top, and a worn ramp of roots and flat stones leads up it. On the terrace the forest grows thick: huge old oaks '
    'packed together, a hollow tree as big as a house with a dark opening in its trunk.',
    'Along the top edge: the land rises in one more mossy step; a waterfall pours over the edge of that bank into a pool sunk at its foot, '
    'and from the pool a stream winds down toward the lower right, set LOWER than the forest floor in its own bed between sloped banks of '
    'dark earth, moss and pebbles, with ferns and blue water irises along it.',
    'Middle: a sunny open glade of short grass and moss with drifts of fallen leaves — keep it clear and roomy, players fight here. A forest '
    'trail of dark packed earth runs diagonally from the bottom-left corner to the top-right corner, with a branch to the woodcutter\'s camp.',
    'Right: the trail crosses the stream on a LONG, WIDE, HEAVY plank bridge like a real bridge for a crowd (never a flimsy little '
    'footbridge): about as wide as five people side by side, thick weathered grey-brown planks laid across it with their ends sticking out '
    'unevenly, a round log beam along each side and thick olive-tan rope lashed in a chunky criss-cross X over every plank, thick wooden '
    'piles standing in the water under both sides with ripples round them, two tall rope-wrapped posts at each end where the deck rests on '
    'the banks, and the bridge\'s shadow lying on the water below. Beyond the stream: a grove of giant mushrooms — a red-capped one with '
    'white spots taller than a person, a cluster of brown ones, a wide flat cream one — and a fairy ring of small orange mushrooms in the moss.',
    'Middle left, beside the trail: a woodcutter\'s camp in a small clearing — a log hut with a mossy shingle roof and a stone chimney, a '
    'neat pile of cut logs, a chopping stump with an axe in it, a carved wooden totem post with a bear face and an owl face (no letters).',
    'Around the edges: huge oaks alone and in clumps, a fallen giant trunk lying in the ferns, round bushes, berry bushes, mossy boulders '
    'half sunk in the ground.',
    'Lower right corner: the stream leaves the map between mossy rocks standing in the water. Lower left: the trail comes in between oaks.'],
  tex=[('T1', 'foFloor', 'พื้นป่ามอส (พื้นหลัก)', 'FOREST FLOOR',
        'soft short grass mixed evenly with moss, a few small fallen leaves and tiny twigs, sunlit yellow-green tops over deep cool green. '
        'Nothing big or eye-catching (it repeats many times across a big map): no rocks, no path, no roots, no flowers.'),
       ('T2', 'foLeaves', 'ใบไม้ร่วง (หย่อมสลับ)', 'FALLEN LEAVES',
        'a carpet of fallen leaves in autumn orange, rust, gold and brown with a few small twigs and acorns, a little moss showing between '
        'them, each leaf lit from the upper left. Even all over (the game blends it softly into the forest floor): no path, no big branch.'),
       ('T3', 'foTrail', 'ทางเดินในป่า', 'FOREST TRAIL',
        'packed dark-brown earth with a few thin roots crossing it, small pebbles, footprints and a few fallen leaves. Even all over, because '
        'the game cuts it into the shape of each trail and blends its edges softly: no grass edge, no straight line across it.'),
       ('T4', 'foStream', 'น้ำลำธาร', 'FOREST STREAM WATER',
        'clear stream water in deep blue-teal with mossy pebbles showing through on the bottom, gentle ripples, a few sun glints, a few floating '
        'leaves. Even all over, because the game cuts it into the shape of each stream and draws the banks itself: no bank, no rocks sticking out.'),
       ('T5', 'foMossStone', 'หินปูมอส', 'MOSSY STONE GROUND',
        'flat old stone slabs half covered in thick soft moss, small ferns in the cracks, a few roots. Even all over: no edge, no big boulder.')],
  kit=[('K3', 'ต้นไม้ 6 ต้น', 'm', 'trees', ': we look a little down onto the leafy crowns', 'tree', 'the leaves are green', [
        ('foOakXL', 'a huge old oak with a wide heavy crown of deep green leaves, a thick gnarled trunk and big roots spreading at its foot'),
        ('foOakL', 'a tall forest oak with a round crown'),
        ('foTreeM', 'a medium leafy tree with a smaller round crown'),
        ('foTreeClump', 'a clump of three forest trees growing together, one tall and two smaller'),
        ('foBeech', 'a tall smooth grey-barked beech tree with a crown of bright golden-green leaves'),
        ('foFir', 'a tall dark-green fir tree')]),
       ('K4', 'สถานที่เด่นของป่า 6 ชิ้น (ไม่มีฐาน)', 'm', 'landmarks', ': buildings show two walls and the roof', 'bare',
        'the moss is green, the wood warm brown', [
        ('foHut', 'a small woodcutter\'s log hut seen from its front corner — a wooden door on the left wall, a small shuttered window on the '
         'right wall, a mossy wooden-shingle roof, a stone chimney, a log bench against the right wall'),
        ('foHollowXL', 'a giant hollow old tree trunk as wide as a house, broken off above head height, a dark arched opening big enough to walk '
         'into in its lower-left side, huge roots spreading at its foot, ferns and moss on its broken top'),
        ('foRootArch', 'an arch made by the roots of a giant tree, big enough for three people to walk under side by side, both ends growing '
         'down into the ground, the space under it empty'),
        ('foGiantLog', 'a fallen giant tree trunk lying from the lower left to the upper right, mossy, with big orange shelf fungus, its broken '
         'end showing pale wood, big enough to walk around'),
        ('foTotem', 'a tall carved wooden totem post with a bear face below and an owl face above (no letters), a few feathers tied on, three '
         'stones at its foot'),
        ('foSpirit', 'a small forest spirit shrine — a little wooden spirit house with a mossy roof on a thick post, two flat stone steps and a '
         'clay offering bowl at its foot')]),
       ('K4b', 'เห็ดยักษ์ 6 ชิ้น (ไม่มีฐาน)', 'm', 'giant mushrooms', ': we look a little down onto the caps', 'bare',
        'the caps are red, orange, cream, brown or glowing sky blue', [
        ('foShroomRed', 'a giant red-capped mushroom with white spots, taller than a person, a thick cream stem with a skirt'),
        ('foShroomBrown', 'a cluster of three giant brown mushrooms of different heights'),
        ('foShroomFlat', 'a giant pale cream mushroom with a wide flat cap a person could stand under'),
        ('foShroomOrange', 'a cluster of tall orange trumpet-shaped mushrooms'),
        ('foShroomGlow', 'a cluster of small mushrooms with softly glowing sky-blue caps'),
        ('foShelfLog', 'a short mossy log with big orange shelf fungus growing along it')]),
       ('K5', 'พื้นที่เป็นผืน (บ่อ ลำธาร วงเห็ด ใบไม้) 6 ชิ้น', 'm', 'pieces of ground', ': we look down onto each one like a patch cut out of '
        'the map — it lies FLAT on the ground and is part of the land itself; water always sits lower than the forest floor, in its own bed '
        'between sloped banks of dark earth, moss and pebbles', 'chunk', 'the moss is green, the water blue-teal', [
        ('foPool', 'a small round forest pool sunk between soft sloped banks of dark earth and moss, ferns on one side, a few floating leaves, '
         'one mossy rock at the edge'),
        ('foFairyRing', 'a fairy ring: a circle of small orange mushrooms growing in the moss, the grass inside the ring a little greener'),
        ('foFerns', 'a big patch of ferns and moss growing thick and low over the ground'),
        ('foLeafGlade', 'a soft drift of fallen autumn leaves in orange, rust and gold with acorns and small twigs'),
        ('foBrook', 'a short brook sunk in a shallow bed between mossy banks with pebbles, running diagonally from the lower left to the upper '
         'right, both ends fading out softly'),
        ('foClearing', 'a small trampled clearing of bare earth and leaves with a stone fire ring of burnt logs (no flames) and a log seat')]),
       ('K6', 'ขอบเนินป่า (เฉพาะหน้าผาดินมีราก) 6 ชิ้น', 'm', 'pieces of the edge of raised forest ground', ': the land has gentle height like '
        'a real place — we see only the FRONT FACE of each raised edge', 'face', 'the moss and ferns are green, the earth dark brown', [
        ('foLedgeA', 'a straight piece of the face running from the lower left to the upper right: a bank of dark brown earth laced with thick '
         'tree roots and a few mossy stones, ferns hanging over its top, about as high as a person\'s chest, three times as long as it is high'),
        ('foLedgeB', 'the same straight face running from the upper left to the lower right'),
        ('foLedgeC', 'the front corner: the face running down from the upper left turns and runs up to the upper right, the corner pointing '
         'toward us'),
        ('foLedgeIn', 'the inner corner: the face running up from the lower left turns back and runs down to the lower right, the corner at '
         'the back like a notch'),
        ('foLedgeRamp', 'a straight face running from the lower left to the upper right with rough steps of flat stones and thick roots going '
         'up through its middle'),
        ('foLedgeCave', 'a straight face running from the upper left to the lower right with a dark arched beast-cave mouth in its middle, '
         'wide enough for two people side by side, roots hanging over the opening, deep claw marks in the earth beside it, a few bones at '
         'its foot')]),
       ('K6b', 'ขอบเนินป่า ปลายลาด น้ำตก หินโผล่ 6 ชิ้น', 'm', 'pieces of the edge of raised forest ground', ': the land has gentle height like '
        'a real place — we see only the FRONT FACE of each raised edge', 'face', 'the moss and ferns are green, the earth dark brown', [
        ('foLedgeA0', 'the LEFT end of the face running to the upper right: it starts at nothing on the ground at its left end and rises to '
         'full height at its right end'),
        ('foLedgeA1', 'the RIGHT end of the face running to the upper right: full height at its left end, sinking to nothing at its right end'),
        ('foLedgeB0', 'the LEFT end of the face running to the lower right: it starts at nothing at its left end and rises to full height at '
         'its right end'),
        ('foLedgeB1', 'the RIGHT end of the face running to the lower right: full height at its left end, sinking to nothing at its right end'),
        ('foLedgeFalls', 'a straight face running from the upper left to the lower right with a small waterfall pouring over its middle into a '
         'little splash pool at its foot (the water stops at the foot of the face)'),
        ('foOutcrop', 'not a face: old grey rock slabs breaking up out of the ground, thickly covered in moss and small ferns — flat-topped, '
         'cracked, much wider than tall — drawn alone with no ground and no grass under them')]),
       ('K7', 'พุ่มไม้ เฟิร์น ดอกไม้ 6 ชิ้น', 'm', 'small plants', ': we look a little down onto them', 'moss',
        'the flowers are blue, white or yellow', [
        ('foFern', 'a big clump of green ferns'),
        ('foBush', 'a round low leafy bush'),
        ('foBerryBush', 'a bush with clusters of bright red berries'),
        ('foGrass', 'a tuft of tall forest grass with tiny white flowers'),
        ('foBluebell', 'a small cluster of blue bellflowers'),
        ('foYellowFlower', 'a small cluster of little yellow forest flowers')]),
       ('K8', 'ของเล็กในป่า 6 ชิ้น', 'm', 'small objects', '', 'moss', 'the moss is green', [
        ('foLogPile', 'a neat pile of cut logs, the cut ends pale'),
        ('foChop', 'a chopping stump with an axe stuck in it and wood chips around it'),
        ('foLog', 'a fallen mossy log running from the lower left to the upper right'),
        ('foStump', 'a mossy tree stump with small mushrooms on it'),
        ('foMossRocks', 'a few low mossy boulders close together'),
        ('foBones', 'a small scatter of animal bones and a broken antler')]),
       ('K11', 'ของริมลำธาร 6 ชิ้น', 'm', 'waterside pieces', ': we look down onto them, the water around them is NOT drawn', 'none',
        'the moss is green, the irises blue, the stones grey', [
        ('foFallsBig', 'a big waterfall: a high mossy rock face about twice a person\'s height running from the upper left to the lower right, '
         'water pouring over its middle in two white ribbons with ferns and roots round it — the water stops at the foot of the face, no pool '
         'drawn, no grass on top'),
        ('foRiverRocks', 'a cluster of three mossy boulders that stand in shallow water — cut flat at the water line, a thin ring of white foam '
         'drawn round their foot'),
        ('foIrises', 'a big clump of blue water irises and reeds standing in shallow water — cut flat at the water line'),
        ('foAlder', 'an alder tree leaning out over the water, its twisted roots reaching down to where the water line would be'),
        ('foDriftLog', 'a mossy drift log lying half in the water — cut flat at the water line, a little foam round it'),
        ('foFishTrap', 'a woven wicker fish trap tied between two wooden stakes standing in the water — cut flat at the water line')]),
       ('K12', 'ของเพิ่มในถ้ำสัตว์อสูร 6 ชิ้น', 'm', 'cave pieces', ': we see the top of each piece and its two front faces', 'rubble',
        'the moss is green, the mushrooms sky blue, the fire warm orange', [
        ('foDCornerIn', 'the inside corner of the cave wall, where a wall running from the lower left to the upper right meets one running '
         'from the upper left to the lower right — rough earth and rock with thick roots hanging down, about four times a person\'s height'),
        ('foDCornerOut', 'the outside corner of the same cave wall, sticking out towards us'),
        ('foDTorch', 'a hunter\'s torch: a bundle of sticks bound to a post, a warm orange fire burning at its top'),
        ('foDRootArch', 'an archway of thick twisted roots, wide enough for three people, the space through it empty'),
        ('foDEggs', 'a clutch of three big speckled beast eggs in a small heap of straw'),
        ('foDMound', 'a tall lumpy pillar of packed earth and stones with a few roots, about twice a person\'s height')])],
  dun=dict(name='the Beast Cave under the forest (dungeon 2F) and the Forest King\'s Nest boss room (2X)', bg='m',
    ban='the moss is green',
    tex=('BEAST CAVE FLOOR', 'packed brown earth with thin roots, scattered straw and dry leaves, deep claw scratches and a few small pebbles. '
         'Even all over: no wall, no edge, nothing big.'),
    walls=[('foDWallW', 'a wide section of cave wall — rough earth-and-rock wall with thick tree roots hanging down its face, about four times '
            'a person\'s height, showing its top and two front faces'),
           ('foDWallN', 'a narrow section of the same cave wall'),
           ('foDRootPillar', 'a thick pillar of twisted tree roots from floor to ceiling height'),
           ('foDRubble', 'a LOW edge of earth, roots and rocks only knee-high, wide, for the front edge of a cave room (it must never hide a '
            'person standing behind it)'),
           ('foDTunnel', 'a dark tunnel opening framed by roots in a rock wall'),
           ('foDClawRock', 'a big boulder with deep claw scratches across it')],
    props=[('foDBones', 'a pile of bones and skulls of forest animals'),
           ('foDNest', 'THE BOSS ROOM CENTREPIECE: a giant beast nest of woven branches, straw and leaves, as wide as a house, with a few huge '
            'feathers and bones in it'),
           ('foDShrooms', 'a cluster of big glowing sky-blue mushrooms'),
           ('foDSkull', 'the huge skull of a horned beast lying on the floor'),
           ('foDRoots', 'a tangle of thick roots coming out of the floor'),
           ('foDStraw', 'a heap of straw and leaves with a few eggshells')])))

B.append(dict(id='03', th='ป่าโบราณ', en='Elderroot Wilds', lv='21–30', px='an', land='ancient forest', edge='thick soft ancient moss', gtex='moss', v2=1,
  ref=dict(files='`iso_meadow_ref.jpg` · `iso_camera_guide.jpg` · `iso_kit_ref.jpg`',
           p13='picture 1 is a real screenshot of my sunny meadow map (a river sunk in its bed and a long plank bridge), picture 3 shows '
               'single pieces from my snowy map at their real sizes',
           other='the meadow and the snowy map', never='their open meadow, farm, windmill, snow, pines or Viking buildings'),
  maps='3A ป่าต้นไม้ยักษ์ · 3B ทางเดินรากไม้ · 3C ป่าเรืองแสง · 3D ซากหมู่บ้าน · 3E ซากวิหาร · ดัน 3F เขาวงกตรากไม้ · บอส 3X วิหารพฤกษา',
  # 2026-11-29 20:35 (owner 'ขอพร้อมทำแมพไบโอมต่อไป ต่อจสกป่า'): the draft rewritten in version 3 like biomes 01 / 02 — temple
  # ruins, giant-tree pieces and the ruined village 'bare', ground pieces 'chunk', height = face-only ledges that are the ancient
  # forest's own terrace walls (mossy fitted stone + giant roots), the long heavy plank bridge in the scene (shared bridge kit) with
  # the piers of a collapsed stone bridge beside it, waterside pieces and root-maze extras. Kept apart from biome 02: no oaks, no
  # giant red mushrooms, no woodcutter; colossal trees, ruins of an old totem people, soft pale-cyan glow, bronze leaves.
  scene=['Elderroot Wilds, an ancient forest of colossal trees, mossy temple ruins and softly glowing flowers, in the cool green light of '
    'late afternoon with a few golden sunbeams falling between the giant trunks',
    'COLOURS: deep mossy greens with sunlit yellow-green tops and cool teal shadows, soft grey-green old stone, dark brown bark and roots, '
    'bronze and gold fallen leaves on the road, small softly glowing pale-cyan flowers, fruit and fungi, still deep-teal water that glows '
    'faintly cyan.',
    'Upper right: a raised temple terrace — its front edge is an old retaining wall of big mossy fitted stone blocks, partly broken, with '
    'giant tree roots pouring over it and dark earth showing where blocks have fallen out; worn ancient stone stairs with roots lying across '
    'the steps lead up it. On the terrace stand the ruins of a small forest temple: stone steps up to a dark doorway between two pillars '
    'carved with stacked animal faces (bear, owl, stag; no letters), a broken stepped stone roof with a giant tree\'s roots spilling over '
    'it; beside it the huge toppled stone head of an owl statue lies on its side and a weathered stag statue stands on its plinth.',
    'Along the top edge: the forest floor rises in one more step of old terrace wall; water pours out of a carved stone bear-head spout in '
    'that wall into a round pool sunk at its foot that glows faintly cyan, and from the pool a slow stream of deep-teal water winds down to '
    'the lower right, set LOWER than the forest floor in its own bed between sloped banks of dark earth, moss and roots, with glowing '
    'pale-cyan bell flowers and reeds along it.',
    'Middle: a soft open glade of thick moss with drifts of fallen bronze leaves — keep it clear and roomy, players fight here. An old road '
    'of broken mossy flagstones runs diagonally from the bottom-left corner to the top-right corner: it passes under a giant arch made by '
    'the roots of an enormous tree (both ends of the arch grow down into the ground), crosses the stream and climbs the stairs to the temple.',
    'Right: the road crosses the stream on a LONG, WIDE, HEAVY plank bridge like a real bridge for a crowd (never a flimsy little '
    'footbridge): about as wide as five people side by side, thick weathered grey-brown planks laid across it with their ends sticking out '
    'unevenly, a round log beam along each side and thick olive-tan rope lashed in a chunky criss-cross X over every plank, thick wooden '
    'piles standing in the water under both sides with ripples round them, two tall rope-wrapped posts at each end where the deck rests on '
    'the banks, and the bridge\'s shadow lying on the water below. Right beside it, two broken piers of a collapsed ancient stone bridge '
    'still stand in the water, mossy.',
    'Middle left, beside the road: the ruins of an old village — a stone cottage with a collapsed roof and a young tree growing up through '
    'it, a wooden hut on stilts with a broken ladder, a broken round well overgrown with roots, a small mossy altar with a carved stag '
    'totem stone (no letters), low broken dry-stone walls.',
    'Lower right, beyond the stream: a glowing grove — trees hung with small pale-cyan glowing fruit like lanterns, giant bell flowers '
    'taller than a person glowing softly, giant ferns.',
    'Around the edges: colossal ancient trees with trunks as wide as houses and huge buttress roots, trees hung with long grey-green moss, '
    'a tree with bronze leaves, a fallen giant trunk lying in the ferns, a tangle of huge roots arching out of the ground, mossy stone '
    'lanterns along the road. The map is closed by giant trees and rising terrace walls, never by a bare rock wall.',
    'Lower right corner: the stream leaves the map over flat mossy stepping stones between reeds. Lower left: the road comes in between two '
    'giant trees.'],
  tex=[('T1', 'anMoss', 'มอสหนา (พื้นหลัก)', 'ANCIENT MOSS',
        'a thick soft carpet of moss in deep greens with small ferns sprouting and a few tiny pale-cyan spores, lit from the upper left. '
        'Nothing big or eye-catching (it repeats many times across a big map): no roots, no rocks, no path, no flowers.'),
       ('T2', 'anRoots', 'พื้นรากไม้ (หย่อมสลับ)', 'ROOT-COVERED GROUND',
        'dark soil covered in many short twisting roots evenly everywhere, moss between them, a few fallen leaves. Even all over (the game '
        'blends it softly into the moss): no single big root, no straight line across it.'),
       ('T3', 'anRoad', 'ถนนหินโบราณ', 'OLD STONE ROAD',
        'broken old flagstones of an ancient road, moss filling the joints, small ferns in the cracks, a few bronze leaves, each slab lit from '
        'the upper left. Even all over, because the game cuts it into the shape of each road and blends its edges softly: no edge, no border '
        'stones.'),
       ('T4', 'anWater', 'น้ำเรืองแสง (ลำธาร สระ)', 'GLOWING TEAL WATER',
        'still deep-teal water with a soft pale-cyan glow in patches, gentle ripples, a few floating white petals and a few tiny sparkles. Even '
        'all over, because the game cuts it into the shape of each stream and pool and draws the banks itself: no bank, no rocks sticking out, '
        'no reflections of anything.'),
       ('T5', 'anGold', 'ใบไม้สีบรอนซ์', 'BRONZE FALLEN LEAVES',
        'a carpet of fallen leaves in bronze, gold and rust with acorns and a little moss between them, each leaf lit from the upper left. '
        'Even all over: no path, no big branch.')],
  kit=[('K3', 'ต้นไม้โบราณ 6 ต้น', 'm', 'trees', ': we look a little down onto the crowns', 'tree',
        'the leaves are green or bronze, the glow pale cyan', [
        ('anGiant', 'a COLOSSAL ancient tree with a trunk as wide as a house and huge buttress roots spreading over the ground, its wide crown '
         'kept flat so the whole tree fits in the cell'),
        ('anTreeL', 'a tall ancient tree with a thick gnarled trunk and a high dark-green crown'),
        ('anMossTree', 'an old tree draped with long hanging grey-green moss'),
        ('anGlowTree', 'a tree hung with small pale-cyan glowing fruit like little lanterns'),
        ('anTreeClump', 'two ancient trees growing together, their roots and trunks twisted into each other'),
        ('anBronzeTree', 'an ancient tree with a crown of bronze and gold autumn leaves')]),
       ('K4', 'ซากวิหารโบราณ 6 ชิ้น (ไม่มีฐาน)', 'm', 'ancient ruins', ': buildings show two walls and the roof', 'bare',
        'the moss is green, the stone grey-green', [
        ('anTemple', 'the ruined front of a small ancient forest temple seen from its front corner — stone steps up to a dark doorway in the '
         'left wall between two pillars carved with stacked animal faces (bear, owl, stag; no letters), a broken stepped stone roof, a giant '
         'tree\'s roots spilling over the roof and down the right wall'),
        ('anPillar', 'a tall broken stone pillar carved with stacked animal faces like a totem pole — a bear at the bottom, an owl in the middle, '
         'a wolf at the top — its top broken off, moss and climbing roots on it'),
        ('anColonnade', 'a row of three broken stone pillars of different heights standing in a line from the lower left to the upper right, '
         'two of them still joined by a cracked stone beam on top'),
        ('anArch', 'an old stone gateway — two square pillars and a carved lintel, cracked, giant roots wrapped round it, wide enough for three '
         'people side by side, the space through it empty'),
        ('anHead', 'the huge toppled stone head of an owl guardian statue lying on its side, cracked, moss over its top, a small fern growing '
         'out of one eye'),
        ('anStatue', 'a tall weathered stone statue of a stag guardian standing on a low square plinth, its branching antlers chipped, moss on '
         'its shoulders and back')]),
       ('K4b', 'ต้นไม้ยักษ์ รากโค้ง ดอกไม้เรืองแสง 6 ชิ้น (ไม่มีฐาน)', 'm', 'forest landmarks', ': we look a little down onto them', 'bare',
        'the moss is green, the glow pale cyan, the bark dark brown', [
        ('anRootArch', 'an arch made by the roots of an enormous tree, big enough for three people to walk under side by side — both ends '
         'growing down into the ground, the space under it empty, moss and small ferns along its top'),
        ('anHollowXL', 'the hollow stump of a dead giant tree, as wide as a house and about twice a person\'s height, broken off jaggedly at '
         'the top, a dark arched opening big enough to walk into in its lower-left side, huge roots spreading at its foot'),
        ('anFallenGiant', 'a fallen giant tree trunk as thick as a person is tall, lying from the lower left to the upper right, mossy, ferns '
         'and small glowing mushrooms growing along it, its torn-off root end on the left'),
        ('anRootKnot', 'a tangle of huge twisting roots arching up out of the ground and back down like a frozen wave, about a person\'s '
         'height, wider than it is high, moss on top'),
        ('anBellGiant', 'a cluster of three giant bell flowers on tall curving stems, taller than a person, their bells glowing softly pale '
         'cyan, big leaves at their foot'),
        ('anGlowShroom', 'a cluster of three giant mushrooms on tall pale stems, the undersides of their wide brown caps glowing softly pale '
         'cyan')]),
       ('K4c', 'ซากหมู่บ้าน 6 ชิ้น (ไม่มีฐาน)', 'm', 'pieces of a ruined village', ': buildings show two walls and the roof', 'bare',
        'the moss and the trees are green, the stone grey, the old thatch straw brown', [
        ('anCottage', 'a ruined stone cottage seen from its front corner — its roof fallen in with a few bare rafters left and a young tree '
         'growing up through it, a doorway on the LEFT wall, a small empty window on the right wall'),
        ('anCottageB', 'a second ruined cottage of stone and old timber seen from its front corner — its doorway on the RIGHT wall, a broken '
         'window on the left wall, half its thatched roof fallen in, ivy over one corner'),
        ('anStiltHut', 'a ruined wooden hut standing on four tall stilts, a broken ladder leaning up to its door, a sagging thatched roof with '
         'holes'),
        ('anTower', 'a ruined round stone watchtower about three times a person\'s height, its top broken off with a small tree and ferns '
         'growing on it, a dark doorway at its foot'),
        ('anWell', 'a broken round stone well, its little wooden roof fallen to one side, roots growing over its rim'),
        ('anAltar', 'a small mossy village altar — a carved totem stone with a stag face (no letters) on a low stepped stone base, two stone '
         'offering bowls in front of it')]),
       ('K5', 'พื้นที่เป็นผืน (สระเรืองแสง ลานหิน ราก ดอกไม้ ไร่ร้าง ลำธาร) 6 ชิ้น', 'm', 'pieces of ground', ': we look down onto each one '
        'like a patch cut out of the map — it lies FLAT on the ground and is part of the land itself; water always sits lower than the forest '
        'floor, in its own bed between sloped banks of dark earth, moss and roots', 'chunk', 'the moss is green, the water deep teal', [
        ('anGlowPool', 'a small round pool of still deep-teal water that glows faintly pale cyan, sunk between soft sloped banks of dark earth '
         'and moss, white petals floating on it, a clump of glowing bell flowers on one side'),
        ('anPlaza', 'a piece of an ancient paved court: big old square flagstones with moss in every joint, a round stone disc carved with a '
         'spiral totem mark (no letters) set in its middle, its edges broken up and swallowed by moss'),
        ('anRootCarpet', 'a patch where thick tree roots run along the ground in a dense twisting net with moss between them'),
        ('anBellBed', 'a big patch of small glowing pale-cyan bell flowers and white star flowers growing thick in the moss'),
        ('anOldField', 'an overgrown old village field: faint old furrows running diagonally from the lower left to the upper right under wild '
         'golden grass, a few forgotten orange pumpkins, one broken stake'),
        ('anBrook', 'a short brook of deep-teal water glowing faintly, sunk in a shallow bed between mossy banks with roots and pebbles, '
         'running diagonally from the lower left to the upper right, both ends fading out softly')]),
       ('K6', 'ขอบเนิน กำแพงขั้นหินโบราณ (เฉพาะหน้า) 6 ชิ้น', 'm', 'pieces of the edge of raised ground', ': the land has gentle height like '
        'a real place — we see only the FRONT FACE of each raised edge', 'face',
        'the moss and ferns are green, the stone grey-green, the earth dark brown', [
        ('anLedgeA', 'a straight piece of the face running from the lower left to the upper right: an ancient terrace wall of big mossy fitted '
         'stone blocks, a few blocks fallen out showing dark earth behind, giant tree roots pouring over its top and down its face, ferns '
         'hanging over its top edge, about as high as a person\'s chest, three times as long as it is high'),
        ('anLedgeB', 'the same straight face running from the upper left to the lower right'),
        ('anLedgeC', 'the front corner: the face running down from the upper left turns and runs up to the upper right, the corner pointing '
         'toward us, a big corner stone carved with a worn owl face (no letters)'),
        ('anLedgeIn', 'the inner corner: the face running up from the lower left turns back and runs down to the lower right, the corner at '
         'the back like a notch'),
        ('anLedgeRamp', 'a straight face running from the lower left to the upper right with worn ancient stone stairs going up through its '
         'middle, roots lying across the steps'),
        ('anLedgeCave', 'a straight face running from the upper left to the lower right with the entrance of a root maze in its middle: a dark '
         'doorway framed by carved stone posts and a lintel, half swallowed by thick roots pouring down over it, wide enough for two people '
         'side by side')]),
       ('K6b', 'ขอบเนิน ปลายลาด น้ำพุหัวหมี ซากโผล่ 6 ชิ้น', 'm', 'pieces of the edge of raised ground', ': the land has gentle height like a '
        'real place — we see only the FRONT FACE of each raised edge', 'face',
        'the moss and ferns are green, the stone grey-green, the earth dark brown', [
        ('anLedgeA0', 'the LEFT end of the face running to the upper right: it starts at nothing on the ground at its left end and rises to '
         'full height at its right end'),
        ('anLedgeA1', 'the RIGHT end of the face running to the upper right: full height at its left end, sinking to nothing at its right end'),
        ('anLedgeB0', 'the LEFT end of the face running to the lower right: it starts at nothing at its left end and rises to full height at '
         'its right end'),
        ('anLedgeB1', 'the RIGHT end of the face running to the lower right: full height at its left end, sinking to nothing at its right end'),
        ('anLedgeFalls', 'a straight face running from the upper left to the lower right with water pouring out of a carved stone bear-head '
         'spout in its middle into a little splash pool at its foot (the water stops at the foot of the face)'),
        ('anOutcrop', 'not a face: the top of a buried ruin breaking up out of the ground — big mossy fitted stone blocks with roots over '
         'them, flat-topped, cracked, much wider than tall — drawn alone with no ground and no grass under them')]),
       ('K7', 'พืชเล็ก 6 ชิ้น', 'm', 'small plants', ': we look a little down onto them', 'moss', 'the glow is pale cyan or gold', [
        ('anFern', 'a giant fern taller than a person\'s waist'),
        ('anBellGlow', 'a cluster of small glowing pale-cyan bell flowers'),
        ('anGoldBush', 'a round bush with bronze-gold leaves'),
        ('anMossShrub', 'a shrub draped in hanging grey-green moss'),
        ('anStarFlower', 'a small cluster of white star-shaped flowers'),
        ('anSeedGrass', 'a tuft of tall grass whose seed heads glow softly gold')]),
       ('K8', 'ของเล็กในซากโบราณ 6 ชิ้น', 'm', 'small objects', '. Things that lie flat on the ground look squashed, like a flat stone seen '
        'from above at an angle', 'moss', 'the moss is green, the stone grey', [
        ('anWallA', 'a low broken dry-stone wall of old mossy blocks, knee-high, running from the lower left to the upper right, a gap where '
         'blocks have fallen'),
        ('anWallB', 'the same low wall running from the upper left to the lower right'),
        ('anLantern', 'a mossy old stone lantern on a short post with a soft pale-cyan glow inside'),
        ('anCairn', 'a small cairn of stacked flat stones with a carved spiral totem mark on the top one (no letters)'),
        ('anShards', 'a few broken carved stone pieces lying in the moss — part of a carved face, a broken stone ring'),
        ('anCart', 'an old broken wooden cart with one wheel off, overgrown with moss and vines')]),
       ('K11', 'ของในน้ำ ริมน้ำ 6 ชิ้น', 'm', 'waterside pieces', ': we look down onto them, the water around them is NOT drawn', 'none',
        'the moss is green, the stone grey, the glow pale cyan', [
        ('anFallsBig', 'a big waterfall: a high ancient terrace wall of mossy fitted stone blocks about twice a person\'s height, running from '
         'the upper left to the lower right, water pouring out of two carved stone animal-head spouts in it in two white ribbons, roots and '
         'ferns round them — the water stops at the foot of the wall, no pool drawn, no grass on top'),
        ('anBridgeRuin', 'the broken pier of a collapsed ancient stone bridge standing in the water — a thick square pier of carved mossy '
         'blocks with the start of a broken arch on top — cut flat at the water line, a thin ring of white foam round its foot'),
        ('anRiverRocks', 'a cluster of three mossy boulders that stand in shallow water — cut flat at the water line, a thin ring of white foam '
         'round their foot'),
        ('anLilies', 'a cluster of big round lily pads with pale glowing lotus flowers lying flat on the water — drawn alone, cut out round '
         'the pads'),
        ('anReeds', 'a big clump of tall reeds and glowing pale-cyan bell flowers standing in shallow water — cut flat at the water line'),
        ('anSteps', 'three big flat mossy stepping stones in a row from the lower left to the upper right, standing in shallow water — cut '
         'flat at the water line, a little foam round each')]),
       ('K12', 'ของเพิ่มในเขาวงกตราก 6 ชิ้น', 'm', 'cave pieces', ': we see the top of each piece and its two front faces', 'rubble',
        'the moss is green, the glow pale cyan or amber', [
        ('anDCornerIn', 'the inside corner of the root wall, where a wall running from the lower left to the upper right meets one running '
         'from the upper left to the lower right — thick interwoven living roots, about four times a person\'s height'),
        ('anDCornerOut', 'the outside corner of the same root wall, sticking out towards us'),
        ('anDLantern', 'a carved stone lantern post with a soft pale-cyan glowing light inside it'),
        ('anDGate', 'an ancient carved stone doorway — two square posts and a lintel carved with a sleeping stag face (no letters), half '
         'swallowed by roots, wide enough for three people, the space through it empty'),
        ('anDHanging', 'a curtain of thick roots hanging down from above and twisting into the floor like a pillar, small glowing pods on it'),
        ('anDStairs', 'rough stairs of flat stones and roots going down into a dark opening in a root wall')])],
  dun=dict(name='the Root Maze under the ancient forest (dungeon 3F) and the Grove Temple of the Heart Tree boss room (3X)', bg='m',
    ban='the moss is green, the glow pale cyan or amber',
    tex=('ROOT MAZE FLOOR', 'packed dark soil threaded with thin roots and patches of faintly glowing pale-cyan moss, a few fallen leaves. '
         'Even all over: no wall, no edge, nothing big.'),
    walls=[('anDWallW', 'a wide wall of thick interwoven living roots, about four times a person\'s height, showing its top and two front faces'),
           ('anDWallN', 'a narrow section of the same root wall'),
           ('anDPillar', 'a pillar of twisted roots from floor to ceiling height'),
           ('anDLow', 'a LOW tangle of roots only knee-high, wide, for the front edge of a room (it must never hide a person behind it)'),
           ('anDArch', 'a doorway arch of roots in a root wall, dark inside'),
           ('anDWallGlow', 'a wide root wall section with glowing pale-cyan fungus growing on it')],
    props=[('anDPod', 'a giant glowing seed pod as tall as a person'),
           ('anDAltar', 'THE BOSS ROOM CENTREPIECE: a stone altar under a wall of living roots, with a glowing amber heart-shaped seed held in '
            'the roots above it'),
           ('anDShrooms', 'a cluster of glowing pale-cyan mushrooms'),
           ('anDTotem', 'a carved wooden totem pillar half swallowed by roots (no letters)'),
           ('anDPool', 'a small pool of glowing teal water lying flat'),
           ('anDThorns', 'a cluster of thorny vines')])))

B.append(dict(id='04', th='ดินแดนหิมะ', en='Frostreach', lv='31–40', px='iso', land='snowy', snow=1,
  maps='4A ชายป่าหิมะ · 4B ป่าสนเหมันต์ · 4C ทะเลสาบน้ำแข็ง · 4D หมู่บ้านร้าง · 4E หุบเขาหิมะ · ดัน 4F ถ้ำน้ำแข็ง · บอส 4X บัลลังก์เหมันต์',
  scene=None, tex=[],
  kit=[('K10', 'หมู่บ้านร้าง 6 ชิ้น', 'g', 'objects', ': buildings show two walls and the roof', 'snow', 'the ice is sky blue, not turquoise', [
        ('isoRuinHouse', 'a ruined Viking longhouse seen from its front corner, its snowy roof half collapsed, a broken door on the left wall'),
        ('isoPalisadeA', 'a broken wooden palisade of sharpened logs with snow on top, running from lower left to upper right'),
        ('isoPalisadeB', 'the same palisade running from upper left to lower right'),
        ('isoRuinRack', 'an overturned sled and a broken drying rack half buried in snow'),
        ('isoTotemFall', 'a toppled wolf-head totem pole lying in the snow'),
        ('isoWellFrozen', 'a frozen stone well with icicles and a snowy roof')])],
  dun=dict(name='the Ice Cave (dungeon 4F) and the Winter Throne boss room (4X)', bg='g',
    ban='the ice is sky blue, not turquoise',
    tex=('ICE CAVE FLOOR', 'dark blue-grey rock with smooth frosted ice in patches, thin white cracks, a dusting of snow and a few tiny ice '
         'crystals. Even all over: no wall, no edge, nothing big.'),
    walls=[('isoDWallW', 'a wide section of ice cave wall — dark rock covered in thick pale-blue ice with icicles, about four times a person\'s '
            'height, showing its top and two front faces'),
           ('isoDWallN', 'a narrow section of the same ice wall'),
           ('isoDPillar', 'a pillar of clear blue ice from floor to ceiling height'),
           ('isoDLow', 'a LOW edge of broken ice blocks only knee-high, wide, for the front edge of a room (it must never hide a person behind it)'),
           ('isoDStairs', 'steps of ice going down into a dark opening in an ice wall'),
           ('isoDFrozen', 'a block of clear ice with a frozen old warrior\'s shield and spear inside')],
    props=[('isoDCrystal', 'a big cluster of pale-blue ice crystals'),
           ('isoDThrone', 'THE BOSS ROOM CENTREPIECE: a great throne carved of ice on a stepped ice dais, frost spikes rising behind it'),
           ('isoDSpikes', 'a cluster of ice spikes growing from the floor'),
           ('isoDPoolIce', 'a small frozen pool lying flat'),
           ('isoDBrazier', 'an iron brazier with a calm pale-blue flame'),
           ('isoDStatue', 'an ice statue of a giant wolf, cracked')])))

B.append(dict(id='05', th='ทะเลทราย', en='Sunscar Desert', lv='41–50', px='ds', land='desert',
  maps='5A ชายทะเลทราย · 5B เนินทราย · 5C โอเอซิส · 5D เมืองที่ถูกฝัง · 5E หุบเขาสุสาน · ดัน 5F สุสานใต้ดิน · บอส 5X มหาวิหารทราย',
  scene=['Sunscar Desert, a golden desert of dunes and buried ruins, under a hot clear afternoon sun',
    'COLOURS: warm golden sand with soft peach-orange sunlit sides and cool lavender-blue shadows, orange-red sandstone, bleached bone white, '
    'clear turquoise oasis water, deep green palms.',
    'Upper left: the half-buried ruins of a sandstone city — a row of broken columns, the top of a buried temple doorway, a toppled guardian '
    'statue.',
    'Along the top edge: tall layered orange-red sandstone cliffs and mesas, closing the map.',
    'Middle: open rippled golden sand — keep it clear and roomy, players fight here. An old caravan trail of worn sandstone flagstones half '
    'covered by sand runs diagonally from the bottom-left corner to the top-right corner.',
    'Right: an oasis — a pool of clear turquoise water ringed by date palms, reeds and a little green grass.',
    'Middle left, beside the trail: a caravan camp — a striped canvas trader tent, crates and rolled carpets, big clay water jars, a stone '
    'well.',
    'Around the edges: palms, dry thorn trees, tall cacti, sandstone boulders, a half-buried giant stone head, bleached animal bones, a '
    'sandstone obelisk carved with sun and animal symbols (no writing).',
    'Lower right corner: dunes rise into a soft ridge. Lower left: the trail comes in between rocks.'],
  tex=[('T1', 'dsSand', 'ทรายทอง (พื้นหลัก)', 'GOLDEN SAND',
        'soft golden sand with small gentle wind ripples running diagonally from the lower left to the upper right at 45 degrees, each ripple '
        'lit from the upper left with a soft cool shadow, a few tiny pebbles. The ripples are the same size everywhere and nothing is big or '
        'eye-catching (it repeats many times across a big map): no rocks, no path, no plants, no bones.'),
       ('T2', 'dsHard', 'ดินแตกระแหง (หย่อมสลับ)', 'CRACKED DRY EARTH',
        'hard sun-baked pale orange earth split by a network of cracks into flat plates, a little sand blown into the cracks. Even all over: '
        'no edge, nothing big.'),
       ('T3', 'dsTrail', 'ทางหินคาราวาน', 'OLD CARAVAN TRAIL',
        'worn flat sandstone flagstones half covered by drifted sand, a few hoof prints, each slab lit from the upper left. Even all over, '
        'because the game cuts it into the shape of each trail: no edge, no border stones.'),
       ('T4', 'dsOasis', 'น้ำโอเอซิส', 'OASIS WATER',
        'clear still water in turquoise and light sky blue with a pale sandy bottom showing through, gentle ripples and a few sun glints. Even '
        'all over, because the game cuts it into the shape of the pool: no bank, no plants, no reflections of anything.'),
       ('T5', 'dsRock', 'พื้นหินทราย', 'SANDSTONE FLOOR',
        'flat layered orange-red sandstone with cracks and a little sand in them, small broken stones. Even all over: no cliff edge, no boulder.')],
  kit=[('K3', 'ปาล์ม ต้นไม้ทะเลทราย 6 ต้น', 'm', 'trees and desert plants', ': we look a little down onto them', 'tree',
        'the palm leaves are green', [
        ('dsPalmL', 'a tall date palm with a crown of green fronds and orange dates'),
        ('dsPalmM', 'a medium palm leaning a little'),
        ('dsPalmClump', 'a clump of three palms growing together'),
        ('dsThornTree', 'a dry thorn tree with a wide flat crown of small leaves'),
        ('dsCactus', 'a tall column cactus with two arms'),
        ('dsDeadTree', 'a dead bleached tree with twisted bare branches')]),
       ('K4', 'ซากเมืองทราย 6 ชิ้น', 'g', 'ruins', '', 'sand', 'the stone is sandstone orange and bone white', [
        ('dsColumn', 'a broken sandstone column'),
        ('dsGate', 'two standing sandstone columns with a stone beam across their tops, a gateway to walk through'),
        ('dsHead', 'the half-buried giant stone head of an ancient king with a cracked crown'),
        ('dsObelisk', 'a sandstone obelisk carved with a sun disc and animal symbols (no writing)'),
        ('dsLion', 'a toppled sandstone statue of a guardian lion lying on its side'),
        ('dsWall', 'a half-buried sandstone wall section running from lower left to upper right')]),
       ('K5', 'ค่ายคาราวาน 6 ชิ้น', 'g', 'objects', ': tents show two sides and the roof', 'sand', 'the canvas is cream with red and blue stripes', [
        ('dsTent', 'a striped canvas trader tent with its front flap tied open'),
        ('dsGoods', 'stacked wooden crates and rolled carpets'),
        ('dsJars', 'three big clay water jars'),
        ('dsWell', 'a desert stone well with a wooden frame, a rope and a bucket'),
        ('dsSaddle', 'a camel saddle with bags and a rolled blanket lying on the sand'),
        ('dsShrine', 'a small sandstone shrine with a gold sun disc on top')]),
       ('K6', 'ผาหินทราย เนินทราย ทางลงสุสาน 6 ชิ้น', 'g', 'pieces of land', ': we see the top of each piece and its two front faces', 'sand',
        'the rock is orange-red sandstone', [
        ('dsCliffW', 'a wide section of layered orange-red sandstone cliff, about four times a person\'s height, with sand drifted against its foot'),
        ('dsCliffN', 'a narrow section of the same cliff'),
        ('dsSpire', 'a tall sandstone rock pillar, wider at the top'),
        ('dsDune', 'a big soft sand dune with a smooth curved crest, much wider than tall'),
        ('dsTombDoor', 'the entrance of an underground tomb — a carved sandstone doorway with steps going down into darkness, half buried in sand'),
        ('dsOutcrop', 'a low rocky sandstone outcrop with a small dark hollow in it')]),
       ('K7', 'พืชทะเลทราย 6 ชิ้น', 'm', 'small plants', ': we look a little down onto them', 'sand', 'the flowers are yellow or orange', [
        ('dsShrub', 'a dry desert shrub with small grey-green leaves'),
        ('dsGrass', 'a tuft of dry desert grass'),
        ('dsBarrel', 'a small round barrel cactus with a yellow flower'),
        ('dsAloe', 'a spiky aloe plant'),
        ('dsReeds', 'a clump of reeds for the oasis bank'),
        ('dsFlowerBush', 'a small desert bush with orange flowers')]),
       ('K8', 'ของเล็กบนพื้น 6 ชิ้น', 'g', 'small objects', '. Things that lie flat on the ground look squashed, like a flat stone seen from '
        'above at an angle', 'sand', 'the bones are white, the clay terracotta', [
        ('dsSkull', 'a bleached animal skull and a few ribs half in the sand'),
        ('dsPot', 'a half-buried broken clay pot'),
        ('dsSteps', 'three flat sandstone stepping stones lying flat in a short row, sand at their edges'),
        ('dsStones', 'a small pile of sand-worn rocks'),
        ('dsWheel', 'a broken wooden wagon wheel lying flat'),
        ('dsDrift', 'a small soft drift of sand with a curved crest')])],
  dun=dict(name='the Underground Tomb (dungeon 5F) and the Sand Cathedral boss room (5X)', bg='g',
    ban='the stone is sandstone, the gold warm yellow',
    tex=('TOMB FLOOR', 'big square sandstone floor tiles with worn edges and thin cracks, a little sand drifted into the joints, the tiles laid '
         'diagonally at 45 degrees. Even all over: no wall, no edge, nothing big.'),
    walls=[('dsDWallW', 'a wide section of tomb wall — big carved sandstone blocks with painted bands of animals and sun discs (no writing), '
            'about four times a person\'s height, showing its top and two front faces'),
           ('dsDWallN', 'a narrow section of the same tomb wall'),
           ('dsDPillar', 'a thick sandstone pillar carved with lotus tops, floor to ceiling'),
           ('dsDLow', 'a LOW edge of fallen sandstone blocks only knee-high, wide, for the front edge of a room (it must never hide a person behind it)'),
           ('dsDStairs', 'sandstone stairs going down into a dark doorway'),
           ('dsDSandfall', 'a broken pillar with sand pouring down from a crack above it into a small heap')],
    props=[('dsDSarco', 'a stone sarcophagus with its carved lid'),
           ('dsDBrazier', 'a standing bronze brazier with a calm flame'),
           ('dsDGuard', 'a tall statue of an animal-headed guardian holding a staff'),
           ('dsDJars', 'a group of urns and jars with animal-head lids'),
           ('dsDAltar', 'THE BOSS ROOM CENTREPIECE: a great golden sun altar on a stepped sandstone dais, a big gold sun disc standing behind it'),
           ('dsDTreasure', 'a small heap of gold coins, a goblet and a jewelled box')])))

B.append(dict(id='06', th='บึงต้องสาป', en='Gloomfen Marsh', lv='51–60', px='sw', land='cursed swamp',
  maps='6A ชายบึง · 6B บึงพิษ · 6C ป่าหมอก · 6D สุสานจมน้ำ · 6E บึงวิญญาณ · ดัน 6F ถ้ำใต้บึง · บอส 6X วิหารต้องสาป',
  scene=['Gloomfen Marsh, a cursed misty swamp of twisted trees and drowned graves, at a soft overcast dusk — still lit from the upper left so '
    'everything reads clearly',
    'COLOURS: murky olive and mossy greens, brown mud, dark teal water, sickly yellow-green toxic pools, grey lichen on stone, soft violet tint '
    'in the shadows, a few pale ghostly lights.',
    'Upper left: a drowned graveyard — leaning old tombstones and a small stone mausoleum half in the water, a rusty iron fence.',
    'Along the top edge: a wall of twisted dead trees and mist, closing the map.',
    'Middle: patches of firm grass and mud between dark pools — keep a wide part clear and roomy, players fight here. A wooden boardwalk of wet '
    'planks runs diagonally from the bottom-left corner to the top-right corner.',
    'Right: a pool of murky water with a sickly yellow-green glowing toxic patch, bubbles, lily pads and rotting stumps.',
    'Middle left, beside the boardwalk: an old swamp shack on wooden stilts, a bubbling cauldron, a cursed totem stake with faint violet '
    'markings.',
    'Around the edges: twisted swamp trees with hanging moss, mangrove roots, reeds, a half-sunk rowboat, hanging lanterns with pale flames.',
    'Lower right corner: the marsh fades into dark water. Lower left: the boardwalk comes in between reeds.'],
  tex=[('T1', 'swGrass', 'หญ้าบึง (พื้นหลัก)', 'SWAMP GRASS AND MUD',
        'short olive-green marsh grass with small patches of wet brown mud between the tufts, a few tiny puddles, lit from the upper left. '
        'Nothing big or eye-catching (it repeats many times): no water pool, no path, no rocks.'),
       ('T2', 'swMud', 'โคลนลึก (หย่อมสลับ)', 'DEEP MUD',
        'wet glossy brown mud with soft footprints, small puddles reflecting a little light and a few bubbles. Even all over: no edge, no plants.'),
       ('T3', 'swPlanks', 'ทางไม้กระดาน', 'WET WOODEN PLANKS',
        'old wet wooden planks laid side by side, every plank running diagonally from the lower left to the upper right at 45 degrees, small gaps '
        'with dark water between them, moss on their edges. Even all over: no posts, no rails, no edge.'),
       ('T4', 'swWater', 'น้ำบึงขุ่น', 'MURKY SWAMP WATER',
        'dark teal-brown murky water with small floating duckweed specks, a few bubbles and soft ripples. Even all over, because the game cuts '
        'it into the shape of each pool: no bank, no plants, no reflections of anything.'),
       ('T5', 'swToxic', 'บ่อพิษ', 'TOXIC POOL',
        'thick sickly yellow-green liquid that glows softly, with bubbles and a few darker swirls. Even all over, because the game cuts it into '
        'the shape of each pool: no bank, no reflections.')],
  kit=[('K3', 'ต้นไม้บึง 6 ต้น', 'm', 'trees', ': we look a little down onto them', 'tree', 'the leaves and moss are green and grey', [
        ('swTreeL', 'a big twisted swamp tree on arching roots, with long grey-green moss hanging from its branches'),
        ('swDeadTree', 'a dead black tree with crooked bare branches'),
        ('swMangrove', 'a medium tree standing on tall stilt roots'),
        ('swTreeClump', 'a clump of two twisted swamp trees'),
        ('swWillow', 'a drooping willow whose long branches nearly reach the ground'),
        ('swRotTrunk', 'a broken rotten trunk with shelf fungus')]),
       ('K4', 'สุสานจมน้ำ 6 ชิ้น', 'g', 'objects', '', 'mud', 'the lichen on the stone is grey, not green', [
        ('swGrave', 'a leaning old tombstone with a rounded top, cracked'),
        ('swGraves', 'a small group of three old grave markers carved like little totem posts (no letters)'),
        ('swCrypt', 'a small stone mausoleum with a rusty iron door, half sunk into the mud'),
        ('swIronFenceA', 'a rusty iron graveyard fence section running from lower left to upper right'),
        ('swIronFenceB', 'the same fence running from upper left to lower right'),
        ('swWeeper', 'a stone statue of a hooded weeping spirit figure')]),
       ('K5', 'ของต้องสาป 6 ชิ้น', 'g', 'objects', ': buildings show two walls and the roof', 'mud', 'the curse glow is violet', [
        ('swShack', 'an old swamp shack on wooden stilts seen from its front corner — a door on the left wall, a small window on the right wall, '
         'a patched roof, a rickety ladder'),
        ('swCurseStake', 'a cursed totem stake with simple glowing violet markings (no letters)'),
        ('swCauldron', 'a black iron cauldron bubbling over a small fire'),
        ('swSkullPoles', 'a ring of four wooden poles topped with animal skulls'),
        ('swBoat', 'a rotting rowboat half sunk, tilted'),
        ('swLantern', 'a crooked pole with a hanging lantern with a pale ghostly flame')]),
       ('K6', 'ขอบบึง ปากถ้ำ 6 ชิ้น', 'm', 'pieces of land', ': we see the top of each piece and its two front faces', 'mud',
        'the moss and reeds are green', [
        ('swRootWallW', 'a wide wall of twisted roots and dead trunks with mist at its foot, about four times a person\'s height, for the edge '
         'of the map'),
        ('swRootWallN', 'a narrow section of the same wall'),
        ('swMound', 'a low mossy rock mound with reeds'),
        ('swBank', 'a long muddy bank with reeds, running from lower left to upper right'),
        ('swCave', 'the entrance of a cave under the swamp — a dark dripping hole under a mound of roots and mud, wide enough for two people'),
        ('swLogBridge', 'a big fallen trunk used as a bridge, running from lower left to upper right')]),
       ('K7', 'พืชบึง 6 ชิ้น', 'm', 'small plants', ': we look a little down onto them', 'mud', 'the flowers are yellow, the glow yellow-green', [
        ('swCattail', 'a clump of cattail reeds'),
        ('swGrass', 'a tuft of tall marsh grass'),
        ('swLily', 'a few lily pads with yellow flowers, lying flat'),
        ('swGlowShroom', 'a cluster of glowing yellow-green mushrooms'),
        ('swBramble', 'a thorny bramble bush'),
        ('swPitcher', 'a cluster of pitcher plants')]),
       ('K8', 'ของเล็กบนพื้น 6 ชิ้น', 'm', 'small objects', '. Things that lie flat on the ground look squashed, like a flat stone seen from '
        'above at an angle', 'mud', 'the moss is green', [
        ('swLog', 'a rotten log running from lower left to upper right'),
        ('swStump', 'a stump with pale fungus'),
        ('swBones', 'a skull and a few bones half in the mud'),
        ('swSteps', 'three flat stepping stones lying flat in mud'),
        ('swLanternFallen', 'a broken lantern lying on its side'),
        ('swPlanks', 'a few loose floating planks lying flat')])],
  dun=dict(name='the Cave under the Marsh (dungeon 6F) and the Cursed Temple boss room (6X)', bg='g',
    ban='the stone has grey lichen, the curse glow is violet',
    tex=('WET CAVE FLOOR', 'dark wet rock floor with shallow puddles, a few bubbles, thin slime streaks and small pebbles. Even all over: no '
         'wall, no edge, nothing big.'),
    walls=[('swDWallW', 'a wide section of dripping dark cave wall with roots and long drips of slime, about four times a person\'s height, '
            'showing its top and two front faces'),
           ('swDWallN', 'a narrow section of the same wall'),
           ('swDPillar', 'a rock pillar wrapped in roots, floor to ceiling'),
           ('swDLow', 'a LOW edge of wet rocks only knee-high, wide, for the front edge of a room (it must never hide a person behind it)'),
           ('swDStairs', 'slimy stone steps going down into a dark doorway'),
           ('swDTempleWall', 'a wide section of a sunken temple wall of carved dark stone with faint violet markings (no letters)')],
    props=[('swDAltar', 'THE BOSS ROOM CENTREPIECE: a cursed stone altar on a dais with a big violet crystal glowing above it and chains '
            'hanging from two pillars'),
           ('swDBones', 'a pile of bones and skulls'),
           ('swDShrooms', 'a cluster of glowing yellow-green mushrooms'),
           ('swDIdol', 'a broken idol statue with a hooded head'),
           ('swDPool', 'a small pool of dark water lying flat'),
           ('swDCage', 'a rusty iron cage standing on the floor')])))

B.append(dict(id='07', th='หุบเขาหิน', en='Redrock Canyons', lv='61–70', px='rk', land='rocky canyon',
  maps='7A เชิงเขา · 7B หุบเขาหินแดง · 7C หน้าผาสูง · 7D เหมืองร้าง · 7E ยอดเขา · ดัน 7F เหมืองใต้พิภพ · บอส 7X ป้อมยักษ์ศิลา',
  scene=['Redrock Canyons, a rugged canyon of red rock, old mines and the ruins of stone giants, on a bright dry afternoon',
    'COLOURS: warm red-orange and tan layered rock with cool violet-blue shadows, dusty ochre ground, dark green hardy pines, weathered grey '
    'timber, a few blue and gold ore glints.',
    'Upper left: an abandoned mine — a timber-framed entrance in the rock, rail tracks with an ore cart, a wooden winch, crates of ore.',
    'Along the top edge: tall layered red canyon walls, closing the map.',
    'Middle: an open dusty canyon floor — keep it clear and roomy, players fight here. A gravel trail runs diagonally from the bottom-left '
    'corner to the top-right corner.',
    'Right: a deep narrow ravine crossed by a rope-and-plank bridge, a natural stone arch beside it.',
    'Middle left, beside the trail: a miners\' camp — a canvas tent, crates and barrels, a pickaxe rack, a lantern post.',
    'Around the edges: hardy mountain pines, twisted junipers, dry shrubs, red boulders, a balanced rock stack, the giant stone fist of a '
    'fallen stone giant half buried.',
    'Lower right corner: the canyon floor ends at a cliff edge. Lower left: the trail comes in between boulders.'],
  tex=[('T1', 'rkDirt', 'ดินฝุ่นหิน (พื้นหลัก)', 'DUSTY ROCKY GROUND',
        'dry ochre-tan dirt with small stones and pebbles spread evenly, lit from the upper left. Nothing big or eye-catching (it repeats many '
        'times): no big rocks, no path, no plants.'),
       ('T2', 'rkGravel', 'กรวดหิน (หย่อมสลับ)', 'SCREE GRAVEL',
        'loose gravel and small broken red rocks lying close together. Even all over: no edge, no boulder.'),
       ('T3', 'rkTrail', 'ทางหิน', 'STONE TRAIL',
        'worn flat rock slabs with packed dirt and gravel between them, a few cart ruts that are short and soft. Even all over, because the game '
        'cuts it into the shape of each trail: no edge, no straight line across it.'),
       ('T4', 'rkSlab', 'พื้นหินแดง', 'RED ROCK SLABS',
        'smooth layered red sandstone with thin cracks and a little dust. Even all over: no cliff edge.'),
       ('T5', 'rkDryGrass', 'หญ้าแห้ง', 'SPARSE DRY GRASS',
        'tan dirt with sparse tufts of dry yellow grass and a few small stones. Even all over: nothing big.')],
  kit=[('K3', 'ต้นไม้ภูเขา 6 ต้น', 'm', 'trees', ': we look a little down onto them', 'tree', 'the needles are dark green', [
        ('rkPineL', 'a tall hardy mountain pine'),
        ('rkJuniper', 'a twisted juniper growing out of a small rock'),
        ('rkDeadTree', 'a dead grey tree with broken branches'),
        ('rkPineClump', 'a clump of two pines'),
        ('rkPineS', 'a small young pine'),
        ('rkOak', 'a gnarled old oak with a small crown')]),
       ('K4', 'หิน ซากยักษ์ 6 ชิ้น', 'g', 'objects', '', 'dust', 'the rock is red, tan and grey', [
        ('rkBoulder', 'a big red boulder about as tall as a person'),
        ('rkRocks', 'a cluster of three smaller red rocks'),
        ('rkBalance', 'a balanced stack of three rounded rocks'),
        ('rkFist', 'the giant stone fist of a fallen stone giant, half buried'),
        ('rkHelm', 'the broken stone helmet of a stone giant, half buried'),
        ('rkCairn', 'a cairn of stacked stones with a carved totem marker on top (no letters)')]),
       ('K5', 'เหมืองร้าง 6 ชิ้น', 'g', 'objects', ': tents and frames show two sides and the top', 'dust', 'the wood is weathered grey-brown', [
        ('rkMineCart', 'an ore cart full of rocks standing on a short piece of rail track, running from lower left to upper right'),
        ('rkRails', 'a short piece of rail track lying on the ground, running from lower left to upper right'),
        ('rkWinch', 'a wooden winch crane with a rope and a hook'),
        ('rkOreCrates', 'crates and barrels of ore'),
        ('rkTent', 'a miners\' canvas tent'),
        ('rkLantern', 'a wooden post with a hanging lantern and a pickaxe rack')]),
       ('K6', 'ผาหุบเขา ปากเหมือง สะพาน 6 ชิ้น', 'g', 'pieces of land', ': we see the top of each piece and its two front faces', 'dust',
        'the rock is red-orange', [
        ('rkCliffW', 'a wide section of layered red canyon wall, about four times a person\'s height'),
        ('rkCliffN', 'a narrow section of the same wall'),
        ('rkSpire', 'a tall red rock spire'),
        ('rkArch', 'a natural stone arch big enough to walk under'),
        ('rkMine', 'a mine entrance — a dark opening framed by heavy timber beams in a red rock face, rail tracks going in'),
        ('rkBridge', 'a rope-and-plank bridge running from lower left to upper right, made to lie over a ravine')]),
       ('K7', 'พืชเขา 6 ชิ้น', 'm', 'small plants', ': we look a little down onto them', 'dust', 'the flowers are yellow or white', [
        ('rkShrub', 'a dry mountain shrub'),
        ('rkGrass', 'a tuft of dry grass'),
        ('rkThorn', 'a thorny bush'),
        ('rkYellow', 'a small cluster of yellow mountain flowers'),
        ('rkEdel', 'a small cluster of white woolly star flowers'),
        ('rkSucc', 'a cluster of small rock succulents')]),
       ('K8', 'ของเล็กบนพื้น 6 ชิ้น', 'g', 'small objects', '. Things that lie flat on the ground look squashed, like a flat stone seen from '
        'above at an angle', 'dust', 'the ore glints blue and gold', [
        ('rkTools', 'a pickaxe and a shovel lying on the ground'),
        ('rkRail', 'a broken piece of rail lying flat'),
        ('rkSteps', 'three flat rock slabs lying flat in a short row'),
        ('rkPile', 'a small pile of broken red rocks'),
        ('rkOre', 'a few ore chunks with blue and gold crystal glints'),
        ('rkBones', 'the bones of a large animal half in the dust')])],
  dun=dict(name='the Deep Mine (dungeon 7F) and the Stone Giant\'s Fortress boss room (7X)', bg='g',
    ban='the crystals are blue and gold',
    tex=('MINE FLOOR', 'dark rocky floor with gravel, a few wooden planks lying here and there and small ore glints. Even all over: no wall, no '
         'rails, no edge.'),
    walls=[('rkDWallW', 'a wide section of mine wall — dark rock with heavy timber supports, about four times a person\'s height, showing its '
            'top and two front faces'),
           ('rkDWallN', 'a narrow section of the same wall'),
           ('rkDPillar', 'a timber support column holding up the ceiling'),
           ('rkDLow', 'a LOW edge of rubble and broken beams only knee-high, wide, for the front edge of a room (it must never hide a person behind it)'),
           ('rkDShaft', 'a mine shaft with a wooden ladder going down into darkness'),
           ('rkDGiantWall', 'a wide section of a giants\' fortress wall of huge rough stone blocks, about four times a person\'s height')],
    props=[('rkDVein', 'a glowing ore vein — blue and gold crystals bursting from a rock'),
           ('rkDCart', 'a mine cart full of glowing ore'),
           ('rkDBarrels', 'barrels of black powder with a coil of fuse'),
           ('rkDRubble', 'a collapsed heap of rocks and beams'),
           ('rkDThrone', 'THE BOSS ROOM CENTREPIECE: a giant stone throne of a stone giant on a stepped dais, two huge carved stone pillars '
            'beside it'),
           ('rkDAnvil', 'a giant stone anvil with a huge hammer leaning on it')])))

B.append(dict(id='08', th='ภูเขาไฟ', en='Emberforge Volcano', lv='71–80', px='vo', land='volcanic',
  maps='8A ทุ่งเถ้าถ่าน · 8B ป่าหินดำ · 8C แม่น้ำลาวา · 8D โรงตีเหล็กร้าง · 8E ปากปล่องไฟ · ดัน 8F ถ้ำแมกมา · บอส 8X วิหารอัคคี',
  scene=['Emberforge Volcano, a land of black rock, grey ash and rivers of glowing lava, in hot hazy light',
    'COLOURS: dark basalt black and charcoal, warm grey ash, glowing orange-yellow lava with a soft warm glow on nearby rocks, rusty iron, '
    'red-orange fire crystals; still lit from the upper left so everything reads clearly.',
    'Upper left: an abandoned forge — a stone forge building with a big chimney and a cold furnace, a giant anvil, bellows, racks of rusty '
    'weapons.',
    'Along the top edge: jagged black basalt cliffs with a lava fall pouring down, closing the map.',
    'Middle: an open plain of grey ash and black rock — keep it clear and roomy, players fight here. A path of cooled black lava flagstones '
    'runs diagonally from the bottom-left corner to the top-right corner.',
    'Right: a river of glowing lava with cooled black crust at its edges, crossed by a stone bridge.',
    'Middle left, beside the path: a forest of dead black stone trees and glossy black obsidian spikes.',
    'Around the edges: charred trees, clusters of hexagonal basalt columns, steaming vents, glowing red fire crystals, braziers on stone pillars.',
    'Lower right corner: the ground ends at the rim of a crater with a glow rising from below. Lower left: the path comes in between basalt rocks.'],
  tex=[('T1', 'voAsh', 'เถ้าถ่าน (พื้นหลัก)', 'ASH GROUND',
        'soft warm-grey volcanic ash with small black rocks and a very few tiny glowing ember specks, lit from the upper left. Nothing big or '
        'eye-catching (it repeats many times): no lava, no path, no cracks.'),
       ('T2', 'voBasalt', 'หินบะซอลต์ (หย่อมสลับ)', 'BLACK BASALT',
        'flat black and charcoal basalt rock with rough texture and thin cracks, a little ash in them. Even all over: no edge, no boulder.'),
       ('T3', 'voPath', 'ทางลาวาเย็น', 'COOLED LAVA PATH',
        'cracked flat plates of cooled black lava crust with a very faint orange glow deep in a few cracks, a little ash. Even all over, because '
        'the game cuts it into the shape of each path: no edge, no straight line across it.'),
       ('T4', 'voLava', 'ลาวา', 'LAVA',
        'molten glowing orange and yellow lava with floating plates of dark cooling crust and soft bright swirls. Even all over, because the game '
        'cuts it into the shape of each river and pool and draws the banks itself: no bank, no rocks.'),
       ('T5', 'voScorch', 'ดินไหม้', 'SCORCHED EARTH',
        'dark red-brown cracked scorched earth with soot and a few small charred twigs. Even all over: nothing big.')],
  kit=[('K3', 'ต้นไม้ไหม้ 6 ต้น', 'g', 'trees', ': we look a little down onto them', 'tree', 'the leaves of the fire tree are red-orange', [
        ('voCharTree', 'a charred dead tree with black bare branches'),
        ('voStoneTree', 'a petrified black stone tree'),
        ('voEmberTree', 'a dead tree with glowing orange ember cracks in its bark'),
        ('voTreeClump', 'a clump of three charred dead trees'),
        ('voFireTree', 'a rare tree with red-orange leaves like flames'),
        ('voStumps', 'a cluster of burnt stumps')]),
       ('K4', 'หินภูเขาไฟ 6 ชิ้น', 'g', 'objects', '', 'ash', 'the crystals are red-orange, the obsidian glossy black', [
        ('voBoulder', 'a big black basalt boulder about as tall as a person'),
        ('voColumns', 'a cluster of hexagonal basalt columns of different heights'),
        ('voObsidian', 'a cluster of glossy black obsidian spikes'),
        ('voCrystal', 'a cluster of glowing red-orange fire crystals'),
        ('voVent', 'a small steaming vent mound with a soft orange glow inside'),
        ('voCairn', 'a cairn of black lava rocks with a carved totem marker (no letters)')]),
       ('K5', 'โรงตีเหล็กร้าง 6 ชิ้น', 'g', 'objects', ': buildings show two walls and the roof', 'ash', 'the iron is rusty brown', [
        ('voForge', 'an abandoned stone forge building seen from its front corner — a door on the left wall, a cold furnace mouth on the right '
         'wall, a big stone chimney'),
        ('voAnvil', 'a giant iron anvil on a stone block with a hammer'),
        ('voBellows', 'a big leather-and-wood forge bellows'),
        ('voRack', 'a rack of rusty swords and axes'),
        ('voBridge', 'a stone bridge with low walls, running from lower left to upper right, made to lie over a lava river'),
        ('voBrazier', 'a brazier with a calm flame on a stone pillar')]),
       ('K6', 'ผาดำ น้ำตกลาวา ปากถ้ำ 6 ชิ้น', 'g', 'pieces of land', ': we see the top of each piece and its two front faces', 'ash',
        'the lava glows orange', [
        ('voCliffW', 'a wide section of jagged black basalt cliff with thin glowing lava cracks, about four times a person\'s height'),
        ('voCliffN', 'a narrow section of the same cliff'),
        ('voLavaFall', 'a lava fall pouring down a black cliff into a small glowing lava pool'),
        ('voPillars', 'a tall group of basalt columns'),
        ('voRim', 'a low crater rim mound of black rock with a glow rising from behind it, much wider than tall'),
        ('voCave', 'a magma cave entrance — a dark opening in a black rock mound with a glow deep inside, wide enough for two people')]),
       ('K7', 'พืชเถ้า คริสตัลเล็ก 6 ชิ้น', 'g', 'small plants and crystals', ': we look a little down onto them', 'ash',
        'the petals are orange and red, the sulfur yellow', [
        ('voFireFlower', 'a cluster of fire flowers with glowing orange petals'),
        ('voAshShrub', 'a dry thorny shrub covered in ash'),
        ('voRedCrystal', 'a few small red crystals'),
        ('voSulfur', 'a small cluster of yellow sulfur crystals'),
        ('voCharBush', 'a burnt bush with a few red leaves'),
        ('voSprout', 'a tiny grey plant with orange buds')]),
       ('K8', 'ของเล็กบนพื้น 6 ชิ้น', 'g', 'small objects', '. Things that lie flat on the ground look squashed, like a flat stone seen from '
        'above at an angle', 'ash', 'the glow is orange', [
        ('voBones', 'scorched bones half in the ash'),
        ('voBlob', 'a lumpy blob of cooled lava'),
        ('voSteps', 'three flat basalt stepping stones lying flat in a short row'),
        ('voSword', 'a broken sword stuck in the ash'),
        ('voCrack', 'a small steaming crack in the ground with an orange glow, lying flat'),
        ('voShards', 'a small pile of black obsidian shards')])],
  dun=dict(name='the Magma Cave (dungeon 8F) and the Temple of Fire boss room (8X)', bg='g',
    ban='the lava and fire glow orange',
    tex=('MAGMA CAVE FLOOR', 'dark cave rock floor with a few thin glowing orange lava cracks and a little ash. Even all over: no wall, no edge, '
         'no lava pool.'),
    walls=[('voDWallW', 'a wide section of basalt cave wall with glowing lava seams, about four times a person\'s height, showing its top and two '
            'front faces'),
           ('voDWallN', 'a narrow section of the same wall'),
           ('voDPillar', 'a basalt pillar from floor to ceiling'),
           ('voDLow', 'a LOW edge of black rocks only knee-high, wide, for the front edge of a room (it must never hide a person behind it)'),
           ('voDStairs', 'black stone stairs going down into a glowing doorway'),
           ('voDTempleWall', 'a wide section of a fire temple wall of carved dark stone with fire-bird reliefs (no letters)')],
    props=[('voDAltar', 'THE BOSS ROOM CENTREPIECE: a fire altar with a great flame bowl on a stepped dais, two carved fire-bird pillars beside it'),
           ('voDPool', 'a small lava pool lying flat'),
           ('voDCrystal', 'a big cluster of glowing fire crystals'),
           ('voDBrazier', 'a chained iron brazier with a calm flame'),
           ('voDStatue', 'a fallen statue of a fire guardian'),
           ('voDChains', 'thick chains hanging from a stone ring post')])))

B.append(dict(id='09', th='ดินแดนที่ถูกลืม', en='Forgotten Realm', lv='81–90', px='fg', land='forgotten',
  maps='9A ที่ราบรกร้าง · 9B ป่าผลึก · 9C เมืองโบราณ · 9D หอคอยพังทลาย · 9E หุบเหวเวทมนตร์ · ดัน 9F สุสานราชวงศ์ · บอส 9X พระราชวังร้าง',
  scene=['the Forgotten Realm, a faded ancient kingdom of white marble ruins and crystal trees, in a pale golden twilight — still lit from '
    'the upper left',
    'COLOURS: pale grey-lilac ground, silver-blue grass, white marble with gold trim, violet and cyan crystals that glow softly, a few gold '
    'accents; no green anywhere.',
    'Upper left: the ruins of an ancient city — broken white marble columns with gold bands, a marble arch, a headless statue of a crowned king.',
    'Along the top edge: pale cliffs with violet crystal veins and the stump of a collapsed magic tower, closing the map.',
    'Middle: open barren ground with silver grass — keep it clear and roomy, players fight here. An ancient road of cracked white marble '
    'tiles runs diagonally from the bottom-left corner to the top-right corner.',
    'Right: a forest of crystal trees with violet and cyan crystal leaves, and a pool of softly glowing violet-cyan magic.',
    'Middle left, beside the road: a raised round stone platform with a faint violet glow ring (an old teleport circle), a broken golden '
    'armillary sphere, a dry marble fountain.',
    'Around the edges: crystal clusters, dead white trees with crystal growths, fallen statue heads, marble wall pieces, crystal lamp posts.',
    'Lower right corner: the ground ends at the edge of a chasm with a violet glow rising from below. Lower left: the road comes in between ruins.'],
  tex=[('T1', 'fgDust', 'ดินร้าง (พื้นหลัก)', 'PALE BARREN GROUND',
        'pale grey-lilac dusty ground with fine cracks and a few tiny pebbles, lit from the upper left. Nothing big or eye-catching (it repeats '
        'many times): no path, no crystals, no plants.'),
       ('T2', 'fgSilver', 'หญ้าเงิน (หย่อมสลับ)', 'SILVER GRASS',
        'short pale silver-blue grass growing evenly, a few tiny white flowers. Even all over (the game blends it softly): no path, nothing big. '
        'No green.'),
       ('T3', 'fgMarble', 'ถนนหินอ่อน', 'ANCIENT MARBLE ROAD',
        'cracked white marble tiles laid diagonally at 45 degrees with thin gold seams, some tiles broken, a little lilac dust. Even all over, '
        'because the game cuts it into the shape of each road: no edge, no border.'),
       ('T4', 'fgMagic', 'สระเวท', 'MAGIC POOL',
        'a still liquid glowing softly in violet and cyan swirls with tiny sparkles. Even all over, because the game cuts it into the shape of '
        'each pool: no bank, no reflections.'),
       ('T5', 'fgShards', 'พื้นเศษคริสตัล', 'CRYSTAL SHARD GROUND',
        'pale ground scattered evenly with small violet and cyan crystal shards that catch the light. Even all over: no big crystal.')],
  kit=[('K3', 'ต้นไม้คริสตัล 6 ต้น', 'g', 'crystal trees', ': we look a little down onto them', 'tree', 'the crystals are violet and cyan', [
        ('fgCrystalTreeV', 'a tall tree with a pale trunk and leaves of glowing violet crystal'),
        ('fgCrystalTreeC', 'a tree with leaves of glowing cyan crystal'),
        ('fgCrystalClump', 'a clump of two crystal trees'),
        ('fgDeadTree', 'a dead white tree with crystal growths on its branches'),
        ('fgSapling', 'a small crystal sapling'),
        ('fgGiantCrystal', 'a giant cluster of violet crystals as tall as a tree')]),
       ('K4', 'ซากหินอ่อน 6 ชิ้น', 'g', 'ruins', '', 'dust', 'the marble is white with gold', [
        ('fgColumn', 'a broken white marble column with gold bands'),
        ('fgArch', 'a white marble arch big enough to walk through'),
        ('fgKing', 'a headless marble statue of a king in a long robe'),
        ('fgHead', 'a fallen marble statue head with a crown, half sunk'),
        ('fgWallA', 'a broken marble wall section running from lower left to upper right'),
        ('fgWallB', 'the same wall section running from upper left to lower right')]),
       ('K5', 'ของเวทโบราณ 6 ชิ้น', 'g', 'objects', '', 'dust', 'the glow is violet and cyan, the metal gold', [
        ('fgTower', 'the stump of a collapsed magic tower of white stone with a faint violet rune ring around it (simple marks, no letters)'),
        ('fgCircle', 'a raised round stone platform with a faint violet glow ring on its top (an old teleport circle)'),
        ('fgOrrery', 'a broken golden armillary sphere on a stone stand'),
        ('fgFountain', 'a dry white marble fountain'),
        ('fgLamp', 'a lamp post topped with a glowing cyan crystal'),
        ('fgBanner', 'a tattered royal banner on a gold pole, faded blue with a gold crown shape')]),
       ('K6', 'ผาซีด ขอบเหว ประตูสุสาน 6 ชิ้น', 'g', 'pieces of land', ': we see the top of each piece and its two front faces', 'dust',
        'the crystals are violet', [
        ('fgCliffW', 'a wide section of pale grey-lilac cliff with violet crystal veins, about four times a person\'s height'),
        ('fgCliffN', 'a narrow section of the same cliff'),
        ('fgSpire', 'a tall violet crystal spire'),
        ('fgChasm', 'the broken edge of a chasm — a long piece of pale rock edge with a violet glow rising from below, running from lower left to upper right'),
        ('fgTombGate', 'the gate of a royal tomb — a carved stone doorway with a gold seal, half sunk into a mound (a dungeon entrance)'),
        ('fgRubble', 'a mound of collapsed tower rubble with marble blocks')]),
       ('K7', 'พืชซีด 6 ชิ้น', 'g', 'small plants', ': we look a little down onto them', 'dust', 'the plants are silver, white, cyan or violet', [
        ('fgGrass', 'a tuft of pale silver grass'),
        ('fgGhostFlower', 'a cluster of white flowers that glow softly'),
        ('fgSmallCrystal', 'a few small violet crystals'),
        ('fgDryShrub', 'a dry white shrub'),
        ('fgBlueFlower', 'a cluster of luminous cyan flowers'),
        ('fgSprout', 'small cyan crystal sprouts')]),
       ('K8', 'ของเล็กบนพื้น 6 ชิ้น', 'g', 'small objects', '. Things that lie flat on the ground look squashed, like a flat stone seen from '
        'above at an angle', 'dust', 'the gold is warm yellow', [
        ('fgFragments', 'broken white marble fragments'),
        ('fgCrown', 'a fallen golden crown lying on the ground'),
        ('fgOrb', 'a cracked crystal orb lying on the ground'),
        ('fgTiles', 'three flat marble tiles lying flat in a short row'),
        ('fgArmour', 'old pieces of gold-trimmed armour lying on the ground'),
        ('fgGiantBones', 'the white bones of a giant beast half sunk')])],
  dun=dict(name='the Royal Tomb (dungeon 9F) and the Abandoned Palace boss room (9X)', bg='g',
    ban='the marble is dark with gold, the glow violet',
    tex=('ROYAL TOMB FLOOR', 'polished dark marble floor tiles laid diagonally at 45 degrees with thin gold inlay lines and a little dust. Even '
         'all over: no wall, no edge, no carpet.'),
    walls=[('fgDWallW', 'a wide section of royal tomb wall — dark marble with gold trim and carved reliefs of kings (no letters), about four '
            'times a person\'s height, showing its top and two front faces'),
           ('fgDWallN', 'a narrow section of the same wall'),
           ('fgDPillar', 'a dark marble pillar with gold bands, floor to ceiling'),
           ('fgDLow', 'a LOW edge of fallen marble blocks only knee-high, wide, for the front edge of a room (it must never hide a person behind it)'),
           ('fgDStairs', 'marble stairs going down into a dark doorway with a gold frame'),
           ('fgDPalaceWall', 'a wide section of a palace wall of white marble with tall arched windows and torn banners')],
    props=[('fgDSarco', 'a royal sarcophagus of dark stone with gold decoration'),
           ('fgDThrone', 'THE BOSS ROOM CENTREPIECE: an abandoned golden throne on a high stepped dais, torn royal banners hanging behind it'),
           ('fgDChandelier', 'a fallen crystal chandelier lying broken on the floor'),
           ('fgDTreasure', 'a heap of gold coins with a crown and a jewelled sword'),
           ('fgDKnight', 'a statue of a knight holding a sword point-down'),
           ('fgDCandles', 'a tall candelabrum with calm candle flames')])))

B.append(dict(id='10', th='เขตชายแดน', en='The Last Frontier', lv='91–99', px='fr', land='frontier',
  maps='10A เส้นทางชายแดน · 10B ป้อมร้าง · 10C สนามรบเก่า · 10D กำแพงทวีป · 10E หุบเขาปลายโลก · ดัน 10F ป้อมปราการใต้ดิน · 10X ประตูแห่งดินแดนใหม่ (ปิด)',
  scene=['the Last Frontier, a windswept highland at the edge of the continent, scarred by an old war, on a cool bright afternoon',
    'COLOURS: dry golden-green grass, cool grey-blue stone, dark earth, rusty iron, faded red war banners, white clouds below the cliffs.',
    'Upper left: an abandoned wooden fort — a gate tower, a palisade wall, an army tent, a supply wagon.',
    'Along the top edge: a huge ancient stone wall with battlements and towers (the Continental Wall), about six people tall, closing the map.',
    'Middle: an old battlefield of trampled earth and grass — keep it clear and roomy, players fight here. An old stone road runs diagonally '
    'from the bottom-left corner to the top-right corner.',
    'Right: broken siege engines, spears and shields stuck in the ground, a tattered red war banner.',
    'Middle left, beside the road: a stone watchtower and a broken spiked barricade.',
    'Around the edges: wind-bent lone pines, a dead battlefield tree, grey rocks with lichen, gorse bushes, thistles.',
    'Lower right corner: the land ends at a cliff edge dropping into a sea of white clouds — the end of the world. Lower left: the road comes '
    'in between rocks.'],
  tex=[('T1', 'frGrass', 'หญ้าลมแรง (พื้นหลัก)', 'WINDSWEPT GRASS',
        'short dry grass in golden green and straw gold, all bent the same way by the wind, a few tiny stones. Nothing big or eye-catching (it '
        'repeats many times): no path, no rocks, no flowers.'),
       ('T2', 'frEarth', 'ดินสนามรบ (หย่อมสลับ)', 'SCARRED EARTH',
        'trampled dark earth with hoof prints, boot prints, small stones and a few broken arrow shafts. Even all over: nothing big.'),
       ('T3', 'frRoad', 'ถนนหินเก่า', 'OLD STONE ROAD',
        'worn grey cobblestones with grass in the joints, a few missing stones. Even all over, because the game cuts it into the shape of each '
        'road: no edge, no border.'),
       ('T4', 'frMud', 'โคลนแอ่งน้ำ', 'MUD AND PUDDLES',
        'dark wet mud with shallow puddles that reflect a little sky blue, wheel ruts that are short and soft. Even all over: no edge.'),
       ('T5', 'frRock', 'หินที่ราบสูง', 'ROCKY HIGHLAND',
        'flat grey rock with lichen spots and a little grass in the cracks. Even all over: no cliff edge, no boulder.')],
  kit=[('K3', 'ต้นไม้ที่ราบสูง 6 ต้น', 'm', 'trees', ': we look a little down onto them', 'tree', 'the needles and leaves are green', [
        ('frPine', 'a wind-bent lone pine leaning one way'),
        ('frDeadTree', 'a dead battlefield tree with a broken branch'),
        ('frCypress', 'a tall slim dark cypress'),
        ('frPineClump', 'a clump of two wind-bent pines'),
        ('frSmallTree', 'a small hardy tree with a few leaves'),
        ('frOldTree', 'a big old tree with a hanging lantern on one branch')]),
       ('K4', 'สนามรบ 6 ชิ้น', 'g', 'objects', '', 'earth', 'the banner is faded red, the iron rusty brown', [
        ('frCatapult', 'a broken wooden siege catapult'),
        ('frSpears', 'a cluster of spears and round shields stuck in the ground'),
        ('frBanner', 'a tattered red war banner on a tall pole'),
        ('frBarricadeA', 'a broken spiked wooden barricade running from lower left to upper right'),
        ('frBarricadeB', 'the same barricade running from upper left to lower right'),
        ('frKnight', 'a giant broken stone statue of an armoured knight')]),
       ('K5', 'ป้อมร้าง 6 ชิ้น', 'g', 'objects', ': buildings show two walls and the roof', 'earth', 'the wood is weathered brown', [
        ('frGateTower', 'an abandoned wooden fort gate tower with a closed gate on its left wall'),
        ('frPalisadeA', 'a wooden palisade of sharpened logs running from lower left to upper right'),
        ('frPalisadeB', 'the same palisade running from upper left to lower right'),
        ('frStoneTower', 'a round stone watchtower with a wooden roof'),
        ('frArmyTent', 'a big army tent with a faded red flag'),
        ('frWagon', 'a supply wagon with crates and barrels')]),
       ('K6', 'กำแพงทวีป ผา ขอบโลก 6 ชิ้น', 'm', 'pieces of land', ': we see the top of each piece and its two front faces', 'earth',
        'the grass on top is green, the clouds white', [
        ('frWallW', 'a wide section of the great Continental Wall — huge grey stone blocks with battlements, about six times a person\'s height'),
        ('frWallTower', 'a tower of the same great wall, taller than the wall'),
        ('frCliffW', 'a wide section of grey rock cliff with grass on its top, about four times a person\'s height'),
        ('frEdge', 'the end of the world — a long piece of cliff edge with a sea of white clouds below it, running from lower left to upper right'),
        ('frFortDoor', 'the entrance of an underground fortress — a heavy iron door set into a rocky hill (a dungeon entrance)'),
        ('frGate', 'a giant sealed stone gate with glowing totem carvings (simple shapes, no letters), firmly closed')]),
       ('K7', 'พืชที่ราบสูง 6 ชิ้น', 'm', 'small plants', ': we look a little down onto them', 'earth', 'the flowers are yellow or white', [
        ('frGrass', 'a tuft of dry grass bent by the wind'),
        ('frThistle', 'a cluster of thistles with pale blue heads'),
        ('frWhite', 'a small cluster of white flowers'),
        ('frGorse', 'a golden-yellow gorse bush'),
        ('frReeds', 'a clump of reeds'),
        ('frSapling', 'a small pine sapling')]),
       ('K8', 'ของเล็กบนพื้น 6 ชิ้น', 'g', 'small objects', '. Things that lie flat on the ground look squashed, like a flat stone seen from '
        'above at an angle', 'earth', 'the iron is rusty brown', [
        ('frSword', 'a broken sword stuck in the ground'),
        ('frHelmShield', 'a helmet and a round shield lying on the ground'),
        ('frArrows', 'a cluster of arrows stuck in the ground'),
        ('frSteps', 'three flat stepping stones lying flat in a short row'),
        ('frSkullHelm', 'a skull inside an old dented helmet'),
        ('frRocks', 'a few grey rocks with lichen')])],
  dun=dict(name='the Underground Fortress (dungeon 10F)', bg='g', ban='the iron is dark grey, the fire orange',
    tex=('FORTRESS FLOOR', 'dark grey square stone floor tiles laid diagonally at 45 degrees, worn and cracked, a little straw. Even all over: '
         'no wall, no edge, no carpet.'),
    walls=[('frDWallW', 'a wide section of fortress wall — dark grey stone with iron bands and a torch bracket, about four times a person\'s '
            'height, showing its top and two front faces'),
           ('frDWallN', 'a narrow section of the same wall'),
           ('frDPillar', 'a square stone pillar with an iron brazier on top'),
           ('frDLow', 'a LOW edge of fallen stones only knee-high, wide, for the front edge of a room (it must never hide a person behind it)'),
           ('frDPortcullis', 'a doorway in a stone wall with a raised iron portcullis'),
           ('frDStairs', 'stone stairs going down into a dark doorway')],
    props=[('frDRack', 'a weapon rack with spears and swords'),
           ('frDTable', 'a war council table with a rolled map and figures (no letters)'),
           ('frDBallista', 'a siege ballista'),
           ('frDBarrels', 'a pile of barrels and crates'),
           ('frDBanner', 'a standing war banner'),
           ('frDCell', 'an iron prison cell door set in a small wall section')])))


# ---------------------------------------------------------------------------------------------------------------------------
def foot(f):
    return {'tree': '', 'grass': ', with a few blades of grass growing against its foot', 'moss': ', with a little moss against its foot',
            'sand': ', with a little sand drifted against its foot', 'mud': ', with a little mud against its foot',
            'dust': ', with a little dust and gravel against its foot', 'ash': ', with a little grey ash against its foot',
            'earth': ', with a little earth and grass against its foot', 'snow': ', with a little soft snow piled against its foot',
            'rubble': ', with a little rubble against its foot', 'none': ''}[f]


def scene_box(b):
    s = b['scene']
    r = b.get('ref', {})
    bul = '\n'.join('• ' + x for x in s[2:])
    return ('Draw ONE finished game-scene picture of a map from my 2.5D fantasy MMORPG, as the player would see it — no characters, no '
            'monsters, no animals, no UI, no text.\n\n'
            'LOOK: exactly the rendering of my game in the attached pictures — %s: a stylized 3D game world rendered to look hand-painted; every rock, cliff, tree '
            'and building has solid rounded 3D volume; soft toon shading in 2–3 tones that follows the forms; one warm golden key light from '
            'the upper left, soft cool shadow sides, soft shadows falling to the lower right; thin clean dark-brown hand-drawn outlines on the '
            'main shapes; matte painted textures that read clearly; warm, slightly retro storybook colours. The ground is one smooth continuous '
            'painted surface: different grounds melt softly into each other with no hard lines, no tiles, no grid, and every object sits '
            'firmly on the ground with a soft contact shadow. Not photorealistic, not glossy plastic, not a flat 2D drawing, not pixel art, '
            'no blur, no depth of field. Like a real place: the land has gentle height — raised terraces and banks with sloped earth edges, water sunk into its bed below the grass — and every bridge, building and rock is built into the land, nothing floats or looks like a sticker. This is a DIFFERENT land from %s: copy its rendering, camera and sizes, never %s.\n\n'
            'CAMERA: copy the camera of the attached grey guide picture (picture 2) — copy only its angle and sizes, never its grid lines, '
            'grey blocks or colours. A fixed high isometric game camera looking down at about 38 degrees with the whole world turned 45 '
            'degrees: paths, cliff edges, walls and fences run diagonally across the picture, every building shows two walls and its roof, a '
            'round thing on the ground is an ellipse 1.6 times wider than tall; no perspective (far things are not smaller), no fisheye. '
            'Size: a hero would be about 40 pixels tall, a house door about 50 pixels, a big tree about 220 pixels.\n\n'
            '%s\n\nSCENE — %s:\n%s\n\n'
            'FORMAT: 1536×1024 landscape; the scene fills the whole picture to every edge (no frame, no border, no vignette, no sky). Never '
            'any text, letters, numbers, logo or UI.') % (r.get('p13', 'picture 1 is a real screenshot of my snowy map, picture 3 shows single pieces from it at their real sizes'), r.get('other', 'the snowy map'), r.get('never', 'its snow, pines or Viking buildings'), s[1], s[0], bul)


def tex_box(b, t, title, desc):
    return ('Draw ONE seamless, tileable ground texture for my 2.5D fantasy MMORPG: %s — for the %s map: painted like the ground in the '
            'map picture earlier in this chat (or the attached map picture): same painting style, same colours, same light.\n\n'
            'Seen straight from above: %s\n\n%s\n\n%s\n\n%s') % (title, b['land'], desc, SEAM, TLOOK, TFMT)


def sheet_box(b, kind, view, ft, bg, ban, items, intro=None):
    bgs, never = BG[bg]
    lst = '; '.join('(%d) %s' % (i + 1, d) for i, (_, d) in enumerate(items))
    g = b.get('gtex', 'grass')   # the biome's own ground word in the chunk / face sheets (biome 03: moss)
    if ft == 'tree':
        base = ('each tree stands with the bottom of its trunk at the bottom of the tree; no ground, no mound under it, no cast shadow')
    elif ft == 'chunk':
        base = ('each piece is a patch of the land itself lying flat: its outer edge is %s that thins out into a soft, irregular, natural '
                'edge (no straight cut, no frame, no rim, no raised border), the %s the same colour as the %s texture earlier in this '
                'chat; nothing stands outside the patch, no cast shadow outside it' % (b.get('edge', 'plain ground'), g, g))
    elif ft == 'bare':
        base = ('NO ground at all — each piece stands straight on the flat background: only its own foot (the stone base, the wooden posts, the '
                'bottom of the stones and walls) touches the bottom of the piece; no grass, no earth, no flowers, no paving, no round base, no '
                'platform, no mound, no rim or outline round a base, no cast shadow — my game sets it on its own grass and draws the shadow')
    elif ft == 'face':
        base = ('draw ONLY the front face of the raised ground — earth and rock seen at the camera angle, with a thin fringe of %s hanging '
                'over its top edge: NOTHING above that fringe (no %s top surface — my game shows its own %s up there) and nothing below '
                'the foot of the face except a few small stones touching it; no ground patch, no outline round the whole piece, no cast '
                'shadow; every piece has the SAME face height where it is at full height, and every end at full height is cut straight down '
                'so pieces join end to end into one long unbroken ledge' % (g, g, g))
    elif ft == 'patch':
        base = ('each piece stands on a small patch of its own ground — %s and a little earth round its foot — that thins out into a soft, '
                'irregular, natural edge (no straight cut, no rim, no round base plate); no cast shadow outside it' % b.get('edge', 'grass'))
    else:
        base = 'the bottom of each piece is where it sits on the ground%s; no ground patch around it, no cast shadow' % foot(ft)
    src = intro or ('rendered exactly like the map picture earlier in this chat (or the attached one) and like the single pieces in my '
                    'attached kit picture')
    return ('Draw SIX separate %s for the same %s map, %s: %s\n\n'
            'Seen from the same high isometric game camera (about 38 degrees down, the world turned 45 degrees, no perspective)%s.\n\n'
            'The six %s: %s.\n\n'
            '%s'
            'SHEET: 1536×1024, a 3×2 grid, one piece per cell, centred, as big as the cell allows with empty space all round; %s. '
            'Background: solid flat pure %s, no gradient — never use %s on the pieces (%s). No text, letters or logo.') % (
        kind, b['land'], src, STYLE, view, kind, lst,
        '' if ft in ('bare', 'face') else 'Like a real place: every piece is built into the land — nothing floats, nothing looks like a sticker laid on top.\n\n',
        base, bgs, never, ban)


def dun_boxes(b):
    d = b['dun']
    src = 'for %s, rendered exactly like the map picture earlier in this chat (or the attached one) and like the single pieces in my attached kit picture' % d['name']
    t = ('Draw ONE seamless, tileable ground texture for my 2.5D fantasy MMORPG: %s — for %s: painted in the same style, colours and light as '
         'the map picture earlier in this chat (or the attached map picture).\n\nSeen straight from above: %s\n\n%s\n\n%s\n\n%s') % (
        d['tex'][0], d['name'], d['tex'][1], SEAM, TLOOK, TFMT)
    w = sheet_box(b, 'wall pieces', ': we see the top of each piece and its two front faces', 'rubble', d['bg'], d['ban'], d['walls'], intro=src)
    p = sheet_box(b, 'dungeon objects', '', 'none', d['bg'], d['ban'], d['props'], intro=src)
    return [('D0', 'พื้นดันเจี้ยน', t, b['px'] + 'DFloor'), ('D1', 'ผนัง เสา ทางลง 6 ชิ้น', w, None), ('D2', 'ของในดัน + ชิ้นกลางห้องบอส 6 ชิ้น', p, None)]


def boxes(b):
    out = []
    if b.get('scene'):
        out.append(('S', 'ภาพลองลุค (ส่งกล่องนี้ก่อน)', scene_box(b), None, None))
    for code, name, th, title, desc in b['tex']:
        out.append((code, 'ลายพื้น ' + th, tex_box(b, code, title, desc), [name], None))
    for code, th, bg, kind, view, ft, ban, items in b['kit']:
        bg_th = 'พื้นเขียว' if bg == 'g' else 'พื้นบานเย็น'
        out.append((code, '%s (%s)' % (th, bg_th), sheet_box(b, kind, view, ft, bg, ban, items), [n for n, _ in items], None))
    d = b['dun']
    for code, th, txt, nm in dun_boxes(b):
        items = d['walls'] if code == 'D1' else d['props'] if code == 'D2' else None
        names = [nm] if nm else [n for n, _ in items]
        if code != 'D0':
            th = '%s (%s)' % (th, 'พื้นเขียว' if d['bg'] == 'g' else 'พื้นบานเย็น')
        out.append((code, th, txt, names, None))
    return out


def md_biome(b, only=None):
    L = []
    L.append('## ไบโอม %s %s · %s (Lv %s)' % (b['id'], b['th'], b['en'], b['lv']))
    L.append('ช่องในผัง: %s' % b['maps'])
    if b.get('snow'):
        L.append('ชุดหิมะ iso มีแล้ว 42 ชิ้น + ลายพื้น 6 แบบ (ISO_MAP_TH.md §9–10) → ขอเพิ่มแค่หมู่บ้านร้าง (4D) + ดันถ้ำน้ำแข็ง (4F) + ห้องบัลลังก์ (4X). '
                 'แชตใหม่: แนบ `iso_style_ref.jpg` + `iso_kit_ref.jpg` (ไม่ต้องมีภาพลองลุค — ภาพแมพหิมะคือแบบอยู่แล้ว)')
    else:
        if not b.get('v2'):
            L.append('⚠️ ร่างแรก — จะปรับแบบฉบับ 2 (ผืนพื้น · ความสูง · ชิ้นเฉพาะไบโอม) ก่อนส่ง')
        L.append('แชต ChatGPT ใหม่ 1 แชต: **กล่อง S** แนบ 3 รูป ' + b.get('ref', {}).get('files', '`iso_style_ref.jpg` · `iso_camera_guide.jpg` · `iso_kit_ref.jpg`') + ' → ส่งภาพมาให้ผมดูก่อน · '
                 'ผ่านแล้วส่งกล่องที่เหลือ**ในแชตเดิม**ทีละกล่อง (ถ้าเปิดแชตใหม่ แนบภาพ S ที่ได้ + `iso_kit_ref.jpg`)')
    L.append('')
    for code, th, txt, names, _ in boxes(b):
        if only and code not in only:
            continue
        nm = (' → `%s`' % ' · '.join(names)) if names else ''
        L.append('**%s-%s %s**%s' % (b['id'], code, th, nm))
        L.append('```')
        L.append(txt)
        L.append('```')
        L.append('')
    return '\n'.join(L)


HEAD = """# ชุดภาพแมพ iso 2.5D ของโลกใหม่ — พรอมต์ ChatGPT (สร้างจาก `tools/iso_world_prompts.py` อย่าแก้มือ)

เจ้าของ 2026-11-29: "ทำแมพใหม่ได้ไหม อาร์ทสไตล์แบบแมพหิมะที่ทำใหม่ ทำให้เนียนๆสวยๆ ขอพร้อมเจนรูปหน่อย"
→ ได้ = ทำแบบแมพหิมะ isoField ทุกไบโอม: เจน **ชุดชิ้นส่วน** (ลายพื้นต่อกันไม่เห็นรอย + ของตั้ง 6 ชิ้นต่อแผ่น) แล้วโค้ดประกอบเป็นแมพกี่แมพก็ได้
(วิธีเดียวกับ ISO_MAP_TH.md §8–11) · ความเนียนมาจากโค้ด: ลายพื้นหลายแบบกลืนกันขอบนุ่ม, ทางเดินขอบนุ่ม, เงาแดด + เงาติดพื้นทุกชิ้น (isoAO), ของวางตามกติกา (§11)

## ใช้ยังไง
- **1 ไบโอม = 1 แชต ChatGPT ใหม่** · ส่ง **S (ภาพลองลุค)** ก่อน แนบ 3 รูป: `tools/ref/iso_style_ref.jpg` (ภาพจริงจากแมพหิมะในเกม) · `tools/ref/iso_camera_guide.jpg` (มุมกล้อง/ขนาด) · `tools/ref/iso_kit_ref.jpg` (ชิ้นเดี่ยวของชุดหิมะตามขนาดในเกม) — ทั้ง 3 เป็นงานของเราเอง
- ส่งภาพ S มาให้ผมดู → ผ่านแล้วส่ง T1–T5 · K3–K8 · D0–D2 **ในแชตเดิม** ทีละกล่อง (กล่องพูดถึง "the map picture earlier in this chat")
- ทุกกล่องครบในตัว ไม่ต้องส่ง 'prompt 0' · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT
- ต่อไบโอม: 1 ภาพลองลุค + 5 ลายพื้น + 6 แผ่นของตั้ง (36 ชิ้น) + ดันเจี้ยน (1 ลายพื้น + 12 ชิ้น รวมชิ้นกลางห้องบอส)
- เมือง T1–T5 ยังไม่ทำ (เจ้าของจะออกแบบธีมเมืองใหม่เอง) · ไบโอม 04 หิมะใช้ชุดเดิม + ขอเพิ่มหมู่บ้านร้าง/ถ้ำน้ำแข็ง

## ฉบับ 2 (เจ้าของ 17:56 'สะพานพอเอามาวางแล้วน่าจะลอยๆ อยากให้เป็นแบบของจริงแบบแรคนารอค · ของบางชิ้นเหมือนแมพหิมะแค่เปลี่ยนธีม')
- ของที่เป็น "ส่วนหนึ่งของแผ่นดิน" เจนเป็น **ผืนพื้น** ทั้งชิ้น ไม่ใช่ของตั้ง: บ่อ · ไร่ · แปลงผัก · ตาน้ำ · ดงดอกไม้ · ทางเกวียน → ขอบนอกเป็นหญ้าที่บางลงจนหมด เกมวางบนชั้นพื้นแล้วทำขอบให้นุ่มกลืนกับลายหญ้า
- แผ่นดินมี **ความสูง** แบบ RO: ขั้นเนินยาว 2 ทิศ + มุม + ทางลาด (แทนผาหินแบบแมพหิมะ), ปากถ้ำฝังอยู่ในเนิน, หินโผล่จากพื้นหญ้า
- **ชิ้นเฉพาะไบโอม** แทนชุดเดียวกับหิมะ (ท่อนไม้ ตอ หินเหยียบ ฯลฯ ตัดออก): ไบโอม 01 ได้กังหันบนเนิน บ้านไร่มีลาน โรงฟาง วงหินตั้ง ศาลข้างทาง รังผึ้ง
- **สะพาน** (เจ้าของ 18:09 ส่งภาพสะพานไม้ยาว: 'แนวนี้ไม่ใช่แบบกิ๊กก๊อก'): ชุดสะพานยาวใช้ร่วมทุกไบโอม (BR1 พื้นสะพานต่อกันตามยาว + BR2 เสา) แทนทางข้ามแม่น้ำในผืนพื้น · สะพานเฉพาะไบโอมในร่างแรก (foBridge rkBridge voBridge swLogBridge) จะเปลี่ยนเป็นพื้นสะพานแบบเดียวกันตอนปรับไบโอมนั้น
- ไบโอม 01 ปรับแล้ว (ใช้ S + K3–K8 ฉบับนี้ · T1–T5 + D0–D2 เหมือนเดิม) · **ไบโอม 02–10 ยังเป็นร่างแรก — ปรับแบบเดียวกันก่อนส่งทุกครั้ง**

## ฉบับ 3 (เจ้าของ 19:44 'ของชุดแบบนี้ทำให้ลอย ให้เจนใหม่ได้นะ แก้จะเสียเวลาเยอะ')
- K4 ฉบับแรกมีเกาะหญ้ากลมๆ มีขอบดิน มีเส้นขอบใต้ทุกชิ้น (คำว่า 'patch' ในกล่องเดิมสั่งให้มีเอง) → **K4 ใหม่ = ไม่มีพื้นเลย** มีแต่ตัวอาคารยืนบนพื้นหลัง เกมวางบนหญ้าของแมพเองแล้วทำเงา
- K6 ฉบับแรกเป็นเกาะหญ้ายกสูง (หญ้าด้านบน + กระโปรงหญ้า + เส้นขอบ) → **K6 + K6b ใหม่ = วาดเฉพาะหน้าผาดินของขอบเนิน** มีหญ้าห้อยบางๆ ที่ขอบบน ไม่มีผิวหญ้าด้านบน ไม่มีหญ้าด้านล่าง (แบบหน้าผาในแมพ RO) → หญ้าบนเนินกับหญ้าล่างเป็นลายพื้นเดียวกันของแมพ เนินจึงกลืนกับพื้น · ชิ้นตรงสูงเท่ากัน ปลายตัดตรงต่อกันเป็นแนวยาว + ชิ้นปลายลาด มุมนอก มุมใน ทางขึ้น ปากถ้ำ น้ำตก
- ระหว่างรอ: ชิ้นเดิมในเกมแก้ด้วยโค้ดแล้ว (ฐานเกาะหญ้าค่อยๆ จางเข้าหญ้าแมพ, สันหินที่ยืนโดดๆ เปลี่ยนเป็นปากถ้ำในเนินป่า)
- เขียนแบบฉบับ 3 แล้ว (ส่งได้เลย): **01 ทุ่งหญ้า · 02 ป่าใหญ่ · 03 ป่าโบราณ** (03 = 20 กล่อง: ซากวิหาร / ต้นไม้ยักษ์ / ซากหมู่บ้าน ไม่มีฐาน 3 แผ่น, ผืนพื้น, ขอบเนินเป็นกำแพงขั้นหินโบราณมีรากไม้, ของในน้ำ, ของเพิ่มในเขาวงกตราก) · 05–10 ยังเป็นร่างแรก

## ลำดับแนะนำ
01 ทุ่งหญ้า (จุดเริ่ม ผู้เล่นเห็นก่อน) → 02 ป่าใหญ่ → 03 ป่าโบราณ → 05 ทะเลทราย → 06 บึง → 07 หุบเขาหิน → 08 ภูเขาไฟ → 09 ดินแดนที่ถูกลืม → 10 ชายแดน → 04 ส่วนเพิ่ม
ระหว่างรอ ผมสร้างแมพไบโอม 04 (หิมะ) จากชุดเดิมได้เลย

## ประโยคแก้รูป (ต่อท้ายแล้วส่งในแชตเดิม)
- ไม่ทแยง / กล้องต่ำ → `Redo: the same picture with the isometric camera of the grey guide — the world turned 45 degrees so paths and walls run diagonally, seen from higher above.`
- แบน 2D → `Redo: make it look more like a 3D game world — stronger rounded volume and soft 3D shading, keep the hand-drawn outlines.`
- เหมือนจริง / มันไป → `Redo: less realistic — matte painted textures, simple soft toon shading, clean hand-drawn outlines.`
- ลอกหิมะ/สนมาจากรูปอ้างอิง → `Redo: this land has no snow and no pine trees — keep only the rendering style of the reference.`
- ของใหญ่/เล็กไป → `Redo: everything smaller (bigger) — a person would be about 40 pixels tall and a door about 50 pixels.`
- ลายพื้นเห็นรอยต่อ / มีของใหญ่ → `Redo: smaller even details all over, nothing big, and it must tile seamlessly on all four edges.`
- แผ่นชิ้นมีพื้น/เงา → `Redo: each piece alone on the flat background, no ground patch and no shadow under it.`
- ยังมีเกาะหญ้า/เนินใต้ชิ้น (K4) → `Redo: no ground under any piece — no grass island, no mound, no round base, no outline under it; only the building itself standing on the flat background.`
- ขอบเนินมีหญ้าด้านบน/ด้านล่าง (K6) → `Redo: draw only the earth face of the bank with a thin fringe of grass hanging over its top edge — no grass surface on top, no grass and no outline under it.`
- สีพื้นหลังไปติดบนชิ้น → `Redo: never use the background colour on the pieces.`

## ตอนรูปมา (ผมทำ)
- ตัดด้วย `tools/iso_art.py` (เพิ่มตาราง SHEETS / P ต่อไบโอม · ชื่อชิ้นตามที่เขียนไว้ใต้ชื่อกล่อง) → `maps/iso/<ชื่อ>.webp` + `maps/iso-cat.js`
- ลายพื้น: `seamless_tex.py` + บีบแนวตั้ง ×0.62
- ผืนพื้น (K5): วางบนชั้นพื้น ขอบ alpha นุ่ม ~30 px · แม่น้ำ = ลายน้ำ T4 ตัดตามเส้นแม่น้ำ + ตลิ่ง/เงาด้วยโค้ด · สะพาน = BR1 วางตามแนวข้ามน้ำ (cfg.bridges) + เงาบนน้ำ + ตอม่อ/เสาหัวสะพานจาก BR2 + ช่องเดินผ่านน้ำ · ขั้นเนิน (K6): หน้าลาดเป็นเส้นชน เดินขึ้นได้ตรงทางลาด
- สร้างแมพของแต่ละช่องในผังทีละไบโอม (กติกาวางของแบบ isoField: ป่าเป็นผืน ขอบนุ่ม, ของเล็กอยู่ที่ของมันควรอยู่, เงาติดพื้น) แล้วเปลี่ยนช่องในโลก (`tools/world/build_v1.py` MAP) จากแมพเก่าเป็นแมพใหม่ · ภาพจากในเกมส่งให้ดูก่อนทุกไบโอม

"""


# ---------------------------------------------------------------------------------------------------------------------------
# shared bridge kit (owner 2026-11-29 18:09: his RO screenshot of a long plank bridge over a lake + 'สะพานที่อยากได้คือแนวนี้ไม่ใช่แบบ
# กิ๊กก๊อก'). The deck is a top-down strip (seamless lengthwise) that the game lays along any path over water, tilts to the camera,
# gives a thickness band + a shadow on the water; posts / piles are upright pieces planted along it. Described in words only — never
# attach or commit his screenshot (other people's art).
# ---------------------------------------------------------------------------------------------------------------------------
BRIDGE_DECK = (
    'Draw ONE long wooden bridge deck for my 2.5D fantasy MMORPG, seen STRAIGHT FROM ABOVE like a ground texture (the game lays it flat '
    'over the water and tilts it to its camera itself). Painted like my game in the attached pictures: a hand-painted stylized game '
    'texture, soft painted shading in 2–3 tones, matte, warm slightly retro storybook colours; not photorealistic, not pixel art.\n\n'
    'THE BRIDGE — big, heavy and solid, a real bridge strong enough for a crowd, never a flimsy little footbridge. The deck runs straight '
    'from the left edge of the picture to the right edge and is made of about 22 thick, wide wooden planks laid side by side ACROSS it '
    '(each plank runs from the top side of the deck to the bottom side): weathered grey-brown wood with clear grain, knots, a few cracks '
    'and old nail holes, every plank a slightly different shade and a slightly different length, so the plank ends stick out unevenly '
    'past both sides. Under the plank ends a long round log beam runs along each side, and a thick twisted rope (dull olive-tan hemp) '
    'ties every plank to the log in a chunky criss-cross X lashing, knot after knot, all along both sides. Narrow dark gaps between the '
    'planks. From side to side the deck is about as wide as five people standing side by side and fills about the middle third of the '
    'picture height.\n\n'
    'LIGHT: soft even light from straight above, only small soft shadows in the gaps between the planks and under the rope (the game '
    'turns the bridge in every direction, so no strong light from one side).\n\n'
    'SEAMLESS LENGTHWISE: the left and right edges join perfectly so the deck repeats end to end with no seam — the planks, the logs and '
    'the rope lashing carry on across the edge at the same height. Straight and level: no curve, no posts, no railing, no water, no '
    'ground, no shadow outside the deck.\n\n'
    'FORMAT: 1536×1024 landscape. Everything above and below the deck is solid flat pure magenta (#FF00FF), no gradient — never use '
    'magenta, pink or purple on the bridge. No text, letters or logo.')
BRIDGE_POSTS = (
    'Draw SIX separate bridge pieces for my 2.5D fantasy MMORPG — the posts and supports of a long, heavy plank bridge (thick weathered '
    'grey-brown timber, thick twisted rope of dull olive-tan hemp), rendered exactly like the single pieces in my attached kit picture: '
    + STYLE + '\n\n'
    'Seen from the same high isometric game camera (about 38 degrees down, the world turned 45 degrees, no perspective): we see the top '
    'of each post and two of its sides.\n\n'
    'The six pieces: (1) a tall thick square timber post for a bridge end, weathered, its top cut at a slant, a thick rope wound round '
    'its middle with a big knot and a loose rope end hanging; (2) the same post with a short iron arm and a small iron lantern hanging '
    'from it; (3) a thick round log pile — the top of a pile standing in water: flat sawn top showing tree rings, a band of rope round '
    'it, its bottom cut straight across where the water line will be; (4) two piles of different heights lashed together with rope, '
    'bottoms cut straight across the same way; (5) a sturdy wooden signpost with two blank arrow boards (no letters); (6) a little heap '
    'of supplies left at a bridge end: a big coil of thick rope, a small wooden crate and a wooden bucket.\n\n'
    'Big and solid, never flimsy: heavy timbers and thick rope. Like a real place: every piece is built to stand in the land or the '
    'water — nothing floats.\n\n'
    'SHEET: 1536×1024, a 3×2 grid, one piece per cell, centred, as big as the cell allows with empty space all round; the bottom of each '
    'piece is where it stands; no ground patch, no water, no ripples, no cast shadow. Background: solid flat pure magenta (#FF00FF), no '
    'gradient — never use magenta, pink or purple on the pieces. No text, letters or logo.')
BRIDGE = [('BR1', 'พื้นสะพานยาว (ลายต่อกันตามยาว · พื้นบานเย็น)', BRIDGE_DECK, ['brDeck']),
          ('BR2', 'เสาหัวสะพาน เสาตอม่อ ป้าย กองเชือก 6 ชิ้น (พื้นบานเย็น)', BRIDGE_POSTS,
           ['brPostA', 'brPostB', 'brPier1', 'brPier2', 'brSign', 'brCoil'])]


def md_bridge(only=None):
    L = ['## ชุดสะพานยาว (ใช้ได้ทุกไบโอมที่มีน้ำ)',
         'เจ้าของ 18:09 ส่งภาพสะพานไม้ยาวข้ามทะเลสาบในเกมอื่น + "สะพานที่อยากได้คือแนวนี้ไม่ใช่แบบกิ๊กก๊อก" → สะพานกว้าง หนัก ยาวข้ามน้ำ '
         '(ห้ามแนบ/เก็บภาพนั้น — บรรยายเป็นคำแล้ว). ไม่เจนสะพานเป็นชิ้นเดียว แต่เจน **พื้นสะพานมองจากบน ลายต่อกันตามยาว** '
         'ให้เกมวางตามแนวทางเดินข้ามน้ำยาวเท่าไหร่ ทิศไหนก็ได้ + เสาตั้งแยก',
         'ส่งในแชตเดียวกับไบโอม 01 หลังภาพ S ผ่าน (หรือแชตใหม่ แนบ `iso_style_ref.jpg` + `iso_kit_ref.jpg`)',
         'เกมทำเอง: บีบพื้นสะพานตามมุมกล้อง หมุนตามแนว ตัดหัวท้ายตรงร่องไม้ · แถบความหนาไม้ด้านหน้า · เงาสะพานบนน้ำ · ตอม่อ (BR2-3/4) '
         'ปักใต้ขอบทั้งสองข้างเป็นระยะ มีวงน้ำรอบเสา · เสาหัวสะพาน (BR2-1/2) คู่ละปลาย ปลายพื้นวางบนตลิ่งต่อเป็นทางดิน · '
         'เดินบนสะพานได้ (ตัดช่องเดินผ่านน้ำตามแนวสะพาน)', '']
    for code, th, txt, names in BRIDGE:
        if only and code not in only:
            continue
        L.append('**%s %s** → `%s`' % (code, th, ' · '.join(names)))
        L.append('```')
        L.append(txt)
        L.append('```')
        L.append('')
    return '\n'.join(L)


def main():
    a = sys.argv[1:]
    if a and a[0] == 'single' and a[1] == 'br':
        print(md_bridge(set(a[2].split(',')) if len(a) > 2 else None))
        return
    if a and a[0] == 'single':
        bid = a[1]
        only = set(a[2].split(',')) if len(a) > 2 else None
        b = next(x for x in B if x['id'] == bid)
        print(md_biome(b, only))
        return
    order = ['01', '02', '03', '05', '06', '07', '08', '09', '10', '04']
    doc = HEAD + md_bridge() + '\n' + '\n'.join(md_biome(next(x for x in B if x['id'] == i)) for i in order)
    open(R + 'ISO_WORLD_PROMPTS_TH.md', 'w').write(doc)
    n = sum(len(boxes(b)) for b in B) + len(BRIDGE)
    print('ISO_WORLD_PROMPTS_TH.md', n, 'boxes', len(doc), 'chars')


if __name__ == '__main__':
    main()
