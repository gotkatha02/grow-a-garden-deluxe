"""UI art prompts (owner 2026-12-20 00:40 "ขอพรอมต์เจนหน้า UI ด้วย").

Pictures the owner generates to replace the code-drawn parts of the menus (home.html) and the battle result screen:
icon sheets and UI pieces on flat magenta (Claude keys them out), full backgrounds for each screen (no cutting).
Every card = ONE copy box. Writes prompts/ui_art.md and docs/ui_prompts.html.
"""
import html, json

POS = ['top-left', 'top-middle', 'top-right', 'middle-left', 'centre', 'middle-right', 'bottom-left', 'bottom-middle', 'bottom-right']
POS4 = ['top-left', 'top-right', 'bottom-left', 'bottom-right']

MAG = ('on one flat solid pure magenta (#FF00FF) background, each piece centred in its own cell with wide empty magenta space around it, '
       'nothing touching another piece or the image edge, no grid lines or cell borders, no text, no letters, no numbers. The magenta stays perfectly '
       'flat: no glow, no shadow, no gradient, no sparkles on it, and never use that magenta inside the pieces. ')
ICON_STYLE = ('Style: clean 2D chibi game icon art like modern anime gacha game UI icons, a bold dark-brown outline around each whole piece, '
              'flat cel shading with crisp highlights, rich matte colours, readable at 40 pixels, all pieces the same size and the same lighting '
              'from the top left. The game is set in a tiny insect-scale forest world, so things look hand-made from natural materials '
              '(beetle shell, seed pods, acorns, leaves, brass, stone). ')
KIT_STYLE = ICON_STYLE.replace('readable at 40 pixels, all pieces the same size and the same lighting', 'all pieces in one matching set with the same lighting')
BG_STYLE = ('Polished painterly hand-painted 2D mobile gacha game background, soft light, matte colours, gentle depth of field at the edges, '
            'the same cosy chibi fantasy style as a game about tiny insect heroes in a forest. ')
NOTXT = 'Wide image 16:9, 1920x1080, no text, no letters, no UI, no characters. '


def grid9(what, cells, extra='', style=None):
    lst = '; '.join(f'{i + 1} {POS[i]}: {c}' for i, (_, c) in enumerate(cells))
    return (f'Square image 1:1, 1024x1024, a sprite sheet of nine separate {what} arranged in a 3x3 grid ' + MAG + (style or ICON_STYLE) + extra +
            f'Pieces in reading order, left to right, top to bottom: {lst}. Keep every piece clearly different from the others.')


# (card id, title, where it is used, kind, [(Thai name, English description)] or None, prompt)
CARDS = []

MENU = [('ฮีโร่', 'a small knight helmet shaped like a rhinoceros-beetle head with a golden horn crest and a tiny star on the brow'),
        ('จัดทีม', 'three small round shields overlapping side by side, red, blue and yellow, with a little pennant flag rising behind them'),
        ('กระเป๋า', 'a brown leather satchel with a leaf-shaped clasp, a violet gem and a rolled scroll peeking out of the top'),
        ('คู่มือ', 'an open storybook with a green leaf bookmark and a tiny glowing firefly above the blank pages'),
        ('จดหมาย', 'a cream envelope sealed with a red wax seal pressed in the shape of a leaf'),
        ('ตั้งค่า', 'a brass cogwheel with a small acorn cap set in its centre'),
        ('ร้านค้า', 'a little market stall with a striped red-and-cream awning, a gold coin and a honey jar on the counter'),
        ('ภารกิจ', 'a wooden notice board on two twig legs with one blank paper pinned by a red thorn and three bold tick marks beside it'),
        ('ซัมมอน', 'a glowing violet-blue crystal orb floating above a small carved stone pedestal with sparkles around it')]
CARDS.append(('u1', 'ไอคอนเมนู 9 อัน', 'ปุ่มข้าวหลามตัดในล็อบบี้ (ฮีโร่ จัดทีม กระเป๋า คู่มือ) ปุ่มกลมขวา (จดหมาย ตั้งค่า) ป้ายสถานที่ (ร้านค้า ภารกิจ ซัมมอน) และหัวแท็บ',
              'grid', MENU, grid9('menu icons for a mobile game', MENU)))

CUR = [('เหรียญ', 'a thick gold coin with a raised leaf emblem, seen at a slight angle'),
       ('คริสตัล', 'a faceted sky-blue crystal like a cut diamond with one bright highlight'),
       ('ตั๋วซัมมอน', 'a violet ticket with round notches cut into both short sides and a gold star stamped in the middle'),
       ('ผงเจม', 'a small cloth pouch open at the top, spilling sparkling violet crystal dust'),
       ('หนังสือ EXP เล็ก', 'a small thin light-blue book with one silver star on the cover'),
       ('หนังสือ EXP กลาง', 'a thicker sky-blue book with silver corners and two silver stars on the cover'),
       ('หนังสือ EXP ใหญ่', 'a big heavy golden tome with three gold stars, a red ribbon bookmark and a soft glow'),
       ('หินทะลวง', 'a rough amber-orange stone with a glowing upward arrow rune carved into it'),
       ('หีบรางวัล', 'a small wooden treasure chest with brass bands, the lid slightly open with golden light spilling out')]
CARDS.append(('u2', 'เงินและวัตถุดิบ 9 อัน', 'ป้ายเงินบนหัวทุกหน้า ร้านค้า ซัมมอน แท็บวัตถุดิบในกระเป๋า รางวัลภารกิจและจดหมาย',
              'grid', CUR, grid9('currency and material icons for a mobile game', CUR)))

ELE = [('ไฟ', 'fire: a red-orange badge with a bold flame'),
       ('ลม', 'wind: a jade-green badge with three curling wind swirls'),
       ('พิษ', 'poison: a violet badge with an acid-green dripping drop and two small bubbles'),
       ('ดิน', 'earth: an amber-brown badge with a sturdy rock mountain'),
       ('สายฟ้า', 'lightning: a deep violet badge with a bright yellow zig-zag bolt'),
       ('น้ำแข็ง', 'ice: an icy cyan badge with a six-point snowflake'),
       ('น้ำ', 'water: an ocean-blue badge with a water drop over a small wave'),
       ('แสง', 'light: a radiant gold-white badge with a sun burst'),
       ('มืด', 'dark: a deep violet-black badge with a silver crescent moon and a tiny star')]
CARDS.append(('u3', 'ธาตุ 9 ธาตุ', 'จุดธาตุบนการ์ดฮีโร่ ป้ายบนหัวศัตรูในฉากสู้ หน้าจัดทีม หน้าฮีโร่',
              'grid', ELE, grid9('element badges for a mobile game', ELE,
                                 'Each piece is a round enamel badge with a thin gold rim, filled with the element colour, with one bold white-edged symbol in the middle. ')))

LINE = [('สายแผล', 'a violet thorn piercing a glowing purple wound drop'),
        ('สายส่งไม้', 'a sky-blue signal flare rocket bursting into a small star at its tip'),
        ('สายทุบเกราะ', 'a cracked steel armour plate shard throwing orange sparks'),
        ('สายมงกุฎ', 'a golden crown with five small jewels set around its band'),
        ('สายรับแทน', 'a sandstone-brown shield with a burning red ember of rage in its centre'),
        ('สายขบวนการ', 'a small brass lantern whose flame shows five colours: red, blue, green, yellow and pink'),
        ('พลังงาน', 'a glowing cyan energy drop with a tiny lightning spark'),
        ('แต้มทีม', 'a gold star medallion with a bright sparkle'),
        ('ป้องกัน', 'a round silver-blue shield raised up with a small white sparkle')]
CARDS.append(('u4', 'สาย 6 สาย + พลังงาน แต้มทีม ป้องกัน', 'ป้ายสายในหน้าฮีโร่และจัดทีม แถบพลังของสายในฉากสู้ ตัวเลขพลังงาน แต้มอัลติ และปุ่มป้องกัน',
              'grid', LINE, grid9('combat symbol icons for a mobile game', LINE,
                                  'Each piece is just the object itself, with no badge, disc or frame behind it. ')))

KIT = [('ปุ่มข้าวหลามตัด', 'a diamond-shaped button: deep navy-violet enamel face, a thick gold rim and a small gold leaf ornament on the top corner, the face empty'),
       ('ปุ่มกลม', 'the same style as a round button: navy-violet enamel face with a thick gold rim, the face empty'),
       ('ปุ่มหลักสีทอง', 'a wide rounded-rectangle main action button about three times wider than tall, glossy warm gold, lighter top half, darker gold rim, the face empty'),
       ('ปุ่มรองสีขาว', 'a wide rounded-rectangle secondary button about three times wider than tall, creamy white with a thin gold rim, the face empty'),
       ('กรอบการ์ดฮีโร่', 'a square card frame with a gold rim and a tiny gem at each corner, the centre empty dark navy'),
       ('ลายมุมกรอบ', 'a gold filigree corner ornament of curling leaves and a beetle-shell stud, made for the top-left corner of a panel'),
       ('ป้ายชื่อ', 'a wide title plaque about four times wider than tall, navy with gold trim and pointed ends, the face empty'),
       ('หมุดแผนที่', 'a map pin marker: a gold teardrop pin with an empty dark round centre'),
       ('ป้ายล็อก', 'a small round navy badge with a gold padlock')]
CARDS.append(('u5', 'ปุ่มและกรอบ', 'หน้าปุ่มทุกปุ่ม (ข้าวหลามตัด กลม ปุ่มหลักทอง ปุ่มรองขาว) กรอบการ์ดฮีโร่ ลายมุมกรอบหน้าต่าง ป้ายชื่อ หมุดและล็อกบนแผนที่',
              'grid', KIT, grid9('blank game UI pieces (buttons and frames) for a mobile game', KIT,
                                 'The straight edges of the wide buttons and the plaque are plain and even so they can be stretched; all ornaments sit at the ends or corners. ', KIT_STYLE)))

LOB = [('ร้านค้า', 'shop: a market stall made from half a walnut shell and twigs, a striped red-and-cream leaf awning, honey jars and seed sacks on the counter, a small hanging lantern'),
       ('บอร์ดภารกิจ', 'mission board: a notice board made from a flat piece of bark on two twig posts, several blank paper notes pinned with thorns, a small brass bell on top'),
       ('ศาลซัมมอน', 'summon shrine: a ring of small round pebbles around a glowing violet-blue magic circle on the ground, a crystal orb floating above a carved acorn-cap altar in the middle, fireflies around it'),
       ('ประตูออกผจญภัย', 'adventure gate: a small arch of two bent green stems tied with a leaf, a wooden arrow signpost pointing right, a tiny backpack and a lantern leaning on it')]
CARDS.append(('b1', 'ล็อบบี้ · สิ่งก่อสร้าง 4 หลัง', 'วางบนสวนในล็อบบี้แทนป้ายตอนนี้ แตะแล้วไปร้านค้า ภารกิจ ซัมมอน แผนที่',
              'grid4', LOB,
              'Square image 1:1, 1024x1024, a sprite sheet of four separate small buildings for an isometric mobile game lobby, arranged in a 2x2 grid '
              + MAG + 'Polished 3D mobile gacha game diorama look (soft global illumination, ambient occlusion, painterly hand-painted textures, matte colours), '
              'true isometric 2:1 camera from high above, about 30 degrees down, light from the top left, matching a tiny-insect-scale home garden. '
              'Each building is about twice as tall as a chibi insect hero, built by insects from garden things, standing on its own small patch of soil '
              'and moss. Buildings: ' + '; '.join(f'{i + 1} {POS4[i]}: {d}' for i, (_, d) in enumerate(LOB)) + '. No characters, no signs with words.'))

CARDS.append(('b2', 'แผนที่เกาะ 1', 'พื้นหลังหน้าแผนที่แทนกระดาษตอนนี้ ผมวางปุ่มโซน 1-1 ถึง 1-6 ลงบนจุดในภาพ', 'bg', None,
              NOTXT + 'A hand-painted fantasy storybook map of one small forest island seen from above with a slight tilt, like an illustrated world map '
              'in a mobile gacha game, warm parchment-coloured sea and a soft coastline at the edges. A winding dirt path with small stepping stones runs '
              'across the island from the lower left to the upper right and links six landmark places in a zig-zag: 1 lower left, a cosy vegetable and '
              'fruit garden with a wooden picket fence, a little greenhouse and giant tomatoes; 2 upper left of centre, a sunny forest clearing ringed by '
              'giant tree trunks; 3 lower centre, a meadow of giant mushrooms with small glowing purple spots; 4 upper right of centre, a stream winding '
              'between huge tangled tree roots, its water turning purple; 5 lower right, a dark cave mouth draped with glowing spider webs; 6 top right, an '
              'enormous ancient mother tree strangled by dark roots and purple shadow mold, a cocoon glowing in its branches. The island darkens from left '
              'to right: sunny and green on the left, swallowed by creeping purple-black shadow mold with glowing spores on the right. Each landmark is a '
              'small clear diorama about one tenth of the image wide. Keep the top 12 percent of the image and the bottom centre calm and simple. ' + BG_STYLE))

CARDS.append(('b3', 'ซัมมอน · ฉากหลัง', 'พื้นหลังหน้าซัมมอน ตัวเฝ้าศาลยืนในวงเวทย์ซ้าย แบนเนอร์อยู่ขวา', 'bg', None,
              NOTXT + 'Background for the summon screen: a mystical summoning glade deep in a night forest at tiny-insect scale. On the left of centre, a ring '
              'of standing pebble stones and seed pods around a large glowing magic circle of violet-blue light on mossy ground, empty in the middle, '
              'with streams of sparkles rising. The right half is calmer: giant ferns, mushrooms and a moonlit flower bud slowly opening, softly '
              'blurred and darker. Moonlight from the top right, fireflies, drifting light motes, deep violet, indigo and teal '
              'colours with gold sparkles. ' + BG_STYLE))

CARDS.append(('b4', 'หน้าฮีโร่ · ฉากหลัง', 'พื้นหลังหน้าฮีโร่และผังพรสวรรค์ ฮีโร่ยืนบนแท่นกลาง แผงข้อมูลซ้ายขวา', 'bg', None,
              NOTXT + 'Background for the hero detail screen: inside a cosy hall carved into a giant hollow tree at night. In the centre bottom, a round '
              'wooden stage made from a cut tree-ring slice with a faint glowing rune circle on it, lit by a soft warm spotlight from above, '
              'empty on top. The left and right thirds are darker and simple, with softly blurred shelves of scrolls, seed jars and hanging leaf banners. Deep violet and indigo tones with warm amber lantern glows and dust motes in the spotlight. ' + BG_STYLE))

CARDS.append(('b5', 'จัดทีม · ฉากหลัง', 'พื้นหลังหน้าจัดทีม ฮีโร่ 4 ตัวยืนแถวกลาง หน้าศัตรูอยู่บนกลาง', 'bg', None,
              NOTXT + 'Background for the team setup screen: a camp at the edge of the forest at dusk before an adventure, seen from a slightly high front '
              'angle. Across the middle band, flat open mossy ground kept completely empty. Behind them a path leads into a '
              'misty purple forest at the top centre. On the far left and right, small leaf tents, a campfire, backpacks and lanterns. Warm orange dusk '
              'light from the left, cool purple mist on the right. ' + BG_STYLE))

CARDS.append(('b6', 'กระเป๋า ร้านค้า ภารกิจ จดหมาย · ฉากหลัง', 'พื้นหลังหน้าที่เป็นกรอบหน้าต่าง (กระเป๋า ร้านค้า ภารกิจ จดหมาย ตั้งค่า คู่มือ)', 'bg', None,
              NOTXT + 'A soft background for inventory and shop menus: inside a cosy storeroom in a hollow tree at night, wooden shelves with seed jars, '
              'honey pots, rolled scrolls, glowing gems and small crates, warm lantern light. The whole image is softly out of focus and darkened toward '
              'navy and indigo so white menu panels on top stay easy to read, with no bright spot in the centre. ' + BG_STYLE))

RES = [('ปีก', 'top half: one large symmetric pair of spread wings made of golden-white feathers and leaf shapes, an empty gap in the middle for a title, about 80 percent of the image wide'),
       ('ดาวทอง', 'a shiny gold five-point star with a bright highlight'),
       ('ดาวว่าง', 'the same star empty: dull dark grey-blue'),
       ('มงกุฎบอส', 'a small golden crown with a green jewel'),
       ('ริบบิ้น', 'a long red-and-gold ribbon banner with a blank centre'),
       ('ธงแพ้', 'a torn grey-blue cloth banner hanging from a broken twig')]
CARDS.append(('b7', 'หน้าผลการต่อสู้ · ชิ้นส่วน', 'ปีก ดาว มงกุฎ ริบบิ้น ตอนชนะ และธงขาดตอนแพ้ แทนที่วาดด้วยโค้ดตอนนี้', 'parts', RES,
              'Wide image 16:9, 1920x1080, a sprite sheet of separate victory-screen pieces ' + MAG.replace('in its own cell', 'in its own space') +
              'Layout: ' + RES[0][1] + '; bottom half, five pieces in a row from left to right: ' +
              '; '.join(d for _, d in RES[1:]) + '. Style: clean 2D chibi game UI art like modern anime gacha game result screens, a bold dark outline, '
              'flat cel shading with crisp highlights, matte colours, light from the top left.'))

# extras asked 2026-12-20 09:57 "UI หน้าอื่นๆ ต้องทำรูปไหม": the small things the 12 cards above do not cover
STAT = [('แผล', 'a glowing purple wound drop'),
        ('ชา', 'a yellow zig-zag spark with two tiny stars'),
        ('มึน', 'three little stars circling in a ring'),
        ('เกราะแตก', 'a steel armour plate split in two with small pieces falling'),
        ('มงกุฎมด', 'a small red-and-gold ant-queen crown'),
        ('ลายเสือ', 'three bold white claw stripes'),
        ('ท่าตั้ง', 'a sword held upright in a guard with a thin blue aura'),
        ('จะโจมตี', 'a red sword pointing down-left like an incoming strike'),
        ('ท่าใหญ่', 'a red-orange warning burst with a bold exclamation shape inside')]
CARDS.append(('c1', 'สถานะในฉากสู้ 9 อัน', 'ชิปสถานะเหนือหัวศัตรูและฮีโร่ (แผล ชา มึน เกราะแตก มงกุฎมด ลายเสือ ท่าตั้ง) และป้ายเจตนาศัตรู (จะโจมตี ท่าใหญ่) แทนเส้นวาดตอนนี้',
              'grid', STAT, grid9('status icons for a mobile turn-based battle', STAT,
                                  'They are shown very small over characters, so each is one very bold simple shape with a thick outline and no tiny details. ')))
KEYS = [('ทุบไม่ยั้ง', 'orange-red', 'a heavy hammer smashing through an armour plate'),
        ('ไม่ถอย', 'orange-red', 'a sword thrusting forward in front of a cracked shield'),
        ('รอจังหวะ', 'golden yellow', 'an hourglass full of gold sand with five small stars above it'),
        ('เก็บแรง', 'golden yellow', 'a clenched fist filling a glowing energy drop'),
        ('ผู้คุ้มกัน', 'mint green', 'a shield wrapped in a curling protective leaf'),
        ('เสียสละ', 'mint green', 'a heart giving half of its glow to a smaller heart'),
        ('หินผา', 'sandstone brown', 'a massive boulder with a heart carved into it'),
        ('ยืนรับ', 'sandstone brown', 'a shield planted in the ground with a red target painted on it'),
        ('ล่าเดี่ยว', 'sky blue', 'a crosshair locked on one single target'),
        ('ตามไม่ลดละ', 'sky blue', 'two arrows, one chasing right behind the other'),
        ('พิษซึม', 'violet purple', 'a poison drop seeping into cracked ground'),
        ('เร่งเพาะ', 'violet purple', 'a purple berry sprouting fast inside a speed swirl')]
CARDS.append(('c2', 'จุดหลักผังพรสวรรค์ 12 อัน', 'จุดใหญ่ 12 จุดในผังพรสวรรค์ (สีตามเขต) และรายการบิลด์ตอนกดค้างในฉากสู้',
              'grid12', [(n, d) for n, _, d in KEYS],
              'Landscape image 3:2, 1536x1024, a sprite sheet of twelve separate talent emblems arranged in a 4x3 grid (four across, three down) '
              + MAG + ICON_STYLE.replace('all pieces the same size', 'all twelve the same size') +
              'Each piece is a round medallion with a thick ornate gold rim and an enamel centre in the listed colour, one bold glowing symbol in the middle. '
              'Pieces in reading order, left to right, top to bottom: ' + '; '.join(f'{i + 1}: {c} medallion, {d}' for i, (_, c, d) in enumerate(KEYS)) +
              '. Keep every piece clearly different from the others.'))
ROLE = [('ตัวหลัก', 'a sword with a gold star on the hilt, the icon for the main attacker role'),
        ('ซับ DPS', 'two crossed daggers, the icon for the second attacker role'),
        ('ซัพพอร์ต', 'a small war banner flag with sparkles, the icon for the support role'),
        ('ฮีลเลอร์', 'a green leaf with a white plus sign, the icon for the healer role'),
        ('แท็งก์', 'a big round shield with a stone rim, the icon for the tank role'),
        ('ตีธรรมดา', 'one bold curved sword slash, the icon for a basic attack'),
        ('สกิล', 'a swirling blue energy spark, the icon for a skill'),
        ('อัลติ', 'a big golden starburst explosion, the icon for an ultimate'),
        ('พรสวรรค์', 'a calm glowing leaf-shaped rune seal, the icon for a passive talent')]
CARDS.append(('c3', 'บทบาท 5 + ชนิดท่า 4', 'จุดเริ่มในผังพรสวรรค์ การ์ดฮีโร่ ป้ายแถวท่าในหน้าฮีโร่และแถวช่องเจม (ตีธรรมดา สกิล อัลติ พรสวรรค์)',
              'grid', ROLE, grid9('role and move-type icons for a mobile game', ROLE)))

for cid, t, use, kind, cells, p in CARDS:
    assert len(p) < 2600, (cid, len(p))
    if kind == 'grid':
        assert len(cells) == 9, cid

GROUPS = [('ใช้ทุกหน้า · ทำก่อน', ['u1', 'u2', 'u3', 'u4', 'u5']), ('ฉากของแต่ละหน้า', ['b1', 'b2', 'b3', 'b4', 'b5', 'b6']), ('หน้าผลการต่อสู้', ['b7']),
          ('เพิ่มเติม · ไอคอนเล็ก ไม่รีบ', ['c1', 'c2', 'c3'])]
BY = {c[0]: c for c in CARDS}
assert sorted(sum((g for _, g in GROUPS), [])) == sorted(BY)

md = ['# พรอมต์รูป UI (2026-12-20)', '',
      'เจ้าของขอ 2026-12-20 00:40: "ขอพรอมต์เจนหน้า UI ด้วย" · รูปที่เอามาแทนส่วนที่วาดด้วยโค้ดในหน้าเมนู (home.html) และหน้าผลการต่อสู้',
      'ไอคอนและชิ้นส่วน = พื้นชมพูม่วง #FF00FF (Claude ตัดพื้นเอง) · ฉากหลัง = ภาพเต็ม 16:9 ไม่ต้องตัด · ไม่มีตัวหนังสือในภาพ ตัวหนังสือไทยยังเป็นโค้ด',
      'เพิ่ม 2026-12-20 09:57 ("UI หน้าอื่นๆ ต้องทำรูปไหม"): c1 สถานะในฉากสู้ · c2 จุดหลักผังพรสวรรค์ 12 · c3 บทบาท 5 + ชนิดท่า 4 · หน้าอื่นใช้ชิ้นจาก 12 รูปแรกร่วมกัน',
      'เจนแล้วส่งรูปในแชท บอกเลขการ์ด (u1–u5, b1–b7, c1–c3) หรือไม่บอกก็ได้ ผมดูออก · หน้ากดคัดลอก docs/ui_prompts.html · สร้างด้วย tools/make_ui_prompts.py', '']
for gt, ids in GROUPS:
    md += [f'## {gt}', '']
    for cid in ids:
        _, t, use, kind, cells, p = BY[cid]
        md += [f'### {cid}. {t}', f'ใช้ที่: {use}']
        if cells:
            md.append('ช่อง (ซ้ายไปขวา บนลงล่าง): ' + ' · '.join(f'{i + 1} {n}' for i, (n, _) in enumerate(cells)))
        md += ['```', p, '```', '']
open('prompts/ui_art.md', 'w', encoding='utf-8').write('\n'.join(md))


def table(kind, cells):
    if not cells:
        return ''
    cols = 2 if kind == 'grid4' else 4 if kind == 'grid12' else 3
    if kind == 'parts':
        rows = [[cells[0][0]], [n for n, _ in cells[1:]]]
        return '<table>' + ''.join('<tr>' + ''.join(f'<td colspan="{5 if len(r) == 1 else 1}"><b>{html.escape(n)}</b></td>' for n in r) + '</tr>' for r in rows) + '</table>'
    return '<table>' + ''.join('<tr>' + ''.join(f'<td><b>{html.escape(n)}</b></td>' for n, _ in cells[r * cols:r * cols + cols]) + '</tr>'
                               for r in range((len(cells) + cols - 1) // cols)) + '</table>'


order = [c for _, ids in GROUPS for c in ids]
prompts = [BY[c][5] for c in order]
sections = ''
for gt, ids in GROUPS:
    sections += f'<h2>{html.escape(gt)}</h2>'
    for cid in ids:
        _, t, use, kind, cells, p = BY[cid]
        tag = 'ภาพเต็ม ไม่ต้องตัด' if kind == 'bg' else 'พื้นชมพูม่วง ผมตัดเอง'
        sections += (f'<div class=c id="{cid}"><div class=h><label><input type=checkbox data-id="{cid}"> <b>{cid}. {html.escape(t)}</b></label>'
                     f'<button data-i="{order.index(cid)}">คัดลอก</button></div><p class=u>{html.escape(use)} · <span class=t>{tag}</span></p>'
                     f'{table(kind, cells)}<pre>{html.escape(p)}</pre></div>')

page = f"""<!DOCTYPE html><html lang=th><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>พรอมต์รูป UI</title><meta name="claude:search" content="Copy-ready image prompts for the game's menu art: icon sheets (menus, currencies, elements, combo lines), button and frame pieces on magenta for cutting, and full backgrounds for the lobby buildings, island map, summon, hero, team and storeroom screens plus victory-screen pieces. Each card has a copy button and a done checkbox.">
<style>body{{font-family:system-ui,sans-serif;background:#16121f;color:#eee;margin:0;padding:14px;max-width:900px;margin:auto}}h1{{font-size:20px}}h2{{font-size:16px;color:#ffcf5a;margin:18px 0 4px}}
.c{{background:#241d33;border-radius:12px;padding:10px 12px;margin:10px 0}}.c.done{{opacity:.45}}.h{{display:flex;justify-content:space-between;align-items:center;gap:8px}}
button{{min-width:88px;min-height:44px;border:0;border-radius:10px;background:#ffcf5a;color:#2a1a00;font-weight:700;font-size:16px}}
.u{{font-size:13px;color:#cfc6de;margin:6px 0 0;line-height:1.4}}.t{{color:#ff9be8}}
table{{width:100%;border-collapse:separate;border-spacing:4px;margin-top:6px;table-layout:fixed}}td{{background:#1a1426;border-radius:8px;padding:6px;font-size:13px;text-align:center;line-height:1.3}}
td b{{font-weight:600}}pre{{white-space:pre-wrap;font-size:12px;color:#bcb4cc;margin:8px 0 0;max-height:4.5em;overflow:hidden}}input{{transform:scale(1.4);margin-right:6px}}#n{{color:#ffcf5a}}</style></head><body>
<h1>พรอมต์รูป UI · {len(order)} รูป</h1>
<p>กด <b>คัดลอก</b> → เจนรูป → ส่งรูปในแชท · ติ๊กช่องเมื่อเจนแล้ว (<span id=n></span>) · ไม่มีตัวหนังสือในภาพ ตัวหนังสือไทยยังเป็นโค้ดให้คมทุกจอ</p>
<p>การ์ดที่พื้น<b>ชมพูม่วง</b>ไม่ต้องลบพื้นเอง ผมตัดให้ · ฉากหลังใช้ทั้งภาพ · เริ่มจาก u1–u5 ก่อน เพราะขึ้นทุกหน้า · c1–c3 ไอคอนเล็ก ทำทีหลังได้</p>
{sections}<script>const P={json.dumps(prompts, ensure_ascii=False)};
let D={{}};try{{D=JSON.parse(localStorage.getItem('uiArtDone')||'{{}}')}}catch(e){{}}
const upd=()=>{{let k=0;document.querySelectorAll('input[data-id]').forEach(b=>{{b.checked=!!D[b.dataset.id];b.closest('.c').classList.toggle('done',b.checked);if(b.checked)k++;}});document.getElementById('n').textContent=k+'/'+P.length+' รูป';}};
document.querySelectorAll('input[data-id]').forEach(b=>b.onchange=()=>{{D[b.dataset.id]=b.checked;try{{localStorage.setItem('uiArtDone',JSON.stringify(D))}}catch(e){{}}upd();}});
document.querySelectorAll('button[data-i]').forEach(b=>b.onclick=async()=>{{const t=P[+b.dataset.i];try{{await navigator.clipboard.writeText(t)}}catch(e){{const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();}}b.textContent='คัดลอกแล้ว ✓';setTimeout(()=>b.textContent='คัดลอก',1500);}});
upd();</script></body></html>"""
open('docs/ui_prompts.html', 'w', encoding='utf-8').write(page)
print(len(order), 'cards:', ', '.join(f'{c} {len(BY[c][5])}' for c in order))
