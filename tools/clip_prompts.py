"""Motion-clip prompts (image-to-video) for one hero: 5 directions x 4 actions = 20 complete copy-paste prompts,
written to <HERO>_CLIP_PROMPTS_TH.md (never edit that file by hand: change this script and run it again).
usage: python3 tools/clip_prompts.py sheep [print]      (print = only the 20 prompts, for pasting into the chat)
       python3 tools/clip_prompts.py cat25 poses [print] (extra-pose VIDEO prompts + a still sit prompt -> <HERO>_POSE_CLIP_PROMPTS_TH.md,
                                                         for heroes with a POSES entry, see POSES below)
       python3 tools/clip_prompts.py cat25 sheets [print] (the same extra poses as ChatGPT PICTURE sheets + the sit prompt
                                                          -> <HERO>_POSE_PROMPTS_TH.md, for heroes with a SHEETS entry)

The template carries the lessons of the earlier clip rounds (snow monkey, axolotl, dragon — NEW_HERO_CONCEPTS_TH.md
'คลิปท่า 20 ตัว'): a facing sentence first (models turn back views toward the camera), a face lock on the views that
show the face and a 'face never turns toward us' sentence on the back views instead, walk in place at ~2 steps a second,
the same strike in every direction ending in a still pose, no blur, no effects, locked camera, flat green.
A new hero = a new entry in HEROES.
An entry with a 'v2' dict uses build2() instead: a shorter prompt that starts with 'Static camera' + the view kept in every
frame and ends with it again (bastet25 since 2026-11-27, after its v1 clips turned and walked off in random directions)."""
import sys, os

DIRS = ['S', 'SE', 'E', 'NE', 'N']
BACK = ('NE', 'N')

def facing(d, P, p, pos):
    return {'S': f"{P} faces straight toward the viewer (front view), exactly as in the picture.",
            'SE': f"{P} is seen in a three-quarter front view, facing down and to the right, exactly as in the picture.",
            'E': f"{P} is seen in a side view, facing right, exactly as in the picture.",
            'NE': f"{P} is seen in a three-quarter back view, facing away from us up and to the right, exactly as in the picture; "
                  f"we mostly see {pos} back and {p} never turns toward the viewer.",
            'N': f"{pos.capitalize()} back faces the viewer (back view), exactly as in the picture; {p} never turns toward the viewer."}[d]

NOFX = "No shadow, no flash, no glow, no sparkles, no particles, no smoke, no magic effects, no text."

LOOK = ("Keep the exact look of the picture: hand-painted chibi cartoon, thick dark-brown outlines, flat cel shading — "
        "not realistic, not 3D.")

def tail(P, pos, weapon, nofx=None, inframe=None, look=None, stay=None):
    return ((look or LOOK) + " The background stays plain flat green for the whole clip. The camera never moves or zooms. "
            + (stay or f"{P} stays in the middle of the frame at the same size and never turns to another direction; ")
            + (inframe or f"{pos} whole body and the whole {weapon} stay inside the frame.") + " " + (nofx or NOFX))

# Extra-pose VIDEOS (owner 2026-11-27, cat 2.5D: 'ขอพร้อมทำพวกท่าพิเศษด้วย จะทำเป็นวีดีโอ ยกเว้นท่านั่ง จะทำเป็นรูป'):
# POSES[hero] = {'title', 'header', 'clips': {key: {n, th, use, prio, frames, text, [d face keep stay nofx inframe fmt]}},
# 'still': {n, th, use, prio, attach, box, fixes}, 'footer'} → `python3 tools/clip_prompts.py <hero> poses [print]` writes
# <HERO>_POSE_PROMPTS_TH.md. A clip uses ONE view (default SE: the hero's own standing picture is the first frame) and the
# hero's look / face / keep / no-effect lines; a clip may replace any of them (a roar opens the mouth, a thrown hat leaves).
POSES = {}

HEROES = {
 'sheep': dict(
  title='แกะขนทอง (Chrysie · Golden Fleece Sheep)',
  who='the little sheep priestess in this picture', P='She', p='she', pos='her', weapon='staff',
  face="Keep her face exactly as in the picture: the same big blue eyes and the same gentle smile, mouth closed.",
  back_face={'NE': "We see her mostly from behind: the back of her fluffy hair, her horns and only the edge of her face "
                   "with one eye, as in the picture; her face never turns toward us.",
             'N': "We only see the back of her fluffy hair and her two curled horns, as in the picture; "
                  "her face never turns toward us."},
  keep={'S': "Her curled golden horns, laurel tiara, earrings and purple cape stay exactly the same.",
        'SE': "Her curled golden horns, laurel tiara, earrings and purple cape stay exactly the same.",
        'E': "Her curled golden horns, laurel tiara, earrings and purple cape stay exactly the same.",
        'NE': "Her curled golden horns, laurel tiara and purple cape stay exactly the same.",
        'N': "Her curled golden horns and purple cape stay exactly the same."},
  spos={'S': 'beside her', 'SE': 'beside her', 'E': 'in front of her', 'NE': 'in front of her', 'N': 'beside her'},
  blink=", her earrings swing gently, and she blinks once",
  vis=" The staff stays visible beside her body during the whole swing.",
  act={
   'idle': "Idle loop of {who}. {facing} She stands in a relaxed pose holding her golden staff upright {spos}, the laurel "
           "wreath and blue orb at the top, and breathes slowly; her fluffy pale-pink woolly hair, her cape and the hem of "
           "her dress sway a little{blink}. The last frame matches the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} She walks in place, like on a treadmill, toward the way she is facing: light, "
           "bouncy little steps (about two steps per second), her golden staff held upright {spos} swinging a little with "
           "each step, her woolly hair bouncing and her cape swaying. She does not move across the frame and the ground "
           "does not move. The last frame matches the first frame so the clip loops.",
   'attack': "Attack of {who}. {facing} She grips her golden staff with both hands, pulls it back over her shoulder in a "
             "short wind-up, then swings it down in a fast diagonal arc in front of her toward the way she is facing, orb "
             "head first, holds the moment of the hit for an instant with the orb low in front of her, then returns to her "
             "starting pose and stands still for the rest of the clip. The whole strike takes about one second. Her feet "
             "stay in place.{vis} Clean outlines in every frame, no motion blur. The blue orb never lights up or glows.",
   'buff': "Spell cast of {who}. {facing} She raises her golden staff high above her head with both hands, the blue orb "
           "pointing to the sky, and holds that pose still for about one second, then lowers the staff back {spos}, "
           "returns to her starting pose and stands still for the rest of the clip. Her feet stay in place. Clean outlines "
           "in every frame, no motion blur. The blue orb never lights up or glows."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า (ภาพกลับด้าน)', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป)',
           'attack': 'ตี (attack · คอมโบไม้เท้าตีปกติ + ปล่อย Light Ball + สกิลที่ใช้ท่าตี)',
           'buff': 'ร่าย (buff · ฮีล / บัฟ / เพลง / อัลติ — เกมค้างเฟรมตอนชูไม้ไว้ตอนชาร์จ Light Ball)'},
  start={'idle': 'sheep_{n}_{d}_stand.png', 'walk': 'sheep_{n}_{d}_stand.png', 'buff': 'sheep_{n}_{d}_stand.png',
         'attack': 'sheep_{n}_{d}_attack.png'},
  header="""เจ้าของส่งภาพ 5 มุม 2026-11-23 20:45 (หน้า · ข้างหันขวา · หลัง · เฉียงหลังหันขวา · เฉียงหน้าหัน**ซ้าย**) + 'ขอพร้อมเจนวีดีโอท่าทางให้หน่อย'

## ภาพที่ได้
- `assets/heroes/sheep/view_S|E|N|NE|SW.webp` = ต้นฉบับบนพื้นเขียว ภาพละมุม (1199×1312) · ภาพเฉียงหน้าวาดหันซ้าย (SW) → กลับด้านเป็น SE ตอนทำภาพตั้งต้น
- หน้าตา: แกะสาวนักบวชกรีก เขาแกะทองม้วน ผมขนแกะฟูสีชมพูอ่อน ตาฟ้าโต มงกุฎใบลอเรลทองมีเพชรฟ้า ต่างหูเพชรฟ้า ชุดกรีกขาว–ม่วงอ่อน เข็มขัดพระอาทิตย์ทอง ผ้าคลุมม่วงขอบลายกรีกทอง หลังผ้าคลุมเป็นเสาไอโอนิก + ช่อลอเรล กำไลทอง รองเท้าสานทองมีเพชรฟ้า · ไม้เท้าทอง หัวเป็นช่อลอเรล + ลูกแก้วฟ้า ปลายล่างหัวแหลมทอง · ไม่มีสีเขียวเลย → ตัดพื้นเขียวได้สะอาด

## ภาพตั้งต้น ชุด 2 (2026-11-23 21:40) — ทิศละ 2 ภาพ
เจ้าของ 21:40 'เจนวีดีโอมาแล้วภาพมันคุณภาพแย่มาก' → แอปของเจ้าของทำคลิป 480p (คลิปลิง = 480×480) · ชุดแรก (900×900 ตัวสูง 450 = ครึ่งจอ, ส่งไปชื่อ sheep_1_S … sheep_5_N.png) ในคลิปตัวเธอสูงแค่ ~240 px ทั้งที่ชุดเต็มไปด้วยลายกรีก ใบลอเรล ต่างหู → รายละเอียดเละ · ชุด 2 ให้ตัวใหญ่ขึ้นในคลิปโดยใช้กรอบไม่สี่เหลี่ยม (แอปให้ 480 กับด้านสั้น):
- `sheep_<n>_<ทิศ>_stand.png` 1080×1920 แนวตั้ง ใช้กับ ยืน · เดิน · ร่าย — ตัวสูง 900 (ในคลิป ~400 px) เท้าที่ 90 % เหลือเหนือหัว 0.9 เท่าตัวให้ชูไม้ ข้างละ 0.25–0.3 เท่าตัว
- `sheep_<n>_<ทิศ>_attack.png` 1920×1080 แนวนอน ใช้กับ ตี — ตัวสูง 630 (ในคลิป ~280 px) เท้าที่ 93 % เหลือเหนือหัว 0.6 เท่าตัว ข้างละ 1.2 เท่าตัวให้เหวี่ยงไม้
```
V=assets/heroes/sheep; for m in "stand 1080x1920 .9 900" "attack 1920x1080 .93 630"; do set -- $m
python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SW.webp:flip E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=$2 feet=$3 ht=$4 clean=0 suf=_$1; done
```
→ start_<ทิศ>_stand.png / start_<ทิศ>_attack.png ทุกทิศสเกลเดียวกันในชุดเดียวกัน · clean=0 = ไม่ทาจุดเขียวในตัว (แกะไม่มีสีเขียว จุดเขียวเล็กๆ ในตัวคือช่องว่างระหว่างใบลอเรล / มือกับไม้ ถ้าทาจะเป็นจุดดำ) · ถ้าแอปเลือกความละเอียดได้ 720p / 1080p ช่วยมากกว่านี้อีก

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น (ตี = ภาพ _attack แนวนอน · ยืน / เดิน / ร่าย = ภาพ _stand แนวตั้ง) + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ตี · ร่าย) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ตี → ร่าย (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกร)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย)
- ล็อกหน้า (ตาฟ้าโต ยิ้มอ่อน ปากปิด) ในมุมที่เห็นหน้า · มุมหลัง (NE, N) ใช้ประโยค 'เห็นแค่หลังหัว หน้าไม่หันมา' แทน — ใส่ประโยคล็อกหน้าในมุมหลังแล้วโมเดลจะหันหน้ามาหากล้อง · มุมหลังไม่มีกะพริบตา
- ล็อกของติดตัว: เขาแกะ มงกุฎ ต่างหู ผ้าคลุม · ไม้เท้าช่อลอเรล + ลูกแก้วฟ้าอยู่ข้างบน
- เดินอยู่กับที่แบบลู่วิ่ง ก้าวเร็ว ~2 ก้าว/วิ (คลิปเดินแอคโซลอเติลช้าจนไถลพื้น)
- ตี = ท่าเดียวกันทุกทิศ (จับไม้สองมือ ง้างข้ามไหล่ ฟาดเฉียงลงหน้าตัว หัวลูกแก้วนำ ค้างจังหวะโดนนิดนึง) แล้วยืนนิ่งจนจบคลิป · มุมหลังสั่งให้ไม้ยังเห็นข้างตัวตลอด (ไม่งั้นโดนตัวบัง)
- ร่าย = ชูไม้เหนือหัวสองมือ ลูกแก้วชี้ฟ้า ค้างนิ่ง ~1 วิ แล้วกลับท่าเดิม (เกมค้างเฟรมนี้ตอนชาร์จ Light Ball / ร่ายยาว)
- ห้ามเบลอ · ห้ามแสง ประกาย วงเวท ลูกแก้วเรืองแสง (เอฟเฟกต์ใส่ด้วยโค้ดในเกม) · กล้องนิ่งไม่ซูม (คลิป N ของแอคโซลอเติล / เดิน S ของมังกรเคยซูม) · พื้นเขียวตลอด · ตัว + ไม้อยู่ในกรอบตลอด
- ไม่ระบุมือที่ถือไม้ (ภาพ SE เป็นภาพกลับด้าน ไม้อยู่มืออีกข้าง) · ไม่พูดถึงสีทองของผม (ผมชมพูอ่อน — คำว่า golden fleece จะทำให้โมเดลระบายผมเป็นทอง)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- คลิปตีถ่ายจากกรอบแนวนอน ตัวเล็กกว่าคลิปอื่นในทิศเดียวกัน (630 / 900 ของภาพตั้งต้น) → ต้องสเกลต่อคลิป: วัดความสูงตัวในเฟรมแรกของทุกคลิป (= ท่ายืนตั้งต้นเดียวกัน) แล้วปรับให้เท่าคลิป idle ของทิศนั้น (cliphero ยังมีแค่ perDir — เพิ่มตัวเลือกต่อคลิปตอนตัด)
- ตัดด้วย `tools/cliphero.py` + แผน `tools/clips/sheep_plan.json` (ดู `tools/clips/wukong_plan.json` เป็นตัวอย่าง: flipDirs ถ้ามีคลิปหันผิดฝั่ง, perDir ถ้าคลิปบางทิศถ่ายมาเล็ก / ใหญ่กว่า, loop ถ้าช่วงต้นคลิปยืนขยับไม่วน) → assets_sheep.js ใหม่ (prefix SHE เดิม — SHE_ART ใน index.html สลับ atlas ให้อยู่แล้ว)
- เวลาเฟรมใช้ของสไปรต์ชั่วคราวเดิม (assets_sheep.js จาก statichero.py): idle 12 × 190 ms · walk 8 × 110 · attack 12 เฟรม [60 × 8, 70, 80, 90, 100] contact 8 · buff 12 × 80 peak 7 · hurt 7 × 70 → จังหวะโดน / ปล่อยสกิลเท่าเดิม bench ไม่เปลี่ยน (แบบลิง)
- sockets: ลูกแก้วฟ้าบนหัวไม้ (cliphero 'orb' แบบแอคโซลอเติล) → แก้ crook() / tip() ใน sheep_vfx.js ให้ใช้ตำแหน่งลูกแก้วแทนปลายไม้ข้อของสไปรต์ชั่วคราว (cell 306,204)
- วัด CHAR_SCALE.sheep ใหม่ (ตอนนี้ 1.54 = สไปรต์ชั่วคราว) ให้สูงเท่าหมาป่า · เช็ก hit times ด้วย tools/fxlab.py hits sheep ก่อน / หลัง (ต้องเท่าเดิม)
- ยังไม่มี: หน้า HUD / หน้าสร้างตัว (ตัดหัวจาก view_S ผ่าน window.HUD_FACE แบบลิง / มังกรอัศวินได้เลย), ไอคอนสกิล (assets/icons/sheep ยังไม่มี), พื้นหลังทรี 4 สาย, ท่านั่ง (hero_sit.js)"""),
 'bastet': dict(
  title='บาสเต็ด (Bastet Priestess · นักบวชแมวแห่งคำสาป)',
  who='the little cat priestess in this picture', P='She', p='she', pos='her', weapon='book',
  face="Keep her face exactly as in the picture: the same big amber cat eyes with the same calm, slightly sly look, "
       "the same little cat smile, mouth closed.",
  back_face={'NE': "We see her mostly from behind: the back of her head with the cream veil, her tall cat ears and only the "
                   "edge of her face with one eye, as in the picture; her face never turns toward us.",
             'N': "We only see the back of her head: her tall cat ears, the gold headband and the long cream veil with the "
                  "gold key pattern, as in the picture; her face never turns toward us."},
  keep={d: ("Her tall brown cat ears, the gold headband with its big turquoise gem, the gold tassel earrings, her long brown "
            "braids, her ringed brown cat tail and the dark-blue apron with the gold ankh stay exactly the same.")
        for d in ('S', 'SE', 'E')} | {d: ("Her tall brown cat ears, the gold headband, the long cream veil, her braids with "
            "gold tassels and her ringed brown cat tail stay exactly the same.") for d in ('NE', 'N')},
  spos={'S': 'just above her open palm', 'SE': 'just above her open palm', 'E': 'in front of her, just above her open palm',
        'NE': 'in front of her, just above her open palm', 'N': 'beside her shoulder'},
  blink=", and she blinks once",
  vis=" Her thrusting hand stays visible beside her head during the thrust.",
  fmt={'look': (', looking up at it', '')},
  nofx="The little blue flame over the open book is part of her design: it stays small and only flickers gently. Nothing "
       "else glows: no shadow, no flash, no sparkles, no particles, no smoke, no other magic effects, no text.",
  act={
   'idle': "Idle loop of {who}. {facing} She stands in a relaxed pose; a small open dark-blue book with a gold ankh on its "
           "cover floats {spos}, a little blue flame curling over its pages, and the book bobs gently up and down. She "
           "breathes slowly; her long braids, the gold tassels, her veil and the cloth of her skirt sway a little, her tail "
           "swishes slowly, her ears twitch once{blink}. The last frame matches the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} She walks in place, like on a treadmill, toward the way she is facing: light little "
           "steps (about two steps per second), the small open book floating {spos} and moving along with her, her braids "
           "and tassels bouncing, her tail and veil swaying. She does not move across the frame and the ground does not "
           "move. The last frame matches the first frame so the clip loops.",
   'attack': "Attack of {who}. {facing} The small open book stays floating {spos}. She pulls her free hand back beside her "
             "shoulder in a short wind-up, then thrusts it forward and a little upward toward the way she is facing, palm "
             "open and fingers spread like a cat's claw, holds that pose for an instant, then lowers her hand back to her "
             "starting pose and stands still for the rest of the clip. The whole move takes about one second. Her feet "
             "stay in place.{vis} Clean outlines in every frame, no motion blur.",
   'buff': "Spell cast of {who}. {facing} She lifts the open book high above her head on her open palm and raises her "
           "other hand beside it{look}, holds that pose still for about one second, then lowers the book back {spos}, "
           "returns to her starting pose and stands still for the rest of the clip. Her feet stay in place. The raised book "
           "stays inside the frame. Clean outlines in every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป)',
           'attack': 'ตี (attack · ตีปกติ = ปาหน้ากระดาษคำสาป + สกิลที่ใช้ท่าตี)',
           'buff': 'ร่าย (buff · คำสาป / เรียกผู้รับใช้ / บัฟ / อัลติ — เกมค้างเฟรมตอนชูหนังสือไว้ตอนร่ายยาว)'},
  start='bastet_{n}_{d}.png',
  header="""เจ้าของส่งภาพ 5 มุม 2026-11-24 11:56 (หน้า · เฉียงหน้าหันขวา · ข้างหันขวา · เฉียงหลังหันขวา · หลัง) + 'ขอพร้อมทำท่าทางหน่อย'

## ภาพที่ได้
- `assets/heroes/bastet/view_S|SE|E|NE|N.webp` = ต้นฉบับบนพื้นเขียว ภาพละมุม (1086×1448) · ทุกมุมหันขวาอยู่แล้ว ไม่ต้องกลับด้าน
- หน้าตา: แมวสาวนักบวชอียิปต์ หูแมวน้ำตาลตั้งสูง ตาอำพันโต ลายเสือที่แก้ม ยิ้มแบบแมว ผมน้ำตาลยาวถักเปียปลายพู่ทอง คาดผมทองมีเพชรเทอร์ควอยซ์ใหญ่ ต่างหูพู่ทอง ผ้าคลุมผมสีครีมขอบลายทอง ปลอกคอทอง เสื้อเกาะอกน้ำเงินเข้ม กำไลทอง กระโปรงครีมผ่าข้าง ผ้าห้อยหน้าสีน้ำเงินลายอังค์ทอง กำไลข้อเท้าทอง รองเท้าแตะ หางแมวน้ำตาลมีวงทอง · หนังสือเปิดปกน้ำเงินลายอังค์ทองลอยเหนือฝ่ามือ มีเปลวไฟสีฟ้าเล็กๆ เหนือหน้ากระดาษ (มุมหลัง: ลอยข้างไหล่) · ไม่มีสีเขียวในชุด (เพชรเป็นสีเทอร์ควอยซ์ฟ้า) → ตัดพื้นเขียวได้สะอาด
- มุมหน้าหนังสืออยู่มือซ้าย มุมหลังหนังสืออยู่ฝั่งขวา → พรอมต์ไม่ระบุมือซ้าย / ขวาเลย ใช้ 'มือที่รองหนังสือ' กับ 'มือว่าง'

## ภาพตั้งต้น (แนบภาพของทิศนั้นทุกคลิป)
- `bastet_<n>_<ทิศ>.png` 900×900 สี่เหลี่ยม (แบบเดียวกับที่ใช้ทำคลิปแกะได้) · ตัวสูง 540 = 60 % ของกรอบ (แกะ 50 %) → ในคลิป 480p ตัวสูง ~290 px (แกะ ~240) รายละเอียดชัดขึ้น · เท้าที่ 88 % เหลือเหนือหัว 0.40–0.48 เท่าตัวให้ชูหนังสือ ข้างละ ~0.45 เท่าตัวให้ผลักมือ
```
V=assets/heroes/bastet; python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SE.webp E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=900 feet=.88 ht=540 clean=0
```
→ start_<ทิศ>.png ทุกทิศสเกลเดียวกัน (สเกลจากมุมหน้า) · clean=0 = ไม่ทาจุดเขียวในตัว (ช่องว่างระหว่างเปีย / แขนกับตัวเป็นพื้นหลังจริง) · ถ้าแอปเลือกความละเอียดได้ 720p ขึ้นไป ช่วยอีก

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ตี · ร่าย) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ตี → ร่าย (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกร / แกะ)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย)
- ล็อกหน้า (ตาอำพันโต ยิ้มแมว ปากปิด) ในมุมที่เห็นหน้า · มุมหลัง (NE, N) ใช้ประโยค 'เห็นแค่หลังหัว หน้าไม่หันมา' แทน และไม่มีกะพริบตา / ไม่มีเงยหน้ามองหนังสือ
- ล็อกของติดตัว: หูแมว คาดผมเพชร ต่างหูพู่ เปีย หาง ผ้าห้อยลายอังค์ (มุมหลัง: ผ้าคลุมผม)
- หนังสือลอยอยู่ที่เดิมตลอด (เหนือฝ่ามือ / ข้างไหล่ในมุมหลัง) · เปลวไฟฟ้าเหนือหนังสือเป็นส่วนของดีไซน์ ให้เล็กเท่าเดิม ไหววูบนิดเดียว ห้ามแสงอื่น
- เดินอยู่กับที่แบบลู่วิ่ง ก้าวเร็ว ~2 ก้าว/วิ (คลิปเดินช้าจะไถลพื้น)
- ตี = ท่าเดียวกันทุกทิศ: ง้างมือว่างข้างไหล่ แล้วผลักฝ่ามือกางนิ้วเหมือนกรงเล็บแมวไปข้างหน้าเฉียงขึ้นนิดๆ ค้างจังหวะนิดนึง แล้วยืนนิ่งจนจบคลิป (หนังสือลอยที่เดิม) · มุมหลังสั่งให้มือที่ผลักยังเห็นข้างหัว (ไม่งั้นโดนตัวบัง)
- ร่าย = ชูหนังสือเหนือหัวบนฝ่ามือ อีกมือยกข้างๆ ค้างนิ่ง ~1 วิ แล้วกลับท่าเดิม (เกมค้างเฟรมนี้ตอนร่ายยาว)
- ห้ามเบลอ · ห้ามแสง ประกาย วงเวท (เอฟเฟกต์ใส่ด้วยโค้ดในเกม) · กล้องนิ่งไม่ซูม · พื้นเขียวตลอด · ตัว + หนังสืออยู่ในกรอบตลอด""",
  footer="""## คลิปมาแล้ว 2026-11-24 16:23 → ใส่เกมแล้ว ('ของบาสเตดเพิ่มเข้าเกมให้หน่อย')
- 20 คลิป (480×640 24 fps พื้นเขียว) มาเรียง ร่าย → ตี → เดิน → ยืน ทีละทิศ SE → S → E → NE → N · ทุกคลิปหันขวา สเกลเดียวกัน ไม่มีซูม
- `assets_bastet.js` (prefix BST, ~5.5 MB) = `python3 -I tools/cliphero.py tools/clips/bastet_plan.json assets_bastet.js BST` · โหลดเฉพาะ ?char=bastet · index.html BST_ART สลับ atlas เข้า (atkRemap {}) · `?bstart=0` = กลับไปร่างหมาป่าเดิม (ไว้เทียบ)
- จังหวะ: จำนวนเฟรม / เวลาเฟรม / contact / peak ของท่าตี + ร่าย = ของสไปรต์หมาป่าเดิมทุกทิศ (NE ใช้แถว E เพราะหมาป่าเดิมแมปท่าตี NE → E) → เวลา event ของทุกสกิล × 8 ทิศ เท่าเดิมทุกตัว · bench A 1,768 / 1,765 · B 1,993 / 1,992 (ใหม่ / เดิม)
- เฟรมเลี่ยงเอฟเฟกต์ที่โมเดลแอบใส่ (ตี: E 22–32 เส้นฟ้า, NE 26–30 แฟลช, N 25–33 วงแหวนฟ้า · ร่าย: E 17–26 รัศมีทอง) และตอนหลับตา (ยืน S 19–28, SE 7–12 / 51–55 / 103–108, E 14–36 · ร่าย S 7–11 / 57–60, SE 5–7 / 71–73, E 78–84 → ท่าลดหนังสือของ E ใช้เฟรมยกย้อนกลับ)
- sockets = เปลวไฟฟ้าเหนือหนังสือทุกท่า (orbAll + orbMask มีเกณฑ์สีแดงขั้นต่ำ 'r':70 กันเพชรเทอร์ควอยซ์) · ท่าตีตั้งแต่ง้างจนค้าง = ฝ่ามือ (orbFix อ่านด้วยตา) → หน้ากระดาษตีปกติเกิดที่มือแล้วพุ่งออกตอนผลัก
- bastet_vfx.js: ตีปกติใช้คลิปตีของเธอเอง (ไม่สลับเป็นคลิปร่ายแล้ว) · tip() / headZ() อ่าน socket ของเฟรมที่เห็นจริง (liveSocket ถูกห่อให้คูณ CHAR_SCALE รอบเท้า) · แสงขอบตัวตอนแอ็กชันเบาลง ×.45 (แบบมังกร / สิงโต)
- CHAR_SCALE.bastet 1.56 (สูงเท่าหมาป่า) · หน้า HUD = assets/heroes/bastet/face.webp (ตัดจาก view_S, window.HUD_FACE)
- ยังไม่มี: ไอคอนสกิล (ใช้โค้ด SVG), พื้นหลังทรี 4 สาย, ท่านั่ง (hero_sit.js)"""),
 'hippo': dict(
  title="ฮิปโป ลุคใหม่ (Hapi · องครักษ์ทาเวเรต · Taweret's Guardian)",
  who='the chubby little hippo guardian in this picture', P='He', p='he', pos='his', weapon='mace and the whole shield',
  face="Keep his face exactly as in the picture: the same big brown eyes under the same bold, determined brows, the same "
       "rosy cheeks, the two small rounded tusks and the same confident smile, mouth closed.",
  back_face={'NE': "We see him mostly from behind: the back of his round head with the gold headband and the two small horns, "
                   "one small round ear and only the edge of his cheek and snout, as in the picture; his face never turns "
                   "toward us.",
             'N': "We only see the back of his round head: his two small round ears, the two small horns and the back of the "
                  "gold headband, as in the picture; his face never turns toward us."},
  keep={d: ("His gold headband with the sun disc and the two small cream horns, the teal cape with the little gold clasp and "
            "its two tassels, the round bronze-and-teal shield on his forearm and the studded bronze mace stay exactly the same.")
        for d in ('S', 'SE', 'E')} | {d: ("His gold headband with the two small cream horns, the teal crocodile-tail cape with "
            "its row of cream spikes, the round shield on his forearm and the studded bronze mace stay exactly the same.")
            for d in ('NE', 'N')},
  spos=dict.fromkeys(DIRS, 'upright beside him'),
  blink=", his small round ears twitch once, and he blinks once",
  vis=" The mace stays visible beside his body during the whole swing.",
  nofx="No shadow, no flash, no glow, no sparkles, no dust, no particles, no smoke, no water, no magic effects, no text.",
  act={
   'idle': "Idle loop of {who}. {facing} He stands in a sturdy, relaxed pose, the studded mace held {spos} and the round "
           "shield on his other forearm, and breathes slowly: his round belly rises and falls with a soft bounce, his cheeks "
           "puff a little and the crocodile-tail cape sways gently{blink}. The last frame matches the first frame so the "
           "clip loops.",
   'walk': "Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: short, stubby, "
           "bouncy steps (about two steps per second) with a cute little waddle, his round body rocking gently from side to "
           "side and his belly bouncing with each step, the mace held {spos} and the shield moving with his arm, the "
           "crocodile-tail cape swinging behind him. He does not move across the frame and the ground does not move. The "
           "last frame matches the first frame so the clip loops.",
   'attack': "Attack of {who}. {facing} He lifts the studded mace back over his shoulder in a short wind-up, then swings it "
             "down in a fast, heavy diagonal smash in front of him toward the way he is facing, the round head of the mace "
             "first, holds the moment of the hit for an instant with the mace head low in front of him and his belly "
             "bouncing from the blow, then returns to his starting pose and stands still for the rest of the clip. The whole "
             "strike takes about one second. His feet stay in place and the shield stays on his other forearm.{vis} Clean "
             "outlines in every frame, no motion blur.",
   'buff': "Power-up of {who}. {facing} He raises the studded mace high above his head, the round head pointing to the sky, "
           "lifts the round shield up beside it and puffs out his chest and round belly proudly, holds that pose still for "
           "about one second, then lowers the mace back {spos}, returns to his starting pose and stands still for the rest "
           "of the clip. His feet stay in place. The raised mace stays inside the frame. Clean outlines in every frame, no "
           "motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป · Waddle Rush ก็ใช้คลิปนี้)',
           'attack': 'ตี (attack · คอมโบกระบอง + จังหวะลงพื้นของท่ากระโดดทับทุกท่า + สกิลที่ใช้ท่าตี)',
           'buff': 'ชูกระบอง (buff · ตอนย่อ + ลอยกลางอากาศของท่ากระโดดทับ · กิน / หาว / เรอ · ร่ายโคลน น้ำ บัว · บัฟ · อัลติ)'},
  start='hippo_{n}_{d}.png',
  header="""เจ้าของเลือกแบบ 4 'องครักษ์ทาเวเรต' 2026-11-24 13:30 ("เอาตัวนี้ ขอพรอมต์ให้ทำแบบแยกท่าทางด้วย") · ชีต `assets/heroes/hippo/sheet_taweret.webp` · หน้าตา + พรอมต์ภาพยืน 5 มุม: `HIPPO_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว'

## ลำดับงาน
1. **ภาพยืน 5 มุม** ✓ มาแล้ว 2026-11-24 13:53 (เจนจากพรอมต์ใน `HIPPO_LOOK_PROMPTS_TH.md`) → `assets/heroes/hippo/view_S|SE|E|NE|N.webp` (ต้นฉบับพื้นเขียว 1254×1254 ทุกมุมหันขวาแล้ว ไม่ต้องกลับด้าน) · มาพร้อมภาพท่าพิเศษ 2 ภาพ (`pose_jump.webp` กระโดดทับ · `pose_gulp.webp` ดูด) ใช้ในเกมเป็นสไปรต์ ไม่เกี่ยวกับคลิป
2. **ภาพตั้งต้น** ✓ ส่งแล้ว 2026-11-24 — ตัดจากภาพ 5 มุม (คำสั่งข้างล่าง) เป็น `hippo_1_S.png … hippo_5_N.png` (ไม่เก็บในรีโป สร้างใหม่ได้ทุกเมื่อ)
3. **คลิป 20 ตัว** ✓ มาแล้ว 2026-11-24 17:58 (เจ้าของส่ง 20 คลิป ไม่มีข้อความ) → ในเกมแล้ว 18:12 = สไปรต์จากคลิป (หัวข้อ 'สร้างแล้ว' ท้ายไฟล์)

## ภาพตั้งต้น
- `hippo_<n>_<ทิศ>.png` 900×900 สี่เหลี่ยม แบบบาสเต็ด · ตัวสูง 520 (58 % ของกรอบ) เท้าที่ 90 % → เหนือหัวว่าง 0.52–0.56 เท่าตัวไว้ชูกระบอง ข้างละ 0.38–0.50 เท่าตัวไว้เหวี่ยง → ในคลิป 480p ตัวสูง ~280 px (แกะ 240 · บาสเต็ด 290)
```
V=assets/heroes/hippo; python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SE.webp E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=900 feet=.9 ht=520 clean=0
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ hippo_1_S … hippo_5_N · ทุกทิศใช้สเกลของมุมหน้า (ภาพ 5 มุมวาดตัวสูงต่างกันแค่ ≤ 3 % ใช้ได้เลย) · clean=0 = ไม่ทาจุดเขียวในตัว (ชุดไม่มีสีเขียว เขียวอมฟ้าบนชีต ≈ RGB 50,154,156 น้ำเงิน ≥ เขียว ไม่โดนตัด ช่องว่างระหว่างแขนกับตัวเป็นพื้นหลังจริง)

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ตี · ชูกระบอง) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ตี → ชูกระบอง (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกร / แกะ)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย)
- ล็อกหน้า (ตาน้ำตาลโต แก้มแดง เขี้ยวมนสองซี่ ยิ้มมั่นใจ ปากปิด) ในมุมที่เห็นหน้า · มุมหลัง (NE, N) ใช้ประโยค 'เห็นแค่หลังหัว หน้าไม่หันมา' แทน และไม่มีกะพริบตา
- ล็อกของติดตัว: คาดผมจานสุริยะ + เขาครีม · ผ้าคลุม + เข็มกลัดทองพู่สองพู่ (มุมหลัง: ผ้าคลุมหางจระเข้หนามครีม) · โล่กลม · กระบองหัวปุ่ม
- เดินอยู่กับที่แบบลู่วิ่ง ก้าวสั้นป้อมเด้งๆ ต้วมเตี้ยม ~2 ก้าว/วิ ตัวโยกซ้ายขวานิดๆ พุงเด้งทุกก้าว (คลิปเดินช้าจะไถลพื้น)
- ตี = ท่าเดียวกันทุกทิศ: ง้างกระบองข้ามไหล่ แล้วทุบเฉียงลงหน้าตัวหัวกระบองนำ ค้างจังหวะโดนนิดนึง พุงเด้งตามแรง แล้วยืนนิ่งจนจบคลิป · โล่อยู่แขนอีกข้างตลอด · มุมหลังสั่งให้กระบองยังเห็นข้างตัวตลอด (ไม่งั้นโดนตัวบัง)
- ชูกระบอง = ชูกระบองเหนือหัว ยกโล่ขึ้นข้างๆ อกพุงยื่นภูมิใจ ค้างนิ่ง ~1 วิ แล้วกลับท่าเดิม — เกมค้างเฟรมนี้ตอนย่อตัว + ลอยกลางอากาศของท่ากระโดดทับ แล้วต่อด้วยท่าตีตอนลงพื้น = 'กระโดดชูกระบอง ลงมาทุบ'
- ห้ามเบลอ · ห้ามแสง ประกาย ฝุ่น น้ำ วงเวท (เอฟเฟกต์ใส่ด้วยโค้ดในเกม) · กล้องนิ่งไม่ซูม · พื้นเขียวตลอด · ตัว + กระบอง + โล่อยู่ในกรอบตลอด
- ไม่ระบุมือซ้าย / ขวาในพรอมต์คลิป (ภาพตั้งต้นบอกเองว่าอะไรอยู่มือไหน และมุมที่กลับด้านมาอาวุธจะสลับมือ)""",
  footer="""## สร้างแล้ว 2026-11-24 18:12 (โน้ตสำหรับแชตที่ทำต่อ)
- คลิปที่ได้: 480×480 24 fps พื้นเขียว 5.2 วิ (124 เฟรม) ทุกอัน · อัปโหลด 1000001224–1229 + 1235–1248 เรียง ร่าย · ตี · เดิน · ยืน ต่อทิศ SE → S → E → NE → N · หันขวาทุกคลิป สเกลเดียวกัน (ตัวสูงเฟรมแรก 275–283 px เท้าที่ y 431 ทุกคลิป) กล้องไม่ซูม
- `assets_hippo.js` (prefix HIP เดิม, 6.62 MB, ?v=3) สร้างด้วย `python3 -I tools/cliphero.py tools/clips/hippo_plan.json assets_hippo.js HIP` แล้วรัน `tools/sheet_state.py tools/clips/hippo_jump.json` + `hippo_gulp.json` ซ้ำ (ท่ากระโดดทับ / ท่าดูดกลับเข้า atlas ใหม่ สเกล .2 เดิมพอดี เพราะตัวยืนสูง 231 เท่าของเดิม 230) — **สร้าง atlas ใหม่เมื่อไหร่ต้องรัน 2 สเปกนี้ซ้ำทุกครั้ง**
- เวลาเฟรมตี / ชูกระบองเท่าสไปรต์ชั่วคราวเดิม: attack [60×8, 70, 80, 90, 100] contact 8 · buff 12 × 80 peak 7 → `tools/fxlab.py hits hippo` 12 สกิลเท่าเดิมหมด (Belly Flop ขยับ 1 เฟรมระหว่างรอบ = ตีพลาด / จังหวะชน ไม่เกี่ยวกับสไปรต์) · herosweep / lostev / combo / leak ไม่มี error
- เลือกเฟรม (เลขเฟรมนับจาก 0 ในแผน `tools/clips/hippo_plan.json` _note มีรายละเอียดครบ): ตี = ยืน → ง้างกระบอง → เฟรม 7 ง้างสุด / เริ่มเหวี่ยง → เฟรม 8 (จังหวะโดน) = เฟรมแรกที่กระบองกระแทกพื้นแบบสะอาด → ค้าง → ลุกกลับ · ข้ามเอฟเฟกต์ที่โมเดลแอบใส่: S โค้งแสง + วงขาวที่พื้น, SE โค้งขาวฟ้า, E โค้งส้ม + ฝุ่นขาว, NE โดมใส + ประกายเหลือง, N น้ำกระเซ็นฟ้าขาว (S / E ใช้ท่าง้างค้างเป็นเฟรม 7 เพราะเฟรมเหวี่ยงเป็นรอยเบลอทั้งหมด) · ชูกระบอง = ยืน → ย่อนิดๆ → ยก → เฟรม 7 = กระบองเหนือหัว + โล่ยก (ท่าที่ hSlam ค้างตอนย่อตัวก่อนกระโดด) → ค้าง → ลดลง → ยืน · NE ช่วงยกมีแสงระเบิดสีทองบัง (เฟรม 1–21) → ใช้ช่วงลดกระบอง 51–56 เล่นกลับหลังเป็นช่วงยก
- ยืน = ลูปพัก → หายใจ → พัก (S 4+63 · SE 2+64 · E 28+48 · NE 37+50 เลี่ยงเครื่องหมาย '!' สีเหลืองเฟรม 3–15 · N 26+49 → รอบละ 2.0–2.7 วิ) · เดิน = รอบละ 24 เฟรม (1 วิ, 2 ก้าว/วิ) S 22 เฟรม
- ใครใช้เฟรมไหน (char_hippo.js): ตีปกติ = attack ตั้งแต่ contact−3 · hSlam (Belly Flop, Bounce Slam, Sky Belly, Double Drop, Mountain Drop, Meteor Belly, ตัวจบคอมโบ) = ค้าง buff peak ตอนย่อ → ท่า 'jump' ตอนลอย → attack ตั้งแต่ contact ตอนลงพื้น · Chomp = attack 7–9 ซ้ำ · Gulp / Gobble Up = ท่า 'gulp' · hBurst + สกิลสาย B = buff · Waddle Rush = walk ×3 · Rolling Hippo / Submerge = ค้าง hurt เฟรม 2 (cliphero ทำ hurt จากเฟรมแรกของ idle)
- CHAR_SCALE.hippo 1.39 เท่าเดิม (ตัวยืนสูงเท่าเดิม) · หน้า HUD `face.webp` + ภาพหน้าเลือกตัว `select.webp` ตัดจากภาพยืน 5 มุมไว้แล้ว ใช้ต่อได้
- ยังเป็นลุคเก่า: ไอคอนสกิล 49 + สกิลเสริม 16, พื้นหลังทรี 4 ภาพ · ยังไม่มี: ท่านั่ง (hero_sit.js) · ภาพหน้าเลือกตัวแบบท่ามีชีวิตชีวา (พรอมต์อยู่ใน `HIPPO_LOOK_PROMPTS_TH.md`)"""),
 'jaguar': dict(
  title='เสือจากัวร์ ลุคใหม่ (นางระบำสุริยคราส · Eclipse Dancer)',
  who='the little jaguar dancer girl in this picture', P='She', p='she', pos='her', weapon='daggers',
  face="Keep her face exactly as in the picture: the same big golden-amber eyes, both open, the same small cat nose and "
       "the same sweet, confident smile, mouth closed.",
  back_face={'NE': "We see her mostly from behind: the back of her head with the high ponytail, one round ear, the sun-disc "
                   "ornament and only the edge of her cheek, as in the picture; her face never turns toward us.",
             'N': "We only see the back of her head: her long dark-chocolate hair falling down her back and the backs of "
                  "her two round spotted ears, as in the picture; her face never turns toward us."},
  keep={d: ("The gold sun-disc ornament on the side of her head with its little fan of scarlet and turquoise feathers and its "
            "gold bell pendant, her gold hoop earrings, the gold collar with its turquoise gem, the black crop top, the "
            "crimson-and-cream skirt with gold borders, the curved black obsidian daggers with gold crescent guards and her "
            "long spotted tail stay exactly the same.") for d in ('S', 'SE', 'E')}
       | {d: ("The gold sun-disc ornament with its feathers, her long dark-chocolate ponytail, the crimson-and-cream skirt "
              "with gold borders, the curved black obsidian daggers with gold crescent guards and her long spotted tail "
              "stay exactly the same.") for d in ('NE', 'N')},
  spos=dict.fromkeys(DIRS, 'low at her sides'),
  blink=", her round ears twitch once, and she blinks once",
  vis=" Both daggers stay visible beside her body during the whole move.",
  fmt={'chin': (', lifting her chin proudly', '')},
  inframe="her whole body, both daggers, all of her long hair and her tail stay inside the frame.",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no light trails, no streaks of colour, no magic "
       "effects, no text.",
  act={
   'idle': "Idle loop of {who}. {facing} She stands light on her feet like a dancer, one obsidian dagger in each hand held "
           "{spos}, and breathes slowly; her long ponytail, the feathers of her headpiece, her skirt and the crimson sash "
           "sway a little and her tail swishes slowly from side to side{blink}. The last frame matches the first frame so "
           "the clip loops.",
   'walk': "Walk loop of {who}. {facing} She walks in place, like on a treadmill, toward the way she is facing: light, "
           "graceful dancer's steps on the balls of her feet (about two steps per second) with a small sway of her hips, the "
           "daggers held {spos} swinging a little with her arms, her ponytail and skirt bouncing and her tail swaying "
           "behind her. She does not move across the frame and the ground does not move. The last frame matches the first "
           "frame so the clip loops.",
   'attack': "Quick double-dagger swing of {who}. {facing} She lifts both daggers up above her head in a short wind-up, then "
             "swings both arms quickly down and forward toward the way she is facing until both arms reach straight out in "
             "front of her, the two daggers pointing ahead; she holds that pose for a moment, then lowers her arms, returns "
             "to her starting pose and stands still for the rest of the clip. The whole move takes about one second. Her feet "
             "stay in place.{vis} The daggers are plain black stone, and the air around them stays empty and plain green in "
             "every frame. Clean outlines in every frame, no motion blur.",
   'buff': "Spell cast of {who}. {facing} She raises one dagger high above her head, the blade pointing to the sky, and "
           "holds the other dagger low behind her{chin}; she holds that pose still for about one second, then lowers the "
           "raised dagger back down to her side, returns to her starting pose and stands still for the rest of the clip. Her feet "
           "stay in place. The raised dagger stays inside the frame. Clean outlines in every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป · Blood Chase ก็ใช้คลิปนี้)',
           'attack': 'ฟันมีดคู่ (attack · ตีปกติ + สกิลฟันมีดทั้งสาย A และ B + Jaguar Cyclone + จังหวะลงฟันของ Predator Drop)',
           'buff': 'ชูมีด (buff · บัฟ / เวท / อัลติ / ปัดป้อง + ตอนลอยของ Predator Drop — เกมค้างเฟรมชูมีดตอนร่ายยาว)'},
  start='jaguar_{n}_{d}.png',
  header="""เจ้าของเลือกแบบ 1 'นางระบำสุริยคราส' 2026-11-24 14:28 ("ชอบแบบนี้") · ชีต `assets/heroes/jaguar/sheet_eclipse_dancer.webp` · หน้าตา + พรอมต์ภาพยืน 5 มุม: `JAGUAR_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว'

## ลำดับงาน
1. **ภาพยืน 5 มุม** ✓ มาแล้ว 2026-11-24 15:41 (เจ้าของส่ง 5 ภาพ 1254² พื้นเขียว หันขวาทุกภาพ มีดครบสองเล่ม ลืมตา ปากปิด ไม่มีตัวอักษร) → `assets/heroes/jaguar/view_S|SE|E|NE|N.webp`
2. **ภาพตั้งต้น** ✓ ส่งแล้ว 2026-11-24 — ตัดจากภาพ 5 มุม (คำสั่งข้างล่าง) เป็น `jaguar_1_S.png … jaguar_5_N.png` (ไม่เก็บในรีโป สร้างใหม่ได้ทุกเมื่อ)
3. **คลิป 20 ตัว** — พรอมต์ในไฟล์นี้ แนบภาพตั้งต้นของทิศนั้นทุกคลิป

## ภาพตั้งต้น
- `jaguar_<n>_<ทิศ>.png` 900×900 สี่เหลี่ยม แบบฮิปโป / บาสเต็ด · ตัวสูง ~520 (58 % ของกรอบ วัดจากยอดหางม้าถึงเท้า) เท้าที่ 90 % → เหนือหัวว่าง ~0.55 เท่าตัวไว้ชูมีด ข้างละ ~0.5 เท่าตัวไว้เหวี่ยงมีด → ในคลิป 480p ตัวสูง ~280 px · ผมเธอฟูยาว: ถ้ามุมข้างผมล้นกรอบให้ลด ht
```
V=assets/heroes/jaguar; python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SE.webp E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=900 feet=.9 ht=520 clean=0
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ jaguar_1_S … jaguar_5_N · ทุกทิศใช้สเกลของมุมหน้า · clean=0 = ไม่ทาจุดเขียวในตัว (ช่องระหว่างแขน มีด ผม เป็นพื้นหลังจริง)
- ที่ตัดจริง (สเกล .438 ของภาพ 1254²): ตัวสูง 519–533 px · เหนือหัว (ยอดหางม้า) ว่าง .52–.56 เท่าตัว · ซ้าย / ขวา .47–.56 · ในคลิป 480p ~277–284 px · ผม หาง มีดสองเล่ม อยู่ในกรอบครบทุกทิศ
- สีเทอร์ควอยซ์บนชีต ≈ RGB 56,180,174 = เขียวเกินน้ำเงินนิดหน่อย (ฮิปโป 50,154,156 น้ำเงิน ≥ เขียว) → พรอมต์ภาพยืนสั่ง 'ฟ้าเทอร์ควอยซ์ น้ำเงินมากกว่าเขียวนิดๆ' · คีย์ของ cliphero ทนเขียวเกินได้ ~18 แล้ว despill ดันกลับเป็นฟ้า · ภาพยืนที่ได้: เทอร์ควอยซ์เฉลี่ย ≈ 20,193,195 (น้ำเงิน ≥ เขียว ผ่าน) · จุดในตัวที่คีย์จะทำให้โปร่ง 100–345 px จาก ~85–106k px ต่อภาพ (< 0.4 % ปลายขนนก / ขอบพลอย) → ไม่ต้องแก้ · ถ้าคลิปออกมาเขียวกว่านี้ (ขนนก พลอย ลูกปัด กำไล) ดูตอนตัด

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ฟันมีดคู่ · ชูมีด) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ฟันมีดคู่ → ชูมีด (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกร / แกะ)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย)
- ล็อกหน้า (ตาทองอำพันโต ลืมทั้งสองข้าง จมูกแมว ยิ้มหวานมั่นใจ ปากปิด — บนชีตภาพใหญ่ขยิบตาอ้าปาก ห้ามติดมา) ในมุมที่เห็นหน้า · มุมหลัง (NE, N) ใช้ประโยค 'เห็นแค่หลังหัว หน้าไม่หันมา' แทน ไม่มีกะพริบตา ไม่มีเชิดคาง
- ล็อกของติดตัว: จานสุริยะทอง + พัดขนนกแดง / ฟ้า + กระดิ่งทอง · ต่างหูห่วงทอง · สร้อยคอทองพลอยเทอร์ควอยซ์ · เสื้อดำ · กระโปรงแดง–ครีมขอบทอง · มีดออบซิเดียนการ์ดเสี้ยวจันทร์ทอง · หางลายจุด
- เดินอยู่กับที่แบบลู่วิ่ง ก้าวเบาแบบนักเต้น ~2 ก้าว/วิ สะโพกส่ายนิดๆ (คลิปเดินช้าจะไถลพื้น)
- ฟันมีดคู่ = ท่าเดียวกันทุกทิศ: ยกมีดสองเล่มขึ้นเหนือหัว แล้วเหวี่ยงลงมาข้างหน้าจนแขนสองข้างเหยียดตรง มีดชี้ไปข้างหน้า ค้างนิดนึง แล้วยืนนิ่งจนจบคลิป · มุมหลังสั่งให้มีดยังเห็นข้างตัว (ไม่งั้นโดนตัวบัง)
- 2026-11-24 19:41 คลิปแรกที่ได้ (ตี SE) ทำจากพรอมต์เดิม 'Attack … slashes … in a fast X' → โมเดลวาดรอยโค้งแดง + แสงขาว + กากบาท X ใหญ่ทับตัวทั้งที่สั่งห้าม (คำว่า Attack / slash / X น่าจะดึงเอฟเฟกต์มา) → พรอมต์ตีใหม่ไม่มีคำพวกนี้ บอกแค่การเคลื่อนไหว ซึ่งเป็นท่าเดียวกับที่โมเดลทำในคลิป SE (ยกมีดเหนือหัว → เหวี่ยงไปข้างหน้า) · คลิป SE เดิมใช้ได้ ไม่ต้องทำใหม่ · ถ้าคลิปใหม่ยังมีเอฟเฟกต์ติดมาก็ส่งมาได้เลย เลือกเฟรมเลี่ยงเอาได้
- ชูมีด = ชูมีดเล่มหนึ่งเหนือหัว ใบชี้ฟ้า อีกเล่มลดต่ำไว้ข้างหลัง (มุมหน้าเชิดคางนิดๆ) ค้างนิ่ง ~1 วิ แล้วกลับท่าเดิม — เกมค้างเฟรมนี้ตอนร่ายยาว และตอนลอยของ Predator Drop ก่อนลงฟัน · บนชีตท่าเวทยกมือเปล่า แต่ในคลิปมีดต้องอยู่ในมือทั้งสองเล่มตลอด จึงชูมีดแทน
- ห้ามเบลอ · ห้ามรอยฟันสีแดง / แสงที่ใบมีด / ดวงอาทิตย์ดำ / ควันม่วงแบบในชีต (เอฟเฟกต์ใส่ด้วยโค้ดในเกม) · กล้องนิ่งไม่ซูม · พื้นเขียวตลอด · ตัว + มีดสองเล่ม + ผม + หางอยู่ในกรอบตลอด
- ไม่ระบุมือซ้าย / ขวาในพรอมต์คลิป (ภาพตั้งต้นบอกเองว่าอะไรอยู่ฝั่งไหน)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- **คลิปครบ 20 อันมาแล้ว 2026-11-24 22:05 → ใส่เกมแล้ว** (`assets_jaguar.js` สร้างจาก `tools/clips/jaguar_plan.json` — ทุกการเลือกเฟรมเขียนไว้ใน `_note` ของไฟล์นั้น): อัปโหลด 1000001249–1268 มาเป็น buff, attack, walk, idle ต่อทิศ SE, S, E, NE, N · เวลาเฟรม attack / buff / walk / hurt = atlas เดิมทุกทิศ (เช็กแล้ว: 35 แอ็กชัน × 8 ทิศ ลำดับเฟรม + เวลา event เท่าเดิมทุกอัน, จังหวะโดนของ 26 สกิลเท่าเดิมเมื่อปิดการตีพลาดแบบสุ่ม) · คลิปทุกทิศมีเอฟเฟกต์ที่โมเดลแอบใส่ (รอยฟัน แสงขาว กากบาท ประกาย) → ท่าตีกระโดดจากท่าง้างไปท่าจบตรงเฟรมโดน · ชูมีด S / N ใช้เฟรมตอนลดมีดเล่นถอยหลัง (ช่วงยกจริงมีรอยแดง / แสงขาวเหลือง) · ใบมีดสว่างขาวใน NE 7–8 ปรับให้ดำด้วยตัวเลือกใหม่ `deglow` · socket = ใบมีดจริง (head = ปลายมีด, grip = โคนมีดที่การ์ดทอง) ตัวเลือกใหม่ `blade` · CHAR_SCALE.jaguar 1.57 (เดิม .94) และ char_jaguar_fx.js ขยายจุดมีดตาม CHAR_SCALE (s2r) ให้รอยฟัน / แสงที่มีดตรงมีด · หน้า HUD `assets/heroes/jaguar/face.webp` · หน้าเลือกตัว = ภาพใหญ่ซ้ายของชีต (`tools/bigpose_cut.py` → `tools/select_cut.py`, SELV jaguar 2)
- คลิปตี SE (เจ้าของส่ง 2026-11-24 19:41, `…1000001250.mp4`, 480² 24 fps 124 เฟรม, พรอมต์เดิม): ยืน 0–8 · กางแขน 9–13 · ยกมีดเหนือหัว 14–21 (มีดเล่มหลังลากรอยโค้งแดง: 15–18 ลบได้ด้วยตัวเลือก `unstreak` ของ cliphero, 19–21 รอยทับผม ห้ามใช้) · เหวี่ยง 22–24 + รอยโค้งแดงขาว 22–35 · แสงขาว + กากบาท 36–46 · ท่าจบมีดชี้หน้า 47–59 (47–51 มีจุดประกายเล็ก คีย์ลบเอง) · กลับ 60–67 · ยืน 68+ → แถว SE 12 เฟรม = 9, 12, 16u, 18u, **47** (contact), 52, 56, 60, 62, 64, 66, 69 (u = `"unstreak":{"attack/SE":[16,18]}`) ตรวจด้วยภาพแล้ว · ท่าจบไม่มีเฟรมเหวี่ยงกลางทาง (ทุกเฟรมเหวี่ยงโดนรอยแดงทับ) → กระโดดจากท่ายกมีดไปท่าจบตรงจังหวะโดน แล้วให้เอฟเฟกต์ฟันของเกมเล่นตรงนั้น
- ตัดด้วย `tools/cliphero.py` + แผนใหม่ `tools/clips/jaguar_plan.json` (ดู `tools/clips/sheep_plan.json` / `wukong_plan.json`: loop ช่วงที่ลืมตา, เลือกเฟรมเลี่ยงแสง / รอยฟันที่โมเดลแอบใส่, flipDirs ถ้ามีคลิปหันผิดฝั่ง, perDir ถ้าคลิปบางทิศถ่ายมาเล็ก / ใหญ่กว่า) → เขียนทับ `assets_jaguar.js` ด้วย prefix เดิม JAG (index.html สลับ atlas ด้วย JAG_ART อยู่แล้ว atkRemap {}) · แก้ขนาดไฟล์ในตาราง MB ของหน้าโหลด + ใส่ ?v= ให้ assets_jaguar.js
- **เวลาเฟรมต้องเท่า atlas เดิมทุกทิศ** (ลุคเดิมจากคลิป) → จังหวะโดน / ปล่อยสกิลเท่าเดิม bench ไม่เปลี่ยน · เช็ก `python3 tools/fxlab.py hits jaguar` ก่อน / หลัง:
  - attack 12 เฟรม 900 ms · N [110,120,50,50,70,50,120,70,50,50,50,110] contact 6 (โดนที่ 450 ms) · NE = E [80,50,50,100,50,120,60,120,50,50,50,120] contact 6 (450) · SE [50,50,190,70,90,50,50,50,50,50,90,110] contact 4 (360) · S [80,50,90,50,50,50,70,200,50,50,50,110] contact 6 (370)
  - buff · N 12 เฟรม [130,50,50,50,50,110,260,450,60,50,50,90] peak 7 (700 ms) · NE [80,60,50,50,50,50,120,160,480,60,60,180] peak 7 (460) · E [70,50,50,50,50,70,170,580,50,50,50,160] peak 7 (510) · SE **6 เฟรม** × 220 peak 3 (660) · S [170,50,50,230,50,110,390,50,50,50,50,150] peak 7 (1,050)
  - walk 8 × 100 (E [110,90,90,110,110,90,90,110]) · idle 12 เฟรม 2.4 วิ · hurt 7 เฟรม 550 ms
- sockets: atlas เดิมมีตำแหน่งมีดจริงทุกเฟรม (head / grip ของท่าตี + ร่าย) · cliphero ทำ socket สังเคราะห์ → ทำ socket ปลายมีดใหม่ (orbFix / orbLerp อ่านด้วยตา หรือหาใบมีดดำ) แล้วเช็กว่ารอยฟัน / ประกายของ char_jaguar_fx.js ยังอยู่ที่มีด
- วัด CHAR_SCALE.jaguar ใหม่ (ตอนนี้ .94 = คลิปลุคเดิม) ให้ยืนสูงเท่าหมาป่า
- หน้า HUD = ตัดหัวจาก view_S ผ่าน window.HUD_FACE (แบบแกะ / ลิง / ฮิปโป) · หน้าเลือกตัว = `assets/heroes/jaguar/select.webp` ใหม่จาก view_SE (`tools/select_cut.py`; ตอนนี้เป็นลุคเดิม) · ชื่อในหน้าเลือกตัวยังเป็น 'Black Jaguar' (char_create.js) — เจ้าของจะเปลี่ยนเป็น 'Eclipse Jaguar' หรือไม่ ยังไม่ได้ถาม
- ยังเป็นลุคเก่า: ไอคอนสกิล 53 + สกิลเสริม 10, พื้นหลังผังสกิล 4 ภาพ, ภาพเอฟเฟกต์ 36 ภาพ · ยังไม่มี: ท่านั่ง (hero_sit.js)"""),
 'dragon': dict(
  title='มังกรคราม ลุคใหม่ (ปรมาจารย์ฝ่ามือสายฟ้า · Thunder Palm Sage)',
  who='the blue dragon martial artist in this picture', P='He', p='he', pos='his', weapon='fists',
  face="Keep his face exactly as in the picture: the same glowing golden eyes under the same heavy brows, the same long "
       "snout and the same fierce, confident look, mouth closed with only the tips of his fangs showing.",
  back_face={'NE': "We see him mostly from behind: the back of his head with the huge silver-white mane, the backs of the two "
                   "gold horns and only the edge of his snout with one eye and one whisker, as in the picture; his face never "
                   "turns toward us.",
             'N': "We only see the back of his head: his huge silver-white mane falling down his back and the backs of the "
                  "two gold horns, as in the picture; his face never turns toward us."},
  keep={d: ("His two gold lightning-bolt horns, his two long white whiskers, his huge silver-white mane, the dark-indigo "
            "sleeveless vest with gold trim, the red rope belt with its round gold clasp and two red tassels, the gold "
            "studded knuckle guards on both fists and his long blue tail with the white tuft stay exactly the same.")
        for d in ('S', 'SE', 'E')}
       | {d: ("His two gold lightning-bolt horns, the silver-white mane, the back of the dark-indigo vest, the red rope belt, "
              "the gold knuckle guards on both fists and his long blue tail with the white tuft stay exactly the same.")
          for d in ('NE', 'N')},
  spos=dict.fromkeys(DIRS, 'loosely clenched at his sides'),
  blink=", and he blinks once",
  vis=" His punching arm stays visible beside his body during the whole punch.",
  fmt={'pvis': ('', " His open palm stays visible beside his body while he holds the pose.")},
  inframe="his whole body, both fists, his whole mane, both horns, both whiskers and his whole tail stay inside the frame.",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no water, no lightning, no clouds, no spirit "
       "dragon, no speed lines, no magic effects, no text.",
  act={
   'idle': "Idle loop of {who}. {facing} He stands in a firm, ready martial-arts stance, both fists {spos}, and breathes "
           "slowly: his chest rises and falls, his long mane and his two whiskers drift gently and the red tassels and his "
           "tail sway slowly{blink}. The last frame matches the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: firm, springy "
           "steps (about two steps per second) in his wooden geta sandals, both fists {spos} swinging a little with his "
           "arms, his mane and whiskers bouncing, the red tassels swinging and his tail swaying behind him. He does not move "
           "across the frame and the ground does not move. The last frame matches the first frame so the clip loops.",
   'attack': "Attack of {who}. {facing} He pulls one fist back to his side in a short, quick wind-up, then shoots a fast, "
             "straight punch forward toward the way he is facing, his arm fully extended with the gold knuckle guard "
             "leading, holds the punch for an instant, then pulls the fist back, returns to his starting pose and stands "
             "still for the rest of the clip. The whole punch takes less than one second. His feet stay in place.{vis} "
             "Clean outlines in every frame, no motion blur.",
   'buff': "Power move of {who}. {facing} He bends his knees a little and draws both hands back to one hip, gathering "
           "strength, then thrusts one open palm forward toward the way he is facing, fingers pointing up, with his other "
           "hand pulled back to his hip in a fist; he holds that palm-strike pose still for about one second, then returns "
           "to his starting pose and stands still for the rest of the clip. His feet stay in place.{pvis} Clean outlines in "
           "every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป · ท่าพุ่ง Horn Rush / Riptide Step / Cloud Step ก็ใช้คลิปนี้เร่ง ×3.2)',
           'attack': 'ต่อย (attack · ตีปกติ + สกิลหมัด / ฝ่ามือทุกท่า — เกมเล่นช่วงง้าง → ยืดสุดซ้ำเร็วๆ เป็นหมัดรัว)',
           'buff': 'ผลักฝ่ามือ (buff · Heaven Push / คำราม / ร่ายน้ำวน ลมหายใจมังกร / บัฟ / อัลติ — เกมค้างเฟรมผลักสุดตอนท่ายาว)'},
  start='dragon_{n}_{d}.png',
  header="""เจ้าของเลือกแบบ 3 'ปรมาจารย์ฝ่ามือสายฟ้า' 2026-11-24 16:51 ("อันนี้เท่ แต่ติดตรงผ้าลายเสือ") แล้วส่งชีต v2 ที่ไม่มีผ้าลายเสือมา 17:10 · ชีต `assets/heroes/dragon/sheet_thunder_palm.webp` · หน้าตา + พรอมต์ภาพยืน 5 มุม: `DRAGON_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว'

## ลำดับงาน
1. **ภาพยืน 5 มุม** ✓ มาแล้ว 2026-11-24 17:28 (เจ้าของส่ง 5 ภาพ 1254² พื้นเขียว เรียง หลัง · เฉียงหลัง · หน้า · เฉียงหน้า · ข้าง ไม่มีข้อความ · หันขวาทุกภาพ กำหมัดข้างตัว ปากปิดเห็นปลายเขี้ยว ไม่มีเอฟเฟกต์ หางอยู่ซ้ายภาพทุกมุม) → `assets/heroes/dragon/view_S|SE|E|NE|N.webp`
2. **ภาพตั้งต้น** ✓ ส่งแล้ว 2026-11-24 — ตัดจากภาพ 5 มุม (คำสั่งข้างล่าง) เป็น `dragon_1_S.png … dragon_5_N.png` (ไม่เก็บในรีโป สร้างใหม่ได้ทุกเมื่อ)
3. **คลิป 20 ตัว** — พรอมต์ในไฟล์นี้ แนบภาพตั้งต้นของทิศนั้นทุกคลิป

## ภาพตั้งต้น
- `dragon_<n>_<ทิศ>.png` 900×900 สี่เหลี่ยม แบบฮิปโป / จากัวร์ · ตัวสูง ~520 (58 % ของกรอบ วัดจากปลายเขาถึงพื้นรองเท้า) เท้าที่ 90 % → ในคลิป 480p ตัวสูง ~280 px · เขาสูง แผงคอฟู หางยาว และหมัดต้องยื่นสุดแขนได้: ถ้ามุมข้าง (หางข้างหลัง + หมัดข้างหน้า) ชิดขอบ ให้ลด ht
```
V=assets/heroes/dragon; python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SE.webp E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=900 feet=.9 ht=520 clean=0
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ dragon_1_S … dragon_5_N · ทุกทิศใช้สเกลของมุมหน้า · clean=0 = ไม่ทาจุดเขียวในตัว (ชุดไม่มีสีเขียวเลย ช่องระหว่างแขน หนวด แผงคอ เป็นพื้นหลังจริง) · น้ำเงินบนชีต ≈ RGB 59,81,183 ตัดพื้นเขียวได้สะอาด
- ที่ตัดจริง (สเกล .430 ของภาพ 1254², ภาพ 5 มุมสูงต่างกันแค่ ≤ 1.3 %): ตัวสูง 520–527 px · เหนือปลายเขาว่าง .54–.56 เท่าตัว · ซ้าย .46–.52 · ขวา .54–.58 (หมัดยื่นสุดแขนยังอยู่ในกรอบ) · ในคลิป 480p ~277–281 px · แผงคอ เขา หนวด หาง อยู่ในกรอบครบทุกทิศ
- เขียวในภาพยืน: แอ่งเขียวใหญ่ที่ถูกล้อม (ระหว่างหางกับขา ใต้แขน ในวงหนวด) = พื้นหลังจริง ~93 % เป็นสีพื้นเป๊ะ · จุดเขียวเข้มเล็กๆ 15–155 px ข้างวงหนวด = พื้นหลังที่มองผ่านช่องแคบ · ตัวมังกรไม่มีสีเขียวเลย → ไม่ต้องแก้

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ต่อย · ผลักฝ่ามือ) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ต่อย → ผลักฝ่ามือ (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกรลุคเดิม / แกะ)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย)
- ล็อกหน้า (ตาทองเรือง คิ้วหนา ปากยาว สีหน้าดุมั่นใจ ปากปิดเห็นแค่ปลายเขี้ยว — บนชีตภาพใหญ่อ้าปากคำราม ห้ามติดมา) ในมุมที่เห็นหน้า · มุมหลัง (NE, N) ใช้ประโยค 'เห็นแค่หลังหัว หน้าไม่หันมา' แทน ไม่มีกะพริบตา
- ล็อกของติดตัว: เขาทองรูปสายฟ้า · หนวดขาวสองเส้น · แผงคอขาวเงิน · เสื้อกั๊กครามขอบทอง · เชือกแดงหัวเข็มขัดทอง + พู่แดงสองพู่ · สนับมือทองปุ่มกลม · หางน้ำเงินปลายพู่ขาว
- ไม่มีอาวุธ: กำหมัดหลวมๆ ข้างตัวทุกคลิป ยกเว้นตอนต่อย / ผลักฝ่ามือ
- เดินอยู่กับที่แบบลู่วิ่ง ก้าวหนักแน่นเด้งๆ ~2 ก้าว/วิ (คลิปเดินช้าจะไถลพื้น · คลิปเดิน S ของมังกรลุคเดิมกล้องซูมเข้า — ห้ามซูม)
- ต่อย = หมัดตรงเร็ว ท่าเดียวกันทุกทิศ: ง้างหมัดข้างเอว พุ่งหมัดตรงยืดสุดแขน สนับมือทองนำ ค้างนิดนึง ดึงกลับ ยืนนิ่งจนจบคลิป — เกมเอา 4 เฟรมรอบจังหวะยืดสุด (ง้าง → พุ่ง → ยืดสุด → เริ่มดึงกลับ) มาเล่นซ้ำเร็วๆ เป็นหมัดรัว ช่วงนี้ต้องคมชัดไม่เบลอ · มุมหลังสั่งให้แขนที่ต่อยยังเห็นข้างตัว (ไม่งั้นโดนแผงคอ / ตัวบัง)
- ผลักฝ่ามือ = ย่อเข่านิดๆ ดึงมือสองข้างมาข้างเอว แล้วผลักฝ่ามือเปิดไปข้างหน้า นิ้วชี้ขึ้น อีกมือกำไว้ข้างเอว ค้างนิ่ง ~1 วิ แล้วกลับท่าเดิม — เกมใช้ทั้งคลิปกับฝ่ามือผลัก คำราม ร่าย บัฟ อัลติ และค้างเฟรมผลักสุดตอนท่ายาว (Calm Breath)
- ห้ามเบลอ · ห้ามน้ำวน สายฟ้า เมฆ มังกรปราณ แบบในชีต (เอฟเฟกต์ใส่ด้วยโค้ดในเกม `dragon_vfx.js`) · กล้องนิ่งไม่ซูม · พื้นเขียวตลอด · ตัว + หมัด + แผงคอ + เขา + หนวด + หางอยู่ในกรอบตลอด
- ไม่ระบุมือซ้าย / ขวาในพรอมต์คลิป (ภาพตั้งต้นบอกเองว่าอะไรอยู่ฝั่งไหน)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- ตัดด้วย `tools/cliphero.py` + แผนใหม่ `tools/clips/dragon_plan.json` (ดู `tools/clips/sheep_plan.json` / `wukong_plan.json`: loop ช่วงที่ลืมตา, เลือกเฟรมเลี่ยงแสง / น้ำ / สายฟ้าที่โมเดลแอบใส่, flipDirs ถ้ามีคลิปหันผิดฝั่ง, perDir ถ้าคลิปบางทิศถ่ายมาเล็ก / ใหญ่กว่า) → เขียนทับ `assets_dragon.js` ด้วย prefix เดิม DRG (index.html สลับ atlas ด้วย DRG_ART อยู่แล้ว atkRemap {}) · แก้ขนาดไฟล์ในตาราง MB ของหน้าโหลด + ใส่ ?v= ให้ assets_dragon.js · atlas ลุคเดิมอยู่ในประวัติ git
- **เวลาเฟรมต้องเท่า atlas เดิมทุกทิศ** → จังหวะโดน / ปล่อยสกิลเท่าเดิม bench ไม่เปลี่ยน · เช็ก `python3 tools/fxlab.py hits dragon` ก่อน / หลัง:
  - attack 12 เฟรม · S = E = NE [55,40,40,40,75×8] contact 2 (โดนที่ 95 ms ยาว 775) · SE [55×4,40×3,75×5] contact 5 (260 ms ยาว 715) · N [55,55,40,40,40,75×7] contact 3 (150 ms ยาว 755) → เฟรม contact = หมัดยืดสุด, ก่อนหน้า = ง้าง / กำลังพุ่ง, หลังจากนั้น = ค้าง + ดึงกลับ + ยืน
  - buff 12 × 70 ms · peak S 2 (140 ms) · SE 3 (210) · E 6 (420) · NE 5 (350) · N 5 (350) → เฟรม peak = ผลักฝ่ามือสุด, ก่อนหน้า = ดึงมือมาข้างเอว, หลังจากนั้น = ค้างท่า + กลับท่าเดิม
  - walk 8 เฟรม · S 125 · SE 135 · E 151 · NE 151 · N 146 ms ต่อเฟรม (รอบละ 1.0–1.2 วิ) · idle 12 เฟรม · S 94 · SE 167 · E 177 · NE 90 · N 132 ms · hurt 7 × 70
- ใครใช้เฟรมไหน (char_dragon.js): dPunches = ตีปกติ (Azure Fist / Dragon Chain / Dragon Tail Sweep) + Tide Jab, Hundred Waves, Whirlpool Hook, Tsunami Uppercut, Wind Palm, Thunder Seal Palm, Twin Dragon Palms, Abyssal Torrent → หมัดกลางคอมโบเล่นเฟรม contact−2 … contact+1 เร็ว ×3.2 หมัดสุดท้ายเล่นจาก contact−3 (หรือเฟรมแรก) ถึงจบ · Great Azure Torrent ค้างเฟรม contact · Komainu Guard + Ebb and Flow ค้าง buff เฟรม 2 · Calm Breath ค้าง buff peak · dBurst / buffAct (Lion's Roar, Heaven Push, Mirror Pond, Maelstrom, Dragon's Breath, Shishi Awakening, Storm Sovereign, Azure Dragon Descends) = buff ทั้งคลิป · dDash (Horn Rush, Riptide Step, Cloud Step) = walk ×3.2
- เอฟเฟกต์ไม่อ่าน socket: หมัดน้ำ / ฝ่ามือใน `dragon_vfx.js` ออกจาก hand() = 17 px หน้าตัว สูง z 38 คงที่ → ถ้าแขนตัวใหม่ยาว / ตัวสูงต่างจากเดิม ปรับ hand() ให้ตรงหมัดจริง (ดูช็อตตอนต่อย 5 ทิศ) · atlas เดิมมี socket ท่าตีแบบสังเคราะห์ (cliphero ทำให้เหมือนเดิม)
- วัด CHAR_SCALE.dragon ใหม่ (ตอนนี้ 1.64 = คลิปลุคเดิม) ให้ยืนสูงเท่าหมาป่า
- หน้า HUD = ตัดหัวจาก view_S ผ่าน window.HUD_FACE (แบบแกะ / ลิง / ฮิปโป — มังกรยังไม่มีเลย ใช้หน้า default) · หน้าเลือกตัว = `assets/heroes/dragon/select.webp` ใหม่ (`tools/select_cut.py`; ตอนนี้เป็นลุคเดิม) · คำโปรยหน้าเลือกตัว 'นักมวยมังกรสิงโต' (char_create.js) — ลุคใหม่ไม่มีสิงโตแล้ว เปลี่ยนเป็น 'นักมวยมังกร' ได้ถ้าเจ้าของโอเค
- ยังเป็นลุคเก่า: ไอคอนสกิล 56, พื้นหลังผังสกิล 4 ภาพ, ภาพเอฟเฟกต์วาด 26 ภาพ (ใช้แค่ ?vfx3=0) · ยังไม่มี: ท่านั่ง (hero_sit.js)"""),
 'wolf': dict(
  title="หมาป่าขาว ลุคใหม่ (ทายาทเฟนรีร์ · Fenrir's Heir)",
  who='the white wolf warrior in this picture', P='He', p='he', pos='his', weapon='greataxe',
  face="Keep his face exactly as in the picture: the same bright ice-blue eyes under the same strong brows, the same red "
       "scar over one brow, the same muzzle and the same calm, confident look, mouth closed.",
  back_face={'NE': "We see him mostly from behind: the back of his head with both pointed ears and the crimson cape with "
                   "its white fur edge; his head is turned to the right, so we see only the side of his face with one "
                   "ice-blue eye, the red scar and his muzzle, as in the picture; his face never turns toward us.",
             'N': "We only see the back of his head with both pointed ears and the crimson cape with its white fur edge "
                  "across his back, as in the picture; his face never turns toward us."},
  keep={d: ("His crimson fur-lined cape with the cream fur collar, the dark-steel wolf-head pauldron, the deep-navy tunic "
            "with the silver knotwork band, the round silver belt buckle, the steel cuff with the broken chain, the leather "
            "bracers, the fur-cuffed boots, his huge bushy white tail and the greataxe with its silver blade carved with a "
            "wolf head stay exactly the same.") for d in ('S', 'SE', 'E')}
       | {d: ("His crimson cape with the white fur edge, the dark-steel wolf-head pauldron, the back of the navy tunic and "
              "the belt, the broken chain, the fur-cuffed boots, his huge bushy white tail and the greataxe with its silver "
              "blade stay exactly the same.") for d in ('NE', 'N')},
  spos=dict.fromkeys(DIRS, 'upright in his hand beside him, its end resting on the ground'),
  blink=", his ears twitch once, and he blinks once",
  vis=" His swinging arm and the whole axe stay visible beside his body during the whole swing.",
  fmt={'pvis': ('', " The raised axe stays visible above his head while he holds the pose."),
       'chin': (', lifting his chin proudly', '')},
  inframe="his whole body, the whole greataxe, both ears and his whole tail stay inside the frame.",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no light trails, no streaks of colour, no red "
       "energy, no ice, no lightning, no runes in the air, no magic effects, no text.",
  act={
   'idle': "Idle loop of {who}. {facing} He stands tall in a firm, ready stance, the greataxe {spos}, his other fist "
           "clenched at his side with the broken chain hanging from its cuff, and breathes slowly: his chest rises and "
           "falls, the fur of his collar stirs, the broken chain and the cape sway a little and his big bushy tail sways "
           "slowly{blink}. The last frame matches the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: firm, springy "
           "steps (about two steps per second) in his fur-cuffed boots, the greataxe carried upright in his hand beside "
           "him with its end just above the ground, his other arm swinging a little with the broken chain, his cape and "
           "his bushy tail bouncing behind him. He does not move across the frame and the ground does not move. The last "
           "frame matches the first frame so the clip loops.",
   'attack': "Overhead axe chop of {who}. {facing} He lifts the greataxe up and back over his shoulder in a short wind-up, "
             "then swings it down and forward toward the way he is facing in one powerful chop until the axe head is low "
             "in front of him; he holds that pose for a moment, then lifts the axe back up, returns to his starting pose "
             "and stands still for the rest of the clip. The whole move takes about one second. His feet stay in "
             "place.{vis} The axe stays exactly as drawn, and the air around it stays empty and plain green in every "
             "frame. Clean outlines in every frame, no motion blur.",
   'buff': "Battle pose of {who}. {facing} He grips the greataxe with both hands and raises it high above his head, holding "
           "the haft level like a bar with the blade at one end, his chest out{chin}; he holds that pose still for about "
           "one second, then lowers the axe back down to his side, returns to his starting pose and stands still for the "
           "rest of the clip. His feet stay in place.{pvis} The raised axe stays inside the frame. Clean outlines in "
           "every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป)',
           'attack': 'ฟันขวาน (attack · ตีปกติ + สกิลฟันขวานทุกท่า — เอฟเฟกต์ฟันวิ่งตามหัวขวานทุกเฟรม)',
           'buff': 'ชูขวาน (buff · บัฟ หอน ร่ายรูน พายุ อัลติ — เกมปล่อยสกิลที่เฟรมชูสุด)'},
  start='wolf_{n}_{d}.png',
  header="""เจ้าของเลือกแบบ 1 'ทายาทเฟนรีร์' 2026-11-24 20:28 ("เอาอันนี้ เก็บภาพซ้ายไว้ด้วย จะเอาไปทำภาพในหน้าเลือกตัวละคร") · ชีต `assets/heroes/wolf/sheet_fenrir_heir.webp` · ภาพใหญ่ = หน้าเลือกตัวแล้ว · หน้าตา + พรอมต์ภาพยืน 5 มุม: `WOLF_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว'

## ลำดับงาน
1. **ภาพยืน 5 มุม** ✓ ครบแล้ว — 4 มุมมา 2026-11-24 20:50 (หลัง · ข้าง · เฉียงหน้า · หน้า) + มุมเฉียงหลังมา 20:57 ('ลืมรูปนึง') · 1254² พื้นเขียว หันขวา ถือขวานทุกมุม ไม่มีสีเขียวบนตัว → `assets/heroes/wolf/view_S|SE|E|NE|N.webp`
2. **ภาพตั้งต้น** ✓ ส่งครบ 5 ทิศแล้ว 2026-11-24 (`wolf_1_S` `wolf_2_SE` `wolf_3_E` `wolf_5_N` 20:50 · `wolf_4_NE` 20:57 สเกลเดียวกัน) — คำสั่งข้างล่าง · ไม่เก็บในรีโป สร้างใหม่ได้ทุกเมื่อ
3. **คลิป 20 ตัว** ✓ มาแล้ว 19 คลิป 2026-11-25 08:34 (ไม่มีคำพูด · 544×544 24 fps) — **ขาด 'ฟันขวาน' เฉียงหลัง (NE)** → ในเกมทิศนั้นยืมท่าฟันด้านข้าง (E) แบบที่หมาป่าเดิมทำมาตลอด · ใส่เกมแล้ว: `assets_wolf.js` (แผน `tools/clips/wolf_plan.json`, บันทึกใน CLAUDE.md หัวข้อ 'Wolf sprite BUILT') · ถ้าส่งคลิปฟัน NE มา: เพิ่มแถว NE ในแผน + `atkRemap:{}` โดยจังหวะฟันต้องเท่าแถว E (โดน 450 ms)

## ภาพตั้งต้น
- `wolf_<n>_<ทิศ>.png` 900×900 สี่เหลี่ยม แบบฮิปโป / จากัวร์ / มังกร · ขวานยาวเกือบเท่าตัว: ยกข้ามไหล่ตอนง้าง + ยื่นไปข้างหน้าตอนฟัน + ชูเหนือหัวตอนบัฟ → ต้องมีที่ว่างเหนือหัวและสองข้างมากกว่าตัวอื่น · เริ่มที่ ht ~480 (ในคลิป 480p ตัวสูง ~255 px) แล้วดูว่าที่ว่างพอไหม
```
V=assets/heroes/wolf; python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SE.webp E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=900 feet=.9 ht=480 clean=0
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ wolf_1_S … wolf_5_N · ทุกทิศใช้สเกลของมุมหน้า (ใส่ S ก่อนเสมอ ตอนเพิ่ม NE ทีหลังก็รัน S + NE ด้วยกัน) · clean=0 = ไม่ทาจุดเขียวในตัว (ชุดไม่มีสีเขียวเลย · ช่องระหว่างด้ามขวานกับตัว ใต้แขน ระหว่างข้อโซ่ เป็นพื้นหลังจริง)
- ที่ตัดจริง (สเกล .392 ของภาพ 1254², ภาพยืน 5 มุมสูงต่างกัน ≤ 2 %): ตัวรวมขวานสูง 471–482 px · เหนือหัวว่าง .69–.72 เท่าตัว (ง้างขวานข้ามไหล่ได้) · ซ้าย .54–.59 · ขวา .52–.56 (เลยใบขวานที่ถืออยู่ไปอีก ฟันลงข้างหน้าพอดี) · ในคลิป 480p ~251–257 px
- ภาพยืนที่ได้: แผลเป็นมุมหน้าเป็นขีดเดียว แต่มุมเฉียงหน้า / ข้าง / เฉียงหลังวาดเป็นกากบาท (เล็กมาก ไม่ต้องแก้) · เปียห้อยหลังหูขวาตรงทุกมุม · มุมข้างถือขวานแล้ว · มุมเฉียงหลังหันหัวไปทางขวาจนเห็นข้างหน้า (ตาฟ้าข้างเดียว แผลเป็น ปาก) → พรอมต์คลิป NE เขียนตามภาพ ไม่สั่งให้ซ่อนตา · เศษโซ่ขาด 2 ชิ้นลอยใต้ข้อมือในมุมเฉียงหลัง ติดมาในภาพตั้งต้นด้วย

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ฟันขวาน · ชูขวาน) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ฟัน → ชู (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกรลุคเดิม / แกะ / บาสเต็ด / ฮิปโป / จากัวร์)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย)
- ล็อกหน้า (ตาฟ้า คิ้วเข้ม แผลเป็นแดง ปากปิด สีหน้ามั่นใจ — บนชีตภาพใหญ่ยิ้มอ้าปาก ห้ามติดมา) ในมุมที่เห็นหน้า · มุมเฉียงหลัง NE: เห็นหลังเป็นหลัก หัวหันข้างเห็นตาฟ้าข้างเดียว แผลเป็น ปาก ตามภาพ แต่หน้าไม่หันมา · มุมหลัง N: เห็นแค่หลังหัว · สองมุมนี้ไม่มีกะพริบตา
- ล็อกของติดตัว: ผ้าคลุมแดงบุขน ปลอกคอขนครีม · เกราะบ่าหัวหมาป่า · เสื้อกรมแถบลายปมเงิน · หัวเข็มขัดเงินกลม · กำไลโซ่ขาด · ปลอกแขนหนัง · บูทขอบขน · หางพวงขาว · ขวานใบเงินสลักหัวหมาป่า
- เดินอยู่กับที่แบบลู่วิ่ง ~2 ก้าว/วิ ถือขวานตั้งข้างตัว ปลายด้ามลอยเหนือพื้นนิดๆ
- ฟันขวาน = ยกขวานข้ามไหล่ แล้วฟันลงทแยงไปข้างหน้าจนหัวขวานต่ำอยู่หน้าตัว ค้างนิดนึง ยกกลับ ยืนนิ่งจนจบคลิป · **ไม่ใช้คำว่า attack / slash ในพรอมต์** (คลิปแรกของจากัวร์: โมเดลวาดรอยฟันสีแดง แสงขาว ตัว X ทับท่า) + สั่งให้อากาศรอบขวานเป็นพื้นเขียวเปล่าทุกเฟรม · มุมหลังสั่งให้แขนกับขวานยังเห็นข้างตัว
- ชูขวาน = จับขวานสองมือ ยกขึ้นเหนือหัว **ด้ามขนานพื้น** (ถ้าชี้ฟ้า ขวานยาวจะล้นกรอบ) ค้างนิ่ง ~1 วิ แล้ววางลงข้างตัว — เกมใช้ทั้งคลิปกับบัฟ หอน ร่ายรูน พายุ อัลติ
- ห้ามเบลอ · ห้ามแสงแดง น้ำแข็ง สายฟ้า รูนลอย แบบในชีต (เอฟเฟกต์ใส่ด้วยโค้ดในเกม `wolf_fx.js` / `wolf_vfx3.js`) · กล้องนิ่งไม่ซูม · พื้นเขียวตลอด · ตัว + ขวานทั้งเล่ม + หู + หางอยู่ในกรอบตลอด
- ไม่ระบุมือซ้าย / ขวาในพรอมต์คลิป (ภาพตั้งต้นบอกเองว่าขวาน / โซ่อยู่ฝั่งไหน)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- ตัดด้วย `tools/cliphero.py` + แผนใหม่ `tools/clips/wolf_plan.json` (ดู `hippo_plan.json` / `bastet_plan.json`: loop ช่วงที่ลืมตา, เลือกเฟรมเลี่ยงรอยฟัน / แสง / ฝุ่นที่โมเดลแอบใส่, flipDirs ถ้ามีคลิปหันผิดฝั่ง, perDir ถ้าคลิปบางทิศถ่ายมาเล็ก / ใหญ่กว่า, "unstreak" ลบรอยสีแดงไม่มีเส้นขอบ)
- **เขียนเป็นไฟล์ใหม่ `assets_wolf.js`** (prefix ใหม่ เช่น WLF + สลับเข้าใน index.html แบบ BST_ART / HIP_ART เฉพาะ `?char=wolf` + รายการ document.write + ตาราง MB ของหน้าโหลด) · **ห้ามเขียนทับ `assets.js`**: มันคือร่างชั่วคราวของจิ้งจอก อนูบิส สิงโต จระเข้ อีกา และ atlas ฐานที่ทุกตัวโหลด
- **เวลาเฟรมต้องเท่า `assets.js` ทุกทิศ** → จังหวะโดน / ปล่อยสกิลเท่าเดิม bench ไม่เปลี่ยน · เช็ก `python3 tools/fxlab.py hits wolf` ก่อน / หลัง:
  - attack 12 เฟรม 900 ms · S [80,50,90,50,50,50,70,200,50,50,50,110] contact 6 (โดนที่ 370 ms) · SE [50,50,190,70,90,50,50,50,50,50,90,110] contact 4 (360 ms) · E [80,50,50,100,50,120,60,120,50,50,50,120] contact 6 (450 ms) · N [110,120,50,50,70,50,120,70,50,50,50,110] contact 6 (450 ms) · NE: atlas เดิมให้เกมเล่นแถว E แทน (atkRemap NE→E) → คลิป NE ใหม่ใช้เวลาเฟรม + contact ของ E แล้วตั้ง atkRemap {} (แบบบาสเต็ด) · เฟรม contact = ใบขวานลงถึงจุดฟัน
  - buff 12 เฟรม 1.4 วิ peak 7 · S [170,50,50,230,50,110,390,50,50,50,50,150] (1,050 ms) · E [70,50,50,50,50,70,170,580,50,50,50,160] (510) · NE [80,60,50,50,50,50,120,160,480,60,60,180] (460) · N [130,50,50,50,50,110,260,450,60,50,50,90] (700) · SE 6 เฟรม [220×6] peak 3 (660) → เฟรม peak = ชูขวานสุด
  - walk 8 × 100 ms (E สลับ 110 / 90) รอบละ 0.8 วิ · idle 12 เฟรม 2.4 วิ · hurt 7 เฟรม 550 ms
- **ตำแหน่งหัวขวานทุกเฟรม** (SPR_META.sockets ของท่า attack + buff ใน atlas เดิม; index.html liveSocket → wolf_fx.js spriteSlash / W.slash / เส้นตามอาวุธ / รอยฟันโค้ดของ wolf_vfx3.js วิ่งตามหัวขวาน) → cliphero 'orb' จับเส้นรูนฟ้าที่คมขวาน หรือ orbFix อ่านด้วยตาทุกเฟรมของท่าตี / ท่าชู
- **ขนาด:** CHAR_SCALE ไม่มีรายการหมาป่า (= 1) และ CHAR_SCALE ของทุกตัววัดเทียบความสูงตอนยืนของหมาป่าเดิม (S idle 196 cell px ที่สเกล atlas .55) → atlas ใหม่ต้องได้ความสูงบนจอเท่าเดิม (เลือก height ของ cliphero ให้ idle S × สเกล META ≈ 108 หรือใส่ CHAR_SCALE.wolf)
- **แฟชั่น:** `FASHION.head` ใน `assets_fashion.js` = จุดหัวทุกเฟรมของ atlas เดิม (ไม่มีเครื่องมือสร้างในรีโป) → ต้องวัดจุดหัว / หลัง / มือใหม่ แล้วจูนหมวกวาด (PHAT ใน fashion_hats.js: sunfirecrown), หมวกโค้ด (ลอเรล มงกุฎเควทซัล หมวกเก่า Aetherfall), ปีก 12 แบบ (PWING จุดโคนปีก), ผ้าคลุม / ของหลัง, สกินขวาน (วาดทับขวานเดิม → ทำใหม่หรือเอาออก)
- **สีขน / สีชุดตอนสร้างตัว:** หน้ากาก `assets_fur.js` / `assets_cloth.js` / `assets_skin.js` ทำจาก atlas เดิม (`tools/dye/wolf_masks.py`) → ซ่อนแถบสี (window.HERO_DYE) จนกว่าจะทำหน้ากากใหม่ · เจ้าของเคยสั่งพักงานหน้ากากสีเพราะเสียเวลา — ถามก่อนทำ
- หน้า HUD = ตัดหัวจาก view_S ผ่าน window.HUD_FACE (หน้า default ของเกมยังเป็นหมาป่าเดิม ให้ตัวที่ยังไม่มีหน้าตัวเองใช้ต่อ) · หน้าเลือกตัว = ภาพใหญ่ของชีตแล้ว (`select.webp`, SELV wolf 2)
- ยังเป็นลุคเก่า: ไอคอนสกิล 63, พื้นหลังผังสกิล 4 ภาพ, ภาพหน้าโหลด 7 จาก 8 ภาพ · ยังไม่มี: ท่านั่ง (hero_sit.js) · ร่างโคลนทองของ Valhalla's Wrath ใช้สไปร์ทหมาป่าเอง → เปลี่ยนตามเอง"""),
 'rhino': dict(
  title='แรดขนยาว ลุคใหม่ (ไททันธารน้ำแข็ง · Glacier Titan)',
  who='the woolly rhino warrior in this picture', P='He', p='he', pos='his', weapon='gauntlets',
  face="Keep his face exactly as in the picture: the same small fierce frost-blue eyes under the same heavy brows, the same "
       "blue war paint on his cheeks, the same two ivory horns and the same calm, confident small smile, mouth closed.",
  back_face={'NE': "We see him mostly from behind: his shaggy chestnut mane hanging down his back and the back of his head "
                   "with both ears; of his face only the side of his snout with the nostril and his two horns pointing to "
                   "the right, as in the picture; his face never turns toward us.",
             'N': "We only see the back of his head with both ears and the tips of his horns, and his shaggy chestnut mane "
                  "hanging down his back, as in the picture; his face never turns toward us."},
  keep={d: ("His two ivory horns with the dark-iron rings, his shaggy chestnut mane, the X harness with the round copper "
            "rhino medallion, the blue capelet with the white fur trim, the dark-iron pauldron with the ice crystal, the "
            "blue tunic skirt with the copper zigzag border, the two huge dark-iron gauntlets with the ice-crystal knuckles, "
            "the fur-wrapped greaves, the iron-shod boots and his tufted tail stay exactly the same.") for d in ('S', 'SE', 'E')}
       | {d: ("His horns, his shaggy chestnut mane covering his back down to the belt, the blue capelet with the white fur "
              "trim, the dark-iron pauldron with the ice crystal, the back of the blue tunic skirt with the copper zigzag "
              "border, the two huge dark-iron gauntlets with the ice-crystal knuckles, the fur-wrapped greaves, the "
              "iron-shod boots and his tufted tail stay exactly the same.") for d in ('NE', 'N')},
  spos=dict.fromkeys(DIRS, 'hanging at his sides with the fists loosely closed'),
  blink=", his ears twitch once, and he blinks once",
  vis=" Both of his arms and gauntlets stay visible beside his body during the whole move.",
  fmt={'pvis': ('', " Both raised fists stay visible above his head while he holds the pose."),
       'chin': (', lifting his chin proudly', '')},
  inframe="his whole body, both gauntlets, both horns, his whole mane and his tail stay inside the frame.",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no dust, no flying rocks, no cracks in the "
       "ground, no ice, no frost, no speed lines, no shockwave, no magic effects, no text. The ice crystals on his knuckles "
       "and his pauldron stay as drawn and never light up.",
  act={
   'idle': "Idle loop of {who}. {facing} He stands tall and heavy in a firm, wide stance, both huge gauntlets {spos}, and "
           "breathes slowly and deeply: his broad chest rises and falls, his shaggy mane stirs, the blue capelet and the hem "
           "of his skirt sway a little and his tufted tail swings slowly{blink}. The last frame matches the first frame so "
           "the clip loops.",
   'walk': "Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: heavy, "
           "powerful steps (about two steps per second) in his iron-shod boots, his big body rocking a little from side to "
           "side, both huge gauntlets swinging a little at his sides, his shaggy mane bouncing and his tail swaying behind "
           "him. He does not move across the frame and the ground does not move. The last frame matches the first frame so "
           "the clip loops.",
   'attack': "Double-fist overhead blow of {who}. {facing} He raises both huge gauntlets together high over his head in a "
             "short wind-up, then brings them down hard in front of him toward the way he is facing, bending forward, until "
             "both fists touch the ground just in front of his feet; he holds that pose for a moment, then straightens up, "
             "returns to his starting pose and stands still for the rest of the clip. The whole move takes about one "
             "second. His feet stay in place.{vis} The gauntlets stay exactly as drawn, and the air and the ground around "
             "his fists stay empty and plain green in every frame: nothing breaks and nothing flies up. Clean outlines in "
             "every frame, no motion blur.",
   'buff': "Power-up of {who}. {facing} He crouches a little and pulls both huge gauntlets together in front of his chest "
           "like a guard, gathering strength for a moment, then stands up tall and raises both fists high above his head, "
           "his chest out{chin}; he holds that pose still for about one second, then lowers his fists back to his sides, "
           "returns to his starting pose and stands still for the rest of the clip. His feet stay in place.{pvis} Clean "
           "outlines in every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)',
           'walk': 'เดิน (walk · วนลูป · Rhino Charge / Glacier Charge ก็ใช้คลิปนี้เร่ง ×3.2 ตอนพุ่ง)',
           'attack': 'ทุบสองหมัด (attack · ตีปกติ + หมัดทุกท่า — หมัดชุดเล่นช่วงยกหมัด → หมัดถึงพื้นซ้ำเร็วๆ · ท่าทุบพื้นต่อจากท่าชูหมัดตรงเฟรมหมัดถึงพื้น)',
           'buff': 'ชูสองหมัด (buff · บัฟ ป้อม คำราม · Iron Guard ค้างเฟรมย่อตัวตั้งการ์ด · ท่าทุบพื้นใช้ช่วงยกหมัดขึ้นเหนือหัว)'},
  start='rhino_{n}_{d}.png',
  header="""เจ้าของเลือกแบบ 1 'ไททันธารน้ำแข็ง' 2026-11-24 20:56 ("เอาอันนี้ภาพซ้ายเอาไปใส่หน้าเลือกตัว") · ชีต `assets/heroes/rhino/sheet_glacier_titan.webp` · ภาพใหญ่ = หน้าเลือกตัวแล้ว · หน้าตา + พรอมต์ภาพยืน 5 มุม: `RHINO_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว'

## ลำดับงาน
1. **ภาพยืน 5 มุม ✓** (2026-11-24 21:48 เจ้าของส่งมา 5 ภาพ ไม่มีข้อความ) → `assets/heroes/rhino/view_S|SE|E|NE|N.webp` · 1254² พื้นเขียว หันขวาทุกภาพ ตัวสูง 1197–1209 px (ต่างกัน 1 %) · ไม่มีสีเขียวบนตัว (จุดเขียวในตัว = ช่องพื้นหลังจริงระหว่างแขนกับตัว ระหว่างงากับหน้า ระหว่างหางกับขา) · ผ้าคลุมไหล่ / เกราะบ่าอยู่ฝั่งถูกทุกมุม (หน้า: ผ้าคลุมซ้ายภาพ · เฉียงหลัง: ผ้าคลุมขวาภาพ เกราะบ่าไกลซ้าย · หลัง: เกราะบ่าซ้าย ผ้าคลุมขวา) · มุมหน้างาใหญ่ชี้ขึ้นกลางหัวมีห่วง 2 วง · มุมเฉียงหลังเห็นข้างจมูก + รูจมูก + งาสองอัน ไม่เห็นตา · มุมหลังเห็นหูสองข้าง + ปลายงา แผงขนคลุมหลังถึงเข็มขัด
2. **ภาพตั้งต้น ✓** ส่งแล้ว 2026-11-24 → `rhino_1_S.png … rhino_5_N.png` (ไม่เก็บในรีโป สร้างใหม่ด้วยคำสั่งข้างล่างได้ทุกเมื่อ)
3. **คลิป 20 ตัว ✓** (2026-11-25 17:40 เจ้าของส่งมา 20 คลิป + 17:43 คลิปทุบสองหมัดหน้าตรงที่ขาด ไม่มีข้อความ · 480×480 24 fps พื้นเขียว ลำดับอัปโหลด buff, attack, walk, idle ต่อทิศ SE, S, E, NE, N · คลิป buff NE ซ้ำ 2 ไฟล์ ใช้ไฟล์แรก)
4. **สไปร้ในเกม ✓** `assets_rhino.js` (prefix RH เดิม โหลด `?v=2`) = `python3 -I tools/cliphero.py tools/clips/rhino_plan.json assets_rhino.js RH` · เวลาทุกเฟรม / contact / buff peak = atlas เดิมทุกทิศ (N ใช้เวลาของ NE เหมือนเดิม) → จังหวะโดน 36 ท่าเท่าเดิมทุกท่า (`tools/fxlab.py hits` เก่า / ใหม่) · cellScale 1.6217 = ความสูงตอนยืนเท่า atlas เดิม → CHAR_SCALE.rhino .96 เดิม · ซ็อกเก็ต = คริสตัลที่ข้อนิ้วถุงมือ (ทิศหลังที่ไม่เห็นหมัด = อ่านด้วยตา) · ท่ายืน: คลิปหลับตาตลอดช่วงที่ขยับ → ใช้ช่วงลืมตานิ่งๆ + ตัวเลือกใหม่ "breath" ของ cliphero (หายใจ 1 ครั้งต่อรอบ) · หน้า HUD = `assets/heroes/rhino/face.webp` (window.HUD_FACE)

## ภาพตั้งต้น
- `rhino_<n>_<ทิศ>.png` 900×900 สี่เหลี่ยม แบบฮิปโป / จากัวร์ / มังกร / หมาป่า · แรดตัวกว้างมาก (ถุงมือใหญ่ + แผงขน มุมหน้ากว้าง .9 เท่าของความสูง) และต้องมีที่ให้ชูสองหมัดเหนือหัว + ก้มทุบหมัดลงพื้นข้างหน้า → ht 480 · เท้าที่ 88 % (ไม่ใช่ 90 % แบบตัวอื่น: มุมหน้า 'พื้นหน้าเท้า' อยู่ต่ำกว่าเท้าในภาพ หมัดยักษ์ต้องมีที่ลง) · ผลที่วัดได้ (สเกล .400 ทุกทิศ): ตัวสูง 480–485 px = ~256–259 px ในคลิป 480p · เหนือหัวว่าง .64–.65 เท่าตัว · ซ้าย / ขวา S .48 / .47 · SE .53 / .52 · E .63 / .60 · NE .54 / .54 · N .50 / .49 · ใต้เท้า 108 px = .22 เท่าตัว
```
V=assets/heroes/rhino; python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SE.webp E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=900 feet=.88 ht=480 clean=0
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ rhino_1_S … rhino_5_N · ทุกทิศใช้สเกลของมุมหน้า (ใส่ S ก่อนเสมอ) · clean=0 = ไม่ทาจุดเขียวในตัว (ชุดไม่มีสีเขียวเลย · ผลึกน้ำแข็ง ≈ RGB 167, 212, 245 ฟ้ามากกว่าเขียว · ช่องระหว่างแขนกับตัว ระหว่างขา เป็นพื้นหลังจริง)

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ทุบสองหมัด · ชูสองหมัด) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ทุบ → ชู (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกรลุคเดิม / แกะ / บาสเต็ด / ฮิปโป / จากัวร์)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย)
- ล็อกหน้า (ตาฟ้าน้ำแข็งเล็กดุ คิ้วหนา ลายสงครามฟ้า งาสองอัน ยิ้มมั่นใจปากปิดแบบภาพ 5 มุม — บนชีตภาพใหญ่ยิ้มเห็นฟัน ท่าสู้อ้าปาก ห้ามติดมา) ในมุมที่เห็นหน้า · มุมหลัง (NE, N) ใช้ประโยค 'เห็นแค่หลังหัว หน้าไม่หันมา' แทน ไม่มีกะพริบตา
- ล็อกของติดตัว: ห่วงเหล็กที่งา · แผงขนเกาลัด · สายหนังไขว้ + เหรียญทองแดงหัวแรด · ผ้าคลุมไหล่น้ำเงินขอบขนขาว · เกราะบ่าฝังผลึก · กระโปรงน้ำเงินขอบซิกแซกทองแดง · ถุงมือยักษ์ข้อนิ้วผลึก · สนับแข้งพันขน · บูทหุ้มเหล็ก · หางพู่
- ไม่มีอาวุธ: หมัดห้อยข้างตัวทุกคลิป ยกเว้นตอนทุบ / ชู
- เดินอยู่กับที่แบบลู่วิ่ง ก้าวหนัก ~2 ก้าว/วิ ตัวโยกซ้ายขวานิดๆ
- ทุบสองหมัด = ยกสองหมัดเหนือหัว แล้วทุบลงข้างหน้าจนหมัดแตะพื้นหน้าเท้า ค้างนิดนึง ยืดตัว ยืนนิ่งจนจบคลิป — ท่าเดียวกันทุกทิศ · เกมเอา 4 เฟรมรอบจังหวะหมัดถึงพื้นมาเล่นซ้ำเร็วๆ เป็นหมัดรัว และท่าทุบพื้นต่อจากท่าชูหมัดตรงเฟรมหมัดถึงพื้น → ช่วงนี้ต้องคมชัดไม่เบลอ · **ไม่ใช้คำว่า attack / smash / slam ในพรอมต์** (คลิปแรกของจากัวร์: โมเดลวาดรอยฟัน แสงขาว ตัว X ทับท่า · แรดทุบพื้นเสี่ยงได้หินแตก ฝุ่น น้ำแข็งพุ่ง) + สั่งให้อากาศกับพื้นรอบหมัดเป็นพื้นเขียวเปล่าทุกเฟรม · มุมหลังสั่งให้แขนกับถุงมือยังเห็นข้างตัว
- ชูสองหมัด = ย่อตัวรวบสองหมัดไว้หน้าอกแบบตั้งการ์ด (เกมค้างเฟรมนี้เป็นท่า Iron Guard และตอนชาร์จ) แล้วยืดตัวชูสองหมัดเหนือหัว อกผาย ค้างนิ่ง ~1 วิ แล้ววางลง · ไม่คำราม (ปากเปิดจะชนกับล็อกหน้า)
- ห้ามเบลอ · ห้ามน้ำแข็ง หิน ฝุ่น แสง แบบในชีต (เอฟเฟกต์ใส่ด้วยโค้ดในเกม `char_rhino_fx.js` + index.html) · กล้องนิ่งไม่ซูม · พื้นเขียวตลอด · ตัว + ถุงมือ + งา + แผงขน + หางอยู่ในกรอบตลอด
- ไม่ระบุมือซ้าย / ขวาในพรอมต์คลิป (ภาพตั้งต้นบอกเองว่าอะไรอยู่ฝั่งไหน)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- ตัดด้วย `tools/cliphero.py` + แผนใหม่ `tools/clips/rhino_plan.json` (ดู `hippo_plan.json` / `bastet_plan.json`: loop ช่วงที่ลืมตา, เลือกเฟรมเลี่ยงฝุ่น / หิน / น้ำแข็ง / แสงที่โมเดลแอบใส่, flipDirs ถ้ามีคลิปหันผิดฝั่ง, perDir ถ้าคลิปบางทิศถ่ายมาเล็ก / ใหญ่กว่า, "unstreak") → **เขียนทับ `assets_rhino.js`** ด้วย prefix เดิม RH (index.html สลับ atlas ด้วย RH_ART อยู่แล้ว · atkRemap {}) · ใส่ ?v= ให้ assets_rhino.js ใน index.html (ตอนนี้ไม่มี) + แก้ขนาดในตาราง MB ของหน้าโหลด (ตอนนี้ 3.15) · atlas ลุคเดิมอยู่ในประวัติ git
- **เวลาเฟรมต้องเท่า atlas เดิมทุกทิศ** → จังหวะโดน / ปล่อยสกิลเท่าเดิม bench ไม่เปลี่ยน · เช็ก `python3 tools/fxlab.py hits rhino` ก่อน / หลัง:
  - attack 12 เฟรม · S [50,50,50,50,50,50,160,73,146,146,109,110] contact 6 (โดนที่ 300 ms) · SE [84,56,56,56,56,50,50,160,84,169,84,110] contact 7 (408) · E [94,50,94,71,50,142,50,160,71,71,71,110] contact 7 (551) · NE [50,50,50,160,50,50,50,56,180,50,50,110] contact 3 (150) · N: atlas เดิมไม่มีคลิปหันหลัง (ทุกท่าใช้ภาพ NE) → คลิป N ใหม่ใช้เวลาเฟรม + contact ของ NE · เฟรม contact = สองหมัดถึงพื้นพอดี · contact−3 … contact−1 = หมัดเหนือหัว → กำลังทุบลง · หลังจากนั้น = ค้าง + ยืดตัว + ยืน
  - buff 12 เฟรม peak 7 ค้าง 480 ms · S [65,65,65,130,65,50,65,480,227,65,97,50] (ถึง peak 505 ms) · SE [75,75,75,113,50,50,75,480,188,75,50,50] (513) · E [90,50,50,50,90,90,90,480,226,50,90,60] (510) · NE = N [50,50,50,50,79,79,79,480,50,276,158,53] (437) → เฟรม 0–2 = ย่อตัวรวบหมัดหน้าอก (เฟรม 2 = ท่าการ์ด) · 3–6 = ยืดตัวยกหมัด · 7 = ชูสุด · 8–11 = วางหมัดลง
  - walk 8 × 100 ms (E [110,90,90,110,110,90,90,110]) รอบละ 0.8 วิ · idle 12 เฟรม 2.4 วิ (S [190,190,250,190,190,220,190,190,190,190,220,190] · SE [210,180,210,210,180,210,210,180,210,210,180,210] · E [170,190,210,210,190,210,210,190,210,210,190,210] · NE = N 12 × 200) · hurt 7 เฟรม 550 ms (ทำจากเฟรมยืน)
- ใครใช้เฟรมไหน (index.html ส่วนแรด): mkRhBasic = ตีปกติ (หมัดสุดท้ายของชุด = ทั้งคลิป ×1.05, หมัดอื่นเล่นจาก contact−3 ×2.1) · rhPunches = Counter Punch, Armor Crusher, Crushing Counter, Revenge Fist, Heavy Knuckle, Double Hammer Fist, Rising Uppercut, Titan Combo, Meteor Knuckle, Bone Crusher, Breaker Rush, Avalanche Punch, Colossus Grip → หมัดกลางคอมโบเล่นเฟรม contact−2 … contact+1 เร็ว ×2.6–3.2, หมัดสุดท้ายเล่นจาก contact−3 (หมัดเดียว = จากเฟรมแรก) ถึงจบ, windHold ค้างเฟรม contact−3 · rhSlam = Iron Retribution, Fortress Quake, Earthshaker, Seismic Follow-up, Crushing Finale, Glacier Bulwark → buff 0 → peak ค้าง แล้วต่อ attack จาก contact · Skybreaker Fist / Worldbreaker Impact → buff ถึง peak แล้วต่อ attack จาก contact+1 (Worldbreaker ค้าง buff เฟรม 2 ก่อน 0.9 วิ) · Iron Guard ค้าง buff เฟรม 2 ทั้งท่า · Absolute Fortress ค้างเฟรม 2 แล้วชูต่อ · rhCharge (Rhino Charge, Glacier Charge) = buff 0–2 แล้ว walk ×3.2 · บัฟอื่น (Battle Roar, Iron Skin, Guardian Stance, Steel Wall, Shielding Pulse, Rhino Fortress, Ground Anchor, Immovable Colossus …) = buff ทั้งคลิป
- **socket ถุงมือ** (SPR_META.sockets attack + buff ใน atlas เดิม → index.html liveSocket → player.socket) → cliphero 'orb' จับผลึกน้ำแข็งฟ้าที่ข้อนิ้ว หรือ orbFix อ่านด้วยตาทุกเฟรมของท่าทุบ / ท่าชู
- วัด CHAR_SCALE.rhino ใหม่ (ตอนนี้ .96 = คลิปลุคเดิม) ให้ยืนสูงเท่าหมาป่า
- **หน้า HUD:** atlas เดิมมี `RH_PORTRAIT` (หน้าแรดลุคเดิม) — cliphero ไม่สร้าง → ตัดหัวจาก view_S เป็น `assets/heroes/rhino/face.webp` แล้วตั้ง window.HUD_FACE (แบบลิง / แกะ / ฮิปโป / บาสเต็ด) ไม่งั้นหน้า HUD จะกลับเป็นหน้า default
- `CHAR_FILTER.rhino` เป็น '' เมื่อมี RH_ART (ไม่ต้องแก้) · หน้าเลือกตัว = ภาพใหญ่ของชีตแล้ว (`select.webp`, SELV rhino 2)
- ยังเป็นลุคเก่า: ไอคอนสกิล 53 + ex_ 11, พื้นหลังผังสกิล 4 ภาพ, ภาพเอฟเฟกต์ที่มีถุงมือเดิม (`assets/fx/rhino` r01_jab, r02_heavy) / ตัวแรดเดิม (`assets/skill-vfx/rhino` colossus-spirit, worldbreaker), ภาพหน้าโหลด ld1 ld7 ld8 · ยังไม่มี: ท่านั่ง (hero_sit.js)"""),
 'anubis': dict(
  title='อนูบิส ลุคใหม่ (อนูบิสโฉมใหม่ · Anubis Reborn)',
  who='the black jackal warrior in this picture', P='He', p='he', pos='his', weapon='chain and spiked ball',
  face="Keep his face exactly as in the picture: the same narrow gold eyes with the gold kohl lines, the same thin gold "
       "band across his brow, the same black muzzle and the same calm, confident small smile, mouth closed.",
  back_face={'NE': "We see him mostly from behind: the back of his head with both tall ears, the striped headcloth covering "
                   "the back of his head and the white shoulder cape; of his face only the side of his muzzle and the tip of "
                   "one gold eye line on the right, as in the picture; his face never turns toward us.",
             'N': "We only see the back of his head with both tall ears, the striped headcloth covering the back of his "
                  "head and the white shoulder cape across his upper back, as in the picture; his face never turns toward us."},
  keep={d: ("His tall ears, the thin gold band across his brow, the deep-blue-and-gold striped headcloth, the white shoulder "
            "cape with its gold zigzag band and the round gold ankh brooch, the black top with its gold trim, the wide gold "
            "belt with its round buckle, the navy kilt with the gold ankh panel, the gold wrist cuffs, the linen shin wraps, "
            "the gold sandals, his big bushy black tail and the gold chain with the dark spiked ball and its gold ankh stay "
            "exactly the same.") for d in ('S', 'SE', 'E')}
       | {d: ("His tall ears, the striped headcloth, the white shoulder cape with its gold zigzag band, the gold belt, the "
              "back of the navy kilt, the gold wrist cuffs, the linen shin wraps, the gold sandals, his big bushy black tail "
              "and the gold chain with the dark spiked ball stay exactly the same.") for d in ('NE', 'N')},
  spos=dict.fromkeys(DIRS, 'wrapped around his fist at his side with the spiked ball hanging beside his leg'),
  blink=", and his tall ears twitch once; his eyes stay open for the whole clip",
  vis=" His swinging arm, the chain and the whole spiked ball stay visible beside his body during the whole swing.",
  fmt={'pvis': ('', " His raised fist and the dangling ball stay visible above his shoulder while he holds the pose."),
       'chin': (', lifting his chin proudly', '')},
  inframe="his whole body, both tall ears, the whole chain and spiked ball, and his whole tail stay inside the frame.",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no sand, no dust, no light trails, no streaks "
       "of colour, no motion lines, no golden swirls, no purple fire, no magic effects, no symbols, no text.",
  act={
   'idle': "Idle loop of {who}. {facing} He stands tall in a relaxed, ready stance, the gold chain {spos}, his other hand "
           "loosely closed at his side, and breathes slowly: his chest rises and falls, the striped headcloth and the white "
           "shoulder cape stir a little, the spiked ball sways gently on its chain and his big bushy tail sways slowly"
           "{blink}. The last frame matches the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: light, "
           "confident steps (about two steps per second) in his gold sandals, the spiked ball swinging a little on its "
           "chain from his fist beside his leg, his other arm swinging a little, the striped headcloth bouncing and his "
           "bushy tail swaying behind him. He does not move across the frame, he does not come closer to the "
           "camera or move away from it, and the ground does not move. The last frame matches the first frame so the clip "
           "loops.",
   'attack': "Flail swing of {who}. {facing} He swings his chain arm up and back so the spiked ball rises over his shoulder "
             "in a short wind-up, then swings it forward and down in one powerful diagonal arc toward the way he is facing, "
             "until his arm points forward and the ball is low in front of him at the end of its chain, just above the ground "
             "without touching it; he holds that pose "
             "for a moment, then lets the ball swing back to hang at his side, returns to his starting pose and stands still "
             "for the rest of the clip. The whole move takes about one second. His feet stay in place.{vis} The chain stays "
             "the same length and the ball stays exactly as drawn, and the air around them stays empty and plain green in "
             "every frame. Clean outlines in every frame, no motion blur.",
   'buff': "Power pose of {who}. {facing} He raises his chain fist high above his head so the spiked ball dangles on its "
           "chain beside his head, and opens his other hand palm up at his side, his chest out{chin}; he holds that pose "
           "still for about one second, then lowers his arm back to his side, returns to his starting pose and stands still "
           "for the rest of the clip. His feet stay in place.{pvis} The raised fist and the ball stay inside the frame. "
           "Clean outlines in every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป)',
           'attack': 'เหวี่ยงลูกตุ้ม (attack · ตีปกติ + สกิลเหวี่ยงทุกท่า — เกมเล่นแค่ช่วงง้าง 3 เฟรม → ลูกตุ้มลงตรงหน้า → 2 เฟรมหลัง)',
           'buff': 'ชูกำปั้น (buff · สกิลร่ายทุกท่า พุ่ง หมุน บัฟ อัลติ — เกมปล่อยสกิลที่เฟรมชูสุด)'},
  start='anubis_{n}_{d}.png',
  header="""เจ้าของเลือกแบบ 5 'อนูบิสโฉมใหม่' 2026-11-24 21:27 ("รูปซ้ายเอาไว้ทำ หน้าเลิอกตัวด้วย") · ชีต `assets/heroes/anubis/sheet_reborn.webp` · ภาพใหญ่ = หน้าเลือกตัวแล้ว · หน้าตา + พรอมต์ภาพยืน 5 มุม: `ANUBIS_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว'

## ลำดับงาน
1. **ภาพยืน 5 มุม ✓** (2026-11-24 21:58 เจ้าของส่งมา 5 ภาพ ไม่มีข้อความ) → `assets/heroes/anubis/view_S|SE|E|NE|N.webp` · 1254² พื้นเขียว หันขวาทุกภาพ ตัวสูง 1173–1196 px (ต่างกัน 2 %) · ไม่มีสีเขียวบนตัว (จุดเขียวอ่อนๆ = ขอบเส้นที่ติดพื้นหลัง · ช่องเขียวในตัว = รูห่วงโซ่ / ระหว่างแขนกับตัว เป็นพื้นหลังจริง) · กำปั้นพันโซ่อยู่ฝั่งถูกทุกมุม (หน้า / เฉียงหน้า: ซ้ายภาพ · ข้าง: ฝั่งใกล้ · เฉียงหลัง / หลัง: ขวาภาพ) ลูกตุ้มห้อยระดับเข่า มือว่างกำหลวมๆ · มุมเฉียงหลังเห็นข้างปากด้านขวา + ปลายเส้นตาทองนิดเดียว · มุมหลังเห็นหูสองข้าง ผ้าโพกคลุมหลังหัวลงมาถึงผ้าคลุมไหล่ · ไม่มีตะขอ ไม่มีเอฟเฟกต์
2. **ภาพตั้งต้น ✓** ส่งแล้ว 2026-11-24 → `anubis_1_S.png … anubis_5_N.png` (ไม่เก็บในรีโป สร้างใหม่ด้วยคำสั่งข้างล่างได้ทุกเมื่อ)
3. **คลิป 20 ตัว** — รอคลิป · พรอมต์ในไฟล์นี้ แนบภาพตั้งต้นของทิศนั้นทุกคลิป · 2026-11-25 19:14 เจ้าของขอพรอมต์อีกรอบ ('ขอพร้อมทำอนิเมชั่นอนูบิส') → ภาพตั้งต้นทำใหม่ (คำสั่งเดิม ตัวเลขเดิม) + พรอมต์ 20 กล่องส่งในแชท ทิศละข้อความ · ปรับตามบทเรียนแรด / หมาป่า: ยืนลืมตาตลอด · เดินไม่เข้าหากล้อง · ลูกตุ้มหยุดเหนือพื้น · ห้ามเส้นความเร็ว / สัญลักษณ์

## ภาพตั้งต้น
- `anubis_<n>_<ทิศ>.png` 900×900 สี่เหลี่ยม แบบฮิปโป / จากัวร์ / หมาป่า / แรด · หูสูงมาก + ต้องมีที่ให้เหวี่ยงลูกตุ้มข้ามไหล่ ฟาดไปข้างหน้า และชูกำปั้นเหนือหัว (ลูกตุ้มห้อยข้างหัว) → ht 480 · เท้าที่ 88 % แบบแรด (มุมหน้า 'ต่ำตรงหน้า' อยู่ต่ำกว่าเท้าในภาพ ลูกตุ้มต้องมีที่ลง) · ผลที่วัดได้ (สเกล .404 ทุกทิศ): ตัวสูง 475–483 px = ~253–258 px ในคลิป 480p · เหนือหูว่าง .64–.67 เท่าตัว · ซ้าย / ขวา S .62 / .70 · SE .65 / .69 · E .69 / .73 · NE .70 / .64 · N .69 / .65 · ใต้เท้า 107–108 px = .22 เท่าตัว
```
V=assets/heroes/anubis; python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SE.webp E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=900 feet=.88 ht=480 clean=0
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ anubis_1_S … anubis_5_N · ทุกทิศใช้สเกลของมุมหน้า (ใส่ S ก่อนเสมอ) · clean=0 = ไม่ทาจุดเขียวในตัว (ชุดไม่มีสีเขียวเลย · แถบผ้า / กระโปรงน้ำเงินมากกว่าเขียวทุกจุด · ช่องในห่วงโซ่ ระหว่างแขนกับตัว ระหว่างขา เป็นพื้นหลังจริง)

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · เหวี่ยงลูกตุ้ม · ชูกำปั้น) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → เหวี่ยง → ชู (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกรลุคเดิม / แกะ / บาสเต็ด / ฮิปโป / จากัวร์ / หมาป่า / แรด)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย)
- ล็อกหน้า (ตาทองเส้นอายไลเนอร์ทอง คาดหน้าผากทอง ปากดำ ยิ้มปากปิด สีหน้ามั่นใจ) ในมุมที่เห็นหน้า · มุมหลัง (NE, N) ใช้ประโยค 'เห็นแค่หลังหัว หน้าไม่หันมา' แทน
- ท่ายืนมุมหน้า: **ลืมตาตลอดคลิป** แทน 'กะพริบตา 1 ครั้ง' (คลิปยืนของแรดหลับตาตลอดช่วงที่ขยับ · หมาป่า / จากัวร์ / บาสเต็ด / แกะ หลับตาเป็นช่วงยาว ต้องตัดทิ้ง)
- ล็อกของติดตัว: หูสูงตั้งพ้นผ้า · ผ้าโพกลายทางน้ำเงินทอง · ผ้าคลุมไหล่ขาวแถบซิกแซกทอง · เข็มกลัดอังค์ทองกลม · เสื้อดำขลิบทอง · เข็มขัดทองหัวกลม · กระโปรงกรมแผงอังค์ · กำไลทอง · ผ้าพันแข้ง · รองเท้าทอง · หางพวงดำ · โซ่ทองพันกำปั้น + ลูกตุ้มหนามอังค์
- เดินอยู่กับที่แบบลู่วิ่ง ~2 ก้าว/วิ ลูกตุ้มแกว่งนิดๆ ข้างขา · **ไม่เดินเข้าหา / ออกจากกล้อง** (คลิปเดินหน้าตรงของหมาป่าเดินเข้าหากล้องจนตัวโตขึ้น 1.4 เท่า)
- เหวี่ยงลูกตุ้ม = เหวี่ยงแขนขึ้นไปข้างหลังให้ลูกตุ้มข้ามไหล่ แล้วฟาดลงทแยงไปข้างหน้าจนแขนชี้ไปข้างหน้า ลูกตุ้มอยู่ต่ำตรงหน้าสุดปลายโซ่ **เหนือพื้น ไม่แตะพื้น** (แรด / ฮิปโป: อาวุธกระทบพื้น → โมเดลใส่น้ำแข็ง ฝุ่น แสงขาวที่พื้นเอง) ค้างนิดนึง ปล่อยกลับมาห้อยข้างตัว ยืนนิ่งจนจบคลิป · **ไม่ใช้คำว่า attack / slash / smash ในพรอมต์** (คลิปแรกของจากัวร์: โมเดลวาดรอยฟัน แสงขาว ตัว X ทับท่า) + สั่งให้อากาศรอบลูกตุ้มเป็นพื้นเขียวเปล่าทุกเฟรม · โซ่ยาวเท่าเดิม · มุมหลังสั่งให้แขน โซ่ ลูกตุ้มยังเห็นข้างตัว
- ชูกำปั้น = ชูกำปั้นที่พันโซ่ขึ้นเหนือหัว ลูกตุ้มห้อยข้างหัว อีกมือแบหงายข้างตัว อกผาย ค้างนิ่ง ~1 วิ แล้ววางลง — เกมใช้ทั้งคลิปกับสกิลร่ายทุกท่า
- ห้ามเบลอ · ห้ามเส้นความเร็ว / สัญลักษณ์ (คลิปยืน NE ของฮิปโปมีเส้น '!' สีเหลือง) · ห้ามวงทอง ฝุ่นทราย ไฟม่วง แบบในชีต (เอฟเฟกต์ใส่ในเกม: `char_anubis.js` + ภาพวาด `char_anubis_fx.js`) · กล้องนิ่งไม่ซูม · พื้นเขียวตลอด · ตัว + หู + โซ่ + ลูกตุ้ม + หางอยู่ในกรอบตลอด
- ไม่ระบุมือซ้าย / ขวาในพรอมต์คลิป (ภาพตั้งต้นบอกเองว่าโซ่อยู่ฝั่งไหน)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- ตัดด้วย `tools/cliphero.py` + แผนใหม่ `tools/clips/anubis_plan.json` (ดู `hippo_plan.json` / `bastet_plan.json`: loop ช่วงที่ลืมตา, เลือกเฟรมเลี่ยงรอยวง / ฝุ่น / แสงที่โมเดลแอบใส่, flipDirs ถ้ามีคลิปหันผิดฝั่ง, perDir ถ้าคลิปบางทิศถ่ายมาเล็ก / ใหญ่กว่า, "unstreak")
- **เขียนเป็นไฟล์ใหม่ `assets_anubis.js`** (prefix ใหม่ เช่น ANB + สลับเข้าใน index.html แบบ BST_ART เฉพาะ `?char=anubis` + รายการ document.write + ตาราง MB ของหน้าโหลด) · **ห้ามเขียนทับ `assets.js`**: มันคือหมาป่า + ร่างชั่วคราวของจิ้งจอก สิงโต จระเข้ อีกา (และอนูบิสตอนนี้)
- **เวลาเฟรมต้องเท่า `assets.js` ทุกทิศ** (อนูบิสถูก bench กับเวลานี้) → จังหวะโดน / ปล่อยสกิลเท่าเดิม · เช็ก `python3 tools/fxlab.py hits anubis` ก่อน / หลัง:
  - attack 12 เฟรม 900 ms · S [80,50,90,50,50,50,70,200,50,50,50,110] contact 6 (โดนที่ 370 ms) · SE [50,50,190,70,90,50,50,50,50,50,90,110] contact 4 (360 ms) · E [80,50,50,100,50,120,60,120,50,50,50,120] contact 6 (450 ms) · N [110,120,50,50,70,50,120,70,50,50,50,110] contact 6 (450 ms) · NE: atlas เดิมให้เกมเล่นแถว E แทน (atkRemap NE→E) → คลิป NE ใหม่ใช้เวลาเฟรม + contact ของ E แล้วตั้ง atkRemap {} (แบบบาสเต็ด) · เฟรม contact = ลูกตุ้มลงต่ำตรงหน้า แขนชี้ไปข้างหน้า · contact−3 … contact−1 = ลูกตุ้มข้ามไหล่ → กำลังฟาดลง (ช่วงนี้ต้องคม ไม่เบลอ)
  - buff 12 เฟรม 1.4 วิ peak 7 · S [170,50,50,230,50,110,390,50,50,50,50,150] (1,050 ms) · E [70,50,50,50,50,70,170,580,50,50,50,160] (510) · NE [80,60,50,50,50,50,120,160,480,60,60,180] (460) · N [130,50,50,50,50,110,260,450,60,50,50,90] (700) · SE 6 เฟรม [220×6] peak 3 (660) → เฟรม peak = ชูกำปั้นสุด
  - walk 8 × 100 ms (E สลับ 110 / 90) รอบละ 0.8 วิ · idle 12 เฟรม 2.4 วิ · hurt 7 เฟรม 550 ms
- ใครใช้เฟรมไหน (`char_anubis.js`): `uSwingAct` = ตีปกติ (Chain Flail ชุด + Chain Frenzy), Ankh Sweep, Chain Lasso, Soul Hook, Heart Crush, Final Judgment, Scale Breaker → เล่น attack ตั้งแต่ contact−3 ถึง contact+2 เร็ว ×1–1.7 × aspd() ดาเมจที่ contact · `uCast` → buffAct = ที่เหลือทั้งหมด (Jackal Lunge, Linen Wraps, Embalming Rite, Standard of Ra, Sandstorm Spin, Meteor Ankh, Duat Cyclone, Chain Guard, Wheel of Ra, Binding Chains, Jackal Pounce, Underworld Gate, Hall of Two Truths, Dust Devil, Rite of Rebirth, Avatar of Anubis, Ra's Wrath, Anubis Verdict) → buff ถึง peak = ปล่อยสกิล · ท่าหมุน (Sandstorm Spin, Wheel of Ra) วาดโซ่ + ลูกตุ้มหมุนรอบตัวด้วยโค้ด (uChain / uBall) ตัวไม่หมุน
- **socket:** โค้ดอนูบิสไม่อ่าน socket ตอนนี้ (ไม่จำเป็นต้องทำ) · ถ้าอยากให้เอฟเฟกต์ออกจากลูกตุ้มจริง → cliphero 'orb' จับอังค์ทอง / ลูกตุ้ม หรือ orbFix อ่านด้วยตา
- **ขนาด:** CHAR_SCALE.anubis ตอนนี้ 1 (ร่างหมาป่า) · CHAR_SCALE ของทุกตัววัดเทียบความสูงตอนยืนของหมาป่า (S idle 196 cell px ที่สเกล atlas .55) → วัดใหม่ให้ยืนสูงเท่าหมาป่า (หูสูงนับรวม)
- **หน้า HUD:** ตอนนี้ใช้หน้า default (หมาป่า) → ตัดหัวจาก view_S เป็น `assets/heroes/anubis/face.webp` แล้วตั้ง window.HUD_FACE ใน installAnubis (แบบลิง / แกะ / ฮิปโป / บาสเต็ด)
- อนูบิสไม่มี CHAR_FILTER (ไม่ต้องแก้) · หน้าเลือกตัว = ภาพใหญ่ของชีตแล้ว (`select.webp`, SELV anubis 2)
- ยังเป็นลุคเก่า: ไอคอนสกิลที่มีตัวอนูบิส (~2 ใน 3 ของ 55 + ex_ 8), พื้นหลังผังสกิล 4 ภาพ, ภาพเอฟเฟกต์ `anubis_head` / `avatar_aura` (เทพหมาจิ้งจอกทองโพกผ้าลายทาง ยังพอเข้ากัน), ภาพหน้าโหลด ld1 ld8 · ยังไม่มี: ท่านั่ง (hero_sit.js)"""),
 'owl': dict(
  title='นกฮูกหิมะ ลุคใหม่ (นกฮูกหิมะโฉมใหม่ · Snowy Owl Reborn)',
  who='the snowy owl crossbowman in this picture', P='He', p='he', pos='his', weapon='crossbow',
  face="Keep his face exactly as in the picture: the same big round golden-orange eyes under the same sharp feathered "
       "brows, the same small grey hooked beak and the same focused, determined look.",
  back_face={'NE': "We see him mostly from behind: the back of his head with its slate-blue spots and two feather tufts, "
                   "the cream fur collar and his folded white wings; of his face only the edge of his face and the tip of "
                   "his beak on the right, as in the picture; his head never turns around toward us like a real owl's.",
             'N': "We only see the back of his head with its slate-blue spots and both feather tufts, the cream fur "
                  "collar, the blue shoulder cape and his folded white wings, as in the picture; his head never turns "
                  "around toward us like a real owl's."},
  keep={d: ("His crown of spiky white feathers with the two tall tufts and the slate-blue spots, the cream fur collar, the "
            "blue scarf, the royal-blue shoulder cape with its cream zigzag pattern, the round snowflake brooch with its two "
            "little white feathers, the brown leather jerkin with its chest strap, the brown gloves with cream fur cuffs, "
            "the wide belt with its big square silver buckle, the brown pouches, the blue snowflake banner, the tall brown "
            "boots with cream fur cuffs and silver buckles, his folded white wings and the wooden crossbow with its blue "
            "cord and big blue crystal point stay exactly the same.") for d in ('S', 'SE', 'E')}
       | {d: ("His crown of spiky white feathers with the slate-blue spots, the cream fur collar, the royal-blue shoulder "
              "cape with its cream zigzag pattern, his folded white wings, the tall brown boots with cream fur cuffs and the "
              "wooden crossbow stay exactly the same.") for d in ('NE', 'N')},
  spos=dict.fromkeys(DIRS, 'low in front of his waist'),
  blink=", the two little feathers under his brooch sway, and he blinks once",
  vis=" The ends of the crossbow's bow arms stay visible beside his head while he aims.",
  fmt={'pvis': (" His spread wings and the raised crossbow stay inside the frame.",
                " His raised crossbow and his spread wings stay visible and inside the frame while he holds the pose.")},
  inframe="his whole body, both feather tufts, his whole wings and the whole crossbow stay inside the frame.",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no snow, no frost, no ice crystals, no moon, "
       "no stars, no bolt or arrow, no light trails, no streaks of colour, no magic effects, no text.",
  act={
   'idle': "Idle loop of {who}. {facing} He stands in a relaxed, ready stance holding his wooden crossbow {spos} with both "
           "hands, and breathes slowly: his chest feathers rise and fall, the feather tufts on his head and the tips of his "
           "folded wings stir a little{blink}. The last frame matches the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: short, steady "
           "steps (about two steps per second) in his big boots, the crossbow held {spos} with both hands bobbing a little "
           "with each step, his folded wings and the blue banner swaying. He does not move across the frame and the ground "
           "does not move. The last frame matches the first frame so the clip loops.",
   'attack': "Crossbow aim of {who}. {facing} He lifts his crossbow with both hands up to his shoulder and aims along it "
             "toward the way he is facing, holds that aim perfectly still for a moment, then the crossbow jerks back a "
             "little in one small recoil, he holds the aim still for an instant again, then lowers the crossbow to hold it {spos} "
             "again, returns to his starting pose and stands still for the rest of the clip. The whole move takes about one and a "
             "half seconds. His feet stay in place.{vis} Nothing leaves the crossbow: it keeps its size and shape, and the "
             "air in front of it stays empty and plain green in every frame. Clean outlines in every frame, no motion blur.",
   'buff': "Power pose of {who}. {facing} He crouches down a little, then rises tall, opens his folded white wings wide on "
           "both sides of his body and lifts his crossbow high above his head with both hands; he holds that pose still for "
           "about one second with his wings spread, then folds his wings back down, lowers the crossbow to hold it {spos} again, "
           "returns to his starting pose and stands still for the rest of the clip. His feet stay on the ground.{pvis} Clean outlines in every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป)',
           'attack': 'เล็งหน้าไม้ (attack · ยิงปกติ + สกิลยิงทุกท่า — เกมค้างเฟรมเล็งนิ่งตอนเล็ง และเฟรมสะบัดตอนยิงแต่ละนัด)',
           'buff': 'กางปีกชูหน้าไม้ (buff · บัฟ กระโดด ล่องหน อัลติ — เกมใช้เฟรมย่อตัว เฟรมกำลังลอย และเฟรมชูสุด)'},
  start='owl_{n}_{d}.png',
  header="""เจ้าของเลือกแบบ 5 'นกฮูกหิมะโฉมใหม่' 2026-11-24 22:25 ("ทำภาพซ้ายเป็นภาพตอนเลือกตัวให้หน่อย") · ชีต `assets/heroes/owl/sheet_reborn.webp` · ภาพใหญ่ = หน้าเลือกตัวแล้ว · หน้าตา + พรอมต์ภาพยืน 5 มุม: `OWL_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว'

## ลำดับงาน
1. **ภาพยืน 5 มุม** — รอภาพ (พรอมต์ใน `OWL_LOOK_PROMPTS_TH.md` ขั้น 1) → `assets/heroes/owl/view_S|SE|E|NE|N.webp`
2. **ภาพตั้งต้น** — ตัดเมื่อภาพยืนมา (คำสั่งข้างล่าง) → `owl_1_S.png … owl_5_N.png` (ไม่เก็บในรีโป)
3. **คลิป 20 ตัว** — พรอมต์ในไฟล์นี้ (เขียนรอไว้ตามแบบที่สั่ง: ตอนภาพยืนมา ปรับประโยคหน้า / มุมหลังให้ตรงภาพจริงแล้วรันใหม่) แนบภาพตั้งต้นของทิศนั้นทุกคลิป

## ภาพตั้งต้น (แผน)
- `owl_<n>_<ทิศ>.png` 900×900 สี่เหลี่ยม แบบฮิปโป / จากัวร์ / หมาป่า / แรด / อนูบิส · ต้องมีที่ให้กางปีกออกสองข้าง ชูหน้าไม้เหนือหัว และยกหน้าไม้ประทับไหล่เล็ง → ตัวเล็กกว่าตัวอื่นนิดนึง (ht ~450) · เท้าที่ 90 % · วัดที่ว่างจริงตอนภาพมา
```
V=assets/heroes/owl; python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SE.webp E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=900 feet=.9 ht=450 clean=0
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ owl_1_S … owl_5_N · ทุกทิศใช้สเกลของมุมหน้า (ใส่ S ก่อนเสมอ) · clean=0 = ไม่ทาจุดเขียวในตัว (ชุดไม่มีสีเขียว: ฟ้า / น้ำเงินทุกจุดน้ำเงินมากกว่าเขียว · ช่องระหว่างแขน ตัว หน้าไม้ ปีก ขา เป็นพื้นหลังจริง)

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · เล็งหน้าไม้ · กางปีกชูหน้าไม้) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → เล็ง → กางปีก (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกรลุคเดิม / แกะ / บาสเต็ด / ฮิปโป / จากัวร์)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย) · นกฮูกหมุนหัวได้รอบ → มุมหลังสั่งเพิ่มว่าหัวไม่หันกลับมาหาคนดูแบบนกฮูกจริง
- ล็อกหน้า (ตากลมทองส้ม คิ้วขนแหลม จะงอยปากเทา สีหน้ามุ่งมั่น) ในมุมที่เห็นหน้า · มุมหลัง (NE, N) ใช้ประโยค 'เห็นแค่หลังหัว' แทน ไม่มีกะพริบตา
- ล็อกของติดตัว: แผงขนแหลม + จุกขนสองข้าง + จุดฟ้าอมม่วง · ปลอกคอขนครีม · ผ้าพันคอน้ำเงิน · ผ้าคลุมไหล่น้ำเงินลายซิกแซกครีม · เข็มกลัดเกล็ดหิมะ + ขนนกเล็ก 2 เส้น · เสื้อหนัง + สายพาดอก · ถุงมือขอบขนครีม · เข็มขัดหัวเงินสี่เหลี่ยม · กระเป๋า · ธงเกล็ดหิมะ · บูตขอบขนครีมหัวเข็มขัดเงิน · ปีกพับ · หน้าไม้ไม้เชือกน้ำเงินหัวคริสตัล
- เดินอยู่กับที่แบบลู่วิ่ง ~2 ก้าว/วิ หน้าไม้ในมือขยับนิดๆ ปีกกับธงแกว่ง
- เล็งหน้าไม้ = ยกหน้าไม้ประทับไหล่ เล็งนิ่ง → สะบัดถอยนิดเดียว 1 ครั้ง → เล็งนิ่งอีกนิด → ลดลง ยืนนิ่งจนจบคลิป · **ไม่ใช้คำว่า attack / shoot / fire ในพรอมต์** (คลิปแรกของจากัวร์: คำว่า attack ทำให้โมเดลวาดรอยฟัน แสงขาว ตัว X ทับท่า) + สั่งว่าไม่มีอะไรออกจากหน้าไม้ อากาศหน้าหน้าไม้เป็นพื้นเขียวเปล่าทุกเฟรม (ลูกดอกเกมวาดเอง) · มุมหลังสั่งให้ปลายคันศรยังเห็นข้างหัว
- กางปีกชูหน้าไม้ = ย่อตัวนิดนึง → ยืดตัวขึ้น กางปีกออกกว้างสองข้าง ชูหน้าไม้เหนือหัวด้วยสองมือ ค้างนิ่ง ~1 วิ → หุบปีก ลดหน้าไม้ · เท้าติดพื้น (ถ้าบอก 'กระโดด' โมเดลจะพาตัวหลุดกรอบ) — เกมใช้ทั้งคลิปกับสกิลบัฟ / กระโดด / อัลติ
- ห้ามเบลอ · ห้ามจันทร์เสี้ยว ดาว หิมะ ผลึกน้ำแข็ง แบบท่าสู้ในชีต (เอฟเฟกต์ใส่ในเกม: `char_owl.js` + ภาพ `char_owl_fx.js`) · กล้องนิ่งไม่ซูม · พื้นเขียวตลอด · ตัว + จุกขน + ปีก + หน้าไม้อยู่ในกรอบตลอด
- ไม่ระบุมือซ้าย / ขวาในพรอมต์คลิป (ภาพตั้งต้นบอกเองว่าเข็มกลัด / หน้าไม้อยู่ฝั่งไหน)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- ตัดด้วย `tools/cliphero.py` + แผนใหม่ `tools/clips/owl_plan.json` (ดู `hippo_plan.json` / `bastet_plan.json`: loop ช่วงที่ลืมตา, เลือกเฟรมเลี่ยงแสง / ประกาย / ลูกดอกที่โมเดลแอบใส่, flipDirs ถ้ามีคลิปหันผิดฝั่ง, perDir ถ้าคลิปบางทิศถ่ายมาเล็ก / ใหญ่กว่า, "unstreak")
- **เขียนทับ `assets_owl.js`** (prefix OW เดิม ใช้กับนกฮูกตัวเดียว · index.html สลับเข้าด้วย OW_ART อยู่แล้ว · atkRemap {} = ทุกทิศใช้ท่าตีของตัวเอง) · อัปเดตขนาดไฟล์ในตาราง MB ของหน้าโหลด + เพิ่ม ?v ให้ assets_owl.js ใน index.html (ตอนนี้ไม่มี ?v)
- **เวลาเฟรมต้องเท่าเดิมทุกทิศ** (นกฮูกถูก bench กับเวลานี้) → เช็ก `python3 tools/fxlab.py hits owl` ก่อน / หลัง:
  - attack 12 เฟรม contact 8 ทุกทิศ · S [50,50,50,50,50,50,50,121,160,180,121,110] (โดนที่ 471 ms) · SE [69,50,50,69,69,69,69,69,160,104,104,110] (514) · E [85,50,50,50,50,50,50,50,160,171,128,110] (435) · NE [69,50,50,69,69,50,50,69,160,173,104,110] (476) · N [72,72,50,50,50,50,50,72,160,143,143,110] (466)
  - **เฟรมที่เกมใช้จริงในท่าตี** (`owShotAction`): เฟรม 6 (contact−2) = เล็งนิ่งประทับไหล่ → ค้างตลอดเวลาเล็งของสกิล · เฟรม 7 (contact−1) = สะบัดตอนยิง → ค้างทุกนัด (ตีปกติ + Piercing, Aimed Shot, Deadeye, Hunter's Mark, Heavy Bolt, Armor Drill, Ricochet, Flurry, Snow Snare, Circling Hunt) · จังหวะยิงมาจากเวลาเล็งของสกิลเอง ไม่ขึ้นกับเวลาเฟรมข้างบน · Silent Execution เล่นต่อตั้งแต่เฟรม 8 จนจบ → เฟรม 8–11 = ลดหน้าไม้ลงสวยๆ · เฟรม 0–5 = ยกหน้าไม้ขึ้น (ไม่ค่อยได้เห็น)
  - buff 12 เฟรม peak 7 ค้าง 480 ms · S [76,76,76,76,76,76,76,480,189,76,76,50] (ถึง peak 532 ms) · SE [50,50,79,79,79,79,79,480,158,79,79,52] (495) · E [50,50,90,90,90,90,90,480,181,90,50,60] (550) · NE [82,50,82,82,82,82,82,480,165,124,50,55] (542) · N [79,50,79,79,79,79,79,480,158,118,79,53] (524)
  - **เฟรมที่เกมใช้จริงในท่าบัฟ**: เฟรม 1 = ย่อตัว (ค้างตอน Wing Hop, Snow Veil, Skyfall ตอนกระโดดขึ้น · Snow Tent ค้างตลอดเวลาพัก) · เฟรม 3 = กำลังยืดตัว ปีกเริ่มกาง (ค้างตอน Skyfall ลอยกลางอากาศ 0.42 วิ, Feather Flash — เกมยกตัวด้วย player.z เอง) · เฟรม 7 = กางปีกชูหน้าไม้สุด (บัฟ + อัลติทั้งหมด + Silent Execution ค้างท่านี้ตอนเล็ง) → เลือกเฟรม 1 / 3 / 7 จากคลิปให้ดี
  - walk 8 × 100 ms (E สลับ 110 / 90) · idle 12 เฟรม 2.4 วิ · hurt 7 เฟรม 550 ms (ทำจากท่ายืน)
- **socket:** `sockets` attack + buff (head / grip) ใช้แค่ประกายตอนร่าย · ลูกดอกออกจาก `owMuzzle` (จุดคงที่ 14 px หน้าตัว สูง 30 × CHAR_SCALE) ไม่อ่าน socket · cliphero 'orb' จับคริสตัลฟ้าหัวหน้าไม้ได้ถ้าอยากให้ประกายตรงหัวหน้าไม้
- **ขนาด:** CHAR_SCALE.owl ตอนนี้ .97 · วัดใหม่ให้ยืนสูงเท่าหมาป่า (จุกขนนับรวม)
- **หน้า HUD:** ตอนนี้ใช้ `OW_PORTRAIT` ที่ฝังใน `assets_owl.js` เดิม (หายไปเมื่อเขียน atlas ใหม่ถ้าไม่ใส่) → ตัดหัวจาก view_S เป็น `assets/heroes/owl/face.webp` แล้วตั้ง window.HUD_FACE ใน installOwl (แบบลิง / แกะ / ฮิปโป / บาสเต็ด) · CHAR_FILTER ของนกฮูกเป็น '' อยู่แล้วเมื่อมี OW_ART
- หน้าเลือกตัว = ภาพใหญ่ของชีตแล้ว (`select.webp`, SELV owl 2)
- ยังเป็นลุคเก่า: ไอคอนสกิล 48 (+ ex_ 7 เป็นโค้ด), พื้นหลังผังสกิล 4 ภาพ, ภาพหน้าโหลด ld1 ld4 ld8 · ภาพเอฟเฟกต์ 36 ภาพไม่มีตัวนกฮูก ใช้ต่อได้ · ยังไม่มี: ท่านั่ง (hero_sit.js)"""),
 'croc': dict(
  title='จระเข้ ลุคใหม่ (นักล่าแห่งทะเลสาบ · Lake Predator)',
  who='the crocodile warrior in this picture', P='He', p='he', pos='his', weapon='harpoon',
  face="Keep his face exactly as in the picture: the same small fierce amber-gold eyes under the same heavy brow ridges, "
       "the same red scar across his snout and the same confident toothy grin with his jaws closed.",
  back_face={'NE': "We see him mostly from behind: the back of his head and the row of orange-gold spikes running down his "
                   "neck and back; of his face only the side of his long snout on the right, as in the picture; his face "
                   "never turns toward us.",
             'N': "We only see the back of his head and the row of orange-gold spikes running down his neck, his back and "
                  "his tail, as in the picture; his face never turns toward us."},
  keep={d: ("His fang necklace with the gold caps, the torn red sash with its cream stepped pattern, the thick rope belt "
            "with the netted gourd, the dark brown loincloth flap with its orange zigzag border, the navy-blue arm and leg "
            "wraps with their gold bands, the gold armbands, the orange-gold spikes along his back and tail, his long tail "
            "and the harpoon with its black-violet barbed obsidian head, its rope coil and its gold bands stay exactly the "
            "same.") for d in ('S', 'SE', 'E')}
       | {d: ("The torn red sash with its cream stepped pattern, the thick rope belt, the navy-blue arm and leg wraps with "
              "their gold bands, the gold armbands, the row of orange-gold spikes down his back and tail, his long tail and "
              "the harpoon with its black-violet barbed obsidian head, its rope coil and its gold bands stay exactly the "
              "same.") for d in ('NE', 'N')},
  spos=dict.fromkeys(DIRS, 'upright in one hand beside him, its gold end resting on the ground'),
  blink="; his eyes stay open for the whole clip",
  vis=" His arms and the whole harpoon stay visible beside his body during the whole thrust.",
  fmt={'pvis': ('', " His raised arms and the whole harpoon stay visible above his shoulders while he holds the pose."),
       'chin': (', lifting his chin proudly', '')},
  inframe="his whole body, his whole tail and the whole harpoon, from its obsidian head to its gold end, stay inside the frame.",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no water, no splashes, no drops, no dust, no "
       "light trails, no streaks of colour, no motion lines, no magic effects, no symbols, no text.",
  act={
   'idle': "Idle loop of {who}. {facing} He stands in a heavy, relaxed, ready stance, the harpoon {spos}, his other hand a "
           "loose fist at his side, and breathes slowly: his big chest rises and falls, the torn red sash and the fang "
           "necklace stir a little, the rope coil on the harpoon sways and his long tail sways slowly on the ground{blink}. "
           "The last frame matches the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: heavy, steady "
           "steps (about two steps per second) on his big clawed feet, the harpoon held upright in one hand beside him with "
           "its gold end just above the ground, bobbing a little with each step, his other arm swinging a little, the red "
           "sash swaying and his long, heavy tail swinging from side to side behind him. He does not move across the frame, "
           "he does not come closer to the camera or move away from it, and the ground does not move. The last frame "
           "matches the first frame so the clip loops.",
   'attack': "Harpoon thrust of {who}. {facing} He grips the harpoon with both hands and pulls it back beside his body in a "
             "short wind-up, the obsidian head pointing toward the way he is facing; then he steps into it and drives the "
             "harpoon straight forward toward the way he is facing in one powerful thrust, until his arms are fully "
             "stretched and the obsidian head is far in front of him at chest height; he holds that pose for a moment, then "
             "pulls the harpoon back, returns to his starting pose holding it upright beside him and stands still for the "
             "rest of the clip. The whole move takes about one second. His back foot stays in place.{vis} The harpoon stays "
             "straight and the same length, its head stays exactly as drawn, and the air around it stays empty and plain "
             "green in every frame. Clean outlines in every frame, no motion blur.",
   'buff': "Power pose of {who}. {facing} He plants his feet wide and raises the harpoon high above his shoulder with both "
           "hands, like a hunter ready to strike, the obsidian head pointing forward and up toward the way he is facing, his "
           "chest puffed out{chin}; he holds that pose still for about one second — he does not throw the harpoon — then "
           "lowers it, returns to his starting pose holding it upright beside him and stands still for the rest of the clip. "
           "His feet stay in place.{pvis} The raised harpoon and its rope coil stay inside the frame. Clean outlines in "
           "every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)',
           'walk': 'เดิน (walk · วนลูป · เกมใช้ตอน Body Crush / Low Ambush / ถอยตั้งท่า Sunpiercer ด้วย)',
           'attack': 'แทงฉมวก (attack · ตีปกติ + สกิลแทงทุกท่า + สกิลงับ — เกมเล่นช่วงง้าง → แทงสุดแขน (เฟรมโดน) ซ้ำตอนแทงรัว)',
           'buff': 'ชูฉมวก (buff · สกิลร่าย บัฟ Tail Sweep Obsidian Rain อัลติ — เกมปล่อยสกิลที่เฟรมชูสุด)'},
  start='croc_{n}_{d}.png',
  header="""เจ้าของส่งชีตแบบ 3 'นักล่าแห่งทะเลสาบ' 2026-11-25 19:27 (ภาพเดียว ไม่มีข้อความ → ถือว่าเลือกแบบนี้) · ชีต `assets/heroes/croc/sheet_lake_predator.webp` · ภาพใหญ่ = หน้าเลือกตัวแล้ว · หน้าตา + พรอมต์ภาพยืน 5 มุม: `CROC_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว'

## ลำดับงาน
1. **ภาพยืน 5 มุม** — พรอมต์ส่งในแชตแล้ว 2026-11-25 · รอภาพ → `assets/heroes/croc/view_S|SE|E|NE|N.webp`
2. **ภาพตั้งต้น** — ทำจากภาพยืนด้วยคำสั่งข้างล่าง แล้วส่งให้เจ้าของ
3. **คลิป 20 ตัว** — พรอมต์ในไฟล์นี้ แนบภาพตั้งต้นของทิศนั้นทุกคลิป

## ภาพตั้งต้น
- `croc_<n>_<ทิศ>.png` **1200×900 แนวนอน (4:3)** ไม่ใช่สี่เหลี่ยมจัตุรัส: ฉมวกยาวกว่าตัว ตอนแทงสุดแขนในมุมข้างปลายฉมวกพุ่งไปข้างหน้าเกือบ 1.3 เท่าความสูงตัว → ภาพ 900² แคบไป (บาสเต็ดเคยใช้ 480×640 แนวตั้ง เครื่องมือของเจ้าของเก็บสัดส่วนตามภาพ) · ht นับรวมฉมวกที่ตั้งข้างตัว (ฉมวกสูงกว่าหัวราว 1/3 ตัว) → ตัวจระเข้สูงราว 390 px = ~208 px ในคลิป 480p (แบบหมาป่าที่ขวานสูงกว่าหัว) · เท้าที่ 88 % แบบแรด / อนูบิส · **ตัวเลขนี้เป็นแผน วัดใหม่ตอนภาพยืนมาถึง** (สูงพอให้ชูฉมวกเหนือไหล่ กว้างพอให้แทงสุดแขนในมุมข้าง)
```
V=assets/heroes/croc; python3 -I tools/dir8cut.py startv <โฟลเดอร์> S=$V/view_S.webp SE=$V/view_SE.webp E=$V/view_E.webp NE=$V/view_NE.webp N=$V/view_N.webp size=1200x900 feet=.88 ht=520 clean=0
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ croc_1_S … croc_5_N · ทุกทิศใช้สเกลของมุมหน้า (ใส่ S ก่อนเสมอ) · clean=0 = ไม่ทาจุดเขียวในตัว (ชุดไม่มีสีเขียวเลย: ผ้าพันน้ำเงิน ≈ RGB 57, 63, 100 · ใบออบซิเดียน ≈ 75, 56, 73 · ช่องในห่วงเชือก ระหว่างแขนกับตัว ระหว่างขา เป็นพื้นหลังจริง)

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · แทงฉมวก · ชูฉมวก) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → แทง → ชู (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปลิง / แอคโซลอเติล / มังกรลุคเดิม / แกะ / บาสเต็ด / ฮิปโป / จากัวร์ / หมาป่า / แรด)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ กันโมเดลหมุนตัวหันหากล้อง (มุมหลังโดนบ่อย)
- ล็อกหน้า (ตาอำพัน สันคิ้วหนา แผลเป็นบนจมูก ยิ้มเห็นฟันแต่หุบปาก) ในมุมที่เห็นหน้า · มุมหลัง (NE, N) ใช้ประโยค 'เห็นแค่หลังหัวกับแนวหนาม หน้าไม่หันมา' แทน
- ท่ายืนมุมหน้า: **ลืมตาตลอดคลิป** (คลิปยืนของแรดหลับตาตลอดช่วงที่ขยับ · หมาป่า / จากัวร์ / บาสเต็ด / แกะ หลับตาเป็นช่วงยาว ต้องตัดทิ้ง)
- ล็อกของติดตัว: สร้อยเขี้ยวครอบทอง · ผ้าแดงลายขั้นบันได · เข็มขัดเชือก + น้ำเต้าในตาข่าย · ผ้าเตี่ยวน้ำตาลขอบซิกแซก · ผ้าพันแขนขาน้ำเงินกรม + แถบทอง · ปลอกแขนทอง · หนามส้มทองตามหลังกับหาง · หางยาว · ฉมวกหัวออบซิเดียนมีเงี่ยง เชือกขด แถบทอง
- เดินอยู่กับที่แบบลู่วิ่ง ~2 ก้าว/วิ ฉมวกตั้งในมือ ปลายด้ามลอยเหนือพื้น หางส่ายตาม · **ไม่เดินเข้าหา / ออกจากกล้อง** (คลิปเดินหน้าตรงของหมาป่าเดินเข้าหากล้องจนตัวโตขึ้น 1.4 เท่า)
- แทงฉมวก = จับสองมือ ดึงไปข้างตัว (ง้าง) แล้วก้าวพุ่งแทงตรงไปข้างหน้าจนแขนเหยียดสุด หัวฉมวกไกลสุดระดับอก (= เฟรมโดน) ค้างนิด ดึงกลับ ยืนนิ่งจนจบคลิป · ฉมวกตรง ยาวเท่าเดิม · **ไม่ใช้คำว่า attack / stab / strike ในพรอมต์** (คลิปแรกของจากัวร์: โมเดลวาดรอยฟัน แสงขาว ตัว X ทับท่า) + สั่งให้อากาศรอบฉมวกเป็นพื้นเขียวเปล่าทุกเฟรม · มุมหลังสั่งให้แขนกับฉมวกยังเห็นข้างตัว
- ชูฉมวก = ยืนกางขา ชูฉมวกสองมือเหนือไหล่แบบนักล่าเตรียมพุ่ง หัวฉมวกชี้ไปข้างหน้าเฉียงขึ้น อกผาย ค้างนิ่ง ~1 วิ (ไม่ขว้างออกไป) แล้ววางลง — เกมใช้ทั้งคลิปกับสกิลร่ายทุกท่า + Tail Sweep (เล่นเร็ว 2.2 เท่า หางเป็นภาพโค้ด) + Obsidian Rain (เล่นถึงจุดชูสุดตอนกระโดด แล้วต่อเฟรมแทงตอนปักลงพื้น)
- ห้ามเบลอ · ห้ามเส้นความเร็ว / สัญลักษณ์ (คลิปยืน NE ของฮิปโปมีเส้น '!' สีเหลือง) · ห้ามน้ำกระเซ็น น้ำหยด ประกาย แบบในชีต (เอฟเฟกต์ใส่ในเกม: `croc_art.js` + `croc_vfx3.js`) · กล้องนิ่งไม่ซูม · พื้นเขียวตลอด · ตัว + หาง + ฉมวกทั้งด้ามอยู่ในกรอบตลอด
- ไม่ระบุมือซ้าย / ขวาในพรอมต์คลิป (ภาพตั้งต้นบอกเองว่าฉมวกอยู่ฝั่งไหน)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- ตัดด้วย `tools/cliphero.py` + แผนใหม่ `tools/clips/croc_plan.json` (ดู `rhino_plan.json` / `bastet_plan.json`: loop ช่วงที่ลืมตา, เลือกเฟรมเลี่ยงรอยฟัน / น้ำ / แสงที่โมเดลแอบใส่, flipDirs ถ้ามีคลิปหันผิดฝั่ง, perDir ถ้าคลิปบางทิศถ่ายมาเล็ก / ใหญ่กว่า, "unstreak", "breath" ถ้าต้องใช้ช่วงยืนนิ่ง)
- **เขียนเป็นไฟล์ใหม่ `assets_croc.js`** (prefix ใหม่ เช่น CRK → CRK_SPR_META / CRK_SPR_ATLAS · อย่าใช้ CRC = ตารางสีของจระเข้ในโค้ด) + สลับเข้าใน index.html แบบ BST_ART เฉพาะ `?char=croc` (เช่น `?crkart=0` = ร่างเก่า) + รายการ document.write + ตาราง MB ของหน้าโหลด · **ห้ามเขียนทับ `assets.js`**: มันคือร่างชั่วคราวของจิ้งจอก อนูบิส สิงโต อีกา (และจระเข้ตอนนี้) + หมาป่าเก่า (`?wlfart=0`)
- **เวลาเฟรมต้องเท่า `assets.js` ทุกทิศ** (จระเข้ถูก bench กับเวลานี้) → จังหวะโดน / ปล่อยสกิลเท่าเดิม · เช็ก `python3 tools/fxlab.py hits croc` ก่อน / หลัง:
  - attack 12 เฟรม 900 ms · S [80,50,90,50,50,50,70,200,50,50,50,110] contact 6 (โดนที่ 370 ms) · SE [50,50,190,70,90,50,50,50,50,50,90,110] contact 4 (360 ms) · E [80,50,50,100,50,120,60,120,50,50,50,120] contact 6 (450 ms) · N [110,120,50,50,70,50,120,70,50,50,50,110] contact 6 (450 ms) · NE: atlas เดิมให้เกมเล่นแถว E แทน (atkRemap NE→E) → คลิป NE ใหม่ใช้เวลาเฟรม + contact ของ E แล้วตั้ง atkRemap {} (แบบบาสเต็ด)
  - **เฟรมที่เกมใช้จริงในท่าตี** (`crStrike` ใน index.html): เฟรม contact = แทงสุดแขน หัวฉมวกไกลสุด (ดาเมจ) · contact−3 = ง้างฉมวกไปข้างตัว (ค้าง 260 ms ตอน Temple Execution, 700 ms ตอน Sunpiercer ชาร์จแสงทอง, 60 ms ตอน Spear Thrust) · แทงรัว (Serpent Thrust ฯลฯ) เล่น contact−2 … contact+1 ซ้ำเร็ว 2.6 เท่า → แทงต้องเป็นเส้นตรงชัด ไม่เบลอ · งับ (Snap, Crushing Bite, Savage Jaw, Jaw Lock, Ripping Bite) ใช้คลิปเดียวกัน (ปากจระเข้ที่งับเป็นภาพโค้ด `JawSnap` ที่ตัวศัตรู) · Obsidian Rain ค้าง contact 120 ms ตอนปักลงพื้นหลังกระโดด · Death Roll = contact−1 → contact แล้ววนเฟรมแรกของท่าเดิน / ท่าโดนตี 8 ทิศ (`rollSeq`) แล้วค้าง contact 180 ms
  - buff 12 เฟรม 1.4 วิ peak 7 · S [170,50,50,230,50,110,390,50,50,50,50,150] (1,050 ms) · E [70,50,50,50,50,70,170,580,50,50,50,160] (510) · NE [80,60,50,50,50,50,120,160,480,60,60,180] (460) · N [130,50,50,50,50,110,260,450,60,50,50,90] (700) · SE 6 เฟรม [220×6] peak 3 (660) → เฟรม peak = ชูฉมวกสุด · Awakening ค้าง peak 600 ms
  - walk 8 × 100 ms (E สลับ 110 / 90) รอบละ 0.8 วิ · idle 12 เฟรม 2.4 วิ · hurt 7 เฟรม 550 ms · walk ใช้ตอน Body Crush (พุ่งชน), Low Ambush, Sunpiercer (เฟรม 0–3 ตอนถอยตั้งท่า)
- **socket:** `sockets` attack + buff ใส่ไว้ที่หัวฉมวก (cliphero 'orb' จับหัวออบซิเดียนม่วงดำ หรือ orbFix อ่านด้วยตา) · เอฟเฟกต์หอก v3 (`croc_vfx3.js` Lance / SpearLine) คำนวณจากตัวฮีโร่ + ทิศ ไม่ได้อ่านจุดนี้ ประกายตอนชาร์จ Sunpiercer ใช้ `spearTip()` (ระยะคงที่หน้าตัว)
- **ขนาด:** `CHAR_SCALE.croc` ตอนนี้ 1 (ร่างหมาป่า) · ทุกตัววัดเทียบความสูงตอนยืนของหมาป่าเก่า (S idle 196 cell px ที่สเกล atlas .55) ไม่นับฉมวก → แล้ว `HERO_SIZE.croc` .882 คูณต่อเอง (ตัวใหญ่กลุ่มเดียวกับแรด)
- **สีย้อม:** `CHAR_FILTER.croc` (ย้อมร่างหมาป่าเป็นเขียวเทา) → ตั้ง '' เมื่อมีร่างใหม่ (แบบ BST_ART / OW_ART)
- **หน้า HUD:** ตอนนี้ใช้หน้า default (หมาป่า) → ตัดหัวจาก view_S เป็น `assets/heroes/croc/face.webp` แล้วตั้ง window.HUD_FACE ใน installCroc (แบบลิง / แกะ / ฮิปโป / บาสเต็ด / แรด)
- **ปากจระเข้ในเอฟเฟกต์:** `croc_art.js` สกินธรรมดา 'n' ยังเป็นจานสีเขียว → เปลี่ยนเป็นน้ำตาลโคลน / ครีมแทน ให้ตรงตัวใหม่ (สกิน g ทอง / i เหล็ก คงไว้)
- หน้าเลือกตัว = ภาพใหญ่ของชีตแล้ว (`select.webp`, SELV croc 2)
- ยังเป็นลุคเก่า: ไอคอนสกิล 49 (+ ex_ 18 เป็นโค้ด), พื้นหลังผังสกิล 4 ภาพ (`SKILL_BG_ALL.croc` 012–015), ภาพหน้าโหลด ld1 ld2 ld8 · ยังไม่มี: ท่านั่ง (hero_sit.js)"""),
}

# Wolf 2.5D (owner 2026-11-26 'แบบเกมแรคนารอค3'): the same Fenrir's Heir as 'wolf', drawn by ChatGPT as a toon-shaded
# 3D game model seen from above. Built from the 'wolf' entry; `look` replaces the shared 'chibi … not 3D' sentence.
HEROES['wolf25'] = dict(HEROES['wolf'],
  title="หมาป่าขาว 2.5D (ทายาทเฟนรีร์ แบบโมเดล 3D มองจากด้านบน · Fenrir's Heir 2.5D)",
  look="Keep the exact look of the picture: a stylized 3D game model with soft toon shading and clean dark-brown outlines, "
       "the same colours and the same fur, cloth, leather and steel textures — not photorealistic and not a flat drawing. "
       "The camera keeps looking down at him from above at the same angle as in the picture.",
  keep={d: ("His thick mane of white fur, the braid with its silver rings, the crimson fur-lined cape with the cream fur collar "
            "and the round silver brooch, the dark-steel wolf-head pauldron, the deep-navy tunic with the silver knotwork band, "
            "the round silver belt buckle, the chain wrapped round his forearm, the leather bracers, the fur-cuffed boots, "
            "his huge bushy white tail and the greataxe with its silver blade and dark-iron wolf head stay exactly the same.")
        for d in ('S', 'SE')}
       # E (08:22 view): only his near side shows — no pauldron, brooch or chain (they are on his far side)
       | {'E': ("His thick mane of white fur, the braid with its silver ring, the crimson fur-lined cape with the cream fur "
                "collar over his shoulder, the deep-navy tunic with the silver knotwork panel, the belt with its round silver "
                "buckle, the leather bracer, the fur-cuffed boots, his huge bushy white tail and the greataxe with its silver "
                "blade and dark-iron wolf head stay exactly the same.")}
       | {d: ("His thick mane of white fur, the braid with its silver rings, the crimson cape with the cream fur collar, the "
              "dark-steel wolf-head pauldron, the back of the navy tunic and the belt, the chain wrapped round his forearm, "
              "the fur-cuffed boots, his huge bushy white tail and the greataxe with its silver blade stay exactly the same.")
          for d in ('NE', 'N')},
  # the side view hides his far arm (chain) and shows the axe held out in front of him, not beside him
  spos=dict(HEROES['wolf']['spos'], E='upright in his hand in front of him, its end resting on the ground'),
  fmt=dict(HEROES['wolf']['fmt'],
           oarm={d: ('his other arm out of sight behind his body, as in the picture' if d == 'E' else
                     'his other fist clenched at his side with the chain wrapped round his forearm') for d in DIRS},
           sway={d: ('the cape sways a little' if d == 'E' else 'the loose end of the chain and the cape sway a little')
                 for d in DIRS},
           carry={d: ('in front of him' if d == 'E' else 'beside him') for d in DIRS},
           warm={d: ('his other arm swinging a little, mostly hidden behind his body' if d == 'E' else
                     'his other arm swinging a little with the chain') for d in DIRS}),
  blink=", and his ears twitch once; his eyes stay open for the whole clip",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no snow, no dust, no light trails, no streaks of "
       "colour, no motion lines, no red energy, no ice, no lightning, no runes in the air, no magic effects, no symbols, no "
       "text; the ice-blue pattern on the axe blade never lights up.",
  act=dict(HEROES['wolf']['act'],
   idle="Idle loop of {who}. {facing} He stands tall in a firm, ready stance, the greataxe {spos}, {oarm}, and breathes "
        "slowly: his chest rises and falls, the fur of his mane and collar stirs, {sway} and his big bushy tail sways "
        "slowly{blink}. The last frame matches the first frame so the clip loops.",
   walk="Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: firm, springy "
        "steps (about two steps per second) in his fur-cuffed boots, the greataxe carried upright in his hand {carry} "
        "with its end just above the ground, {warm}, his cape and his bushy tail bouncing behind him. He does not move across the frame, he does not come closer to the camera or move away from "
        "it, and the ground does not move. The last frame matches the first frame so the clip loops.",
   attack="Overhead axe chop of {who}. {facing} He lifts the greataxe up and back over his shoulder in a short wind-up, "
          "then swings it down and forward toward the way he is facing in one powerful chop until the axe head is low in "
          "front of him, just above the ground without touching it; he holds that pose for a moment, then lifts the axe "
          "back up, returns to his starting pose and stands still for the rest of the clip. The whole move takes about one "
          "second. His feet stay in place.{vis} The axe stays exactly as drawn — the same long greataxe in every frame, it "
          "never gets shorter, bends or changes shape — and the air around it stays empty and plain green in every frame. "
          "Clean outlines in every frame, no motion blur.",
   buff=HEROES['wolf']['act']['buff'].replace(
          "The raised axe stays inside the frame.",
          "The raised axe stays inside the frame and keeps its full length and shape in every frame — it never gets "
          "shorter, bends or changes.")),
  start='wolf25_{n}_{d}.png',
  header="""เจ้าของ 2026-11-26 07:39 "อยากลองปรับสไปร้หมาป่าใหม่ให้เป้นแบบ2.5d แบบเกมแรคนารอค3" → 07:47 "รูปหมาป่าใช้แบบเก่าก่อนไม่ใช่จิบิ" → 08:01 ส่งรูปทดสอบมุมเฉียงหน้ามา + "ขอพร้อมมุมอื่นและอยากให้มีพื้นที่สีเขียวเพิ่มเพื่อเอาไปทำวีดีโอ" · ตัวเดียวกับหมาป่าในเกมตอนนี้ (ทายาทเฟนรีร์ตัวโต) แต่เรนเดอร์เหมือนโมเดล 3D ลงเงาการ์ตูน เส้นขอบแบบวาดมือ มองจากด้านบน · หน้าตา + พรอมต์ภาพยืน: `WOLF_LOOK_PROMPTS_TH.md` หัวข้อ 'ลอง 2.5D แบบ Ragnarok 3' · คลิปลุคเดิมอยู่ที่ `WOLF_CLIP_PROMPTS_TH.md` (ห้ามใช้กับภาพ 2.5D: ประโยคลุคของมันสั่ง 'not 3D')

## ลำดับงาน
1. **ภาพยืน 5 มุม (2.5D)** — ✓ ครบ 2026-11-26 08:22 (เจ้าของส่ง S · E · NE · N + SE ชุดใหม่มาพร้อมกัน: 1254² พื้นเขียว ตัวสูง 58–62 % ของภาพ ทุกมุมหันขวา ไม่มีสีเขียวบนตัว — จุดเขียวในตัวคือช่องในห่วงโซ่ / ใต้แขน / ระหว่างขา = พื้นหลังจริง · ขนปลายพู่ข้างด้ามขวานในมุม S ติดเขียวจางๆ ไม่กี่จุด cliphero ดึงเขียวออกเองตอนตัด) → `assets/heroes/wolf/view25_<ทิศ>.webp` · รูปทดสอบ SE (08:01 ตัวเต็มกรอบ 96 %) เก็บเป็น `view25_SE_test.webp`
2. **ภาพตั้งต้น** — ✓ ครบ 5 ทิศ ส่งแล้ว 08:30 (SE ทำใหม่จากภาพ SE ชุดใหม่ให้เข้าชุดกับอีก 4 มุม · ภาพ SE แรกที่ส่ง 08:10 ทำจากรูปทดสอบ ตัวสูงเท่ากัน ใช้แทนกันได้)
3. **คลิป 20 ตัว** — รอ · ในเกมยังไม่เปลี่ยนอะไร (ร่างที่เล่นอยู่ = `assets_wolf.js` ลุคเดิม)

## ภาพตั้งต้น
- `wolf25_<n>_<ทิศ>.png` 1024×1024 · ตัวสูง 490 px = ~48 % ของภาพ (เจ้าของขอที่ว่างเพิ่ม): เหนือหัวว่าง .84 เท่าตัวทุกมุม · ซ้าย .64–.68 · ขวา .60–.63 (รูปทดสอบ SE .70 / .65) — ลุคเดิมใช้ 900² ht 480 = .69 / .59 / .54 · ในคลิป 480p ตัวสูง ~230 px (544p ~260)
- ภาพจาก ChatGPT แต่ละมุมขนาดไม่เท่ากัน (รูปทดสอบตัวเต็มกรอบ · มุมอื่นสั่งให้ตัวสูงแค่ครึ่งภาพ) → **รันทีละมุม** ทุกมุมได้ตัวสูง 490 px เท่ากัน (startv ตั้งสเกลจากภาพแรกของคำสั่ง):
```
V=assets/heroes/wolf; for d in S SE E NE N; do python3 -I tools/dir8cut.py startv <โฟลเดอร์> $d=$V/view25_$d.webp size=1024 feet=.88 ht=490 clean=0; done
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ wolf25_1_S … wolf25_5_N · clean=0 (ชุดไม่มีสีเขียว) · 'ht' วัดจากปลายหูถึงพื้นรองเท้า (หรือยอดขวานถ้าสูงกว่าหู)

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ฟันขวาน · ชูขวาน) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ฟัน → ชู (สลับได้ ดูเองว่าคลิปไหนเป็นท่าอะไร) · ทำทิศ SE ก่อนได้เลย ไม่ต้องรอภาพมุมอื่น

## กติกาที่อยู่ในทุกพรอมต์ (ต่อจากหมาป่าลุคเดิม + บทเรียนแรด / อนูบิส)
- **ประโยคลุค 2.5D** (คีย์ `look` ของสคริปต์) แทนประโยค 'chibi … not 3D' ของตัวอื่น: โมเดล 3D ลงเงาการ์ตูน เส้นขอบน้ำตาลเข้ม สีและพื้นผิว (ขน ผ้า หนัง เหล็ก) เดิม ไม่สมจริง ไม่แบน + กล้องมองลงจากด้านบนมุมเดิมตลอดคลิป
- ยืน: ตาเปิดตลอดคลิป ไม่กะพริบ (คลิปแรดหลับตาตอนขยับ · คลิปหมาป่าเดิมช่วงหลับตาต้องตัดทิ้ง) · เดิน: ไม่เดินเข้าหา / ถอยห่างกล้อง (คลิป S หมาป่าเดิมเดินเข้ากล้อง ×1.4) · ฟัน: หัวขวานหยุดเหนือพื้นไม่แตะ (คลิปเดิมฟันลงพื้นแล้วมีน้ำแข็ง / แสงขาว / ดาวแตกติดมา) · ลายรูนฟ้าบนใบขวานห้ามสว่างขึ้น · ห้ามหิมะ ฝุ่น เส้นความเร็ว สัญลักษณ์
- โซ่: ภาพ 2.5D วาดเป็นโซ่พันรอบแขนท่อนล่างซ้าย ปลายขาดห้อยลงมา (ไม่ใช่กำไลเหล็ก) → พรอมต์เขียนตามภาพ
- มุมข้าง E (ภาพ 08:22): เห็นแค่ซีกขวาของตัว — แขนซ้าย โซ่ บ่าเกราะหัวหมาป่า เข็มกลัด อยู่ฝั่งไกล ภาพไม่เห็น → พรอมต์ E ไม่สั่งให้คงของพวกนี้ และบอกว่าแขนอีกข้างอยู่หลังตัว (กันโมเดลวาดเพิ่มผิดข้าง) · ขวานถืออยู่ข้างหน้าตัว ไม่ใช่ข้างตัว (คีย์ fmt oarm / sway / carry / warm + spos E)
- มุมหลัง NE / N: เปียกับห่วงเงินยังเห็นข้างหัว → อยู่ในรายการของที่ต้องคง
- เหมือนหมาป่าเดิม: ประโยคบอกทิศขึ้นต้น · ล็อกหน้า / ของติดตัว · ไม่ใช้คำ attack / slash · ฟัน = ยกข้ามไหล่แล้วฟันลงทแยงไปข้างหน้า · ชูขวานสองมือ **ด้ามขนานพื้น** ค้าง ~1 วิ · ไม่ระบุมือซ้าย / ขวา (ภาพตั้งต้นบอกเอง)""",
  footer="""## ✓ คลิปเข้าเกมแล้ว (2026-11-26 11:44)
- `assets_wolf25.js` = `python3 -I tools/cliphero.py tools/clips/wolf25_plan.json assets_wolf25.js WLF` แล้ว `python3 -I tools/headtrack.py assets_wolf25.js WLF_ tools/clips/wolf25_head.json` — หมาป่าค่าเริ่มต้นในเกม · `?wlf25=0` = ร่างแบนเดิม · เวลาเฟรมทุกแถวเท่าร่างแบน (เวลาโดนตีเท่าเดิม) · คลิปฟัน NE ของจริงมาแล้ว → ไม่ยืมแถว E
- ท่าเสริม (กระโดด หอน ชาร์จ พุ่ง การ์ด หมุน นั่ง): `WOLF25_POSE_PROMPTS_TH.md` หัวข้อ 'สร้างแล้ว'

## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- แผนใหม่ `tools/clips/wolf25_plan.json` คัดลอกจาก `wolf_plan.json` (เวลาเฟรมทุกแถวคัดมาจาก `assets.js` แล้ว: attack contact S 6 · SE 4 · E 6 · N 6 · buff peak 7 / SE 6 เฟรม peak 3 · walk 100 ms · idle 200 ms · hurt 550 ms) → ดาเมจ / จังหวะเท่าเดิม เช็ก `python3 tools/fxlab.py hits wolf` ก่อน / หลัง · เลือกเฟรมเลี่ยงช่วงหลับตา / เอฟเฟกต์ที่โมเดลแอบใส่แบบรอบก่อน ("frames", "breath", "unstreak")
- ภาพมองจากด้านบน: เท้าหดนิดหน่อย ตัวดูเตี้ยกว่ามุมสายตา → ตั้ง cellScale ใหม่ให้ตัวยืน idle S บนจอสูงเท่าร่างปัจจุบัน (HERO_SIZE.wolf ไม่ต้องแก้)
- เขียนเป็นไฟล์แยก (เช่น `assets_wolf25.js` prefix W25) + สวิตช์ URL ให้เจ้าของเทียบกับร่างปัจจุบันในเกมก่อนตัดสินใจสลับ · แล้วรัน `tools/headtrack.py` (จุดหัวให้ปีกแฟชั่น) · ตำแหน่งหัวขวาน: cliphero "axe" หาก้อนฟ้าบนใบขวาน (ใบ 2.5D มีลายปมฟ้าใหญ่กว่าเดิม เช็กให้จับกลางใบทุกเฟรม · "axeFix" ช่วยเฟรมเบลอ)
- ถ้าขาดคลิปฟันมุมเฉียงหลัง (NE) แบบรอบก่อน → ยืมแถว E (atkRemap NE→E) เหมือนเดิม
- หน้า HUD / ภาพหน้าเลือกตัว: ตัดจากภาพ 2.5D ได้ถ้าเจ้าของเลือกใช้ลุคนี้""")

# Jaguar 2.5D (owner 2026-11-26 09:49 'อยากอัพเกรดดีไซน์เป็น2.5d แบบ ragnarok3 อันนี้ตัวอย่างของหมาป่าที่ทำมาแล้ว'): the same
# Eclipse Dancer as 'jaguar', drawn as a toon-shaded 3D game model seen from above like 'wolf25'. Built from the 'jaguar'
# entry; `look` replaces the shared 'chibi … not 3D' sentence; eyes open / no walking toward the camera / no symbols
# (lessons of the rhino, wolf and hippo clips). Re-check face / back lines against the 2.5D views when they come.
HEROES['jaguar25'] = dict(HEROES['jaguar'],
  title='เสือจากัวร์ 2.5D (นางระบำสุริยคราส แบบโมเดล 3D มองจากด้านบน · Eclipse Dancer 2.5D)',
  who='the jaguar dancer in this picture',
  look="Keep the exact look of the picture: a stylized 3D game model with soft toon shading and clean dark-brown outlines, "
       "the same colours and the same fur, hair, cloth, gold and obsidian textures — not photorealistic and not a flat "
       "drawing. The camera keeps looking down at her from above at the same angle as in the picture.",
  keep=dict(HEROES['jaguar']['keep'],
            **{d: ("The gold sun-disc ornament with its feathers and bell, her long dark-chocolate ponytail, the big crimson "
                   "bow of her sash, the crimson-and-cream skirt with gold borders, the curved black obsidian daggers with "
                   "gold crescent guards and her long spotted tail stay exactly the same.") for d in ('NE', 'N')}),
  blink=", and her round ears twitch once; her eyes stay open for the whole clip",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no dust, no light trails, no streaks of colour, "
       "no motion lines, no magic effects, no symbols, no text.",
  act=dict(HEROES['jaguar']['act'],
   walk="Walk loop of {who}. {facing} She walks in place, like on a treadmill, toward the way she is facing: light, "
        "graceful dancer's steps on the balls of her feet (about two steps per second) with a small sway of her hips, the "
        "daggers held {spos} swinging a little with her arms, her ponytail and skirt bouncing and her tail swaying behind "
        "her. She does not move across the frame, she does not come closer to the camera or move away from it, and the "
        "ground does not move. The last frame matches the first frame so the clip loops.",
   buff="Proud dagger pose of {who}. {facing} She raises one dagger high above her head, the blade pointing to the sky, "
        "and holds the other dagger low behind her{chin}; she holds that pose still for about one second, then lowers the "
        "raised dagger back down to her side, returns to her starting pose and stands still for the rest of the clip. Her "
        "feet stay in place. The raised dagger stays inside the frame. The daggers are plain black stone, and the air "
        "around them stays empty and plain green in every frame. Clean outlines in every frame, no motion blur."),
  start='jaguar25_{n}_{d}.png',
  header="""เจ้าของ 2026-11-26 09:49 ส่งภาพตั้งต้นหมาป่า 2.5D 5 ทิศ + "อยากอัพเกรดดีไซน์เป็น2.5d แบบ ragnarok3 อันนี้ตัวอย่างของหมาป่าที่ทำมาแล้ว" → ทำจากัวร์ทางเดียวกับหมาป่า (ภาพ → คลิป) · ตัวเดียวกับจากัวร์ในเกมตอนนี้ (นางระบำสุริยคราส) แต่เรนเดอร์เหมือนโมเดล 3D ลงเงาการ์ตูน เส้นขอบแบบวาดมือ มองจากด้านบน มุมกล้อง / แสงเดียวกับหมาป่า 2.5D · หน้าตา + พรอมต์ภาพยืน: `JAGUAR_LOOK_PROMPTS_TH.md` หัวข้อ '2.5D แบบ Ragnarok 3' · คลิปลุคเดิมอยู่ที่ `JAGUAR_CLIP_PROMPTS_TH.md` (ห้ามใช้กับภาพ 2.5D: ประโยคลุคของมันสั่ง 'not 3D')

## ลำดับงาน
1. **ภาพยืน 5 มุม (2.5D)** — ส่งพรอมต์แล้ว 2026-11-26 (กล่อง 1 มุม SE เป็นรูปทดสอบ แนบรูปหมาป่า 2.5D เป็นตัวอย่างลุค · กล่อง 2–5 แนบรูป SE ที่ได้) → รอภาพ → เก็บเป็น `assets/heroes/jaguar/view25_<ทิศ>.webp`
2. **ภาพตั้งต้น** — ตัดจากภาพ 5 มุม (คำสั่งข้างล่าง) เป็น `jaguar25_1_S.png … jaguar25_5_N.png` (ไม่เก็บในรีโป)
3. **คลิป 20 ตัว** — พรอมต์ในไฟล์นี้ แนบภาพตั้งต้นของทิศนั้นทุกคลิป · ส่งในแชตแล้ว 2026-11-26 11:14 (เจ้าของถาม 'ขอพร้อมทำวีดีโอต่อหรือใข้พร้อมเดิมได้' → พรอมต์เดิมใช้ไม่ได้ เพราะสั่ง 'not 3D') ก่อนภาพ 2.5D มาถึงผม: ประโยคหน้า / ด้านหลังมาจากคลิปลุคเดิมที่ใช้ได้แล้ว (พรอมต์ภาพ 2.5D สั่งให้หันตัว วางมีด เครื่องประดับ ผม หาง ตามภาพยืนลุคเดิม) → ภาพมุมไหนต่างไป (เช่นมุมเฉียงหลังเห็นตา) แก้ประโยคมุมนั้นแล้วส่งใหม่ · ถ้าเจ้าของไม่ส่งภาพมาตัด ใช้ภาพ 2.5D ตรงๆ ได้เมื่อตัวสูงไม่เกินครึ่งภาพ (ขนาดตัวที่ต่างกันแต่ละมุมแก้ทีหลังด้วย cliphero `perDir`)

## ภาพตั้งต้น (แผน — วัดจริงตอนภาพมา)
- `jaguar25_<n>_<ทิศ>.png` 1024×1024 แบบหมาป่า 2.5D · ตัวสูง ~490 px (~48 % ของภาพ วัดจากยอดหางม้าถึงเท้า) เท้าที่ 88 % · ภาพจาก ChatGPT แต่ละมุมขนาดไม่เท่ากัน → **รันทีละมุม** ทุกมุมได้ตัวสูงเท่ากัน · ผมเธอฟูยาว ถ้ามุมข้างผมล้นกรอบให้ลด ht
```
V=assets/heroes/jaguar; for d in S SE E NE N; do python3 -I tools/dir8cut.py startv <โฟลเดอร์> $d=$V/view25_$d.webp size=1024 feet=.88 ht=490 clean=0; done
```
→ start_<ทิศ>.png → ตั้งชื่อใหม่ jaguar25_1_S … jaguar25_5_N · clean=0 (ช่องระหว่างแขน มีด ผม เป็นพื้นหลังจริง) · เช็กสีเทอร์ควอยซ์ (ต้องน้ำเงิน ≥ เขียว แบบภาพยืนลุคเดิม 20,193,195)

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ฟันมีดคู่ · ชูมีด) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ฟัน → ชู (สลับได้)

## กติกาที่อยู่ในทุกพรอมต์ (ต่อจากจากัวร์ลุคเดิม + บทเรียนหมาป่า 2.5D / แรด / ฮิปโป)
- **ประโยคลุค 2.5D** (คีย์ `look`) แทนประโยค 'chibi … not 3D': โมเดล 3D ลงเงาการ์ตูน เส้นขอบน้ำตาลเข้ม สีและพื้นผิว (ขน ผม ผ้า ทอง ออบซิเดียน) เดิม ไม่สมจริง ไม่แบน + กล้องมองลงจากด้านบนมุมเดิมตลอดคลิป
- ยืน: ตาเปิดตลอดคลิป ไม่กะพริบ (คลิปแรดหลับตาตอนขยับ) · เดิน: ไม่เดินเข้าหา / ถอยห่างกล้อง (คลิป S หมาป่าเดินเข้ากล้อง ×1.4) · ห้ามเส้นความเร็ว ฝุ่น สัญลักษณ์ (คลิปฮิปโปมีเส้น '!' เหลือง)
- มุมหลัง NE / N: โบว์ผ้าคาดแดงใหญ่ด้านหลังเอว (เห็นในภาพยืนลุคเดิม) อยู่ในรายการของที่ต้องคง
- ชูมีด: ชื่อท่า 'Proud dagger pose' (ไม่ใช้ 'Spell cast' ของลุคเดิม) + 'มีดเป็นหินดำ อากาศรอบมีดว่าง พื้นเขียว' เหมือนท่าฟัน เพราะคลิปชูมีดลุคเดิมมุม S / N มีโค้งแสงแดง / ขาวเหลืองติดมาตอนยกมีด (ต้องใช้เฟรมลดมีดเล่นกลับ)
- เหมือนจากัวร์ลุคเดิม: ประโยคบอกทิศขึ้นต้น · ล็อกหน้า / ของติดตัว · ฟันมีดคู่ = ยกมีดสองเล่มเหนือหัวแล้วเหวี่ยงลงไปข้างหน้า ไม่ใช้คำ attack / slash / X (ดึงเอฟเฟกต์มา) · ชูมีดเล่มเดียวเหนือหัว อีกเล่มลดต่ำไว้ข้างหลัง ค้าง ~1 วิ · ไม่ระบุมือซ้าย / ขวา""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- แผนใหม่ `tools/clips/jaguar25_plan.json` คัดลอกจาก `jaguar_plan.json` (เวลาเฟรมทุกแถว = atlas ตอนนี้: attack contact 6 / SE 4 · buff peak 7 / SE 6 เฟรม × 220 peak 3 · walk 8 × 100 E 110/90 · idle 12 เฟรม 2.4 วิ · hurt 7 เฟรม 550 ms (`stateDur`)) → ดาเมจ / จังหวะเท่าเดิม เช็ก `python3 tools/fxlab.py hits jaguar` ก่อน / หลัง (FXSEED + o.sure) · socket ใบมีด = ตัวเลือก `blade` (สีม่วงดำ ยาวบาง: เช็กว่าเงาโมเดล 3D ไม่ทำให้จับผิด) · `deglow` / `unstreak` / `frames` / `breath` ตามคลิป
- เขียนเป็นไฟล์แยก (เช่น `assets_jaguar25.js` prefix J25) + สวิตช์ URL เทียบกับร่างปัจจุบันก่อนเจ้าของตัดสินใจสลับ · ภาพมองจากด้านบน เท้าหดนิดหน่อย → ตั้ง cellScale / CHAR_SCALE ให้ตัวยืน idle S บนจอสูงเท่าร่างปัจจุบัน · char_jaguar_fx.js ขยายจุดมีดตาม CHAR_SCALE (s2r) อยู่แล้ว
- **ท่าพิเศษ** (`jaguar_pose.js`: pounce dash guard roar cast throw spin) อยู่ใน atlas ปัจจุบัน → atlas ใหม่ที่ยังไม่มีท่าเหล่านี้ jaguar_pose.js ปิดตัวเอง (เช็ก SPR_META.states.pounce / spin) = กลับไปใช้เฟรมคลิป · จะได้ท่าคืนต้องวาด 8 แผ่นใหม่ในลุค 2.5D (แนบแผ่นเดิม `assets/heroes/jaguar/poses/<ท่า>.webp` + รูป 2.5D, ตำแหน่งท่าเดิม) แล้วรัน spec `tools/clips/jaguar_<ท่า>.json` กับ atlas ใหม่ (แก้ js / prefix / scale / anchors) · ท่านั่ง (`assets/sit/jaguar_*`, hero_sit.js) ยังเป็นลุคแบน ต้องทำใหม่ด้วย
- หน้า HUD / ภาพหน้าเลือกตัว: ตัดจากภาพ 2.5D ได้ถ้าเจ้าของเลือกใช้ลุคนี้""")

# Rhino 2.5D (owner 2026-11-26 'ขอพร้อมดีไซน์แรดเป็นแบบ2.5d' → SE picture → 'พร้อมเคลื่อนไหวใช้อันเดิมได้เลยไหม'): the same Glacier
# Titan as 'rhino', drawn as a toon-shaded 3D game model seen from above like 'wolf25' / 'jaguar25'. Built from the 'rhino'
# entry by text replacement (mane = rust-orange as drawn in view25_SE) + `look`; eyes open, no walking toward the camera,
# fists stop just above the ground (the flat clips baked ice bursts / flashes into the blow), no symbols.
def _r25(v):
    if isinstance(v, str): return v.replace('shaggy chestnut mane', 'shaggy rust-orange mane')
    if isinstance(v, dict): return {k: _r25(x) for k, x in v.items()}
    return v
HEROES['rhino25'] = dict(_r25(HEROES['rhino']),
  title='แรดขนยาว 2.5D (ไททันธารน้ำแข็ง แบบโมเดล 3D มองจากด้านบน · Glacier Titan 2.5D)',
  look="Keep the exact look of the picture: a stylized 3D game model with soft toon shading and clean dark-brown outlines, "
       "the same colours and the same hide, wool, iron, copper, cloth and ice textures — not photorealistic and not a flat "
       "drawing. The camera keeps looking down at him from above at the same angle as in the picture.",
  blink=", and his ears twitch once; his eyes stay open for the whole clip",
  nofx=HEROES['rhino']['nofx'].replace('no speed lines,', 'no speed lines, no motion lines, no symbols,'),
  act=dict(HEROES['rhino']['act'],
   walk=HEROES['rhino']['act']['walk'].replace("He does not move across the frame and the ground",
        "He does not move across the frame, he does not come closer to the camera or move away from it, and the ground"),
   attack=HEROES['rhino']['act']['attack'].replace("until both fists touch the ground just in front of his feet",
        "until both fists stop just above the ground in front of his feet, without touching it")),
  start='rhino25_{n}_{d}.png',
  header="""เจ้าของ 2026-11-26 ขอแรดแบบ 2.5D (ทางเดียวกับหมาป่า / จากัวร์: ภาพ → คลิป) · ภาพ SE มาแล้ว `assets/heroes/rhino/view25_SE.webp` (แผงขนออกส้มสนิม) · พรอมต์ภาพอีก 4 มุมส่งแล้ว · เจ้าของถาม 'พร้อมเคลื่อนไหวใช้อันเดิมได้เลยไหม' → ไม่ได้ (ชุดเดิมสั่ง 'chibi … not 3D') ใช้ไฟล์นี้ · หน้าตา + พรอมต์ภาพ: `RHINO_LOOK_PROMPTS_TH.md` หัวข้อ '2.5D แบบ Ragnarok 3'

## ภาพตั้งต้น
- `rhino25_<n>_<ทิศ>.png` 1024×1024 · ตัวสูง ~490 px เท้าที่ 88 % · **รันทีละมุม** ให้ทุกมุมตัวสูงเท่ากัน (ภาพจาก ChatGPT ขนาดไม่เท่ากัน)
```
V=assets/heroes/rhino; for d in S SE E NE N; do python3 -I tools/dir8cut.py startv <โฟลเดอร์> $d=$V/view25_$d.webp size=1024 feet=.88 ht=490 clean=0; done
```

## ต่างจากชุดเดิม
- ประโยคลุค 2.5D (คีย์ `look`) + กล้องมองลงจากด้านบนมุมเดิม · แผงขน 'rust-orange' ตามภาพ 2.5D
- ยืน: ตาเปิดตลอดคลิป (คลิปเดิมหลับตาตอนขยับ) · เดิน: ไม่เข้าหา / ถอยห่างกล้อง · ทุบ: หมัดหยุดเหนือพื้นนิดเดียว ไม่แตะพื้น (คลิปเดิมมีน้ำแข็งแตก / แสงขาวติดมา) · ห้ามเส้นความเร็ว / สัญลักษณ์""",
  footer="""## ตอนคลิปมาถึง
- `tools/clips/rhino25_plan.json` คัดลอกจาก `rhino_plan.json` (เวลาเฟรม / contact / buff peak เดิมทุกทิศ) → ไฟล์แยก (เช่น `assets_rhino25.js`) + สวิตช์ URL เทียบกับร่างปัจจุบัน · เช็ก `tools/fxlab.py hits rhino` ก่อน / หลัง · ซ็อกเก็ต = คริสตัลข้อนิ้ว · cellScale ให้ idle S สูงเท่าเดิม
- รูปหมัด rx_* ของเอฟเฟกต์ v3 เป็นลุคแบน""")

# Ronin Cat 2.5D = Nekomata Wanderer (owner 2026-11-26 19:58 picked design 4 'ออกแบบเป็น 2.5d' → 20:22 his 5 standing views
# + 'ขอพร้อมทำวีดีโอหน่อย เอาแค่พร้อมนะ รูปที่ส่งให้ยังไม่ต้องเอาไปทำอะไร'). There is no flat 'cat' entry, so this one is
# complete. He attaches his own 2.5D views as the first frames (no start frames cut); every view sentence below follows those
# pictures (where the mask, the hilt, the hat and BOTH tails are). Lessons kept: 2.5D look, eyes open, no walking toward the
# camera, no attack / slash words, plain green air round the blade, the sheet's wind lines / petals / fire never drawn.
HEROES['cat25'] = dict(
  title='แมวโรนิน 2.5D (เนโกะมาตะพเนจร แบบโมเดล 3D มองจากด้านบน · Nekomata Wanderer 2.5D)',
  who='the two-tailed cat swordsman in this picture', P='He', p='he', pos='his', weapon='katana',
  look="Keep the exact look of the picture: a stylized 3D game model with soft toon shading and clean dark-brown outlines, "
       "the same colours and the same fur, straw, cloth, rope and lacquer textures — not photorealistic and not a flat "
       "drawing. The camera keeps looking down at him from above at the same angle as in the picture.",
  face="Keep his face exactly as in the picture: the same half-closed golden-yellow eyes with the small red marks at their "
       "outer corners, the same white blaze down his grey tabby face, the same small pink nose and whiskers and the same "
       "calm, sly little smile, mouth closed.",
  back_face={'NE': "We see him mostly from behind: the back of his head with both pointed ears and his shaggy grey mane, and "
                   "only the edge of one cheek with its whiskers, as in the picture; his face never turns toward us.",
             'N': "We only see the back of his head with both pointed ears and his shaggy grey mane above the big straw hat, "
                  "as in the picture; his face never turns toward us."},
  keep={d: (f"He has two tails in every frame, and they never merge into one; in the picture they are {w}. His two fluffy grey "
            "tails with dark rings and pale lavender tips, the golden straw cloak with the thick red rope bow and red tassels "
            "at his chest, the red collar with its gold bell, the plum-purple kimono with lavender cloud swirls, the dark "
            "hakama, the white leg wraps and straw sandals, the white fox mask hanging at his hip, the big round straw hat on "
            "his back and the black-sheathed katana with its gold paw-print guard and two little gold bells stay exactly the "
            "same.") for d, w in (('S', 'one beside each leg'), ('SE', 'both behind him'))}
       | {'E': ("He has two tails in every frame, and they never merge into one; in the picture they are both behind him. His two "
                "fluffy grey tails with dark rings and pale lavender tips, the golden straw cloak over his shoulder, the red "
                "rope and gold bell at his neck, the plum-purple kimono sleeve with lavender cloud swirls, the dark hakama, the "
                "white leg wraps and straw sandals, the white fox mask at his hip, the big straw hat seen edge-on on his back "
                "and the katana with its black sheath, gold paw-print guard and two little gold bells stay exactly the same."),
          'NE': ("He has two tails in every frame, and they never merge into one; in the picture they both hang below the "
                 "straw hat. The big round straw hat on his back with its red knot, two red tassels and two white paper "
                 "strips, the golden straw cloak, his two fluffy grey tails with pale lavender tips, the plum kimono sleeve, "
                 "the dark hakama, the white leg wraps, the straw sandals and the hilt of the katana sticking out in front of "
                 "him stay exactly the same."),
          'N': ("He has two tails in every frame, and they never merge into one; in the picture they both hang between his "
                "legs. The big round straw hat covering his upper back with its red knot, two red tassels and two white paper "
                "strips, the golden straw cloak, his two fluffy grey tails with pale lavender tips, the dark hakama, the "
                "white leg wraps and the straw sandals stay exactly the same.")},
  spos={'S': 'one paw resting on the sheathed katana at his hip, right at its gold guard, and his other paw relaxed at his side',
        'SE': 'one paw resting on the sheathed katana at his hip, right at its gold guard, and his other paw relaxed at his side',
        'E': 'the hilt of the sheathed katana pointing forward at his hip, his near paw relaxed in front of him and his other '
             'paw out of sight behind his body',
        'NE': 'the hilt of the sheathed katana sticking out in front of him and his near paw relaxed at his side',
        'N': 'his paws and the sheathed katana out of sight in front of him'},
  blink=", and his ears twitch once; his eyes stay open for the whole clip",
  vis=" His sword arm and the whole blade stay visible beside his body and above his shoulder during the whole move.",
  fmt={'wpaw': {'S': 'one paw keeping the sheathed katana steady at his hip and his other arm swinging a little',
                'SE': 'one paw keeping the sheathed katana steady at his hip and his other arm swinging a little',
                'E': 'the sheathed katana steady at his hip and his near arm swinging a little',
                'NE': 'his arms swinging a little at his sides', 'N': 'his arms swinging a little at his sides'},
       'dpaw': {'S': 'His free paw reaches across his body and grips the hilt while the other paw holds the sheath just '
                     'under the guard.',
                'SE': 'His free paw reaches across his body and grips the hilt while the other paw holds the sheath just '
                      'under the guard.',
                'E': 'His near paw reaches forward and grips the hilt of the sword at his hip.',
                'NE': 'He reaches across his body to the hilt in front of him.',
                'N': 'He reaches across his body to the hilt in front of him.'},
       'bpaw': {'S': 'One paw grips the hilt of his sheathed katana and the other holds the sheath just under the guard',
                'SE': 'One paw grips the hilt of his sheathed katana and the other holds the sheath just under the guard',
                'E': 'His near paw grips the hilt of the sheathed katana at his hip',
                'NE': 'His paws grip the sheathed katana in front of him',
                'N': 'His paws grip the sheathed katana in front of him'},
       'aend': {'S': 'until his arm is raised high and the blade points straight up above his head',
                'SE': 'until his arm is stretched up and forward and the blade points high and forward',
                'E': 'until his arm is stretched up and forward and the blade points high and forward',
                'NE': 'until his arm is raised high and the blade points up above his shoulder',
                'N': 'until his arm is raised high and the blade points up above his shoulder'},
       'focus': {'S': ', narrows his eyes in focus', 'SE': ', narrows his eyes in focus', 'E': ', narrows his eyes in focus',
                 'NE': '', 'N': ''},
       'tvis': {'S': ' Both raised tails show behind his shoulders, one on each side, while he holds the pose.',
                'SE': ' Both raised tails stay visible behind him while he holds the pose.',
                'E': ' Both raised tails stay visible behind him while he holds the pose.',
                'NE': ' Both raised tails stay visible beside the straw hat while he holds the pose.',
                'N': ' Both raised tails stay visible beside the straw hat while he holds the pose.'}},
  inframe="his whole body, both ears, both tails, the whole straw hat and the whole katana stay inside the frame.",
  nofx="No shadow, no flash, no glow, no sparkles, no particles, no smoke, no dust, no light trails, no streaks of colour, no "
       "motion lines, no wind lines, no cherry petals, no fire, no ghost flames, no magic effects, no symbols, no text; the "
       "gold bells and the gold guard never glow.",
  act={
   'idle': "Idle loop of {who}. {facing} He stands in a calm, ready stance, {spos}, and breathes slowly: his chest rises "
           "and falls, his shaggy mane and the straw cloak stir a little, the little bells sway and his two tails sway "
           "slowly and gently{blink}. The last frame matches the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: light, quick, "
           "cat-like steps (about two steps per second) in his straw sandals, {wpaw}, the straw cloak bouncing, the little "
           "bells swinging and his two tails swaying; the big straw hat stays on his back. He does not move across the "
           "frame, he does not come closer to the camera or move away from it, and the ground does not move. The last frame "
           "matches the first frame so the clip loops.",
   'attack': "Quick sword draw of {who}. {facing} {dpaw} He bends his knees a little and leans forward in a short wind-up, "
             "then in one fast move pulls the katana out of its sheath and sweeps the blade forward and up in a rising "
             "diagonal arc toward the way he is facing, {aend}; he holds that pose for a moment, flicks the blade down once at his side, slides it back into the "
             "sheath at his hip, returns to his starting pose and stands still for the rest of the clip. The draw and the "
             "sweep are very fast; the whole move, putting the sword away included, takes less than two seconds. His feet "
             "stay in place.{vis} The katana keeps its full length and shape in every frame, the sheath stays at his hip, "
             "the blade is plain bright steel that never glows, and the air around it stays empty and plain green in every "
             "frame. Clean outlines in every frame, no motion blur.",
   'buff': "Focus pose of {who}. {facing} {bpaw}, he bends his knees a little and settles into a steady stance{focus}, and "
           "his two tails rise up behind him and spread apart into a V; he holds that pose still for about one second, then "
           "his tails sink back down, he lets go of the hilt, straightens up into his starting pose and stays still for the "
           "rest of the clip. The katana stays in its sheath at his hip for the whole clip. His feet stay in place.{tvis} "
           "Clean outlines in every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป)',
           'attack': 'ชักดาบฟัน (attack · ตีปกติ + สกิลฟันทุกท่า — เกมวาดเส้นฟันตามคลิปนี้)',
           'buff': 'ท่ารวมสมาธิ (buff · Ki Gather, Feline Focus, Sakura Dance, Gale Counter, Oni Roar, Ashura Mask, Kasa Throw, '
                   'Shadow Dance, Mountain Stance … — เกมปล่อยสกิลที่เฟรมค้าง)'},
  start='ภาพยืน 2.5D มุม {d} ที่ได้จาก ChatGPT',
  header="""เจ้าของ 2026-11-26 19:58 เลือกแบบ 4 'เนโกะมาตะพเนจร' + "ออกแบบเป็น 2.5d" → 20:22 ส่งภาพยืน 2.5D ครบ 5 มุม + "ขอพร้อมทำวีดีโอหน่อย เอาแค่พร้อมนะ รูปที่ส่งให้ยังไม่ต้องเอาไปทำอะไร" → ไฟล์นี้ = พรอมต์คลิป 20 ตัวอย่างเดียว · ไม่ได้ตัดภาพตั้งต้น ไม่ได้เก็บภาพยืนไว้ใน repo (ตามที่เจ้าของสั่ง) · เจ้าของแนบภาพยืนของทิศนั้นเป็นเฟรมแรกเอง · หน้าตา + พรอมต์ภาพยืน: `CAT_LOOK_PROMPTS_TH.md` หัวข้อสุดท้าย · ไม่มีชุดคลิปลุคแบนของตัวนี้ (คลิปเดิมเป็นแมวขาวสวมงอบ)

## ภาพยืน 2.5D ที่เป็นเฟรมแรก (มาแล้ว 20:22)
- 1254² พื้นเขียว ตัวสูง ~60 % ของภาพ (ปลายหูถึงรองเท้า) ทุกมุมหันขวา ไม่มีสีเขียวบนตัว · ที่ว่างเหนือหัว ~0.5 เท่าตัว (หมาป่า 2.5D .84) → ถ้าดาบตอนชักฟัน หรือหางตอนชูขึ้น หลุดขอบภาพ: ย่อภาพก่อนทำคลิป (`tools/dir8cut.py startv <โฟลเดอร์> <ทิศ>=<ภาพ> size=1024 feet=.88 ht=490 clean=0` ทีละมุม แบบหมาป่า 2.5D)
- ตามที่วาด: **S** หน้ากากซ้ายของภาพ ด้ามดาบขวา อุ้งเท้าแตะกระบัง หางโผล่ข้างขาข้างละหาง ขอบงอบโผล่หลังไหล่ · **SE** หางสองหางหลังตัวทางซ้ายของภาพ (บน + ล่าง) งอบโผล่ซ้าย · **E** งอบเห็นเป็นวงรีด้านข้าง หน้ากากอยู่หน้าตัว ด้ามชี้หน้าเฉียงขึ้น เห็นแขนข้างใกล้ · **NE** งอบเต็มวง หางห้อยใต้งอบไปทางซ้าย เห็นขอบแก้มกับหนวด ด้ามดาบโผล่ขวา · **N** งอบคลุมหลังบน หางห้อยระหว่างขาปลายม้วนไปขวา ไม่เห็นหน้า หน้ากาก ดาบ

## วิธีใช้
แนบภาพยืน 2.5D ของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ชักดาบฟัน · ท่ารวมสมาธิ) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ฟัน → บัฟ (สลับได้)

## กติกาที่อยู่ในทุกพรอมต์
- **ลุค 2.5D** (คีย์ `look`): โมเดล 3D ลงเงาการ์ตูน เส้นขอบน้ำตาลเข้ม สีและพื้นผิว (ขน ฟาง ผ้า เชือก ฝักเคลือบ) เดิม ไม่สมจริง ไม่แบน + กล้องมองลงจากด้านบนมุมเดิมตลอดคลิป
- **หางสองหางทุกเฟรม ห้ามรวมเป็นหางเดียว** + บอกตำแหน่งหางตามภาพของแต่ละมุม · หน้ากากอยู่ที่สะโพก งอบอยู่ที่หลังตลอด
- ยืน: ตาเปิดตลอดคลิป (คลิปแรดหลับตาตอนขยับ) · เดิน: ไม่เข้าหา / ถอยห่างกล้อง (คลิป S หมาป่าเดินเข้ากล้อง) · ห้ามเส้นลม กลีบซากุระ ไฟ เปลวผี (ท่าสู้ในชีตมีเส้นลมฟ้า กลีบ อสูรไฟ — โมเดลอาจวาดเพิ่มเอง) · กระดิ่ง / กระบังทองไม่เรือง
- **ชักดาบฟัน** = อุ้งที่ว่างเอื้อมไปจับด้าม อีกอุ้งจับฝัก ย่อเข่านิด → ชักดาบออกจากฝักแล้วกวาดขึ้นเฉียงไปข้างหน้าเร็วๆ จนแขนเหยียด ปลายดาบชี้สูง (= เฟรมโดน) ค้างนิดนึง → สะบัดดาบลงหนึ่งที เสียบกลับเข้าฝัก กลับท่าเดิม · ไม่ใช้คำ attack / slash / strike (คลิปแมวเดิมมีโค้งฟันขาวติดมาในมุม SE / E และแสงดาวแตกในมุม N) · ดาบยาวเท่าเดิมทุกเฟรม ใบเหล็กไม่เรือง อากาศรอบดาบเป็นพื้นเขียวเปล่า · มุมหลังสั่งให้แขนกับใบดาบโผล่ข้างตัว / เหนือไหล่
- **ท่ารวมสมาธิ** (บัฟ) = อุ้งหนึ่งจับด้าม อีกอุ้งจับฝัก ดาบอยู่ในฝักตลอด ย่อเข่านิด หรี่ตา **หางสองหางชูขึ้นแยกเป็นรูปตัว V** ค้าง ~1 วิ (เกมค้างเฟรมนี้ตอนร่าย) แล้วกลับท่าเดิม · คลิปบัฟของแมวเดิมเป็นท่าย่อตัวจับดาบ · แผนในไฟล์ลุค ("ถือดาบทั้งฝักแนวนอนหน้าเอว") เปลี่ยนเป็นท่านี้ เพราะต้องดึงดาบทั้งฝักออกจากผ้าคาดแล้วเสียบคืน โมเดลวิดีโอมักทำเพี้ยน และหางตัว V คือจุดเด่นเนโกะมาตะ
- ไม่ระบุมือซ้าย / ขวา (ใช้ 'อุ้งที่ว่าง' / 'อุ้งที่จับฝัก' / 'อุ้งข้างใกล้')""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- แผน `tools/clips/cat25_plan.json` → ไฟล์แยก `assets_cat25.js` (prefix CAT แบบ jaguar25 / wolf25 — โหลดไฟล์เดียว) + สวิตช์ URL เช่น `?cat25=0` ในบรรทัดโหลดของ index.html (`CAT_ART` เช็กแค่ `CAT_SPR_META`) · **เวลาเฟรมเท่า `assets_cat.js` ทุกแถว** (`stateDur` + dur ของแถวตี / บัฟ): ตี 14 เฟรม S 55×6 · 40×3 · 75×5 (โดนเฟรม 7) · ทิศอื่น 55×4 · 40×3 · 75×7 (โดนเฟรม 5) · บัฟ 12 × 70 ms จุดค้างเฟรม 6 · โดนตี 7 × 70 · เดิน 8 เฟรม S 120 SE 135 E 161 NE 125 N 156 ms · ยืน 12 เฟรม S 139 SE 56 E 212 NE 205 N 167 ms → เช็ก `python3 tools/fxlab.py hits cat` ก่อน / หลัง (FXSEED + o.sure)
- เฟรมตี: เฟรม 3 (`KT_DRAWF` ใน char_cat.js) = ดาบเพิ่งออกจากฝัก — ท่าชาร์จแทนเฟรมก่อนหน้านี้ · เฟรมโดน = แขนเหยียด ปลายดาบชี้สูง · เลี่ยงเฟรมที่โมเดลแอบใส่เส้น / แสง (`frames`, `unstreak`, `deglow`) · ซ็อกเก็ตท่าตี = ปลายดาบ (head) + ด้าม (grip) แบบตัวเลือก `blade` ของจากัวร์ (ใบเหล็กสว่าง ต้องตั้งสีใหม่) หรือ `orbFix` อ่านด้วยตา
- **ท่าชาร์จ** (state `charge`) มาจากแผ่นแมวขาวลุคเดิม → atlas ใหม่ยังไม่มี = `ktChgDir` ปิดตัวเอง (เช็ก `SPR_META.states.charge`) กลับไปค้างเฟรมคลิป · แผ่นท่าชาร์จ 2.5D ทำทีหลังแบบแผ่นท่าเสริมหมาป่า / จากัวร์
- **จุดหัว:** `cat_mask.js` ตาราง `HAT` (กลางงอบบนหัวทุกเฟรม) ใช้วางหน้ากากตอนสวม (Ashura Mask) + ปีกแฟชั่น (`cat_wings.js`) → หัวใหม่ไม่มีงอบ ต้องจับจุดหัวใหม่ด้วย `tools/headtrack.py` (+ `cat25_head.json`) · ภาพหน้ากากบนหน้า `mask8_*` ตัดจากแมวเดิม → ทำใหม่ หรือให้โค้ดวาง `mask_white` ที่จุดหน้า
- `CHAR_SCALE.cat` 1.59 → ตั้ง cellScale ให้ idle S สูงเท่าเดิม · หน้า HUD ตัดจากคลิปยืน S (`window.HUD_FACE`) · ท่านั่ง `assets/sit/cat_*` ยังเป็นแมวเดิม · `cat_vfx.js` `hand()` / `CHG_HILT` ตั้งตามท่าชาร์จเดิม
- **คลิปมาแล้ว 2026-11-27 09:32** (20 คลิป อัปโหลด 1000001485–1509) → `assets_cat25.js` = ตัวหลักของแมว (`?cat25=0` = แมวขาวลุคเก่า) · สร้างใหม่: `python3 -I tools/cliphero.py tools/clips/cat25_plan.json assets_cat25.js CAT` → ท่าเสริม 10 state ด้วย sheet_state → `python3 -I tools/headtrack.py assets_cat25.js CAT_ tools/clips/cat25_head.json` (ต้องทำตามลำดับนี้: cliphero เขียนทั้งไฟล์ใหม่) · รายละเอียด + ตารางท่า: `CAT25_POSE_PROMPTS_TH.md` 'สร้างแล้ว'""")
# Ronin Cat 2.5D extra poses (owner 2026-11-27 08:09 'ขอพร้อมทำพวกท่าพิเศษด้วย จะทำเป็นวีดีโอ ยกเว้นท่านั่ง จะทำเป็นรูป'):
# 9 one-view clips from his own SE standing picture (the first frame, like the 20 clips) + one ChatGPT sit sheet of 8 views.
# Which skill borrows which frame today was read from char_cat.js (see the header). Words that made earlier video models paint
# effects (attack / slash / strike / slam / smash) are not used; every clip holds its key pose still so the game can loop it.
_C25 = HEROES['cat25']
_K25 = _C25['keep']['SE']
_SWORD25 = ("The katana keeps its full length and shape in every frame, the sheath stays at his hip, the blade is plain bright "
            "steel that never glows, and the air around it stays empty and plain green in every frame.")
_CLEAN25 = "Clean outlines in every frame, no motion blur."
def _rep25(s, a, b):
    assert a in s, a
    return s.replace(a, b)
POSES['cat25'] = dict(
  title='แมวโรนิน 2.5D (เนโกะมาตะพเนจร) — ท่าพิเศษ: คลิปวิดีโอ 9 ท่า + ภาพท่านั่ง 8 มุม',
  header="""**เวอร์ชันวิดีโอ (เก็บไว้):** 09:06 เจ้าของเปลี่ยนเป็น "ขอพร้อมทำรูปดีกว่า" → ใช้ภาพแผ่นท่าใน `CAT25_POSE_PROMPTS_TH.md` (`python3 tools/clip_prompts.py cat25 sheets`) แทน · ไฟล์นี้เก็บไว้เผื่อกลับไปทำเป็นวิดีโอ

เจ้าของ 2026-11-27 08:09 "ขอพร้อมทำพวกท่าพิเศษด้วย จะทำเป็นวีดีโอ ยกเว้นท่านั่ง จะทำเป็นรูป" (หลังได้พรอมต์คลิป 20 ตัวใน `CAT25_CLIP_PROMPTS_TH.md`) → ไฟล์นี้ = พรอมต์คลิปท่าพิเศษ 9 ท่า (วิดีโอ ทำแบบเดียวกับคลิป 20 ตัว) + พรอมต์ภาพท่านั่ง 8 มุม (ChatGPT) · ภาพยืน 2.5D ของเจ้าของยังไม่อยู่ใน repo (ตามที่สั่ง) — เจ้าของแนบเอง

## ทำไมต้องมีท่าพิเศษ
คลิป 20 ตัวให้แค่ 5 ชุดท่า: ยืน · เดิน · ชักดาบตวัดขึ้น (attack) · ท่ารวมสมาธิ (buff) · โดนตี (ทำจากท่ายืน) — สกิลแมวที่ไม่ใช่การชักดาบตวัดขึ้นจึงต้องยืมท่าพวกนี้ (อ่านจาก `char_cat.js`):
- ท่าชาร์จก่อนฟัน (state `charge`) มาจากแผ่นแมวขาวลุคเดิม → แอตลาส 2.5D ไม่มี = Mountain Cleave · Sky Drop · Final Cleave · Oni Executioner · Avalanche Rush กลับไปค้างเฟรมคลิปแทน
- Sky Drop · Earthfall: กระโดดข้ามไปฟันเป้า (ตัวลอยสูง 90 / 60) แต่ภาพยังเป็นท่าชักดาบตวัดขึ้นกลางอากาศ
- Cat Step · Mirage Step · ช่วงวิ่งของ Avalanche Rush: เล่นแถวเดินเร็ว ×3
- Nekomata Roll: เล่นแถว "โดนตี" ×1.6 ตลอดช่วงกลิ้ง
- Grinding Wheel: วนเฟรมโดนของท่าชักดาบ 8 ทิศ 3 รอบ
- Kasa Throw · Oni Roar · Ashura Mask ใช้ท่ารวมสมาธิท่าเดียวกับ Ki Gather · Feline Focus · Sakura Dance · Gale Counter · Petal Fall · Shadow Dance · Mountain Stance
- ทุกท่าฟันทั้งสายลม (A) และสายอสูร (B) = ท่าชักดาบตวัดขึ้นท่าเดียว — Mountain Cleave · Quake Slash · Final Cleave · Oni Executioner ของสายอสูรก็ตวัดขึ้น
- ยังไม่มีท่านั่งของร่างใหม่ (`assets/sit/cat_*` เป็นแมวขาวเดิม)

## วิธีใช้
- **คลิป 9 ท่า:** แนบ**ภาพยืน 2.5D มุมเฉียงหน้า (SE) = รูปที่ 1** ที่ส่งมาเมื่อ 2026-11-26 20:22 เป็นเฟรมแรก แล้ววางพรอมต์ทีละตัว · คลิปละ 3–5 วิ · ทำมุมเดียวพอ: เกมกลับด้านเองตอนหันซ้าย (SW / W) · ตอนหันขึ้น (N / NE / NW) ใช้เฟรมจากคลิป 20 ตัวต่อ แบบท่าเสริมของหมาป่ากับจากัวร์ · ท่าหมุน ⑤ หมุนครบรอบในคลิปเดียว ได้ภาพทุกด้าน
- **ท่านั่ง ⑩:** เป็นภาพ ไม่ใช่คลิป → แชต ChatGPT ใหม่ แนบภาพยืน 2.5D ทั้ง 5 มุม แล้ววางกล่อง ⑩
- ได้ท่าไหนส่งมาท่านั้น ไม่ต้องรอครบ (ใส่เกมทีละท่าได้)

## ที่ว่างในเฟรม
ภาพเฉียงหน้า: ตัวสูง ~60 % ของภาพ ที่ว่างเหนือหัว ~0.5 เท่าตัว → ② กระโดดฟัน · ⑤ หมุนดาบ · ⑧ ฟันลงจากเหนือหัว ดาบขึ้นสูง / ยื่นออกข้าง อาจหลุดขอบ · พรอมต์สั่งกระโดดต่ำ (เท้าลอยแค่ ¼ ความสูงตัว — ในเกมความสูงตอนลอยมาจากโค้ด ไม่ได้มาจากคลิป) และสั่งให้ทุกอย่างอยู่ในเฟรม · ถ้ายังหลุด: ส่งภาพเฉียงหน้ามา ผมทำภาพตั้งต้นที่ย่อตัวลงให้ (`python3 -I tools/dir8cut.py startv <โฟลเดอร์> SE=<ภาพ> size=1024 feet=.86 ht=430 clean=0`)

## กติกาที่อยู่ในทุกพรอมต์คลิป
- ลุค 2.5D · หน้า · หางสองหาง · ของที่ต้องคงไว้ · ห้ามเอฟเฟกต์ = ชุดเดียวกับคลิป 20 ตัว (คีย์ `look` / `face` / `keep` / `nofx` ของ `cat25`) · กล้องนิ่ง พื้นเขียวเรียบ ไม่หันไปทิศอื่น (ยกเว้นท่าหมุน)
- ไม่ใช้คำ attack / slash / strike / slam / smash (คลิปแมวเดิมติดรอยฟันขาว / แสงดาวแตกมา) · ดาบยาวเท่าเดิม ใบเหล็กไม่เรือง อากาศรอบดาบเป็นพื้นเขียวเปล่า · พื้นไม่แตก ไม่มีฝุ่น หิน ไฟ (ชีตออกแบบมีอสูรไฟกับเส้นลม — โมเดลอาจวาดเพิ่มเอง)
- ท่าที่ต้องค้าง (ชาร์จ · ลงพื้น · คำราม · ฟันลง · สวมหน้ากาก) สั่งค้างนิ่งให้ชัด เพราะเกมดึงเฟรมช่วงค้างไปเล่นวน / ค้างไว้
- ต่างจากคลิป 20 ตัว: คำราม = อ้าปาก (แทนประโยคปิดปาก) · สวมหน้ากาก = หน้ากากย้ายจากสะโพกขึ้นหน้า · ขว้างงอบ = งอบหลุดออกนอกเฟรม · หมุน = หันครบรอบแล้วกลับมาทางเดิม · กลิ้ง / กระโดด = เคลื่อนนิดเดียวแล้วอยู่ในเฟรม
- ไม่ระบุมือซ้าย / ขวา (ใช้ 'อุ้งที่ว่าง' / 'อุ้งที่จับฝัก' / 'อุ้งที่ห้อยข้างตัว')""",
  clipsHead='## คลิปวิดีโอ 9 ท่า · แนบภาพยืน 2.5D มุมเฉียงหน้า (SE = รูปที่ 1) เป็นเฟรมแรกทุกคลิป · วางพรอมต์ทีละตัว',
  clips={
   'charge': dict(n='①', th='ท่าชาร์จ (ย่อตัวเตรียมชักดาบ)', prio='สำคัญ',
     use='Mountain Cleave · Sky Drop · Final Cleave · Oni Executioner · Avalanche Rush (ช่วงชาร์จทั้งหมด)',
     frames='ยืน → ย่อลง 4 เฟรม → ท่าค้าง 3 เฟรม (ขยับนิดเดียว เล่นวนระหว่างชาร์จ) — ลำดับเดียวกับท่าชาร์จเดิม',
     text="Iai stance of {who}. {facing} {dpaw} He spreads his feet wide and sinks into a deep, low ready stance: knees "
          "bent, body leaning forward, head low, his narrowed eyes fixed straight ahead, the katana still in its sheath at "
          "his hip and ready to be drawn, his two tails stretched out low behind him. He holds this stance very still for "
          "about two seconds — only his breathing, his mane, the straw cloak and the tips of his tails move a little — then "
          "he rises back into his starting pose and stands still for the rest of the clip. The katana stays in its sheath "
          "for the whole clip, and his feet stay planted after he spreads them. " + _CLEAN25),
   'jump': dict(n='②', th='ท่ากระโดดฟันลง', prio='สำคัญ', use='Sky Drop · Earthfall',
     frames='ย่อ → ถีบตัว → ลอยชูดาบเหนือหัว → ฟันลงขณะตก → ลงพื้นดาบชี้พื้น (= จังหวะโดน) → ค้าง',
     text="Jumping sword cut of {who}. {facing} {dpaw} He crouches low, then springs straight up a short way — his feet "
          "leave the ground by only about a quarter of his height — drawing the katana as he rises and lifting it high above "
          "his head with both paws at the top of the jump, the straw cloak and both tails flaring out behind him. He comes "
          "down on the same spot and lands in a deep crouch, swinging the blade straight down in front of him as he lands, "
          "so it ends pointing down at the ground just in front of his feet, its tip just above the ground without touching "
          "it. He holds that landing pose for a moment, then stands up, slides the katana back into the sheath at his hip, "
          "returns to his starting pose and stands still for the rest of the clip. The jump and the cut are quick; the whole "
          "move, putting the sword away included, takes about two seconds. Nothing appears on the ground when he lands: no "
          "cracks, no rocks, no dust. " + _SWORD25 + " " + _CLEAN25,
     stay="He jumps straight up and comes down on the same spot, stays in the middle of the frame at the same size and "
          "never turns to another direction; "),
   'dash': dict(n='③', th='ท่าพุ่งต่ำ', prio='สำคัญ', use='Cat Step · Mirage Step · ช่วงวิ่งของ Avalanche Rush',
     frames='ก้าววิ่งก้มต่ำ 4 เฟรม (เล่นวนระหว่างพุ่ง) → เบรกไถล',
     text="Low dash of {who}. {facing} He breaks into a low, fast sprint on the spot, like on a treadmill, toward the way "
          "he is facing: body leaning far forward and head low, one paw keeping the sheathed katana steady at his hip and the "
          "other arm swept back, quick long strides in his straw sandals, the straw cloak, his mane and both tails streaming "
          "straight out behind him. After about one second he skids to a stop with one foot braced forward and his body still "
          "low, then straightens up into his starting pose and stands still for the rest of the clip. He does not move "
          "across the frame, he does not come closer to the camera or move away from it, and the ground does not move. The "
          "katana stays in its sheath at his hip and the straw hat stays on his back for the whole clip. " + _CLEAN25),
   'roll': dict(n='④', th='ท่าม้วนกลิ้ง', prio='สำคัญ', use='Nekomata Roll (ตอนนี้เล่นท่าโดนตีแทน)',
     frames='ย่อ → ม้วนเป็นลูกบอล 3–4 เฟรม → ลุกขึ้นหมอบ',
     text="Forward roll of {who}. {facing} He crouches, tucks into a tight round ball — head, paws and knees tucked in, "
          "both tails wrapped around him — and does one quick forward somersault toward the way he is facing, rolling only "
          "a short way, then uncurls and springs up into a low crouch with one paw touching the ground. He holds that crouch "
          "for a moment, then stands up into his starting pose and stands still for the rest of the clip. The roll is quick "
          "and smooth. The katana stays in its sheath at his hip and the straw hat stays on his back for the whole clip. "
          + _CLEAN25,
     stay="He rolls only a short way, stays near the middle of the frame at the same size and never turns to another "
          "direction; "),
   'spin': dict(n='⑤', th='ท่าหมุนดาบรอบตัว', prio='ดี', use='Grinding Wheel',
     frames='มุมต่างๆ ระหว่างหมุน (หน้า · เฉียง · ข้าง · หลัง) ดาบยื่นออกข้างตัวทุกมุม — แทนการวนเฟรมฟัน 8 ทิศ',
     text="Spinning sword turn of {who}. {facing} He draws the katana and holds it straight out to one side at waist "
          "height with the blade level, then spins around on the spot one full turn, steadily, keeping the blade level and "
          "stretched out, so that during the turn we see him from every side, including his back with the big straw hat and "
          "both tails; he stops facing exactly the same way as at the start. He holds the sword out for a moment, then slides "
          "it back into the sheath at his hip, returns to his starting pose and stands still for the rest of the clip. The "
          "turn takes about one and a half seconds and his feet stay on the same spot. " + _SWORD25 + " " + _CLEAN25,
     stay="He stays on the same spot in the middle of the frame at the same size; apart from the one full turn he never "
          "turns to another direction; "),
   'throw': dict(n='⑥', th='ท่าขว้างงอบ', prio='ดี', use='Kasa Throw',
     frames='เอื้อมจับงอบ → ดึงออก → ง้างข้ามตัว → สะบัดขว้าง (= จังหวะงอบออกจากมือ) → ค้างท่าขว้าง',
     text="Straw hat throw of {who}. {facing} He reaches up over his shoulder with one paw, takes the big round straw hat "
          "off his back, swings it across his body and flings it forward flat, like a spinning disc, toward the way he is "
          "facing with a quick flick of his arm; the hat spins away and quickly flies out of the frame. He holds his throwing "
          "pose for a moment, arm stretched forward, then lowers his arm, returns to his starting pose and stands still for "
          "the rest of the clip, now without the hat. His feet stay in place and the katana stays in its sheath at his hip "
          "for the whole clip. " + _CLEAN25,
     keep=_rep25(_K25, ", the big round straw hat on his back and the black-sheathed katana with its gold paw-print guard and "
                       "two little gold bells stay exactly the same.",
                 " and the black-sheathed katana with its gold paw-print guard and two little gold bells stay exactly the "
                 "same; the big round straw hat keeps its shape, its red knot, red tassels and white paper strips until it "
                 "leaves the frame."),
     inframe="his whole body, both ears, both tails and the whole katana stay inside the frame, and the straw hat stays "
             "inside the frame until he throws it."),
   'roar': dict(n='⑦', th='ท่าคำราม', prio='ดี', use='Oni Roar',
     frames='เริ่ม → อ้าปาก → คำรามเต็ม (ค้าง = จังหวะบัฟติด) → หุบปาก',
     text="Roar of {who}. {facing} He plants his feet wide, leans forward a little, pulls both arms down and back with "
          "his paws clenched, opens his mouth wide and roars toward the way he is facing; his ears flatten back, his mane and "
          "the straw cloak blow back, and his two tails stand straight up behind him with their fur puffed out. He holds the "
          "roar for about one second, then closes his mouth, relaxes, returns to his starting pose and stands still for the "
          "rest of the clip. His feet stay planted and the katana stays in its sheath at his hip for the whole clip. No sound "
          "waves, no rings and no lines around his mouth. " + _CLEAN25,
     face="Keep his face as in the picture: the same golden-yellow eyes with the small red marks at their outer corners, "
          "the same white blaze down his grey tabby face and the same small pink nose and whiskers; while he roars his eyes "
          "open wide and his mouth opens wide, showing small sharp fangs, and afterwards his calm, sly little smile comes "
          "back with his mouth closed."),
   'chop': dict(n='⑧', th='ท่าฟันลงจากเหนือหัว', prio='ดี',
     use='Mountain Cleave · Quake Slash · Final Cleave · Oni Executioner — สายอสูรได้ท่าฟันหนักของตัวเอง แยกจากท่าชักดาบตวัดขึ้นของสายลม',
     frames='ชักดาบ → ยกเหนือหัว (ท่าง้าง) → ฟันลง → ดาบชี้พื้น (= จังหวะโดน) → ค้าง',
     text="Overhead sword cut of {who}. {facing} {dpaw} He draws the katana and in one smooth move lifts it high above "
          "his head with both paws on the hilt, the blade pointing back over his head as he leans back a little; then he "
          "bends his knees into a low, wide stance and swings the blade straight down in front of him in one heavy cut, so it "
          "ends pointing down in front of his feet, its tip just above the ground without touching it. He holds that low pose "
          "for a moment, then straightens up, slides the katana back into the sheath at his hip, returns to his starting pose "
          "and stands still for the rest of the clip. The whole move, putting the sword away included, takes about two "
          "seconds, and his feet stay in place. Nothing appears on the ground: no cracks, no rocks, no dust, no fire. "
          + _SWORD25 + " " + _CLEAN25),
   'mask': dict(n='⑨', th='ท่าสวมหน้ากาก', prio='เสริม', use='Ashura Mask',
     frames='จับหน้ากาก → ยกขึ้น → แนบหน้า (= จังหวะบัฟติด) → ยืนสวมหน้ากาก · หลังจากนั้นหน้ากากบนหน้าตลอดบัฟยังวาดด้วยโค้ด (`cat_mask.js`)',
     text="Fox-mask pose of {who}. {facing} With the paw that hangs at his side he unhooks the white fox mask from his "
          "hip, lifts it up in front of him and presses it onto his face so it covers his face; as it goes on, he straightens "
          "up proudly and his two tails rise behind him. He holds still wearing the mask for about one second, then lowers "
          "his paw and stands still, still wearing the mask, for the rest of the clip. His feet stay in place and the katana "
          "stays in its sheath at his hip for the whole clip. The mask is plain white with red markings and never glows. "
          + _CLEAN25,
     face="At the start his face is exactly as in the picture: the same half-closed golden-yellow eyes with the small red "
          "marks at their outer corners, the same white blaze down his grey tabby face, the same small pink nose and whiskers "
          "and the same calm, sly little smile, mouth closed; once the mask is on, only the white fox mask shows where his "
          "face was, with his ears and grey mane around it.",
     keep=_rep25(_rep25(_K25, "the white fox mask hanging at his hip, ", ""), "stay exactly the same.",
                 "stay exactly the same, and the white fox mask with its red markings, red cord and red tassel keeps exactly "
                 "its shape and colours as it moves from his hip to his face.")),
  },
  clipFix="""ถ้าคลิปออกมาไม่ดี (เติมประโยคท้ายพรอมต์แล้วทำใหม่):
- มีเส้นฟัน / แสง / ฝุ่น / ไฟโผล่ → `Absolutely no effects of any kind: only the cat on plain flat green.`
- ตัวใหญ่ขึ้น / เดินเข้าหากล้อง → `He never gets bigger in the frame and never comes closer to the camera.`
- หางรวมเป็นหางเดียว → `He has two separate tails in every single frame.`
- ดาบสั้นลง / งอ / หาย → `The katana keeps its full length and stays straight in every frame.`
- ดาบ / หาง / งอบหลุดขอบ → ส่งภาพเฉียงหน้ามา ผมทำภาพตั้งต้นที่ย่อตัวลงให้""",
  still=dict(n='⑩', th='ท่านั่งพัก (ภาพ 8 มุม · ChatGPT ไม่ใช่คลิป)', prio='เสริม',
    use='นั่งพัก (ปุ่ม Insert / 🧘) + สถานะนั่งพัก ×2',
    head='## ภาพท่านั่ง (ChatGPT · ไม่ใช่คลิป)',
    attach='แชต ChatGPT ใหม่ · แนบภาพยืน 2.5D ทั้ง 5 มุม (รูปที่ 1–5 ที่ส่งมาเมื่อ 2026-11-26 20:22) แล้ววางกล่องนี้ · '
           'ไม่แนบภาพหน้าโหลดหรือชีตออกแบบ 2D (มันจะดึงกลับเป็นภาพวาดแบน) · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT',
    box="""2.5D game sprite sheet — the two-tailed cat swordsman sitting down to rest, the same pose seen from 8 directions.
Use the attached pictures: they show him standing, seen from five sides, exactly as he looks and how he is rendered — copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached pictures — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft fur in clumps, dry layered straw, woven cloth, glossy black lacquer, gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the pictures: a big head and a compact body about three heads tall.
Camera: the same as in the attached pictures — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a nekomata, a cat swordsman with two tails. A grey tabby cat: soft silver-grey fur with a slight lilac tint and darker grey stripes on his forehead, cheeks, arms and tails; a white blaze between his eyes, a white muzzle and chin and white paws; a small coral-pink nose and whiskers; half-closed golden-yellow cat eyes with slit pupils and a short red stroke at the outer corner of each eye; two big pointed cat ears, dark grey outside, pink inside with white fur tufts; a shaggy, spiky grey mane with a side-swept fringe. TWO long fluffy tails that grow from one base: grey with darker grey rings and soft pale lavender tips (not glowing). A red collar with a round gold bell. A golden straw mino rain cloak of shaggy layered straw (warm golden yellow, never greenish) over his shoulders and down his back, tied across his chest with a thick twisted red rope in a bow with red tassels. Under it a deep plum-purple kimono with wide sleeves and pale lavender cloud swirls, a white collar, a dark sash with a twisted red cord, wide black hakama trousers to mid-calf, white bandage wraps on his shins, and white cat feet in straw sandals with black straps. ONE katana: a black lacquered sheath, a black hilt wrap with red diamonds and a gold end cap, a round black guard with a gold rim and a gold paw print, and two small gold bells on red cords hanging under the guard. A white fox mask with red markings on a red cord, a red tassel under it. On his back a big round woven straw kasa hat on a red cord, with a red ornamental knot and two red tassels in its middle and two blank white paper strips hanging from its rim (nothing written on them); it never sits on his head.
Pose (the same in all 8 pictures): he sits cross-legged on the ground with his back straight and both paws resting on his knees; the sheathed katana stays tucked in his sash on his LEFT hip with its hilt pointing forward, the white fox mask hangs at his RIGHT hip, the big straw hat stays on his back, and his two tails curl around his sides and lie on the ground in front of his crossed legs — two separate tails, both always visible; a calm, content face with his usual half-closed golden eyes and a small smile, mouth closed.
Layout: landscape 1536×1024, 8 pictures in 2 rows of 4, read left to right, top row first. Each picture sits in its own eighth of the picture, the cat the same size in every picture, his whole body (ears, both tails, the whole straw hat and the sword hilt) inside his own area with clear empty space around it — pictures never touch or overlap.
Pictures:
1. Front view, facing us.
2. Front three-quarter view, turned toward the lower right.
3. Side view, facing right.
4. Back three-quarter view, turned toward the upper right.
5. Back view: we see the big straw hat on his back and both tails.
6. Back three-quarter view, turned toward the upper left.
7. Side view, facing left.
8. Front three-quarter view, turned toward the lower left.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no cherry petals, no wind lines, no fire, no sparkles, no dust, no symbols, no text, no numbers, no frame borders — only the cat. No green anywhere on him: the straw is warm golden yellow, the kimono plum purple, the tail tips pale lavender. The bells and the gold do not glow.""",
    fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- เหลือหางเดียว → `Redo: he must have TWO separate tails in every picture, both visible.`
- ตัวแบนเหมือนภาพวาด → `Redo: make him look like the attached 2.5D pictures — a 3D game model with rounded volume and soft 3D shading, clean hand-drawn outlines.`
- ภาพชนกัน / หลุดกรอบ → `Redo: draw him smaller so each picture, including the straw hat and both tails, fits inside its own area with green space around it.`
- งอบขึ้นไปอยู่บนหัว → `Redo: the straw hat stays on his back, never on his head.`
- ดาบ / หน้ากากสลับข้าง → `Redo: the katana is on his LEFT hip and the fox mask on his RIGHT hip, in every picture.`
- มุมซ้ำ / ไม่ครบ 8 → `Redo: 8 different directions in this order: front, front three-quarter right, side right, back three-quarter right, back, back three-quarter left, side left, front three-quarter left.`
- ฟางออกเขียว → `Redo: the straw is warm golden yellow, not greenish.`
- แก้บางภาพ → ใช้แปรงเลือกเฉพาะภาพนั้นใน ChatGPT (สั่งแก้ทั้งภาพ มันจะวาดใหม่หมด)"""),
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
1. รอแอตลาส 2.5D จากคลิป 20 ตัวก่อน (ท้าย `CAT25_CLIP_PROMPTS_TH.md`) — ท่าพิเศษต้องใช้ cell / pivot / สเกลเดียวกับแอตลาสนั้น
2. ตัดคลิปเป็น state: ตอนนี้ `tools/sheet_state.py` รับแค่แผ่นภาพ → เพิ่มทางรับวิดีโอ (เช่น `"video":"<คลิป>.mp4","pick":[เฟรม 0-based]` คีย์พื้นเขียวแบบ cliphero) หรือเรียงเฟรมที่เลือกเป็นแผ่นแล้วใช้ทางเดิม · สเกล: ทุกคลิปเริ่มจากภาพยืน SE เดียวกับคลิปยืน SE → วัดความสูงตัวในเฟรมแรกเทียบ idle SE ของแอตลาส = สเกลเดียวทุกท่า · เฟรมลอยกลางอากาศ anchor ที่เท้าข้างต่ำสุด (เกมยกตัวด้วย player.z) · `store` = cellScale ของแอตลาส · `tone` ถ้าวิดีโอคมกว่าคลิป
   - state + เฟรมที่เลือก: `charge` 8 (0 ยืน · 1–4 ย่อลง · 5–7 ค้าง = ลำดับเดียวกับ state เดิม → `ktChargeSeq` ใช้ได้เลย) · `jump` 6–7 · `dash` 5 · `roll` 5 · `spin` 8 มุม (d ตามทิศที่เห็นในเฟรม) · `throw` 5 · `roar` 4 · `chop` 6 · `mask` 4 · socket ปลายดาบ / ด้ามทุกเฟรมของ `jump` `spin` `chop` (ให้เส้นฟันตาม — ตัวเลือก `sockets` ของ sheet_state)
3. ผูกท่าในไฟล์ใหม่ `cat_pose.js` (แบบ `jaguar_pose.js` / `wolf_pose.js`): เปลี่ยนแค่เฟรมที่โชว์ — ความยาว เวลาโดน event ทุกตัวเท่าเดิม · ท่ามุมเดียวใช้เฉพาะตอนหันลง / ข้าง (S SE E SW W) · `?catpose=0` = ท่าเดิม
   - ชาร์จ: state `charge` ใหม่แทนตัวเดิม (`ktChgDir` เช็ก `SPR_META.states.charge` อยู่แล้ว)
   - กระโดด: Sky Drop (ช่วงลอย .28 วิก่อน windup = เฟรมลอย · contact = เฟรมลงพื้น) · Earthfall (ลอยตลอดช่วง wind-up)
   - พุ่ง: Cat Step · Mirage Step (`ktDash` ตัวเลือก `st` จาก 'walk' → 'dash') · ช่วงวิ่งของ Avalanche Rush
   - กลิ้ง: Nekomata Roll (`ktDash` `st` จาก 'hurt' → 'roll')
   - หมุน: Grinding Wheel (แทนเฟรมโดน 8 ทิศที่วนอยู่ — 3 รอบหมุนตาม DIR8 อยู่แล้ว)
   - ขว้าง / คำราม / หน้ากาก: Kasa Throw · Oni Roar · Ashura Mask (`buffAct`: เฟรมปล่อย / ค้าง = จุด peak เดิม) · หน้ากากที่ค้างบนหน้าตลอดบัฟต้องจับจุดหัวใหม่ก่อน (ท้าย `CAT25_CLIP_PROMPTS_TH.md`)
   - ฟันลง: Mountain Cleave · Quake Slash · Final Cleave · Oni Executioner (แทนเฟรมท่าตีทีละช่อง เวลาเท่าเดิม · ท่าชาร์จยังแทนเฟรมก่อน `KT_DRAWF`) + เส้นฟันใน `cat_vfx.js` (KArc) เปลี่ยนเป็นรูป 'down' สำหรับ 4 สกิลนี้
4. ท่านั่ง: โหมด `pics` ของ sheet_state (แบบ `jaguar25_sit.json` / `wolf25_sit.json`) → `assets/sit/cat25_<8 ทิศ>.webp` + รายการ cat ใน `hero_sit.js` (เลือกตามแอตลาสที่โหลด)
5. เช็ก: make() ทุกสกิลที่เปลี่ยน × 8 ทิศ (ความยาว / windup / event เท่ากับ `?catpose=0`) · `tools/fxlab.py hits cat` (FXSEED + sure hits) · herosweep / lostev / combo / leak""")
# ---- Picture pose sheets (owner 2026-11-27 09:06 'ขอพร้อมทำรูปดีกว่า': the cat's extra poses as ChatGPT pictures instead of
# videos, like the wolf / jaguar 2.5D pose sheets that tools/sheet_state.py cuts straight into atlas states). One box per sheet,
# every box self-contained; the style / camera / look / background lines are the sit box's own lines (the sit box went out
# first, so every sheet describes him the same way). Lessons of the wolf's axe round: the weapon described part by part as one
# rigid object, the figure drawn small enough that the weapon fits ('never shorten it'), where the weapon is in every frame.
# `python3 tools/clip_prompts.py cat25 sheets [print]` writes <HERO>_POSE_PROMPTS_TH.md (print = only the boxes).
SHEETS = {}
_SIT25 = POSES['cat25']['still']['box'].split('\n')
def _line25(p):
    return next(l for l in _SIT25 if l.startswith(p))
_STY25, _CAM25, _LOOK25, _BG25 = _line25('Style:'), _line25('Camera:'), _line25('His look'), _line25('Background:')
_USE25 = ("Use the attached pictures: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) "
          "shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other "
          "sides. Copy his look and the rendering exactly, but not the standing pose.")
_USE25ALL = ("Use the attached pictures: they show him from several sides, exactly as he looks and how he is rendered from "
             "each side — copy his look and the rendering exactly, but not the standing pose.")
_KAT25 = ("His katana: the one katana described above, with a long, slightly curved single-edged blade of plain grey steel — "
          "the whole sword is about as long as he is tall. It is one rigid object that never changes from frame to frame: "
          "always the same length and shape, never shorter, never bent, never a second sword. Its black lacquered sheath "
          "always stays tucked through his sash on his LEFT hip; when the sword is drawn, the empty sheath stays there. When "
          "he holds the drawn sword in both paws, his right paw grips the hilt just below the guard and his left paw grips it "
          "next to the gold end cap.")
_KAT25S = ("His katana: the one katana described above — the whole sword is about as long as he is tall — stays in its black "
           "lacquered sheath, tucked through his sash on his LEFT hip with the hilt pointing forward, in every frame; he "
           "never draws it in this sheet. It is one rigid object: never shorter, never bent, never a second sword.")
_VIEW25 = ("View: every frame shows him from the same front three-quarter view as the 2.5D picture — body and face turned "
           "toward the lower right of the picture.")
_NOFX25 = ("No effects at all: no slash trails, motion lines, speed lines, glow, sparkles, dust, cracks, impact bursts, "
           "cherry petals, wind lines, fire, ghost flames, oni spirits, symbols, text, numbers or frame borders — only the "
           "cat, his katana and what he carries; show the movement with the pose alone. The blade is plain steel and the "
           "bells and the gold never glow. No green anywhere on him: the straw is warm golden yellow, the kimono plum "
           "purple, the tail tips pale lavender.")
_GRID25 = {'2x4': ("%d frames in 2 rows of 4, read left to right, top row first. Each frame sits in its own eighth of "
                   "the picture"),
           '2x3': ("%d frames in 2 rows of 3, read left to right, top row first. Each frame sits in its own sixth of the "
                   "picture"),
           '2x2': ("%d frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame "
                   "sits in its own quarter of the picture")}
def _rules25(hat=True, mask=True):
    r = ["He has TWO separate tails in every frame, both always visible; they never merge into one tail."]
    if hat:
        r.append("The big straw hat stays on his back in every frame, never on his head.")
    if mask:
        r.append("The white fox mask hangs at his RIGHT hip in every frame.")
    return ' '.join(r)
def _box25(what, n, grid, pct, frames, rules, after='', view=_VIEW25, use=_USE25, sword=False):
    """sword=True: he draws the katana in this sheet (drawn-sword paragraph + 'never shorten it to fit'); else it stays sheathed."""
    fit = ", so the whole katana fits in every pose — never shorten the katana to make it fit" if sword else ""
    lay = ("Layout: landscape 1536×1024, " + _GRID25[grid] % n + ", the cat the same size in every frame — when he "
           "crouches he gets lower, never bigger — his whole body (both ears, both tails, the whole straw hat, the whole "
           "katana and his feet) inside his own frame with clear empty green space around it; frames never touch or "
           "overlap. Draw him small: standing up straight he would be only about %d%% of a frame's height%s." % (pct, fit))
    L = ["2.5D game sprite sheet — the two-tailed cat swordsman's %s." % what, use, _STY25, _CAM25, _LOOK25,
         _KAT25 if sword else _KAT25S, rules,
         view, lay, 'Frames:'] + ['%d. %s' % (i + 1, f) for i, f in enumerate(frames)]
    if after:
        L.append(after)
    return '\n'.join(L + [_BG25, _NOFX25])
_SH25 = {}
_SH25['charge'] = dict(n='①', th='ท่าชาร์จ (8 เฟรม)', prio='สำคัญ',
  use='Mountain Cleave · Sky Drop · Final Cleave · Oni Executioner · Avalanche Rush (ช่วงชาร์จ)',
  frames='1 ยืน → 2–5 ย่อลง → 6–8 ท่าค้าง (เล่นวนระหว่างชาร์จ) — ลำดับเดียวกับแผ่นชาร์จแมวขาวเดิม `charge_sheet.webp` → โค้ดเดิมใช้ได้เลย',
  box=_box25("iai charge stance (the low ready crouch he holds before drawing his sword), 8 frames", 8, '2x4', 55, [
    "Standing calm as in the 2.5D picture: his left paw resting on the sheath just under the guard, his right paw relaxed "
    "at his side, both tails behind him.",
    "His right paw reaches across his body to the hilt, his body starts turning toward the lower right, his feet still "
    "close together.",
    "He steps his front foot forward toward the lower right, knees starting to bend, his right paw gripping the hilt, his "
    "left paw holding the sheath with the thumb against the guard.",
    "Sinking lower: knees bent, body leaning forward, head lowering, eyes narrowing.",
    "Deep iai stance: a very low, wide stance — front knee bent deep over the front foot, back leg stretched out behind — "
    "upper body leaning forward, head low, his half-closed golden eyes sharp and fixed on the lower right; his right paw "
    "on the hilt ready to draw, his left paw holding the sheath; both tails stretched out low behind him.",
    "The same deep stance, almost identical — only his tails, his mane and the straw cloak moved very slightly, as if he "
    "is breathing and gathering power.",
    "The same deep stance again with another very small change.",
    "The same deep stance again, almost identical to frame 6, so frames 6 to 8 can loop."],
    _rules25()))
_SH25['jump'] = dict(n='②', th='ท่ากระโดดฟันลง (6 เฟรม)', prio='สำคัญ', use='Sky Drop · Earthfall',
  frames='1 ย่อ → 2 ถีบตัว → 3–4 ลอย (ไล่ตามช่วงลอยจริง เกมยกตัวเอง) → 5 ลงพื้นดาบชี้พื้น (= จังหวะโดน) → 6 ลุก',
  box=_box25("leaping downward cut, 6 frames", 6, '2x3', 40, [
    "Crouch to spring: knees bent deep, body low and leaning forward, the katana already drawn and held low behind his "
    "right side in both paws with the blade pointing back, eyes on the target to the lower right.",
    "Take-off: legs pushing off the ground, body rising and leaning forward, the katana swinging up past his right "
    "shoulder in both paws.",
    "Rising: in the air with his knees tucked up, both paws above his head, the katana raised high above him pointing up "
    "and back.",
    "Top of the leap: body arched back, both paws above his head, the katana swung back over his head with the blade "
    "pointing down behind his back, ready to cut; both tails, the straw cloak and his mane streaming upward.",
    "Landing cut: landed in a deep crouch, one knee down and one foot planted, both paws low in front of him, the katana "
    "brought all the way down in front of him toward the lower right with its tip just above the ground (not touching "
    "it), head low, both tails thrown forward.",
    "Rising from the cut: still crouched, starting to stand up, the katana held low in front of him in both paws."],
    _rules25(), "Frames 2 to 4 are in the air (feet off the ground); draw them the same size as the other frames. The "
    "empty sheath stays at his left hip.", sword=True))
_SH25['dash'] = dict(n='③', th='ท่าพุ่งต่ำ (4 เฟรม)', prio='สำคัญ', use='Cat Step · Mirage Step · ช่วงวิ่งของ Avalanche Rush',
  frames='1–3 วนเป็นจังหวะวิ่งระหว่างพุ่ง → 4 เบรกไถลตอนถึง',
  box=_box25("low sprinting dash, 4 frames", 4, '2x2', 50, [
    "Pushing off: body leaning far forward and low, his front leg reaching forward toward the lower right and his back "
    "leg pushing off behind, his right paw on the hilt and his left paw holding the sheath steady, head forward, eyes "
    "fixed ahead, both tails streaming straight out behind him, the straw cloak flying back.",
    "Mid-stride: both feet off the ground in a long, low stride, body flat and low, tails and cloak streaming back.",
    "The other leg forward, the same low lean, tails streaming back.",
    "Sliding stop: feet planted wide and skidding, knees bent, body coming upright and turned a little, his right paw on "
    "the hilt, ready to draw."],
    _rules25(), "Frames 1 to 3 are one running stride; frame 4 is where he stops."))
_SH25['roll'] = dict(n='④', th='ท่าม้วนกลิ้ง (4 เฟรม)', prio='สำคัญ', use='Nekomata Roll (ตอนนี้เล่นท่าโดนตีแทน)',
  frames='1 พุ่งตัว → 2–3 ม้วนเป็นลูกบอล → 4 ลุกขึ้นหมอบ (ไล่ตามช่วงกลิ้ง)',
  box=_box25("quick forward roll, 4 frames", 4, '2x2', 50, [
    "Diving into the roll: crouched low, head tucking in, both paws holding the sheathed sword close to his body, body "
    "tipping forward toward the lower right.",
    "Rolling: curled into a tight round ball on his shoulder — head tucked under, knees pulled up to his chest, both tails "
    "and the straw cloak wrapped round the ball, the straw hat pressed flat against his back.",
    "Halfway over: the same tight ball turned upside down, his sandals on top and his back underneath.",
    "Out of the roll: up in a low crouch on both feet, facing the lower right again, his right paw on the hilt, ready."],
    _rules25()))
_SH25['spin'] = dict(n='⑤', th='ท่าหมุนดาบรอบตัว (4 ด้าน = หมุน 1 รอบ)', prio='ดี', use='Grinding Wheel',
  frames='4 ด้านวนตามทิศที่หมุน (แทนการวนเฟรมฟัน 8 ทิศ) · แผ่นนี้แนบภาพยืนครบ 5 มุม',
  box=_box25("spinning sword wheel, 4 frames = one full turn in place", 4, '2x2', 45, [
    "Front view, facing us: the blade points out to the left of the picture.",
    "Side view, facing the right of the picture: his sword arm reaches toward us and the blade points toward the lower "
    "left of the picture.",
    "Back view: we see the big straw hat on his back and both tails; the blade points out to the right of the picture.",
    "Side view, facing the left of the picture: his sword arm reaches away from us and the blade points toward the upper "
    "right of the picture, partly behind his body."],
    _rules25(),
    view=("View: the four frames are one full turn in place, all from the same camera; in every frame his feet stay on the "
          "same spot, his right arm is stretched straight out to his right side at waist height holding the drawn katana "
          "level and pointing outward like the spoke of a wheel, his left paw holds the empty sheath at his hip, and he "
          "leans a little into the spin with his straw cloak, both tails and his mane flaring out."),
    use=_USE25ALL, sword=True))
_SH25['throw'] = dict(n='⑥', th='ท่าขว้างงอบ (4 เฟรม)', prio='ดี', use='Kasa Throw',
  frames='1–2 ก่อนปล่อย → 3 = จังหวะงอบออกจากมือ → 4 ค้าง · งอบที่บินออกไปเกมวาดเอง (ตัดภาพงอบจากเฟรม 3 ได้)',
  box=_box25("straw hat throw, 4 frames", 4, '2x2', 50, [
    "Reaching back: his right paw reaches up over his right shoulder and grips the rim of the big straw hat on his back, "
    "his left paw on the sheath, body starting to twist.",
    "Wind-up: the hat pulled off his back and swung across his body to his left side at chest height, held flat by its "
    "rim like a flying disc, body twisted away, weight on his back foot.",
    "Throw: his right arm whipped forward toward the lower right, the hat just leaving his paw and flying flat, body "
    "leaning forward, weight on his front foot.",
    "Follow-through: his right arm stretched out forward toward the lower right with the paw open, eyes following the "
    "throw; the hat is gone — it is not in this frame at all and not on his back."],
    _rules25(hat=False),
    "The hat is on his back only in frame 1; in frames 2 and 3 it is in his paw; in frame 4 there is no hat anywhere."))
_SH25['roar'] = dict(n='⑦', th='ท่าคำราม (4 เฟรม)', prio='ดี', use='Oni Roar',
  frames='1 → วน 2–3 (= ช่วงคำราม) → 4',
  box=_box25("oni war roar, 4 frames", 4, '2x2', 50, [
    "Drawing breath: chest swelling, shoulders up, head tilted back a little, mouth closed, paws clenched at his sides "
    "(his left paw on the sheath).",
    "Roar: leaning forward with his head thrust toward the lower right, mouth wide open showing his fangs, eyes wide and "
    "fierce, ears laid back, his mane, fur and both tails bristling up, paws spread wide with claws out.",
    "The same roar a moment later, almost identical — his mane, the straw cloak and both tails swayed the other way — so "
    "frames 2 and 3 can loop.",
    "Ending: mouth closing, standing tall again and breathing out, his face calming back to his usual sly look, paws back "
    "at his sides."],
    _rules25()))
_SH25['chop'] = dict(n='⑧', th='ท่าฟันลงจากเหนือหัว (6 เฟรม)', prio='ดี',
  use='Mountain Cleave · Quake Slash · Final Cleave · Oni Executioner — สายอสูรได้ท่าฟันหนักของตัวเอง แยกจากท่าชักดาบตวัดขึ้นของสายลม',
  frames='1–4 ก่อนโดน → 5 ดาบชี้พื้น (= จังหวะโดน) → 6 เก็บดาบ · สกิลที่ชาร์จ: ท่าชาร์จ ① มาก่อนแล้วต่อเฟรม 2',
  box=_box25("overhead downward cut, 6 frames", 6, '2x3', 40, [
    "Drawing: his right paw pulls the katana out of the sheath on his left hip, the blade sweeping up across his body.",
    "Raised: both paws on the hilt, the katana held high above his head with the blade pointing up and back, body "
    "stretched tall, weight on his back foot, eyes on the target to the lower right.",
    "Cut begins: the blade starting to come down above his head, his front foot stepping forward toward the lower right.",
    "Cutting down: the katana swinging down in front of him at chest height, both arms reaching forward, body lunging.",
    "End of the cut: a deep lunge toward the lower right, front knee bent, both paws low in front of him at knee height, "
    "the katana brought all the way down with its tip just above the ground in front of him (not touching it), head "
    "low, both tails thrown forward.",
    "Recovering: rising from the lunge and sliding the blade back into the sheath on his left hip."],
    _rules25(), "The empty sheath stays at his left hip while the sword is out.", sword=True))
_SH25['mask'] = dict(n='⑨', th='ท่าสวมหน้ากาก (4 เฟรม)', prio='เสริม', use='Ashura Mask',
  frames='1 → 2 → 3 แนบหน้า (= จังหวะบัฟติด) → 4 ค้าง · เฟรม 4 = ต้นแบบหน้ากากที่ค้างบนหน้าตลอดบัฟ',
  box=_box25("mask move: putting the white fox mask on his face, 4 frames", 4, '2x2', 50, [
    "His right paw lifts the white fox mask off his right hip by its red cord, eyes on the mask.",
    "Raising the mask up in front of his face, its fox face turned away from him toward the lower right.",
    "Pressing the mask onto his face with his right paw: the white fox mask now covers his whole face, his ears and mane "
    "showing around it.",
    "Wearing the mask: the white fox mask over his face with its red markings, its red cord tied behind his head, his "
    "right paw lowered to his side, standing tall and still, his left paw on the sheath."],
    _rules25(mask=False), "From frame 3 on the mask is on his face and no longer at his hip."))
SHEETS['cat25'] = dict(
  title='แมวโรนิน 2.5D (เนโกะมาตะพเนจร) — ภาพแผ่นท่าเสริม 9 แผ่น + ภาพท่านั่ง 8 มุม',
  header="""เจ้าของ 2026-11-27 08:09 ขอพรอมต์ท่าพิเศษเป็นวิดีโอ (เก็บไว้ที่ `CAT25_POSE_CLIP_PROMPTS_TH.md`) → 09:06 "ขอพร้อมทำรูปดีกว่า" → ไฟล์นี้ = ท่าเดิมทั้ง 9 ท่า แต่เป็นภาพแผ่นท่าจาก ChatGPT แบบท่าเสริม 2.5D ของหมาป่ากับจากัวร์ (`tools/sheet_state.py` ตัดแผ่นเข้าแอตลาสได้ตรงๆ ไม่ต้องมีทางรับวิดีโอ) + ท่านั่ง ⑩ กล่องเดิมที่ส่งไปแล้ว · ภาพยืน 2.5D ของเจ้าของยังไม่อยู่ใน repo (ตามที่สั่ง) — เจ้าของแนบเอง

## ทำไมต้องมีท่าเสริม
คลิป 20 ตัวให้แค่ 5 ชุดท่า: ยืน · เดิน · ชักดาบตวัดขึ้น (attack) · ท่ารวมสมาธิ (buff) · โดนตี — สกิลที่ไม่ใช่การชักดาบตวัดขึ้นต้องยืมท่าพวกนี้ (อ่านจาก `char_cat.js`): ท่าชาร์จก่อนฟันมาจากแผ่นแมวขาวลุคเดิม (แอตลาส 2.5D ไม่มี) · Sky Drop / Earthfall กระโดดลอยแต่ภาพเป็นท่าชักดาบ · Cat Step / Mirage Step / ช่วงวิ่งของ Avalanche Rush เล่นแถวเดินเร็ว ×3 · Nekomata Roll เล่นท่าโดนตี · Grinding Wheel วนเฟรมฟัน 8 ทิศ · Kasa Throw / Oni Roar / Ashura Mask ใช้ท่ารวมสมาธิท่าเดียวกับบัฟทั้งหมด · ท่าฟันของสายอสูร = ท่าชักดาบตวัดขึ้นเหมือนสายลม

## วิธีใช้
- เปิดแชต ChatGPT ใหม่ 1 แชต · ทุกกล่องแนบ**รูปที่ 1** (ภาพยืน 2.5D เฉียงหน้า หันไปทางขวาล่าง ที่ส่งมาเมื่อ 2026-11-26 20:22) · แนบครบ 5 มุมด้วยก็ได้ (ช่วยให้เห็นด้านหลัง) — **กล่อง ⑤ ต้องแนบครบ 5 มุม**
- วางกล่องทีละกล่อง ได้รูปแล้วค่อยวางกล่องต่อไป · ทำ ①–④ ก่อน (สกิลพวกนี้ยืมท่าผิดชัดที่สุด)
- ไม่แนบชีตออกแบบ 2D หรือภาพหน้าโหลด (มันจะดึงกลับเป็นภาพวาดแบน) · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT
- มุมเดียวพอ (เฉียงหน้า หันขวาล่าง): เกมกลับด้านเองตอนหันซ้าย · ตอนหันขึ้นใช้เฟรมจากคลิป 20 ตัวต่อ · ท่าหมุน ⑤ มี 4 ด้านในแผ่นเดียว · ท่านั่ง ⑩ 8 มุม
- ได้แผ่นไหนส่งมาแผ่นนั้น ไม่ต้องรอครบ

## กติกาในทุกกล่อง
- ลุค / กล้อง / หน้าตาทั้งตัว / พื้นเขียว = บรรทัดเดียวกับกล่องท่านั่งที่ส่งไปก่อน (สคริปต์ดึงจากกล่องนั้น) → ทุกแผ่นบอกหน้าตาเหมือนกันทุกคำ
- ดาบบอกเป็นชิ้นเดียวแข็ง ยาวเท่าตัว ห้ามหด ห้ามงอ ห้ามมีสองเล่ม · ฝักอยู่สะโพกซ้ายตลอดแม้ชักดาบออก (บทเรียนรอบขวานหมาป่า)
- ขนาดตัวในแผ่น: ยืนตรงสูง ~55 % ของช่อง (แผ่น 8 เฟรม ดาบอยู่ในฝัก) · ~40 % (แผ่น 6 เฟรมที่ชักดาบชูสูง) · ~45–50 % (แผ่น 4 เฟรม) — ตัวเท่ากันทุกเฟรม ย่อตัวแล้วเตี้ยลงแต่ไม่ใหญ่ขึ้น
- หางสองหางทุกเฟรม · งอบอยู่หลัง (ยกเว้นแผ่นขว้าง) · หน้ากากที่สะโพกขวา (ยกเว้นแผ่นสวมหน้ากาก) · ไม่มีเอฟเฟกต์ ไม่มีเงา ไม่มีตัวหนังสือ กรอบ หรือตัวเลข""",
  boxes=_SH25,
  fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- เหลือหางเดียว → `Redo: he must have TWO separate tails in every frame, both visible.`
- ตัวแบนเหมือนภาพวาด → `Redo: make him look like the attached 2.5D picture — a 3D game model with rounded volume and soft 3D shading, clean hand-drawn outlines.`
- เฟรมชนกัน / หลุดกรอบ → `Redo: draw him smaller so each frame, including the whole katana, the straw hat and both tails, fits inside its own area with green space around it.`
- ตัวโตไม่เท่ากัน → `Redo: draw him the same size in every frame; when he crouches he gets lower, not bigger.`
- ดาบสั้น / งอ / มีสองเล่ม → `Redo: one katana in every frame, always the same full length and shape as in the picture — draw him smaller if it does not fit.`
- งอบขึ้นไปอยู่บนหัว → `Redo: the straw hat stays on his back, never on his head.`
- ฝักดาบ / หน้ากากสลับข้าง → `Redo: the sheath is on his LEFT hip and the fox mask on his RIGHT hip, in every frame.`
- หันผิดทาง (ไม่ใช่แผ่น ⑤) → `Redo: every frame faces the lower right, the same view as the attached 2.5D picture.`
- จำนวน / ลำดับเฟรมผิด → `Redo: exactly the frames listed, in that order, in the grid described.`
- มีเอฟเฟกต์ (แสง เส้นฟัน ฝุ่น ไฟ) → `Redo: remove every effect — only the cat on flat green.`
- ฟางออกเขียว → `Redo: the straw is warm golden yellow, not greenish.`
- แก้แค่บางเฟรม → ใช้แปรงเลือกเฉพาะเฟรมนั้นใน ChatGPT (สั่งแก้ทั้งภาพ มันจะวาดใหม่หมด)""",
  sit=dict(POSES['cat25']['still'], th='ท่านั่งพัก (ภาพ 8 มุม)', head='## ภาพท่านั่ง (กล่องเดิมที่ส่งไปแล้ว ถ้าทำแล้วข้ามได้)'),
  footer="""## พอได้รูปแล้วทำต่อยังไง (โน้ตสำหรับแชตที่ทำต่อ)
1. รอแอตลาส 2.5D จากคลิป 20 ตัวก่อน (ท้าย `CAT25_CLIP_PROMPTS_TH.md`) — ท่าเสริมต้องใช้ cell / pivot / สเกลเดียวกับแอตลาสนั้น · เก็บแผ่นดิบไว้ที่ `assets/heroes/cat/poses25/<ท่า>.webp` ได้ตั้งแต่ได้รูป
2. ตัดแต่ละแผ่นเป็น state: `python3 -I tools/sheet_state.py tools/clips/cat25_<ท่า>.json [preview.png]` (แบบ `jaguar25_<ท่า>.json` / `wolf25_<ท่า>.json`) · rows / cols ตามแผ่น · scale = เทมเพลตหัว (หน้า + หู) เทียบ idle SE ของแอตลาส · anchor กลางเท้า เฟรมลอย (② 2–4 · ③ 2 · ④ 2–3) ใช้สะโพกเหนือเท้าต่ำสุด (เกมยกตัวด้วย player.z) · `store` = cellScale ของแอตลาส · `clean` / `erase` / `tone` ตามต้องการ · `sockets` + `sheet_coords` = ปลายดาบ / ด้ามทุกเฟรมของ jump / spin / chop (อ่านด้วยตา แบบ `wolf25_dance.json`) ให้เส้นฟันตาม
   - state: `charge` 8 (0 ยืน · 1–4 ย่อลง · 5–7 ค้าง = ลำดับเดียวกับแผ่นเดิม → `ktChargeSeq` ใช้ได้เลย) · `jump` 6 · `dash` 4 · `roll` 4 · `spin` 4 (มุม S E N W) · `throw` 4 · `roar` 4 · `chop` 6 · `mask` 4
   - งอบที่บินออกไป: ตัดงอบจากเฟรม 3 ของ ⑥ แทนรูป `18_kasa` เดิม (งอบแมวขาวลุคเก่า) · หน้ากากที่ค้างบนหน้าตลอดบัฟ: เฟรม 4 ของ ⑨ เป็นต้นแบบ (ต้องจับจุดหัวต่อเฟรมแบบ `tools/headtrack.py` ก่อน — `cat_mask.js` จับจากงอบบนหัวของแมวขาวเดิม)
3. ผูกท่าในไฟล์ใหม่ `cat_pose.js` (แบบ `jaguar_pose.js` / `wolf_pose.js`): เปลี่ยนแค่เฟรมที่โชว์ — ความยาว เวลาโดน event ทุกตัวเท่าเดิม · ท่ามุมเดียวใช้ตอนหัน S SE E SW W · `?catpose=0` = ท่าเดิม
   - ชาร์จ: state `charge` ใหม่แทนตัวเดิม (`ktChgDir` เช็ก `SPR_META.states.charge` อยู่แล้ว)
   - กระโดด: Sky Drop (ช่วงลอย .28 วิก่อน windup = เฟรม 2–4 · contact = เฟรม 5) · Earthfall (ลอยตลอดช่วง wind-up)
   - พุ่ง: Cat Step · Mirage Step (`ktDash` `st` 'walk' → 'dash' วน 1-2-3-2 แล้วเฟรม 4 ตอนถึง) · ช่วงวิ่งของ Avalanche Rush
   - กลิ้ง: Nekomata Roll (`ktDash` `st` 'hurt' → 'roll')
   - หมุน: Grinding Wheel (4 ด้านตามทิศที่หมุน แทนเฟรมฟัน 8 ทิศ — 3 รอบหมุนตาม DIR8 อยู่แล้ว)
   - ขว้าง / คำราม / หน้ากาก: Kasa Throw (เฟรม 3 = ตอนปล่อยงอบ tP×.6) · Oni Roar · Ashura Mask (`buffAct`: เฟรมค้าง = จุด peak เดิม)
   - ฟันลง: Mountain Cleave · Quake Slash · Final Cleave · Oni Executioner (แทนเฟรมท่าตีทีละช่อง เวลาเท่าเดิม · contact = เฟรม 5 · ท่าชาร์จยังแทนเฟรมก่อน `KT_DRAWF`) + เส้นฟันใน `cat_vfx.js` (KArc) เป็นรูป 'down' สำหรับ 4 สกิลนี้
4. ท่านั่ง: โหมด `pics` ของ sheet_state (แบบ `jaguar25_sit.json` / `wolf25_sit.json`) → `assets/sit/cat25_<8 ทิศ>.webp` + รายการ cat ใน `hero_sit.js` (เลือกตามแอตลาสที่โหลด)
5. เช็ก: make() ทุกสกิลที่เปลี่ยน × 8 ทิศ (ความยาว / windup / event เท่ากับ `?catpose=0`) · `tools/fxlab.py hits cat` (FXSEED + sure hits) · herosweep / lostev / combo / leak

## สร้างแล้ว (2026-11-27)
- **ได้มา:** 8 แผ่นตามกล่อง ① ชาร์จ ② กระโดด ③ พุ่ง ④ กลิ้ง ⑤ หมุน ⑥ ขว้างงอบ ⑦ คำราม ⑧ ฟันลง + 2 แผ่นที่เจ้าของทำเอง (โดนตี 4 มุม · ล้ม KO 4 มุม) · ⑨ หน้ากากไม่ได้ทำ — เจ้าของ 2026-11-26 19:40 'แฟชั่นยังไม่ต้องทำ ไม่ต้องทำหน้ากากตอนอัลติด้วย' · ⑩ ท่านั่งมาทีหลัง (2026-11-27 10:56 'ท่านั่ง')
- **ไฟล์:** ภาพดิบ `assets/heroes/cat/poses25/<ท่า>.webp` · spec `tools/clips/cat25_<charge|jump|dash|roll|spin|throw|roar|chop|hurt|ko>.json` (scale = ขนาดหัวเทียบ idle SE, จุดยึดเท้า / สะโพกตอนลอย, erase = สายฟ้า ดาว วงหมุน และงอบที่บินออกไปในเฟรม 3 ของท่าขว้าง เพราะเกมวาดงอบบินเอง) → `python3 -I tools/sheet_state.py tools/clips/cat25_<ท่า>.json [preview.png]` ลงใน `assets_cat25.js` แล้วรัน headtrack ปิดท้าย
- **ใหม่ใน sheet_state.py:** `"views"` = แถวของแต่ละทิศสร้างจากเฟรมของแผ่น (โดนตี / KO: S กับ SE ใช้ภาพหน้า, E / NE / N ภาพของมุมนั้น) · `"nudge"` = ขยับกล่องแต่ละเฟรม (โดนตีถอยหลังทีละนิดตามทิศ)
- **ผูกท่า `cat_pose.js`** (เปลี่ยนแค่เฟรม ความยาว / windup / event / contact เท่าเดิม · ท่ามุมเดียวใช้เมื่อหันหน้า S SE E SW W · ทิศหลังใช้เฟรมคลิป · `?catpose=0` = เฟรมคลิปล้วน):

| ท่า | สกิล |
|---|---|
| charge | ท่าชาร์จเดิมของ char_cat.js (Mountain Cleave · Sky Drop · Final Cleave · Oni Executioner · Avalanche Rush) — state ใหม่ลำดับเฟรมเดียวกัน ใช้ได้เลย |
| jump | Sky Drop (ลอย .28 วิสุดท้ายก่อน windup แล้วลงท่าลงพื้น) · Earthfall (ลอยตลอดช่วง wind-up) |
| dash | Cat Step · Mirage Step (เงาร่างใช้ท่าเดียวกัน) · ช่วงวิ่งของ Avalanche Rush |
| roll | Nekomata Roll (ทุกทิศ) |
| spin | Grinding Wheel (4 ด้านหมุนตามเข็มนาฬิกา 3 รอบ ทุกทิศ) |
| throw | Kasa Throw (เฟรม 3 = ตอนปล่อยงอบ) |
| roar | Oni Roar · Ashura Mask (ไม่มีหน้ากากบนหน้า) |
| chop | Mountain Cleave · Quake Slash · Final Cleave · Oni Executioner (ต่อจากท่าชาร์จ · contact = เฟรม 5 · เส้นดาบเป็นแบบฟันลง `_ktShape` 'down') · ท้าย Avalanche Rush |
| hurt | ท่าโดนตีทุกครั้ง (แถว hurt เดิม 7 เฟรม) |
| ko | ตอนตายในโหมดเล่น (#deathov ขึ้นและไม่มี action) |

- **ท่านั่ง ⑩ (10:56):** ChatGPT วาดไม่ตรงลำดับที่สั่ง — แผ่นจริง = SE, S, SE ซ้ำ, E / NE, N, NW, W และไม่มีมุมเฉียงหน้าซ้าย (SW) → spec `tools/clips/cat25_sit.json` (โหมด `pics`, names ตามลำดับแผ่น · SW = ภาพที่ 3 พลิกซ้ายขวา ด้วยตัวเลือกใหม่ `"mirror": ["SW"]` — ท่ายืน SW ของเกมก็พลิกจาก SE เหมือนกัน) → `assets/sit/cat25_<8 ทิศ>.webp` · k .41 = ขนาดหัวเทียบ idle (S .415 · SE .40 / .405 · E .405) · cx = ตำแหน่งหัวตอนยืนของทิศเดียวกัน (หัวไม่กระโดดตอนนั่ง / ลุก) · fy = ขอบล่างของขาที่ขัดสมาธิ (หางวางข้าง / หลังต่ำกว่านั้นได้) · `hero_sit.js` รายการ cat เมื่อ `window.CAT25` (`?cat25=0` = รูปนั่งแมวขาวเดิม) · สถานะนั่งพักเป็นของ char_cat.js เอง · เช็กแล้ว: ยืน / นั่ง 8 ทิศในเกม (jpnF1) ขนาดหัวเท่ากัน สถานะนั่งพักขึ้น ไม่มี error · `jaguar25_sit` / `wolf25_sit` ตัดใหม่ได้ไฟล์เดิมทุกไบต์
- **อื่น ๆ:** หน้า HUD `assets/heroes/cat/face25.webp` · `cat_vfx.js` จุดอุ้งมือบนด้ามตอนชาร์จ (`CHG_HILT`) + `leadOf` อ่าน `a._ctT` · ปีกแฟชั่นเดิมยังใส่ได้ (รากปีกย้ายมาที่หลัง ตามจุดหัวใหม่) · หน้ากากตอนอัลติปิด (`MASK25` ใน cat_mask.js — ภูตอสูรไฟยังเล่นด้านหลัง)
- **เช็กแล้ว:** make() 31 สกิล + ตีปกติ × 8 ทิศ เท่ากับ `?catpose=0` ทุกค่า · `tools/fxlab.py hits` ทุกสกิลเท่ากับ `?cat25=0` (FXSEED 7 + sure hits) · ตีปกติ 4.5 วิ + ทุกปุ่มสกิลเวลาเกมเท่ากัน · herosweep / lostev / combo / leak สะอาด · play1 (สร้างแมวใหม่ → jpnT → jpnF1 ฆ่ามอน) · PC + มือถือ 844×390
- **ยังไม่ได้:** ท่าเสริมมุมหลัง (N NE NW) · ไอคอน / ภาพพื้นหลังต้นสกิล / ภาพเอฟเฟกต์วาด (ยังเป็นแมวขาวลุคเก่า)""")
# Nine-Tail Miko 2.5D (owner 2026-11-26 20:24 'ขอพร้อมทำสไปร้2.5d' + his look-5 sheet 'Nine-Tail Miko Reborn'): her FIRST own
# sprite (until now she wears the wolf placeholder assets.js) → no flat 'kitsune' entry; written straight for the 2.5D look
# with every lesson of the wolf / jaguar / rhino / anubis rounds: eyes open in idles, no walking toward the camera, the staff
# cast says no attack / slash words and keeps the air round the orb empty, no glow round the pink orb, no symbols; the nine
# tails keep their number (video models merge / add tails); hands not named (the start frame shows which hand holds the staff).
# 2026-11-26 20:48 her 5 standing views came + 'ขอพร้อมอย่างเดียว รูปที่ส่งไม่ต้องทำไร' → he attaches his own views as the first
# frames (like cat25): she fills 65-67 % of the 1254² picture with ~0.33 body of room above → the buff lifts the staff only
# until the orb is a little above her ear tips, the thrust keeps the elbows a little bent; face / back lines read off the views.
HEROES['kitsune25'] = dict(
  title='จิ้งจอกเก้าหาง 2.5D (มิโกะเก้าหางโฉมใหม่ แบบโมเดล 3D มองจากด้านบน · Nine-Tail Miko Reborn 2.5D)',
  who='the nine-tailed fox shrine maiden in this picture', P='She', p='she', pos='her', weapon='staff',
  face="Keep her face exactly as in the picture: the same big amber-red eyes with the sharp red eyeliner, the same three red "
       "stripe marks on each cheek and the same serious, focused look with her brows drawn slightly together, small mouth "
       "closed.",
  back_face={'NE': "We see her mostly from behind: the back of her head with her long white hair, both fox ears from behind, "
                   "the twisted red rope loop and the red flower with its gold bell and red tassels at the back of her head, "
                   "and her nine tails fanned out over her back like a big open flower; of her face only the edge of her "
                   "cheek on the right shows, as in the picture; her face never turns toward us.",
             'N': "We only see the back of her head with her long white hair, the backs of both fox ears, the twisted red "
                  "rope loop and the red flower with its gold bell and red tassels at the back of her head, and her nine "
                  "tails fanned out over her whole back like a big open flower with only her white socks and geta showing "
                  "below them, as in the picture; her face never turns toward us."},
  keep={d: ("Her big white fox ears with crimson tips, the red flower with its gold bell and red tassels, the twisted red "
            "rope in her hair, the white kimono top and the wide white sleeves with red cherry blossoms, the dark-red sash "
            "with its gold cord knot, big gold bell and gold tassel, the two white paper charms, the short white-and-red "
            "skirt with its pointed front panel, the white socks, the red-strapped black geta, her nine white tails with "
            "crimson tips and the gold staff with its little torii top, pink orb, small red flowers and white paper "
            "streamers stay exactly the same.") for d in ('S', 'SE', 'E')}
       | {d: ("Her big white fox ears with crimson tips, the red flower with its gold bell and red tassels, the twisted red "
              "rope in her hair, her long white hair, her nine white tails with crimson tips, the wide white sleeve with a red "
              "cherry blossom on the arm that holds the staff, the red-strapped black geta and the gold staff with its little "
              "torii top, pink orb, small red flowers and white paper streamers stay exactly the same.") for d in ('NE', 'N')},
  spos={'S': 'beside her', 'SE': 'beside her', 'E': 'a little in front of her', 'NE': 'beside her', 'N': 'beside her'},
  blink=", and her big fox ears twitch once; her eyes stay open for the whole clip",
  vis=" The staff stays visible beside her body and above her tails during the whole move.",
  fmt={'pvis': ('', " The raised staff stays visible beside her head while she holds the pose.")},
  inframe="her whole body, both fox ears, all nine tails and the whole staff stay inside the frame.",
  nofx="No shadow, no flash, no glow, no light around the orb, no sparkles, no particles, no smoke, no flames, no foxfire, "
       "no moonlight, no petals, no light trails, no streaks of colour, no motion lines, no magic effects, no symbols, "
       "no text.",
  look="Keep the exact look of the picture: a stylized 3D game model with soft toon shading and clean dark-brown outlines, "
       "the same colours and the same fur, hair, silk, paper, lacquer, glass and gold textures — not photorealistic and not "
       "a flat drawing. The camera keeps looking down at her from above at the same angle as in the picture.",
  act={
   'idle': "Idle loop of {who}. {facing} She stands gracefully holding her staff upright {spos}, the pink orb at the top, "
           "her other hand relaxed at her side, and breathes slowly: her nine fluffy tails sway slowly in a soft wave one "
           "after another, and her long white hair, the red tassels and the little bells stir a little{blink}. All nine "
           "tails stay attached behind her and keep their number. The last frame matches the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} She walks in place, like on a treadmill, toward the way she is facing: light, "
           "graceful little steps (about two steps per second) in her tall geta, her staff held upright {spos} bobbing a "
           "little with each step, her nine tails bouncing and swaying behind her, her hair and wide sleeves swaying. All "
           "nine tails stay attached behind her and keep their number. She does not move across the frame, she does not "
           "come closer to the camera or move away from it, and the ground does not move. The last frame matches the first "
           "frame so the clip loops.",
   'attack': "Staff cast of {who}. {facing} She takes her staff in both hands, pulls it back beside her shoulder in a short "
             "wind-up, then thrusts it forward toward the way she is facing so the staff points forward and a little up, "
             "the orb farthest forward, like aiming a wand, her elbows still a little bent; she holds that pose for a "
             "moment, then brings the staff back upright {spos}, returns to her starting pose and stands still for the "
             "rest of the clip. The whole move takes about one second. She does not step forward: her feet stay in place "
             "and her tails follow the move.{vis} The staff keeps its full length and shape, and the air around the orb "
             "stays empty and plain green in every frame. Clean outlines in every frame, no motion blur.",
   'buff': "Prayer cast of {who}. {facing} She lifts her staff straight up with the hand that holds it until the pink orb "
           "is a little above the tips of her ears, no higher, the staff still upright, and raises her other hand open in "
           "front of her chest like a prayer, her nine tails spreading a little wider behind her; she holds that pose "
           "still for about one second, then lowers the staff back {spos}, returns to her starting pose and stands still "
           "for the rest of the clip. Her feet stay in place.{pvis} The top of the staff stays inside the frame. Clean "
           "outlines in every frame, no motion blur."},
  # v2 2026-11-27 21:37 (owner 'ดูพร้อมอีกที ทิศทางมันมั่วอีกแล้ว' = her v1 clips turned / walked off like bastet25's v1; no
  # clip was sent): the same lock-first template (build2). Staff side named by the picture side (S / SE left, E just in
  # front of her, NE / N right; the flower sits on the staff's side in every view but E), no direction of travel in the
  # walk, no '3D game model', no 'gracefully', no names of her effects in the ban list (v1 listed foxfire / moonlight /
  # petals), the nine tails stay attached and counted. The v1 fields above stay for future pose prompts (pbuild).
  v2=dict(
    lock={'S': "Static camera, no camera movement. Front view: the nine-tailed fox shrine maiden in this picture faces the "
               "viewer, exactly as in the picture, and she keeps facing the viewer in every frame, on the same spot in the "
               "middle of the frame and at the same size.",
          'SE': "Static camera, no camera movement. Three-quarter front view: the nine-tailed fox shrine maiden in this "
                "picture is angled toward the lower right, exactly as in the picture, and she keeps this same angle in every "
                "frame, on the same spot in the middle of the frame and at the same size.",
          'E': "Static camera, no camera movement. Side view: the nine-tailed fox shrine maiden in this picture faces right in "
               "profile, exactly as in the picture, and she stays in this same side view in every frame, on the same spot in "
               "the middle of the frame and at the same size.",
          'NE': "Static camera, no camera movement. Three-quarter back view: the nine-tailed fox shrine maiden in this picture "
                "faces away from the viewer toward the upper right, exactly as in the picture, and she keeps this same angle "
                "in every frame, on the same spot in the middle of the frame and at the same size; we see mostly her back and "
                "her fanned-out tails, and only the edge of her cheek shows.",
          'N': "Static camera, no camera movement. Back view: the nine-tailed fox shrine maiden in this picture has her back to "
               "the viewer, exactly as in the picture, and her back stays toward the viewer in every frame, on the same spot "
               "in the middle of the frame and at the same size; her face stays hidden."},
    spos={'S': 'at the left side of the picture, beside her', 'SE': 'at the left side of the picture, beside her',
          'E': 'just in front of her chest', 'NE': 'at the right side of the picture, beside her',
          'N': 'at the right side of the picture, beside her'},
    fmt={'blink': ('; her big fox ears twitch once', ''),
         'vis': ('', ' The staff stays visible beside her head, above her tails.'),
         'pvis': ('', ' The raised staff stays visible beside her head.'),
         'thr': {'S': 'straight out in front of her toward the viewer and a little upward',
                 'SE': 'out in front of her toward the lower right and a little upward',
                 'E': 'straight out in front of her toward the right and a little upward',
                 'NE': 'out ahead of her toward the upper right and a little upward',
                 'N': 'straight out ahead of her, away from the viewer and a little upward'},
         'bpos': {'S': 'at the left side of the picture', 'SE': 'at the left side of the picture', 'E': 'in front of her',
                  'NE': 'at the right side of the picture', 'N': 'at the right side of the picture'}},
    act={
     'idle': "Idle loop: she stands still and breathes slowly; her staff stays upright {spos}, the pink orb at the top, and "
             "her other hand rests relaxed at her side. Her nine tails sway slowly in a soft wave, one after another, and her "
             "long white hair, the red tassels and the little bells stir a little{blink}. All nine tails stay attached and "
             "keep their number. The last frame matches the first frame so the clip loops.",
     'walk': "Walk loop on the spot: she walks in place like on a treadmill, with small steps in her tall geta, about two "
             "steps per second. Her body bobs a little with each step but stays on the same spot and keeps the same angle as "
             "in the picture. Her staff bobs a little with each step but stays upright {spos}. Her nine tails, her wide "
             "sleeves and her hair bounce a little; all nine tails stay attached and keep their number. The last frame "
             "matches the first frame so the clip loops.",
     'attack': "Staff thrust: she takes her staff in both hands, draws it back beside her shoulder, then thrusts it {thr}, "
               "the pink orb farthest forward and her elbows still a little bent; she holds that pose for a moment, then "
               "brings the staff back upright {spos}, and she stands still for the rest of the clip. About one second of "
               "motion. Her feet stay planted, and her tails follow the move.{vis} The staff keeps its full length and "
               "shape, and the air around the orb stays plain green. Clean outlines, no motion blur.",
     'buff': "Prayer pose: with the hand that holds it, she lifts her staff straight up {bpos}, still upright, until the "
             "pink orb is a little above the tips of her ears, no higher; at the same time she raises her other hand open in "
             "front of her chest like a prayer, and her nine tails spread a little wider. She holds this pose still for "
             "about one second, then lowers the staff back down {spos}, and she stands still for the rest of the clip. Her feet "
             "stay planted.{pvis} The top of the staff stays inside the frame. Clean outlines, no motion blur."},
    keep={d: ("Keep her face as in the picture: big amber-red eyes with red eyeliner, three red stripes on each cheek, a "
              "serious look, mouth closed; her eyes stay open the whole time. Keep her whole design as in the picture: big "
              "white fox ears with crimson tips, the red flower with its gold bell on the same side as the staff, her long "
              "white hair, the white kimono with wide sleeves and red cherry blossoms, the dark-red sash with its big gold "
              "bell, the short white-and-red skirt, white socks, black geta, her nine white tails with crimson tips and the "
              "gold staff with its torii top and pink orb.") for d in ('S', 'SE')}
         | {'E': "Keep her face as in the picture, seen in profile: her amber-red eye with red eyeliner, the red stripes on "
                 "her cheek, a serious look, mouth closed; her eye stays open the whole time. Keep her whole design as in the "
                 "picture: big white fox ears with crimson tips, the red rope loop and red flower with its gold bell at the "
                 "back of her head, the white kimono with wide sleeves and red cherry blossoms, the "
                 "dark-red sash with its big gold bell, the short white-and-red skirt, white socks, black geta, her nine white "
                 "tails with crimson tips fanned out behind her and the gold staff with its torii top and pink orb.",
            'NE': "Keep her whole design as in the picture: her long white hair, both fox ears from behind with crimson "
                  "tips, the red rope loop and red flower with its gold bell at the back of her head on the same side as the "
                  "staff, her nine white tails with crimson tips fanned out over her back like a big open flower, the wide "
                  "white sleeve with a red cherry blossom, the black geta and the gold staff with its torii top and pink "
                  "orb.",
            'N': "Keep her whole design as in the picture: her long white hair, both fox ears from behind with crimson tips, "
                 "the red rope loop and red flower with its gold bell at the back of her head on the same side as the staff, "
                 "her nine white tails with crimson tips fanned out over her whole back like a big open flower with only her "
                 "white socks and black geta showing below them, and the gold staff with its torii top and pink orb."},
    look="Same rendering as the picture: soft toon shading with rounded volume and clean dark-brown outlines, the same "
         "colours and textures, seen from above at the same camera angle — not photorealistic, not flat.",
    fx="Plain flat green background for the whole clip, no shadow. Nothing glows: no light around the orb, no flash, no "
       "sparkles, no particles, no smoke, no light trails, no motion lines, no magic effects, no text.",
    end="From the first frame to the last she stays on the same spot, at the same size, seen from the same angle as in the "
        "picture."),
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดินย่ำอยู่กับที่ (walk · วนลูป)',
           'attack': 'ยื่นไม้เท้าร่าย (attack · ตีปกติ — เกมเล่นแค่ช่วงง้าง 3 เฟรม → ยื่นสุด → 2 เฟรมหลัง)',
           'buff': 'ชูไม้เท้าอธิษฐาน (buff · สกิลร่ายทุกท่า — เกมปล่อยสกิลที่เฟรมชูสุด)'},
  start='ภาพยืน 2.5D มุม {d} ที่ได้จาก ChatGPT',
  header="""เจ้าของเลือกแบบ 5 'มิโกะเก้าหางโฉมใหม่' 2026-11-26 20:24 ('ขอพร้อมทำสไปร้2.5d' + ชีต `assets/heroes/kitsune/sheet_reborn.webp`) → ภาพใหญ่ = หน้าเลือกตัวแล้ว (`select.webp`, SELV kitsune 2) → 20:48 ส่งภาพยืน 2.5D ครบ 5 มุม + "ขอพร้อมทำอนิเมขั่นขยับ ขอพร้อมอย่างเดียว รูปที่ส่งไม่ต้องทำไร" → พรอมต์ชุดแรก (v1, commit e9e9bf7) → **2026-11-27 21:37 เจ้าของ: "ดูพร้อมอีกที ทิศทางมันมั่วอีกแล้ว"** (อาการเดียวกับคลิปบาสเทตชุดแรก · ไม่ได้ส่งคลิปมา) → ไฟล์นี้ = **ชุดใหม่ v2** โครงเดียวกับ `BASTET25_CLIP_PROMPTS_TH.md` · ไม่ได้ตัดภาพตั้งต้น ไม่ได้เก็บภาพยืนไว้ใน repo (ตามที่เจ้าของสั่ง) · เจ้าของแนบภาพยืนของทิศนั้นเป็นเฟรมแรกเอง · หน้าตา + พรอมต์ภาพยืน: `KITSUNE_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว: แบบ 5' · เป็นสไปรต์ตัวแรกของเธอเอง (ตอนนี้ในเกมยังใส่ร่างหมาป่า `assets.js`) · ไม่มีชุดคลิปลุคแบนของตัวนี้

## ทำไมชุดแรกหมุน (เดาจากตัวพรอมต์ — ยังไม่เห็นคลิป) และ v2 แก้อะไร
- v1 ยาว 2,200–2,665 ตัวอักษร ประโยคกล้องนิ่ง / ไม่หันอยู่ท้ายสุด และเขียนแบบปฏิเสธ (never turns, does not move across …) → โมเดลวิดีโออ่านคำปฏิเสธไม่เก่ง บางแอปตัดท้ายพรอมต์ยาวทิ้ง → **v2 ขึ้นต้นด้วย `Static camera` + มุมของทิศนั้นแบบบอกให้ทำ** (S keeps facing the viewer in every frame · SE / NE keeps this same angle · E stays in this same side view · N her back stays toward the viewer) แล้ว**ย้ำอีกครั้งท้ายพรอมต์** · ทุกกล่อง 1,685–1,994 ตัวอักษร (ไม่เกิน 2,000)
- ท่าเดิน v1 สั่ง 'walks … toward the way she is facing' → อ่านเหมือนให้เดินไปจริง → **v2 = เดินย่ำอยู่กับที่ ตัวอยู่จุดเดิม มุมเดิม ไม่มีคำบอกทิศทางการเดินเลย**
- ตัดคำ '3D game model' (โมเดลวิดีโอชอบทำเป็นคลิปหมุนโชว์รอบตัว) และ 'gracefully' (ชวนหมุนตัวแบบเต้น) · ตัดชื่อเอฟเฟกต์ออกจากประโยคห้าม (ไฟจิ้งจอก แสงจันทร์ กลีบดอกไม้ — เอ่ยชื่อแล้วโมเดลอาจวาดออกมา) เหลือ 'Nothing glows: no light around the orb …'
- บอกตำแหน่งไม้เท้าเป็นฝั่งของภาพ: S / SE **ซ้ายของภาพ** · E หน้าอก (ตัวหันขวา) · NE / N **ขวาของภาพ** + ดอกไม้แดง 'อยู่ฝั่งเดียวกับไม้เท้า' (ทุกมุมยกเว้น E ที่อยู่ท้ายทอย) → ถ้าตัวกลับด้าน ไม้เท้าจะผิดฝั่ง โมเดลยึดทิศเดิมง่ายขึ้น
- ที่คงไว้จาก v1: ชูไม้เท้าแค่ลูกแก้วเลยปลายหูนิดเดียว · ยื่นไม้เท้าไม่ก้าว ศอกงอนิด อากาศรอบลูกแก้วเขียวเปล่า · หาง 9 หางติดอยู่และจำนวนเท่าเดิม · มุมหน้าลืมตาตลอด

## วิธีใช้ (สำคัญ)
- **แนบภาพให้ตรงกล่อง**: S = หน้าตรง มองกล้อง (ไม้เท้าซ้ายของภาพ) · SE = ตัวเอียงไปทางขวาล่าง ตาเหลือบไปทางขวา (ไม้เท้าซ้ายของภาพ — คล้าย S มาก ดูดีๆ) · E = ข้าง หันขวา (ไม้เท้าตั้งหน้าตัว) · NE = เฉียงหลัง หางบานเหมือนดอกไม้ เห็นขอบแก้มนิดเดียว (ไม้เท้าขวาของภาพ) · N = หลังตรง หางคลุมทั้งหลัง (ไม้เท้าขวาของภาพ) — แนบผิดมุม = โมเดลหมุนตัวไปหามุมที่พรอมต์บอก
- คลิปละ **5 วิ** (ยาวกว่านี้ยิ่งเพี้ยน)
- ถ้าแอปมีช่อง **เฟรมสุดท้าย / end frame**: ใส่ภาพยืนรูปเดียวกันอีกช่อง → คลิปต้องจบท่าเดิม มุมเดิม (กันหมุน + วนลูปเนียน) ใช้ได้ทั้ง 4 ท่า · ถ้าท่าเดินออกมาขยับน้อยไป ลองแบบไม่ใส่
- ถ้าแอปมีปุ่ม **กล้องนิ่ง / fixed camera / static camera**: เปิด
- **ลองทิศ S ก่อน** (ยืน + เดิน) ถ้าโอเคค่อยทำที่เหลือ · ถ้ายังหมุน: ส่งคลิปที่เพี้ยนมา 1 ตัว
- ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ยื่น → ชู

## ภาพยืน 2.5D ที่เป็นเฟรมแรก (มาแล้ว 20:48)
- 1254² พื้นเขียว ตัวสูง 65–67 % ของภาพ (ปลายหูถึงพื้นเกี๊ยะ ~815–845 px) ทุกมุมหันขวา ไม่มีสีเขียวบนตัว · ไม้เท้าตั้งตรงสูงเท่าตัว (ยอดเสมอปลายหู) · ที่ว่างเหนือหัว 262–297 px = 0.31–0.36 เท่าตัว (หมาป่า 2.5D .84 · แมว 2.5D ~.5) · ซ้าย / ขวา 298–354 px · ใต้เท้า 141–152 px → ท่าชูไม้เท้าเขียนให้ชูแค่ **ลูกแก้วเลยปลายหูนิดเดียว** (ชูสุดแขนแล้วยอดไม้เท้าหลุดขอบบน) · ท่ายื่นไม้เท้า: ไม่ก้าว ข้อศอกงอนิด (มุมข้าง ไม้เท้าอยู่หน้าตัว ที่ว่างข้างหน้า ~350 px) · ถ้าคลิปไหนยังหลุดขอบภาพ: ย่อภาพก่อนทำคลิป (`python3 -I tools/dir8cut.py startv <โฟลเดอร์> <ทิศ>=<ภาพ> size=1024 feet=.88 ht=460 clean=0` ทีละมุม)
- ตามที่วาด: **S** ไม้เท้าซ้ายของภาพ (มือขวาของเธอ) ลูกแก้วสูงระดับหน้า มืออีกข้างห้อยข้างตัว ดอกไม้แดง + กระดิ่งซ้ายของภาพ หาง 9 หางแผ่สองข้าง หน้าจริงจัง คิ้วขมวดนิด · **SE** แบบเดียวกัน ตัวหันขวาล่าง · **E** ไม้เท้าตั้งหน้าตัว (ขวาของภาพ) มือข้างไกลถือระดับอก แขนข้างใกล้ห้อยข้างตัว หางแผ่หลังตัว (ซ้ายของภาพ) ห่วงเชือกแดง + ดอกไม้ท้ายทอย · **NE** ไม้เท้าขวาของภาพ หางแผ่คลุมหลังเหมือนดอกไม้บาน เห็นขอบแก้มนิดเดียวทางขวา ห่วงเชือก + ดอกไม้ท้ายทอยขวา · **N** ไม้เท้าขวาของภาพ หางคลุมหลังทั้งหมด โผล่แค่ถุงเท้า + เกี๊ยะ ห่วงเชือก + ดอกไม้ท้ายทอยขวา ไม่เห็นหน้า
- ตรวจซ้ำ 2026-11-27 จากไฟล์ที่อัปโหลด: ทั้ง 5 ภาพหันตรงตามชื่อมุม (SE หันขวาล่าง · E หันขวา · NE หันหลังไปทางขวาบน) → ทิศในพรอมต์ตรงกับภาพ ปัญหาอยู่ที่ตัวพรอมต์ v1

## โครงพรอมต์ v2 (ทุกกล่อง · `build2()` ใน `tools/clip_prompts.py`)
1. `Static camera, no camera movement.` + มุมของทิศนั้นแบบบอกให้ทำ + 'on the same spot in the middle of the frame and at the same size' · NE 'we see mostly her back and her fanned-out tails, and only the edge of her cheek shows' · N 'her face stays hidden'
2. ท่า: ยืน (หายใจ หางโบกเป็นคลื่นทีละหาง หูกระดิกครั้งเดียวในมุมหน้า) · เดินย่ำอยู่กับที่ (treadmill, เกี๊ยะ ~2 ก้าว/วิ ตัวอยู่จุดเดิมมุมเดิม ไม้เท้าตั้งฝั่งเดิม) · ยื่นไม้เท้า (สองมือ ง้างข้างไหล่ → ยื่นไปทางที่หัน ลูกแก้วหน้าสุด ศอกงอนิด → ค้างนิด → ไม้เท้ากลับตั้งฝั่งเดิม ยืนนิ่ง · ไม่ก้าว · มุมหลังไม้เท้าโผล่ข้างหัวเหนือหาง) · ชูไม้เท้า (ยกตรงฝั่งเดิมจนลูกแก้วเลยปลายหูนิดเดียว ไม่สูงกว่านั้น อีกมือแบหน้าอกแบบอธิษฐาน หางกางขึ้นนิด ค้าง ~1 วิ)
3. หน้า (มุมหน้า: ตาเปิดตลอด) + ดีไซน์ย่อ (หู ดอกไม้แดงฝั่งไม้เท้า ผม กิโมโน ผ้าคาด กระดิ่ง กระโปรง ถุงเท้า เกี๊ยะ หาง 9 หาง ไม้เท้า)
4. ลุค: `Same rendering as the picture: soft toon shading with rounded volume and clean dark-brown outlines … not photorealistic, not flat`
5. พื้นเขียวเรียบ ไม่มีเงา · 'Nothing glows': ห้ามแสงรอบลูกแก้ว แฟลช ประกาย อนุภาค ควัน เส้นแสง เส้นความเร็ว เวทมนตร์ ตัวหนังสือ (เอฟเฟกต์ใส่ในเกม: `kitsune_vfx.js`)
6. ย้ำท้าย: `From the first frame to the last she stays on the same spot, at the same size, seen from the same angle as in the picture.`
- คำที่เลิกใช้: turn / never turns · toward the way she is facing · does not move across / come closer / move away · 3D game model · gracefully · ชื่อเอฟเฟกต์ (foxfire / moonlight / petals / flames) · ไม่ระบุมือซ้าย / ขวา (ภาพบอกเอง)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- ตัดด้วย `tools/cliphero.py` + แผนใหม่ `tools/clips/kitsune25_plan.json` (ดู `wolf25_plan.json` / `jaguar25_plan.json`: frames ช่วงลืมตา, เลี่ยงเฟรมที่โมเดลแอบใส่แสง / รอยวง, perDir, scaleFix, breath)
- **ไฟล์ใหม่ `assets_kitsune.js`** (prefix ใหม่ เช่น KIT) สลับใน index.html แบบ BST_ART เฉพาะ `?char=kitsune` + รายการ document.write + ตาราง MB หน้าโหลด · **ห้ามเขียนทับ `assets.js`** (หมาป่าเก่า + ร่างชั่วคราวของสิงโต จระเข้ อีกา อนูบิส)
- **เวลาเฟรมต้องเท่า `assets.js` ทุกทิศ** (เธอถูก bench กับเวลานี้) → เช็ก `python3 tools/fxlab.py hits kitsune` ก่อน / หลัง (FXSEED + o.sure):
  - attack 12 เฟรม 900 ms · S [80,50,90,50,50,50,70,200,50,50,50,110] contact 6 (370 ms) · SE [50,50,190,70,90,50,50,50,50,50,90,110] contact 4 (360) · E [80,50,50,100,50,120,60,120,50,50,50,120] contact 6 (450) · N [110,120,50,50,70,50,120,70,50,50,50,110] contact 6 (450) · NE: atlas เดิมเล่นแถว E (atkRemap NE→E) → คลิป NE ใช้เวลา + contact ของ E แล้วตั้ง atkRemap {} · เฟรม contact = ไม้เท้ายื่นสุด ลูกแก้วอยู่หน้าสุด
  - buff 12 เฟรม 1.4 วิ peak 7 · S [170,50,50,230,50,110,390,50,50,50,50,150] (1,050 ms) · E [70,50,50,50,50,70,170,580,50,50,50,160] (510) · NE [80,60,50,50,50,50,120,160,480,60,60,180] (460) · N [130,50,50,50,50,110,260,450,60,50,50,90] (700) · SE 6 เฟรม [220×6] peak 3 (660) → เฟรม peak = ชูไม้เท้าสุด
  - walk 8 × 100 ms (E สลับ 110 / 90) · idle 12 เฟรม 2.4 วิ · hurt 7 เฟรม 550 ms
- ใครใช้เฟรมไหน (`char_kitsune.js`): `kStaff` = ตีปกติเท่านั้น → attack ตั้งแต่ contact−3 ถึง contact+2 · **ตอนนี้ KIV (`kitsune_vfx.js` v3) สลับตีปกติไปเล่นคลิป buff** (เพราะท่าตีของร่างหมาป่าคือฟันขวาน) → atlas ใหม่มีท่ายื่นไม้เท้าแล้ว ให้ปิดการสลับเฉพาะ atlas ของเธอ (แบบ OWN ใน `bastet_vfx.js`) · `kCast` → buffAct = สกิลทุกท่า → buff ถึง peak = ปล่อยสกิล
- **socket:** `kitsune_vfx.js` tip() / KIV.staffStart / KIV.from อ่าน `player.socket.w` → ไฟจิ้งจอกออกจากหัวไม้เท้า → ทุกเฟรมต้องมี socket = ลูกแก้วชมพู (cliphero orbAll: ตัวจับลูกแก้วหาสีฟ้าเป็นค่าเริ่ม ต้องตั้ง orbMask ให้จับสีชมพู หรือ orbFix อ่านด้วยตา) + liveSocket ขยายตาม CHAR_SCALE (แบบ bastet_vfx.js)
- **ขนาด:** CHAR_SCALE.kitsune ตอนนี้ 1 (ร่างหมาป่า) → วัดใหม่ให้ยืนสูงเท่ามาตรฐาน · HERO_SIZE.kitsune .869 ตั้งตอนเป็นร่างหมาป่า → ถามเจ้าของ (เครื่องปรับขนาด) ว่าเด็กชิบิหาง 9 หางควรสูงเท่าไร
- **ขนาดในคลิป:** ภาพยืนตัวสูง ~66 % ของภาพ → คลิป 544² ตัวสูง ~360 px (ชัดกว่าคลิปรุ่นก่อน ~280) · คลิปชูไม้เท้า ยอดไม้เท้าอาจชิดขอบบน → ดูก่อนตัด (`topFade` ถ้าโดนขอบ)
- **หน้า HUD:** ภาพยืนไม่ได้เก็บใน repo (เจ้าของสั่ง) → ตัดหัวจากเฟรมแรกของคลิปยืน S เป็น `assets/heroes/kitsune/face25.webp` + window.HUD_FACE ใน installKitsune
- `kitsune_art.js` 'tails' (พัดหางครีมปลายชมพู) → ย้อมเป็นขาวปลายแดงเข้มให้เข้ากับหางจริง
- ยังเป็นลุคเก่า: ไอคอน 56, พื้นหลังผังสกิล 032–035, ภาพหน้าโหลด ld1 ld2 ld7 ld8 · ยังไม่มี: ท่านั่ง, ท่าพิเศษ (แบบจากัวร์ / หมาป่า)""")

# Bastet 2.5D = Daughter of Ra (owner 2026-11-26 20:57 picked design 4 of BASTET_LOOK_PROMPTS_TH.md + 'ขอพร้อมเป็น2.5d';
# 21:42 his 5 standing views in the 2.5D look + 'ขอพร้อมทำอนิเมชั่นหน่อยรูปที่ส่งให้ยังไม่ต้องเอาไปทำไร' = prompts only, his
# views are the first frames, not stored in the repo). A complete entry: the flat 'bastet' entry describes her old look
# (braids, veil, dark-blue book). Re-read against his views: book on her left palm (S / SE picture-right at shoulder height,
# E in front of her at chin height on the far hand, NE / N picture-left), the other hand relaxed at her side, the cobra
# peeks out at the right of the disc in NE, only the edge of her right cheek in NE. Lessons kept: 2.5D look, eyes open,
# no walking toward the camera, no attack / claw-slash words, plain green air round the hand, no rings / halos (the first
# Bastet clips baked blue streaks, a flash, a cyan ring and a gold halo), the book flame small and solid, the sun disc never
# shining, the sheet's curse eye / ankhs / locusts / mummies / soul wisps never drawn. Cast: a chibi arm cannot lift the book
# above the disc, so the book floats up off her palm to the disc's height, beside it.
# v2 2026-11-27 12:47 (owner 'ลองดูพร้อมอีกทีได้ไหม เจนออกมาแช้วทิศทางมั่วเดินหมุนมั่วซั่วเลย' = the v1 clips turned and walked off
# in random directions; no clip was sent): the entry now has a 'v2' dict and build() hands it to build2() = a compact prompt
# that starts with 'Static camera' + the view kept in every frame (said positively, no 'turn' / 'never turns'), then the
# motion, a short face / design line, the look WITHOUT the words '3D game model' (turntable videos), the effects, and the
# lock again at the end; the walk has no direction of travel (no 'toward the way she is facing', no book 'moving along with
# her'), no 'gracefully' / 'looking up at the book', the book's side of the picture is named (S / SE right, E in front at
# chin height, NE / N left). v1 = commit 76ca6af.
HEROES['bastet25'] = dict(
  title='บาสเทต 2.5D (ธิดาแห่งรา แบบโมเดล 3D มองจากด้านบน · Daughter of Ra 2.5D)',
  who='the little white cat priestess in this picture', P='She', p='she', pos='her', weapon='book',
  # v2 (owner 2026-11-27 12:47, the v1 clips 'ทิศทางมั่ว เดินหมุนมั่วซั่ว'): build2() = lock first, motion, short design line,
  # look without the words '3D model', effects, lock again. No 'turn' / 'never turns', no direction of travel in the walk.
  v2=dict(
    lock={'S': "Static camera, no camera movement. Front view: the little white cat priestess in this picture faces the "
               "viewer, exactly as in the picture, and she keeps facing the viewer in every frame, on the same spot in the "
               "middle of the frame and at the same size.",
          'SE': "Static camera, no camera movement. Three-quarter front view: the little white cat priestess in this picture "
                "is angled toward the lower right, exactly as in the picture, and she keeps this same angle in every frame, "
                "on the same spot in the middle of the frame and at the same size.",
          'E': "Static camera, no camera movement. Side view: the little white cat priestess in this picture faces right in "
               "profile, exactly as in the picture, and she stays in this same side view in every frame, on the same spot "
               "in the middle of the frame and at the same size.",
          'NE': "Static camera, no camera movement. Three-quarter back view: the little white cat priestess in this picture "
                "faces away from the viewer toward the upper right, exactly as in the picture, and she keeps this same angle "
                "in every frame, on the same spot in the middle of the frame and at the same size; we see mostly her back, "
                "and her face stays hidden.",
          'N': "Static camera, no camera movement. Back view: the little white cat priestess in this picture has her back to "
               "the viewer, exactly as in the picture, and her back stays toward the viewer in every frame, on the same spot "
               "in the middle of the frame and at the same size; her face stays hidden."},
    spos={'S': 'at the right side of the picture, just above her raised open palm at shoulder height',
          'SE': 'at the right side of the picture, just above her raised open palm at shoulder height',
          'E': 'in front of her at chin height, just above her open palm',
          'NE': 'at the left side of the picture, just above her raised open palm beside her head',
          'N': 'at the left side of the picture, just above her raised open palm beside her shoulder'},
    fmt={'blink': ('; her ears twitch once', ''),
         'vis': ('', ' Her pushing hand stays visible beside her head.'),
         'thr': {'S': 'straight out in front of her toward the viewer and a little upward',
                 'SE': 'out in front of her toward the lower right and a little upward',
                 'E': 'straight out in front of her toward the right at chest height, just below the floating book',
                 'NE': 'out ahead of her toward the upper right and a little upward',
                 'N': 'straight out ahead of her, away from the viewer and a little upward'},
         'bup': {'S': 'up beside her head', 'SE': 'up beside her head', 'E': 'up in front of her face',
                 'NE': 'up beside her head', 'N': 'up beside her head'},
         'bhov': {'S': 'beside the disc, never in front of her face', 'SE': 'beside the disc, never in front of her face',
                  'E': 'just ahead of her head, never covering her face', 'NE': 'beside her head, fully in view',
                  'N': 'beside her head, fully in view'},
         'oth': {'S': 'beside her head on the other side, palm forward', 'SE': 'beside her head on the other side, palm forward',
                 'E': 'beside her shoulder, palm forward', 'NE': 'beside her head on the other side',
                 'N': 'beside her head on the other side'}},
    act={
     'idle': "Idle loop: she stands still and breathes slowly. The small open gold book floats {spos}; it bobs gently and "
             "its little blue flame flickers. Her other hand rests relaxed at her side. Her hair locks, the long sash ends and "
             "her tail sway a little{blink}. The last frame matches the first frame so the clip loops.",
     'walk': "Walk loop on the spot: she walks in place like on a treadmill, with light, small steps, about two steps per "
             "second. Her body bobs a little with each step but stays on the same spot and keeps the same angle as in the "
             "picture. The book keeps floating {spos}. Her hair locks, the long sash ends and her tail bounce a little. The "
             "last frame matches the first frame so the clip loops.",
     'attack': "Palm push: she draws her free hand back beside her shoulder, then pushes it {thr}, palm open and fingers "
               "spread like a cat's paw, holds that pose for a moment, then lowers her hand and stands still for the rest "
               "of the clip. About one second of motion. Her feet stay planted, the book keeps floating {spos}, and her "
               "pushing hand never touches the book.{vis} The air around her hand stays plain green. Clean outlines, no "
               "motion blur.",
     'buff': "Spell pose: she lifts the hand under the book {bup}, and the book rises with it to the height of the sun disc, "
             "{bhov}; at the same time she opens her other hand {oth}. She holds this pose still for about one second, then "
             "lowers both hands, the book settles back {spos}, and she stands still for the rest of the clip. Her feet stay "
             "planted. The book, its little flame and the sun disc stay inside the frame. Clean outlines, no motion blur."},
    keep={d: ("Keep her face as in the picture: big golden-amber eyes with bold black winged eyeliner, two short red stripes "
              "on each cheek, a small pink nose and a calm little cat smile, mouth closed; her eyes stay open the whole time. "
              "Keep her whole design as in the picture: the gold sun disc with the small gold cobra on her head, big white "
              "cat ears with golden tips, white hair locks with gold beads, the gold winged collar, the white pleated dress, "
              "the scarlet sash with the gold sistrum, her white tail with its golden tip and the small gold book.")
          for d in ('S', 'SE')}
         | {'E': "Keep her face as in the picture, seen in profile: her big golden-amber eye with bold black winged eyeliner, "
                 "the short red stripes on her cheek, her small pink nose and her calm little cat smile, mouth closed; her eye "
                 "stays open the whole time. Keep her whole design as in the picture: the gold sun disc with the small gold "
                 "cobra on her head, big white cat ears with golden tips, white hair locks with gold beads, the gold winged "
                 "collar, the white pleated dress, the scarlet sash with the gold sistrum, her white tail with its golden tip "
                 "and the small gold book.",
            'NE': "Keep her whole design as in the picture: the back of the gold sun disc with the small gold cobra peeking "
                  "out at its side, big white cat ears with golden tips, the long curtain of white hair locks with gold "
                  "beads, the scarlet sash with its round gold clasp at the back, her white tail with its golden tip and the "
                  "small gold book.",
            'N': "Keep her whole design as in the picture: the back of the gold sun disc, big white cat ears with golden tips, "
                 "the long curtain of white hair locks with gold beads, the scarlet sash with its round gold clasp at the "
                 "back, her white tail with its golden tip and the small gold book."},
    look="Same rendering as the picture: soft toon shading with rounded volume and clean dark-brown outlines, the same "
         "colours and textures, seen from above at the same camera angle — not photorealistic, not flat.",
    fx="Plain flat green background for the whole clip, no shadow. Only the little blue flame on the book flickers; no "
       "flash, no rings or halos, no sparkles, no particles, no smoke, no light trails, no motion lines, no magic effects, "
       "no text.",
    end="From the first frame to the last she stays on the same spot, at the same size, seen from the same angle as in the "
        "picture."),
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดินย่ำอยู่กับที่ (walk · วนลูป)',
           'attack': 'ผลักฝ่ามือ (attack · ตีปกติ = ปาหน้ากระดาษคำสาป + สกิลที่ใช้ท่าตี — เฟรมยื่นสุด = ปล่อย)',
           'buff': 'ชูคัมภีร์ร่าย (buff · คำสาป / เรียกผู้รับใช้ / บัฟ / อัลติ — เกมค้างเฟรมชูสุดตอนร่ายนาน)'},
  start='ภาพยืน 2.5D มุม {d} ที่ได้จาก ChatGPT',
  header="""เจ้าของเลือกแบบ 4 'ธิดาแห่งรา' 2026-11-26 20:57 (ชีต `assets/heroes/bastet/sheet_daughter_of_ra.webp` + 'ขอพร้อมเป็น2.5d') → ภาพใหญ่ = หน้าเลือกตัวแล้ว (`select.webp`, SELV bastet 2) → 21:42 ส่งภาพยืน 2.5D ครบ 5 มุม + "ขอพร้อมทำอนิเมชั่นหน่อยรูปที่ส่งให้ยังไม่ค้องเอาไปทำไร" → พรอมต์ชุดแรก (v1, commit 76ca6af) → **2026-11-27 12:47 เจ้าของ: "ลองดูพร้อมอีกทีได้ไหม เจนออกมาแช้วทิศทางมั่วเดินหมุนมั่วซั่วเลย"** (ไม่ได้ส่งคลิปมา) → ไฟล์นี้ = **ชุดใหม่ v2** · ไม่ได้ตัดภาพตั้งต้น ไม่ได้เก็บภาพยืนไว้ใน repo (ตามที่เจ้าของสั่ง) · เจ้าของแนบภาพยืนของทิศนั้นเป็นเฟรมแรกเอง · หน้าตา + พรอมต์ภาพยืน: `BASTET_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว: แบบ 4' · **ห้ามใช้ `BASTET_CLIP_PROMPTS_TH.md` (ชุดแบน ลุคเก่า) กับภาพ 2.5D**

## ทำไมชุดแรกหมุน (เดาจากตัวพรอมต์ — ยังไม่เห็นคลิป) และ v2 แก้อะไร
- v1 ยาว ~2,500 ตัวอักษร ประโยค 'กล้องนิ่ง / ไม่หัน' อยู่ท้ายสุด และเขียนแบบปฏิเสธ (never turns, does not move across …) → โมเดลวิดีโออ่านคำปฏิเสธไม่เก่ง บางแอปตัดท้ายพรอมต์ยาวทิ้ง → **v2 ขึ้นต้นด้วย `Static camera` + มุมของทิศนั้นแบบบอกให้ทำ** (S keeps facing the viewer in every frame · SE / NE keeps this same angle · E stays in this same side view · N her back stays toward the viewer) แล้ว**ย้ำอีกครั้งท้ายพรอมต์** · ยาว ~1,500–2,000 ตัวอักษร (ทุกกล่องไม่เกิน 2,000)
- ท่าเดิน v1 สั่ง 'walks … toward the way she is facing' + คัมภีร์ 'moving along with her' → อ่านเหมือนให้เดินไปจริง → **v2 = เดินย่ำอยู่กับที่ ตัวอยู่จุดเดิม มุมเดิม ไม่มีคำบอกทิศทางการเดินเลย**
- คำว่า '3D game model' โมเดลวิดีโอชอบทำเป็นคลิปหมุนโชว์รอบตัว (turntable) → v2 เขียนแค่ 'same rendering as the picture: soft toon shading with rounded volume and clean dark-brown outlines'
- 'gracefully' / 'looking up at the book' ชวนหมุนตัวแบบเต้น / หันหัวตามคัมภีร์ → ตัดออก · รายชื่อของในชีตท่าร่าย (ตั๊กแตน มัมมี่ ดวงวิญญาณ ตาคำสาป) ตัดออกจากประโยคห้าม (เอ่ยชื่อแล้วโมเดลอาจวาดออกมา)
- บอกตำแหน่งคัมภีร์เป็นฝั่งของภาพ (S / SE ขวาของภาพ · E หน้าตัวระดับคาง · NE / N ซ้ายของภาพ) → ถ้าตัวกลับด้าน คัมภีร์จะผิดฝั่ง โมเดลยึดทิศเดิมง่ายขึ้น

## วิธีใช้ (สำคัญ)
- **แนบภาพให้ตรงกล่อง**: S = หน้าตรง (คัมภีร์ขวาของภาพ) · SE = เฉียงหน้าหันขวาล่าง (คัมภีร์ขวาของภาพ) · E = ด้านข้างหันขวา (คัมภีร์ลอยหน้าหน้า) · NE = เฉียงหลัง (คัมภีร์ซ้ายของภาพ) · N = หลัง (คัมภีร์ซ้ายของภาพ) — แนบผิดมุม = โมเดลหมุนตัวไปหามุมที่พรอมต์บอก
- คลิปละ **5 วิ** (ยาวกว่านี้ยิ่งเพี้ยน)
- ถ้าแอปมีช่อง **เฟรมสุดท้าย / end frame**: ใส่ภาพยืนรูปเดียวกันอีกช่อง → คลิปต้องจบท่าเดิม มุมเดิม (กันหมุน + วนลูปเนียน) ใช้ได้ทั้ง 4 ท่า · ถ้าท่าเดินออกมาขยับน้อยไป ลองแบบไม่ใส่
- ถ้าแอปมีปุ่ม **กล้องนิ่ง / fixed camera / static camera**: เปิด
- **ลองทิศ S ก่อน** (ยืน + เดิน) ถ้าโอเคค่อยทำที่เหลือ · ถ้ายังหมุน: ส่งคลิปที่เพี้ยนมา 1 ตัว
- ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ผลัก → ชู

## ภาพยืน 2.5D ที่เป็นเฟรมแรก (มาแล้ว 21:42)
- 1254² พื้นเขียว ตัวสูง 58–63 % ของภาพ (ปลายจานสุริยะถึงพื้นรองเท้า ~730–795 px) ทุกมุมหันขวา ไม่มีสีเขียวบนตัว · ที่ว่างเหนือหัว 326–374 px = 0.41–0.51 เท่าตัว · ซ้าย 336–397 · ขวา 341–444 · ใต้เท้า 135–184 px → ท่าร่าย: ให้คัมภีร์ **ลอยขึ้นจากฝ่ามือถึงระดับจานสุริยะ อยู่ข้างจาน** (แขนชิบิสั้น ยกตรงสุดแขนมือยังแค่ระดับหู — เขียนว่า 'สูงกว่าจาน' โมเดลจะยืดแขน) · ท่าตี: ไม่ก้าว มือไม่โดนคัมภีร์ · ถ้าคลิปไหนหลุดขอบภาพ: ย่อภาพก่อนทำคลิป (`python3 -I tools/dir8cut.py startv <โฟลเดอร์> <ทิศ>=<ภาพ> size=1024 feet=.88 ht=460 clean=0` ทีละมุม)
- ตามที่วาด: **S** คัมภีร์ขวาของภาพบนฝ่ามือซ้ายระดับไหล่ มือขวาพักที่สะโพกข้างหาง (ซ้ายของภาพ) หางม้วนขึ้นซ้ายของภาพ มองกล้อง ยิ้มมั่นใจ มีเงาจางใต้เท้า · **SE** แบบเดียวกัน ตัวหันขวาล่าง ตาเหลือบมองคัมภีร์ · **E** คัมภีร์ลอยหน้าตัวระดับคางบนมือข้างไกล มองคัมภีร์ แขนข้างใกล้ห้อยข้างตัว ซิสตรัมห้อยหน้า ผม หาง ชายผ้าอยู่หลังตัว (ซ้ายของภาพ) · **NE** คัมภีร์ซ้ายของภาพระดับหัว เห็นเต็ม งูเห่าโผล่ขวาของจาน เห็นขอบแก้มขวามีขีดแดงนิดเดียว มือขวาห้อยขวาของภาพข้างหาง · **N** คัมภีร์ซ้ายของภาพ จานจากด้านหลัง ม่านผมยาวถึงเหนือผ้าคาดเอว ปลายลูกปัดทอง หัวเข็มขัดทองกลม + แผ่นแดงปลายแหลมทองด้านหลัง ชายผ้ายาวซ้ายของภาพ หางม้วนขวาของภาพ ไม่เห็นหน้า

## โครงพรอมต์ v2 (ทุกกล่อง · `build2()` ใน `tools/clip_prompts.py`)
1. `Static camera, no camera movement.` + มุมของทิศนั้นแบบบอกให้ทำ + 'on the same spot in the middle of the frame and at the same size' · มุมหลัง 'her face stays hidden'
2. ท่า: ยืน (หายใจ คัมภีร์ลอยขึ้นลงเบาๆ) · เดินย่ำอยู่กับที่ (treadmill, ~2 ก้าว/วิ ตัวอยู่จุดเดิมมุมเดิม) · ผลักฝ่ามือ (ง้าง → ผลักกางนิ้วแบบอุ้งเท้าแมว → ค้างนิด → ลดมือ ยืนนิ่ง · E ผลักระดับอกใต้คัมภีร์ · ไม่ก้าว มือไม่โดนคัมภีร์ · มุมหลังมือที่ผลักโผล่ข้างหัว) · ชูคัมภีร์ (ยกมือข้างหัว คัมภีร์ลอยขึ้นถึงระดับจานสุริยะ ข้างจาน ไม่บังหน้า อีกมือแบ ค้าง ~1 วิ)
3. หน้า (มุมหน้า: ตาเปิดตลอด) + ดีไซน์ย่อ (จาน งูเห่า หู ผม ปลอกคอ ชุด ผ้าคาด ซิสตรัม หาง คัมภีร์)
4. ลุค: `Same rendering as the picture: soft toon shading with rounded volume and clean dark-brown outlines … not photorealistic, not flat`
5. พื้นเขียวเรียบ ไม่มีเงา · ไฟคัมภีร์เล็ก ไหวเบาๆ · ห้ามแฟลช / วงแหวน / รัศมี / ประกาย / อนุภาค / ควัน / เส้นแสง / เส้นความเร็ว / เวทมนตร์ / ตัวหนังสือ
6. ย้ำท้าย: `From the first frame to the last she stays on the same spot, at the same size, seen from the same angle as in the picture.`
- คำที่เลิกใช้: turn / never turns · toward the way she is facing · moving along with her · does not move across / come closer / move away · 3D game model · gracefully · looking up at the book · ชื่อเอฟเฟกต์ในชีต · ไม่ระบุมือซ้าย / ขวา (ภาพบอกเอง)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- `tools/clips/bastet25_plan.json` จาก `bastet_plan.json` (เวลาเฟรม / contact / peak เดิมทุกทิศ = ของร่างหมาป่าที่เธอถูก bench ไว้ · atkRemap {}) → **ไฟล์ใหม่ `assets_bastet25.js`** (prefix BST เดิม — โหลดทีละไฟล์) + สวิตช์ `window.BST25` / `?bst25=0` (แบบ JG25 / WLF25) · ตาราง MB หน้าโหลด · เช็ก `python3 tools/fxlab.py hits bastet` ก่อน / หลัง (FXSEED + o.sure)
  - attack 12 เฟรม 900 ms · S [80,50,90,50,50,50,70,200,50,50,50,110] contact 6 (370 ms) · SE [50,50,190,70,90,50,50,50,50,50,90,110] contact 4 (360) · E และ NE [80,50,50,100,50,120,60,120,50,50,50,120] contact 6 (450) · N [110,120,50,50,70,50,120,70,50,50,50,110] contact 6 (450) · เฟรม contact = มือยื่นสุด
  - buff 12 เฟรม 1.4 วิ peak 7 · S [170,50,50,230,50,110,390,50,50,50,50,150] (1,050 ms) · E [70,50,50,50,50,70,170,580,50,50,50,160] (510) · NE [80,60,50,50,50,50,120,160,480,60,60,180] (460) · N [130,50,50,50,50,110,260,450,60,50,50,90] (700) · SE 6 เฟรม [220×6] peak 3 (660) · เฟรม peak = คัมภีร์ลอยสูงสุดระดับจาน
  - walk 8 เฟรมตามจังหวะคลิป (ชุดแรก S 125 · SE 146 · E 151 · NE 156 · N 130 ms) · idle 12 เฟรม · hurt 7 × 70 ms
- **socket:** ไฟบนคัมภีร์ทุกท่า (orbAll) — ไฟใหม่สีฟ้าอมเขียว R ต่ำ (ในภาพยืน: B ≥ 200, R < 140 · ชุดแรก R 80–140 → orbMask มี 'r':70) → วัด orbMask ใหม่ ไม่งั้นจับไม่เจอ · ท่าตีตั้งแต่ง้างจนค้าง = ฝ่ามือ (orbFix อ่านด้วยตา) · `bastet_vfx.js` OWN = ใช้คลิปตีของเธอเอง (ไม่สลับเป็นคลิปร่าย) อยู่แล้ว
- **ขนาด:** วัด `CHAR_SCALE.bastet` ใหม่ (ตอนนี้ 1.56) จากความสูง**ถึงปลายหู ไม่รวมจานสุริยะ** (จานสูงอีก ~15 %) ไม่งั้นตัวจะเล็กลง · `HERO_SIZE.bastet` .724 คงไว้ · `bastet_vfx.js` headZ() = ขอบบนของภาพยืน S + 6 → ตอนนี้จะเป็นปลายจาน → ปรับให้วงวิญญาณ / ของบนหัวอยู่เหนือจานพอดี
- **ขนาดในคลิป:** ภาพยืนตัวสูง ~60 % ของภาพ → คลิป 544² ตัวสูง ~325 px · คลิปร่าย คัมภีร์ + ไฟอาจชิดขอบบน → ดูก่อนตัด (`topFade` ถ้าโดนขอบ) · ภาพ S มีเงาจางใต้เท้า → ถ้าคลิปมีเงาด้วย ตัดออกตอนคีย์
- **หน้า HUD:** ภาพยืนไม่ได้เก็บใน repo (เจ้าของสั่ง) → ตัดหัวจากเฟรมแรกของคลิปยืน S เป็น `assets/heroes/bastet/face25.webp` + window.HUD_FACE (ร่างเก่าใช้ face.webp)
- ท่าเสริม 7 แผ่น + โดนตี / KO 4 มุม + ท่านั่ง 8 มุม: พรอมต์ภาพแผ่นอยู่ใน `BASTET25_POSE_PROMPTS_TH.md` (รอรูป · วิธีผูกท่าอยู่ท้ายไฟล์นั้น)
- ยังไม่มี: ไอคอนสกิล (โค้ด SVG), พื้นหลังผังสกิล · ภาพหน้าโหลด ld1 ld8 ยังเป็นลุคเก่า""")

# ---- Bastet 2.5D extra pose sheets (owner 2026-11-27 15:54 'ขอพร้อมเจนท่าพิเศษเป็นรูป', after the v2 clip prompts): ChatGPT
# picture sheets like the cat's (SHEETS['cat25']): one view (front three-quarter facing the lower right, the game mirrors the
# left side and keeps clip frames for the back directions) + hurt and KO in 4 views + sit in 8. Every Bastet skill but the
# basic attack calls bCast → buffAct = the ONE 'book raised' clip (24 skills, incl. Cat's Grace, which teleports during it),
# so the poses are grouped by gesture: leap · curse point · summon from the ground · release burst · sky call · prayer · drain.
# Her look line = the words of her 2.5D standing-view prompts (BASTET_LOOK_PROMPTS_TH.md 'เลือกแล้ว: แบบ 4'), the sash ends
# 'as in the attached picture' (the 2.5D views drew them over both sides of the skirt). The book = one object that floats by
# itself (two-handed poses let it float beside her head). Things the game draws itself (mummies, locusts, souls, the eye, the
# red sun, sand) are never named: the ground / the space above her is 'plain green' instead.
_BSTY = ("Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered "
         "with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in "
         "2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin "
         "bright rim light along the edges, matte painted textures (soft white fur, thick smooth hair locks, pleated linen, "
         "silk, paper pages, red gemstones, gold with soft painted highlights). Not photorealistic, not glossy plastic, not a "
         "flat 2D drawing. Keep her chibi proportions exactly as in the picture: a small cat girl about three heads tall, with "
         "a big head.")
_BCAM = "Camera: the same as in the attached picture — looking down at her from about 30 degrees above, with no perspective distortion."
_BLOOK = ("Her look (nothing added and nothing left out): a young snow-white cat girl with a real cat face covered in soft white "
          "fur — a short muzzle, a small pink nose, a small cat smile and a few fine whiskers — big golden-amber eyes with bold "
          "black winged eyeliner, and two short red stripes on each cheek. Two big pointed cat ears, white with golden-orange "
          "tips, pink inside with white fluff. Long straight snow-white hair made of thick smooth locks like an Egyptian wig: "
          "side-swept bangs, locks framing her face down to her chest and a curtain of locks down her back, every lock ending "
          "in a gold tube bead. On top of her head, between her ears, a round gold-and-orange sun disc with short spiky gold "
          "rays and a small rearing gold cobra in front of it. A broad gold collar shaped like two spread wings over her "
          "shoulders, with an oval red gem in the middle, and a small gold ankh hanging on her chest below it. A short white "
          "sleeveless linen dress with a pleated skirt that ends above the knee and a wide gold border at the hem. A wide "
          "scarlet sash round her waist with a big gold sistrum charm hanging at the front (a gold loop with three bars across "
          "it, a gold bead and a gold tassel), a round gold clasp at the back, and long scarlet sash ends with gold-banded tips "
          "hanging down over her skirt exactly as in the attached picture. Gold bands round her upper arms, wide gold cuffs "
          "with red gems on her wrists, double gold anklets with red gems, and gold sandals with thick straps on white furry "
          "paws. A long fluffy white cat tail with a golden-orange tip.")
_BBOOKD = ("a small book, a little smaller than her head, with a gold cover framing a dark brown panel that shows a gold winged "
           "sun disc with an orange sun in the middle")
_BBG = "Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her."
_BUSE = ("Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows "
         "exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. "
         "Copy her look and the rendering exactly, but not the standing pose.")
_BUSEALL = ("Use the attached pictures: they show her standing, seen from five sides, exactly as she looks and how she is "
            "rendered from each side — copy her look and the rendering exactly, but not the standing pose.")
def _bbook(side=True):
    return ("Her spellbook, in every frame: " + _BBOOKD + ", open, with cream pages and a small solid blue flame over "
            "the open pages — always the same size and shape; never a second book. It floats by itself in the air and she "
            "never grips it: "
            "unless a frame says otherwise it floats just above her raised LEFT palm, beside her left shoulder" +
            (", on the right side of the picture" if side else "") + ", never in front of her face. She holds no staff, no "
            "wand and no blade.")
_BRULE = ("She has ONE long fluffy white tail with a golden-orange tip in every frame. The gold sun disc with the small gold "
          "cobra stays on top of her head between her ears in every frame. Her eyes are open unless a frame says otherwise.")
_BVIEW = ("View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face "
          "turned toward the lower right of the picture. Her free RIGHT hand is the one nearest to us, on the left side of the "
          "picture; her LEFT hand with the floating book is on the right side of the picture.")
_BVIEW4 = ("View: the four frames are the SAME pose seen from four directions, all from the same camera, in this order: 1. front "
           "three-quarter view, turned toward the lower right; 2. side view, facing right; 3. back three-quarter view, turned "
           "away from us toward the upper right; 4. back view.")
_BNOFX = ("No effects at all: no glow, no sparkles, no magic circles, no light beams, no motion lines, no speed lines, no dust, "
          "no symbols, no text, no numbers and no frame borders — only the cat girl and her small book; show the movement with "
          "the pose alone. The small blue flame over the pages is a solid flame shape with no light around it, the sun disc is "
          "plain shiny gold and does not shine, and the gold never glows. No green anywhere on her.")
def _bpl(t):  # boxes that attach all 5 views say 'pictures'
    return t.replace('the attached picture', 'the attached pictures')
def _bbox(what, n, grid, pct, frames, after='', view=_BVIEW, use=_BUSE, book=None, nofx=_BNOFX):
    lay = ("Layout: landscape 1536×1024, " + _GRID25[grid] % n + ", the cat girl the same size in every frame — when she "
           "crouches, kneels or lies down she gets lower, never bigger — her whole body (the sun disc, both ears, her tail, the "
           "book and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. "
           "Draw her small: standing up straight, from the tip of the sun disc to her feet, she would be only about %d%% of a "
           "frame's height." % pct)
    sty, cam = (_bpl(_BSTY), _bpl(_BCAM)) if use is _BUSEALL else (_BSTY, _BCAM)
    L = ["2.5D game sprite sheet of the little white cat priestess — %s." % what, use, sty, cam, _BLOOK,
         book or _bbook(view is _BVIEW), _BRULE, view, lay, 'Frames:'] + ['%d. %s' % (i + 1, f) for i, f in enumerate(frames)]
    if after:
        L.append(after)
    return '\n'.join(L + [_BBG, nofx])
_SHB = {}
_SHB['leap'] = dict(n='①', th="ท่ากระโดดแบบแมว (6 เฟรม)", prio='สำคัญ',
  use="Cat's Grace (+ Shadow Cat) — ตอนนี้ชูคัมภีร์แล้ววาร์ปไปเฉยๆ",
  frames='1 ย่อ → 2 ถีบตัว → 3–4 ลอย (เกมยกตัวเอง) → 5 ลงพื้นมือแตะพื้นแบบแมว → 6 ลุก · กระโดดถอยหลังหนีศัตรู หน้ายังหันไปหาศัตรู',
  box=_bbox("a light, cat-like backward leap away from danger, 6 frames", 6, '2x3', 45, [
    "Crouch to spring: knees bent deep, body low and leaning forward a little, ears forward, eyes on the lower right; her "
    "right hand held out low for balance, the book floating close above her left palm.",
    "Take-off: legs pushing off the ground, her body springing up and back, leaning backward, both arms lifting, her tail "
    "swinging up.",
    "Rising: in the air with her knees tucked up under her like a leaping cat, her body curled, her hair locks, the sash ends "
    "and her tail flowing forward; she still looks toward the lower right.",
    "Top of the hop: still in the air, body arched lightly backward, legs tucked, both arms out to the sides for balance, the "
    "book floating close beside her left hand.",
    "Landing: landed lightly on both feet in a low crouch, her free right hand touching the ground in front of her like a "
    "cat's paw, her tail curving up behind her, eyes on the lower right.",
    "Rising from the landing: straightening up into her calm standing pose, the book back above her left palm."],
    "Frames 2 to 4 are in the air (feet off the ground): draw them the same size as the other frames and in the middle of "
    "their own frames — the game moves her across the ground itself. She hops backward, away from the way she faces; she "
    "does not turn around and does not do a full flip."))
_SHB['sign'] = dict(n='②', th='ท่าชี้คำสาป (4 เฟรม)', prio='สำคัญ',
  use='สาย A: Curse Glyph · Curse Link · Mark of Apep · Mummy\'s Wrap · Plague of Locusts · Locust Storm',
  frames='1 รวมคำสาป (ช่วงก่อนปล่อย) → 2 ชี้ (= จังหวะปล่อย) → 3 ค้าง → 4 ลดมือ',
  box=_bbox("pointing a curse forward, 4 frames", 4, '2x2', 50, [
    "Gathering the curse: her free right hand raised beside her face with the fingers curled like a little claw, eyes "
    "narrowed, a sly little smile, ears tilted forward; the book tilting toward her face above her left palm.",
    "Pointing: her right arm thrust straight forward toward the lower right, her index finger pointing straight ahead and the "
    "other fingers curled, body leaning a little forward, weight on her front foot, her tail flicking up.",
    "The same pointing pose a moment later, almost identical — only her hair locks, the sash ends and her tail moved "
    "slightly — so frames 2 and 3 can be held.",
    "Lowering: her right hand coming back down to her side, standing calm again, the book settled above her left palm."]))
_SHB['summon'] = dict(n='③', th='ท่าเรียกจากพื้นดิน (4 เฟรม)', prio='สำคัญ',
  use='สาย B: Raise Mummy · Army of the Duat · Mummy Lord · Anubis Shade · Duat Gate + Temple Obelisk',
  frames='1–2 คุกเข่ามือแตะพื้น (วนตอนร่าย) → 3 ยกมือขึ้นจากพื้น (= จังหวะผู้รับใช้โผล่) → 4 ยืนยกมือค้าง',
  box=_bbox("summoning from the ground: kneeling with her palm on the ground, then lifting it, 4 frames", 4, '2x2', 50, [
    "Kneeling: down on one knee, her free right palm pressed flat on the ground in front of her, head bowed, eyes on her "
    "hand, her tail curled on the ground behind her; the book floating above her left palm beside her shoulder.",
    "The same kneeling pose a moment later, almost identical — only her hair locks and the tip of her tail moved slightly — "
    "so frames 1 and 2 can loop.",
    "Lifting: rising from her knee and sweeping her right hand up from the ground, the palm turning upward, as if lifting "
    "something up out of the earth; her chin rising.",
    "Raised: standing tall, her right arm held out forward at shoulder height with the palm up, chin up, proud; her tail up."],
    "The ground under her hand stays plain green: nothing comes out of it."))
_SHB['burst'] = dict(n='④', th='ท่ากางแขนปล่อยพลัง (4 เฟรม)', prio='ดี',
  use="Word of Doom · Soul Harvest · Scarab Swarm · Judgment of Osiris",
  frames='1 รวมพลัง (ก่อนปล่อย) → 2 กางแขน (= จังหวะระเบิด / ปล่อย) → 3 ค้าง → 4 ลดแขน',
  box=_bbox("a power release: gathering, then flinging both arms wide, 4 frames", 4, '2x2', 50, [
    "Gathering: both arms crossed over her chest, shoulders hunched, knees slightly bent, eyes closed, ears laid back, her "
    "tail wrapped close round her legs; the book floating on its own beside her head on the right side of the picture.",
    "Release: both arms flung wide open to the sides, palms open, chest out, chin up, eyes wide open; her hair locks, the "
    "sash ends and her tail flaring outward; the book floating on its own beside her head.",
    "The same release pose a moment later, almost identical — her hair locks, the sash ends and her tail swayed back a "
    "little — so frames 2 and 3 can be held.",
    "Settling: arms lowering to her sides, standing calm, the book floating back above her left palm."]))
_SHB['sky'] = dict(n='⑤', th='ท่าชูแขนเรียกฟ้า (4 เฟรม)', prio='ดี',
  use="อัลติ + ท่าใหญ่: Curse of the Pharaoh · Sekhmet's Plague Sun · Avatar of Bastet",
  frames='1 เงยหน้า → 2–3 ชูแขนเรียกฟ้า (ค้างจนปล่อย) → 4 ฟาดแขนลง (= ดวงอาทิตย์ตก / ร่างเทพ) แล้วกลับท่ายืน',
  box=_bbox("a sky call: raising her arms to the heavens, 4 frames", 4, '2x2', 45, [
    "Looking up: chin raised toward the sky, both hands starting to rise in front of her with the palms up, the book floating "
    "up beside her head.",
    "Calling: both arms raised high above her head with the palms open toward the sky, standing tall on her toes, her tail "
    "standing straight up and the sash ends lifting; the book floating high above her head between her raised hands.",
    "The same calling pose a moment later, almost identical — so frames 2 and 3 can be held.",
    "Bringing it down: both arms swinging down and forward toward the lower right, palms pointing at the ground in front of "
    "her, body leaning forward; the book floating back beside her left shoulder."],
    "The space above her stays plain green except for the book."))
_SHB['pray'] = dict(n='⑥', th='ท่าประนมมือภาวนา (4 เฟรม)', prio='ดี',
  use="ฮีล / โล่: Ankh of Life · Bastet's Blessing · Sand Veil",
  frames='1 ประนมมือ → 2–3 ภาวนา (= จังหวะฮีล / โล่ติด) → 4 แบมืออวยพร',
  box=_bbox("a prayer: a blessing with joined hands, 4 frames", 4, '2x2', 50, [
    "Joining her hands: both hands coming together in front of her chest, eyes on her hands, the book floating up on its "
    "own beside her head on the right side of the picture.",
    "Praying: both palms pressed together in front of her chest just above the small gold ankh, eyes closed, "
    "head bowed a little, a calm, gentle smile, her tail curled softly round her feet; the book floating beside her head.",
    "The same praying pose a moment later, almost identical — so frames 2 and 3 can be held.",
    "Blessing: eyes open, both hands opening outward at chest height with the palms up, a warm smile; the book floating "
    "back down above her left palm."]))
_SHB['drain'] = dict(n='⑦', th='ท่ายื่นมือดูดวิญญาณ (4 เฟรม)', prio='ดี',
  use='Soul Siphon (+ Soul Tether)',
  frames='1 ยื่นมือ → 2–3 ดึงสลับกัน (ทุกครั้งที่ดูด) → 4 ปล่อย',
  box=_bbox("a soul drain: reaching out and pulling, 4 frames", 4, '2x2', 50, [
    "Reaching: her free right arm stretched straight forward toward the lower right, the palm open and facing forward, "
    "fingers spread.",
    "Pulling: her fingers curled into a claw as if gripping something, her hand drawn back halfway, body leaning back, "
    "weight on her back foot.",
    "Pulling harder: her clawed hand pulled back close to her chest, leaning back further, eyes narrowed, her tail fluffed "
    "up.",
    "Releasing: her hand opening in front of her chest, standing calm again."],
    "Frames 2 and 3 alternate while she drains. Nothing is drawn in front of her hand: the air there stays plain green."))
_SHB['hurt'] = dict(n='⑧', th='ท่าโดนตี (4 มุม)', prio='เสริม',
  use='ทุกครั้งที่โดนตี (คลิป 20 ตัวไม่มีท่านี้ — เกมทำจากภาพยืน)',
  attach='ภาพยืน 2.5D ครบ 5 มุม',
  frames='ภาพละ 1 ทิศ: 1 เฉียงหน้า = S + SE · 2 ข้าง = E · 3 เฉียงหลัง = NE · 4 หลัง = N (แบบแผ่นโดนตีของแมว)',
  box=_bbox("a hit reaction: the same flinch seen from four sides, 4 frames", 4, '2x2', 50, [
    "Front three-quarter view: she flinches back from a hit coming from the lower right — leaning back, eyes squeezed shut, "
    "mouth open in a small cry, ears flattened, her right hand raised in front of her face, her tail puffed up; the book "
    "knocked a little back beside her left shoulder.",
    "Side view facing right: the same flinch — leaning back to the left, eyes squeezed shut, ears flattened, her hand raised "
    "in front of her face, the book knocked back beside her.",
    "Back three-quarter view: the same flinch seen from behind — her hair locks, the back of the sun disc and her flattened "
    "ears, shoulders hunched, her tail puffed up, the book beside her head.",
    "Back view: the same flinch from behind — shoulders hunched, ears flattened, her tail puffed up, the book beside her "
    "head."], view=_BVIEW4, use=_BUSEALL))
_SHB['ko'] = dict(n='⑨', th='ท่าล้ม KO (4 มุม)', prio='เสริม',
  use='ตอนตายในโหมดเล่น',
  attach='ภาพยืน 2.5D ครบ 5 มุม',
  frames='ภาพละ 1 ทิศ (แบบแผ่น KO ของแมว) · คัมภีร์ปิดตกพื้นข้างตัว',
  box=_bbox("knocked out: lying on the ground, the same pose seen from four sides, 4 frames", 4, '2x2', 50, [
    "Front three-quarter view: she lies flat on her front on the ground, knocked out, her head toward the lower right "
    "resting on her folded arms, eyes closed, ears drooping, her tail lying flat behind her; the book lies closed on the "
    "ground beside her.",
    "Side view facing right: the same pose — lying flat on her front with her head on the right resting on her arms, eyes "
    "closed, the book closed on the ground beside her.",
    "Back three-quarter view: the same pose — lying flat with her head toward the upper right; we see her back, her hair "
    "locks spread over her shoulders, the back of the sun disc and her tail.",
    "Back view: the same pose — lying flat with her head away from us; we see the back of the sun disc, her hair locks, her "
    "tail and the soles of her sandals."],
    "The sun disc with the cobra stays on her head. Draw her at the same scale as standing: if she stood up she would be "
    "about half of a frame's height.", view=_BVIEW4, use=_BUSEALL,
    book=("Her spellbook: " + _BBOOKD + " — in this sheet it lies CLOSED on the ground beside her, with no flame, "
          "always the same size. She holds no staff, no wand and no blade."),
    nofx=("No effects at all: no glow, no sparkles, no marks or symbols around her head, no motion lines, no dust, no text, "
          "no numbers and no frame borders — only the cat girl and her closed book. The sun disc is plain shiny gold and "
          "does not shine, and the gold never glows. No green anywhere on her.")))
SHEETS['bastet25'] = dict(
  title='บาสเทต 2.5D (ธิดาแห่งรา) — ภาพแผ่นท่าเสริม 9 แผ่น + ภาพท่านั่ง 8 มุม',
  boxHead='## กล่องพรอมต์ (ภาษาอังกฤษ วางทีละกล่อง · ①–⑦ แนบภาพยืน 2.5D มุมเฉียงหน้า · ⑧ ⑨ ⑩ แนบครบ 5 มุม)',
  header="""เจ้าของ 2026-11-27 15:54 "ขอพร้อมเจนท่าพิเศษเป็นรูป" (หลังพรอมต์คลิป 20 ตัวชุด v2 ใน `BASTET25_CLIP_PROMPTS_TH.md`) → ไฟล์นี้ = ภาพแผ่นท่าเสริมจาก ChatGPT แบบเดียวกับแมว / จากัวร์ / หมาป่า 2.5D (`tools/sheet_state.py` ตัดแผ่นเข้าแอตลาสได้ตรงๆ) · ภาพยืน 2.5D ของเจ้าของยังไม่อยู่ใน repo (ตามที่สั่ง) — เจ้าของแนบเอง

## ทำไมต้องมีท่าเสริม
คลิป 20 ตัวให้แค่ 4 ท่า: ยืน · เดิน · ผลักฝ่ามือ (ตีปกติ) · ชูคัมภีร์ (buff) — ใน `char_bastet.js` ทุกสกิลยกเว้นตีปกติเรียก `bCast` → `buffAct` = **ท่าชูคัมภีร์ท่าเดียวทั้ง 24 สกิล**: Cat's Grace ชูคัมภีร์แล้ววาร์ปไปเฉยๆ (ไม่มีท่ากระโดด) · คำสาปเล็งเป้าสาย A · การเรียกมัมมี่ / ผู้รับใช้สาย B · ระเบิดคำสาป / ปล่อยวิญญาณ · อัลติ · ฮีล / โล่ หน้าตาเหมือนกันหมด · คลิปไม่มีท่าโดนตี (เกมทำจากภาพยืน) · ไม่มีท่าล้ม KO และท่านั่ง → แผ่นท่าแบ่งตามท่วงท่า 7 แผ่น (ครบทั้ง 24 สกิล) + โดนตี + KO + นั่ง

## วิธีใช้
- เปิดแชต ChatGPT ใหม่ 1 แชต · กล่อง ①–⑦ แนบ**ภาพยืน 2.5D มุมเฉียงหน้า** (หันขวาล่าง · คัมภีร์อยู่ขวาของภาพ — ภาพที่ส่งมาเมื่อ 2026-11-26 21:42) · แนบครบ 5 มุมด้วยก็ได้ · **กล่อง ⑧ ⑨ ⑩ แนบครบ 5 มุม**
- วางกล่องทีละกล่อง ได้รูปแล้วค่อยวางกล่องต่อไป · ทำ ①–③ ก่อน (ยืมท่าผิดชัดที่สุด)
- ไม่แนบชีตออกแบบ 2D หรือภาพหน้าโหลด (มันจะดึงกลับเป็นภาพวาดแบน) · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT
- มุมเดียวพอ (เฉียงหน้า หันขวาล่าง): เกมกลับด้านเองตอนหันซ้าย · ตอนหันขึ้นใช้เฟรมจากคลิป 20 ตัว · โดนตี / KO มี 4 มุม · ท่านั่ง 8 มุม
- ไม่ต้องรอคลิป · ได้แผ่นไหนส่งมาแผ่นนั้น ไม่ต้องรอครบ

## กติกาในทุกกล่อง
- ลุค / กล้อง / หน้าตาทั้งตัว / พื้นเขียว = บรรทัดเดียวกันทุกกล่อง (คำเดียวกับพรอมต์ภาพยืน 2.5D ที่ได้ผลแล้ว) · ชายผ้าแดงสั่ง 'ตามภาพที่แนบ' (ภาพ 2.5D วาดคลุมกระโปรงทั้งสองข้าง ต่างจากชีตนิดหน่อย)
- คัมภีร์ = ชิ้นเดียว ขนาดเท่าเดิม เปิดอยู่ ไฟสีฟ้าเล็กทึบ ลอยเอง ไม่จับ · ปกติลอยเหนือฝ่ามือซ้าย ข้างไหล่ ขวาของภาพ ไม่บังหน้า · ท่าใช้สองมือ (④ ⑤ ⑥) คัมภีร์ลอยเองข้างหัว · KO คัมภีร์ปิดตกพื้น · ไม่มีไม้เท้า / คทา
- มือขวา = มือว่าง อยู่ใกล้กล้อง ซ้ายของภาพ (ชี้ / แตะพื้น / ดึง / ยกกัน) · บอกทิศเป็นฝั่งของภาพด้วย กันมือสลับ
- หางเดียว · จานสุริยะ + งูเห่าอยู่บนหัวทุกเฟรม · ตาเปิด ยกเว้นเฟรมที่บอก (หลับตาภาวนา / รวมพลัง / โดนตี / KO)
- ขนาดตัว: ยืนตรงสูง ~50 % ของช่อง (วัดจากปลายจานสุริยะ) · ~45 % ในแผ่นกระโดด ① และชูแขนเรียกฟ้า ⑤ (ลอย / ชูแขน + คัมภีร์สูง) — ตัวเท่ากันทุกเฟรม ย่อ / คุกเข่า / นอนแล้วเตี้ยลงแต่ไม่ใหญ่ขึ้น
- ไม่มีเอฟเฟกต์ เงา ตัวหนังสือ กรอบ ตัวเลข · **ไม่เอ่ยชื่อของที่เกมวาดเอง** (มัมมี่ ตั๊กแตน ดวงวิญญาณ ตาฟาโรห์ ดวงอาทิตย์แดง ทราย) — บทเรียนรอบคลิปบาสเทต: เอ่ยแล้วโมเดลมักวาดออกมา → เขียนว่า 'พื้น / อากาศตรงนั้นเป็นเขียวเปล่า' แทน""",
  boxes=_SHB,
  fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ตัวแบนเหมือนภาพวาด → `Redo: make her look like the attached 2.5D picture — a 3D game model with rounded volume and soft 3D shading, clean hand-drawn outlines.`
- เฟรมชนกัน / หลุดกรอบ → `Redo: draw her smaller so each frame, including the sun disc, the floating book and her tail, fits inside its own area with green space around it.`
- ตัวโตไม่เท่ากัน → `Redo: draw her the same size in every frame; when she crouches or kneels she gets lower, not bigger.`
- คัมภีร์หาย / มีสองเล่ม / ถือไม้เท้า → `Redo: one small open book in every frame, floating by itself as described, always the same size; she holds no staff or wand.`
- จานสุริยะ / งูเห่าหาย → `Redo: the gold sun disc with the small gold cobra stays on top of her head between her ears in every frame.`
- มีหางสองหาง → `Redo: she has only ONE tail.`
- หันผิดทาง (①–⑦) → `Redo: every frame faces the lower right, the same view as the attached 2.5D picture.`
- มือสลับข้าง → `Redo: her free right hand is the one nearest to us, on the left side of the picture; the book stays on the right side of the picture.`
- จำนวน / ลำดับเฟรมผิด → `Redo: exactly the frames listed, in that order, in the grid described.`
- มีเอฟเฟกต์ / ของโผล่จากพื้น / ของลอยบนฟ้า → `Redo: remove every effect and everything else — only the cat girl and her book on flat green.`
- ไฟ / จานสุริยะเรืองแสง → `Redo: no glow anywhere — the flame over the book is a small solid blue flame shape and the sun disc is plain shiny gold.`
- แก้แค่บางเฟรม → ใช้แปรงเลือกเฉพาะเฟรมนั้นใน ChatGPT (สั่งแก้ทั้งภาพ มันจะวาดใหม่หมด)""",
  sit=dict(n='⑩', th='ท่านั่งพัก (ภาพ 8 มุม)', prio='เสริม', use='นั่งพัก (ปุ่ม Insert / 🧘) + ฟื้น ×2',
    head='## ภาพท่านั่ง (8 มุม)',
    attach='แนบภาพยืน 2.5D ครบ 5 มุม แล้ววางกล่องนี้ · ไม่แนบชีตออกแบบ 2D หรือภาพหน้าโหลด · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT',
    box='\n'.join([
      "2.5D game sprite sheet of the little white cat priestess — kneeling down to rest and read her book, the same pose "
      "seen from 8 directions.",
      _BUSEALL, _bpl(_BSTY), _bpl(_BCAM), _BLOOK,
      "Pose (the same in all 8 pictures): she kneels on the ground sitting back on her heels, her back straight and both "
      "hands resting on her knees; her spellbook (" + _BBOOKD + ", open, with cream pages and a small solid blue "
      "flame over them) floats by itself in front of her chest, below her chin, and she reads it with calm half-closed "
      "eyes and a small smile, mouth closed; her tail curls "
      "round her side and lies on the ground beside her knees; the gold sun disc with the small gold cobra stays on top of "
      "her head between her ears. She has ONE tail. She holds no staff, no wand and no blade.",
      "Layout: landscape 1536×1024, 8 pictures in 2 rows of 4, read left to right, top row first. Each picture sits in its "
      "own eighth of the picture, the cat girl the same size in every picture, her whole body (the sun disc, both ears, her "
      "tail and the book) inside her own area with clear empty space around it — pictures never touch or overlap.",
      "Pictures:",
      "1. Front view, facing us.",
      "2. Front three-quarter view, turned toward the lower right.",
      "3. Side view, facing right.",
      "4. Back three-quarter view, turned toward the upper right.",
      "5. Back view: we see the curtain of her hair locks, the back of the sun disc and her tail.",
      "6. Back three-quarter view, turned toward the upper left.",
      "7. Side view, facing left.",
      "8. Front three-quarter view, turned toward the lower left.",
      _BBG, _BNOFX]),
    fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ตัวแบนเหมือนภาพวาด → `Redo: make her look like the attached 2.5D pictures — a 3D game model with rounded volume and soft 3D shading, clean hand-drawn outlines.`
- ภาพชนกัน / หลุดกรอบ → `Redo: draw her smaller so each picture, including the sun disc, the book and her tail, fits inside its own area with green space around it.`
- มุมซ้ำ / ไม่ครบ 8 → `Redo: 8 different directions in this order: front, front three-quarter right, side right, back three-quarter right, back, back three-quarter left, side left, front three-quarter left.`
- ท่านั่งไม่เหมือนกันทุกภาพ → `Redo: the same kneeling pose in all 8 pictures — only the direction changes.`
- คัมภีร์บังหน้า → `Redo: the book floats below her chin, in front of her chest; her face stays fully visible.`
- แก้บางภาพ → ใช้แปรงเลือกเฉพาะภาพนั้นใน ChatGPT (สั่งแก้ทั้งภาพ มันจะวาดใหม่หมด)"""),
  footer="""## พอได้รูปแล้วทำต่อยังไง (โน้ตสำหรับแชตที่ทำต่อ)
1. รอแอตลาส 2.5D จากคลิป 20 ตัว (`assets_bastet25.js`, ท้าย `BASTET25_CLIP_PROMPTS_TH.md`) — ท่าเสริมต้องใช้ cell / pivot / สเกลเดียวกับแอตลาสนั้น · เก็บแผ่นดิบไว้ที่ `assets/heroes/bastet/poses25/<ท่า>.webp` ได้ตั้งแต่ได้รูป
2. ตัดแต่ละแผ่นเป็น state: `python3 -I tools/sheet_state.py tools/clips/bastet25_<ท่า>.json [preview.png]` (แบบ `cat25_<ท่า>.json`) · rows / cols ตามแผ่น · scale = เทมเพลตหัว (หน้า + หู **ไม่รวมจานสุริยะ**) เทียบ idle SE ของแอตลาส · anchor กลางเท้า · เฟรมลอยของ ① (2–4) ใช้สะโพกเหนือเท้าต่ำสุด (เกมยกตัวด้วย player.z) · `store` = cellScale ของแอตลาส · `clean` / `erase` / `tone` ตามต้องการ · `sockets` + `sheet_coords` = ไฟบนคัมภีร์ทุกเฟรม (อ่านด้วยตา) → `bastet_vfx.js` tip() ปล่อยเวทจากคัมภีร์ต่อได้ · ② ⑦ เพิ่มจุดปลายนิ้ว / ฝ่ามือถ้าอยากให้เวทออกจากมือ
   - state: `leap` 6 · `sign` 4 · `summon` 4 · `burst` 4 · `sky` 4 · `pray` 4 · `drain` 4 · `hurt` (views: S + SE = ภาพ 1 · E = 2 · NE = 3 · N = 4, 7 × 70 ms + nudge แบบ `cat25_hurt.json`) · `ko` (views แบบ `cat25_ko.json`)
3. ผูกท่าในไฟล์ใหม่ `bastet_pose.js` (แบบ `cat_pose.js`: เปลี่ยนแค่เฟรมที่โชว์ ความยาว / windup / event ทุกตัวเท่าเดิม · ท่ามุมเดียวใช้ตอนหัน S SE E SW W · `?bstpose=0` = ท่าเดิม) · ทุกสกิลเป็น `buffAct` → tP = a.windup = จังหวะปล่อย
   - leap: `bnGrace` (buffAct speed 3, วาร์ปที่ tP) → [0, 1, 2, 3 ก่อน tP] [4, 5 หลัง tP] · ถ้าอยากให้ลอยจริงต้องเปลี่ยนวาร์ปเป็น dashUpd + player.z ช่วง 0 → tP (เปลี่ยนเกมเพลย์นิดหน่อย: โดนตีกลางอากาศได้ — ถามเจ้าของก่อน)
   - sign: `baGlyph` `baLink` `baApep` `baWrap` `baLocust` `bcStorm` → [0 ถึง tP] [1 ที่ tP] [2 ค้าง] [3 ที่เหลือ]
   - summon: `bbMummy` `bbArmy` `bcLord` `bbAnubis` `bbGate` `bnObelisk` → [0, 1 สลับก่อน tP] [2 ที่ tP] [3 ที่เหลือ]
   - burst: `baDoom` `bbHarvest` `bbScarab` `bcOsiris` → [0 ถึง tP] [1 ที่ tP] [2 ค้าง] [3]
   - sky: `baPharaoh` `bcSekhmet` `bcAvatar` → [0 ช่วงแรก] [1, 2 จนถึง tP] [3 หลัง tP]
   - pray: `bnAnkh` `bcBless` `bnVeil` → [0 ช่วงแรก] [1, 2 รอบ tP] [3 ท้าย]
   - drain: `bbSiphon` → [0 ถึง tP] [1, 2 สลับ] [3] (ดูด 4 ครั้งทุก .3 วิต่อหลังจบท่า — ท่าครอบแค่ช่วง action)
   - hurt: แถว hurt ใหม่ทุกครั้งที่โดนตี · ko: playerFrame คืน 'ko' ตอน #deathov เปิดและไม่มี action (แบบ cat_pose.js)
4. ท่านั่ง: โหมด `pics` ของ sheet_state (แบบ `cat25_sit.json`) → `assets/sit/bastet25_<8 ทิศ>.webp` + รายการ bastet ใน `hero_sit.js` เมื่อ `window.BST25` และโหลด `hero_sit.js` ให้บาสเทตด้วย · cx = หัวตอนยืนของทิศเดียวกัน (ไม่ใช่จานสุริยะ)
5. เช็ก: make() ทุกสกิลที่เปลี่ยน × 8 ทิศ (ความยาว / windup / event เท่ากับ `?bstpose=0`) · `tools/fxlab.py hits bastet` (FXSEED + sure hits) · herosweep / lostev / combo / leak""")

# ---- Kitsune 2.5D extra pose sheets (owner 2026-11-28 20:28 'ขอพร้อมเจนรูปสไปร้ท่าพิเศษของจิ้งจอก9หางหน่อย'): ChatGPT picture
# sheets like Bastet's (SHEETS['bastet25']). Every kitsune skill but the basic attack calls kCast → buffAct = the ONE 'prayer
# cast' clip (24 actives) → one-view gesture sheets (front three-quarter, staff in her RIGHT hand on the LEFT of the picture as
# in her 2.5D SE view) + hurt / KO in 4 views + sit in 8. Things the game draws itself (foxfire, moon mirror, pillars, torii,
# lanterns, stars, beams) are never named: the air / ground stays plain green.
_KSTY = ("Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered "
         "with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in "
         "2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin "
         "bright rim light along the edges, matte painted textures (soft white fur on the ears and tails, long silky hair, "
         "silk, paper charms, black lacquer, glass and gold with soft painted highlights). Not photorealistic, not glossy "
         "plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.")
_KLOOK = ("Her look (nothing added and nothing left out): a young shrine maiden with a pale human face, big amber-red eyes with "
          "sharp red eyeliner, three short red stripe marks on each cheek and a serious, focused look; big white fox ears "
          "with crimson tips on top of her head; long wavy snow-white hair down to her mid-back, with a hair loop wrapped in "
          "a twisted red rope and a big red five-petal flower with a small gold bell and two red tassels at the back of her "
          "head on the same side as her staff; NINE fluffy white fox tails with crimson tips that fan out behind her. A white "
          "off-shoulder kimono top with separate wide white sleeves tied with red bands, each sleeve with one big red cherry "
          "blossom; a dark-red sash with a gold cord knot, a big gold bell with a gold tassel and two white paper charms with "
          "a round red stamp hanging from it; a short white skirt with red blossoms over a dark-red pleated skirt with a "
          "pointed front panel that has a gold four-pointed star; slouchy white socks and tall black geta with red straps and "
          "gold rims.")
_KSTAFF = ("Her staff, in every frame: a brown wooden staff as tall as she is, with gold bands and a short gold spear point at "
           "the bottom; its head is a gold ring holding a glossy pink glass orb, with a small torii gate on top (gold beam, "
           "red posts), a small red flower on each side and white zigzag paper streamers — always the same size and shape, "
           "never bent and never shorter; never a second staff. Unless a frame says otherwise she holds it in her RIGHT hand.")
_KRULE = ("She has exactly NINE tails in every frame, always attached behind her, never fewer, never merged, never covering her "
          "head. Her eyes are open unless a frame says otherwise.")
_KVIEW = ("View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face "
          "turned toward the lower right of the picture. Her RIGHT hand with the staff is on the LEFT side of the picture; "
          "her free LEFT hand is on the right side of the picture.")
_KVIEW4 = ("View: the four frames are the SAME pose seen from four directions, all from the same camera, in this order: 1. front "
           "three-quarter view, turned toward the lower right; 2. side view, facing right; 3. back three-quarter view, turned "
           "away from us toward the upper right; 4. back view.")
_KUSE = ("Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows "
         "exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. "
         "Copy her look and the rendering exactly, but not the standing pose.")
_KUSEALL = ("Use the attached pictures: they show her standing, seen from five sides, exactly as she looks and how she is "
            "rendered from each side — copy her look and the rendering exactly, but not the standing pose.")
_KNOFX = ("No effects at all: no foxfire, no flames, no glow, no light around the orb, no sparkles, no petals, no magic circles, "
          "no light beams, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only "
          "the fox shrine maiden and her staff; show the movement with the pose alone. The pink orb is plain glossy glass and "
          "never lights up. No green anywhere on her.")
def _kbox(what, n, grid, pct, frames, after='', view=_KVIEW, use=_KUSE, staff=None, nofx=_KNOFX):
    lay = ("Layout: landscape 1536×1024, " + _GRID25[grid] % n + ", the shrine maiden the same size in every frame — when she "
           "crouches, kneels or lies down she gets lower, never bigger — her whole body (both ears, all nine tails, the whole "
           "staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. "
           "Draw her small: standing up straight, from her ear tips to her geta, she would be only about %d%% of a frame's "
           "height." % pct)
    sty, cam = (_bpl(_KSTY), _bpl(_BCAM)) if use is _KUSEALL else (_KSTY, _BCAM)
    L = ["2.5D game sprite sheet of the nine-tailed fox shrine maiden — %s." % what, use, sty, cam, _KLOOK,
         staff or _KSTAFF, _KRULE, view, lay, 'Frames:'] + ['%d. %s' % (i + 1, f) for i, f in enumerate(frames)]
    if after:
        L.append(after)
    return '\n'.join(L + [_BBG, nofx])
_SHK = {}
_SHK['hop'] = dict(n='①', th='ท่ากระโดดถอยแบบจิ้งจอก (6 เฟรม)', prio='สำคัญ',
  use='Fox Step (+ Phantom Step) — ตอนนี้ยกไม้เท้าสวดแล้ววาร์ปไปเฉยๆ',
  frames='1 ย่อ → 2 ถีบตัว → 3–4 ลอย → 5 ลงพื้น → 6 ลุก · กระโดดถอยหลัง หน้ายังหันไปหาศัตรู',
  box=_kbox("a light, fox-like backward hop away from danger, 6 frames", 6, '2x3', 45, [
    "Crouch to spring: knees bent deep, body low and leaning forward a little, ears forward, eyes on the lower right, the "
    "staff held across her body in both hands.",
    "Take-off: legs pushing off the ground, her body springing up and back, leaning backward, the staff lifting, her nine "
    "tails sweeping up.",
    "Rising: in the air with her knees tucked up, her long hair, wide sleeves and nine tails flowing forward; she still looks "
    "toward the lower right.",
    "Top of the hop: still in the air, body arched lightly backward, legs tucked, the staff held out to the side for balance "
    "in her right hand, her free left arm out to the other side.",
    "Landing: landed lightly on both feet in a low crouch, the bottom of the staff touching the ground beside her, her free "
    "left hand touching the ground in front of her, her tails fanning up behind her.",
    "Rising from the landing: straightening up into her calm standing pose, the staff upright in her right hand."],
    "Frames 2 to 4 are in the air (feet off the ground): draw them the same size as the other frames and in the middle of "
    "their own frames — the game moves her across the ground itself. She hops backward, away from the way she faces; she "
    "does not turn around and does not do a flip."))
_SHK['throw'] = dict(n='②', th='ท่าส่งเวทไปข้างหน้า (4 เฟรม)', prio='สำคัญ',
  use='Foxfire Orb · Moon Mirror Beam · Crescent Blade · Starfall · Fox Fire Wheel · Full Moon Disc · Tsukuyomi Descends',
  frames='1 ดึงไม้เท้าไปหลัง (ก่อนปล่อย) → 2 กวาดไม้เท้าชี้ไปหน้า + ผลักมือซ้าย (= จังหวะปล่อย) → 3 ค้าง → 4 กลับท่ายืน',
  box=_kbox("sending a spell forward with a sweep of her staff, 4 frames", 4, '2x2', 50, [
    "Wind-up: the staff swung back behind her right shoulder, the orb high behind her, her free left hand drawn back beside "
    "her hip, body twisted back a little, eyes on the lower right.",
    "Release: the staff swept forward and pointing toward the lower right with the orb farthest forward at chest height, her "
    "free left palm pushed forward beside it with the fingers open, weight on her front foot, her sleeves and tails "
    "swinging forward.",
    "The same release pose a moment later, almost identical — only her hair, the sleeves and the tails moved slightly — so "
    "frames 2 and 3 can be held.",
    "Recovering: the staff coming back upright in her right hand, her left hand lowering, standing calm again."],
    "The air in front of the orb and her hand stays plain green: nothing leaves them."))
_SHK['plant'] = dict(n='③', th='ท่ากระแทกไม้เท้าลงพื้น (4 เฟรม)', prio='สำคัญ',
  use='Spirit Flame Pillar · Fox Rain · Yata Mirror · Lunar Circle · Torii Gate · Tamamo',
  frames='1 ยกไม้เท้าสูง (ก่อนปล่อย) → 2 กระแทกปลายไม้เท้าลงพื้น (= จังหวะเวทเกิด) → 3 ค้าง → 4 ยกกลับ',
  box=_kbox("striking the ground with the bottom of her staff to set a spell there, 4 frames", 4, '2x2', 50, [
    "Lifting: the staff raised upright high in both hands, the gold spear point at the bottom lifted off the ground in "
    "front of her, chin up, ears forward.",
    "Striking: the bottom of the staff driven straight down onto the ground in front of her feet, both hands on the staff, "
    "knees bent, her body leaning over it, her nine tails flaring out behind her and her sleeves swinging down.",
    "The same strike pose a moment later, almost identical — so frames 2 and 3 can be held.",
    "Rising: standing up straight again, the staff upright in her right hand, the left hand lowering."],
    "The ground where the staff strikes stays plain green: no cracks, no circle, nothing comes out of it."))
_SHK['tails'] = dict(n='④', th='ท่ากางเก้าหาง (4 เฟรม)', prio='ดี',
  use='Tail Burst · Foxfire Veil · Fox Lantern Trail · Nine-Tail Awakening',
  frames='1 ห่อหางรวมพลัง → 2 กางหางกับแขนเต็มที่ (= จังหวะปล่อย) → 3 ค้าง → 4 หุบหางกลับ',
  box=_kbox("spreading her nine tails wide in a burst of power, 4 frames", 4, '2x2', 50, [
    "Gathering: her nine tails wrapped close round her body like a cocoon, the staff held upright against her chest in both "
    "hands, eyes closed, ears laid back, knees slightly bent.",
    "Burst: all nine tails flung wide open behind her like a big fan, the staff thrust up beside her in her right hand, her "
    "free left arm flung out to the side with the palm open, chest out, eyes wide open, her hair and sleeves flaring "
    "outward.",
    "The same burst pose a moment later, almost identical — her hair, the sleeves and the tails swayed back a little — so "
    "frames 2 and 3 can be held.",
    "Settling: the tails folding back into their normal fan, the staff upright in her right hand, standing calm."],
    "Count the tails: exactly nine in every frame, also when they are wrapped round her or spread wide."))
_SHK['sky'] = dict(n='⑤', th='ท่าชูไม้เท้าเรียกฟ้า (4 เฟรม)', prio='ดี',
  use="อัลติ: Nine-Tailed Inferno · Tsukuyomi's Night",
  frames='1 เงยหน้า → 2–3 ชูไม้เท้าสูงค้าง (จนปล่อย) → 4 ฟาดไม้เท้าลงชี้หน้า แล้วกลับท่ายืน',
  box=_kbox("a sky call: raising her staff to the heavens, 4 frames", 4, '2x2', 45, [
    "Looking up: chin raised toward the sky, the staff starting to rise in both hands in front of her.",
    "Calling: the staff raised high above her head in both hands, the orb pointing at the sky, standing tall on her toes, "
    "her nine tails fanned up high behind her like a crown.",
    "The same calling pose a moment later, almost identical — so frames 2 and 3 can be held.",
    "Bringing it down: the staff swinging down and forward to point at the ground toward the lower right, body leaning "
    "forward, her tails sweeping forward."],
    "The space above her stays plain green except for the staff."))
_SHK['charm'] = dict(n='⑥', th='ท่าคีบยันต์สวดมนต์ (4 เฟรม)', prio='ดี',
  use='ฮีล / โล่ / บัฟ: Ofuda Ward · Bless · Moonlight Form · Grace',
  frames='1 ยกยันต์ขึ้นหน้า → 2–3 สวด (= จังหวะบัฟติด) → 4 ปล่อยยันต์ลอยไป / ลดมือ',
  box=_kbox("a prayer with a paper charm, 4 frames", 4, '2x2', 50, [
    "Raising the charm: her free left hand lifting one white paper charm with a round red stamp, held between two fingers in "
    "front of her chest, eyes on it; the staff upright in her right hand.",
    "Praying: the charm held upright between two fingers in front of her lips, eyes closed, head bowed a little, calm; the "
    "staff upright beside her, her tails curled softly round her feet.",
    "The same praying pose a moment later, almost identical — so frames 2 and 3 can be held.",
    "Releasing: eyes open, her left hand opening forward at chest height, palm up, the paper charm floating just above her "
    "palm, a calm look."],
    "Only ONE paper charm in her hand, the same as the two on her sash, always the same size."))
_SHK['hurt'] = dict(n='⑦', th='ท่าโดนตี (4 มุม)', prio='เสริม',
  use='ทุกครั้งที่โดนตี', attach='ภาพยืน 2.5D ครบ 5 มุม',
  frames='ภาพละ 1 ทิศ: 1 เฉียงหน้า = S + SE · 2 ข้าง = E · 3 เฉียงหลัง = NE · 4 หลัง = N',
  box=_kbox("a hit reaction: the same flinch seen from four sides, 4 frames", 4, '2x2', 50, [
    "Front three-quarter view: she flinches back from a hit coming from the lower right — leaning back, eyes squeezed shut, "
    "mouth open in a small cry, ears flattened, her free left arm raised in front of her face, the staff knocked back in her "
    "right hand, her tails puffed up.",
    "Side view facing right: the same flinch — leaning back to the left, eyes squeezed shut, ears flattened, her arm raised "
    "in front of her face, the staff knocked back.",
    "Back three-quarter view: the same flinch seen from behind — her long hair, the red flower, her flattened ears, "
    "shoulders hunched, her nine tails puffed up, the staff tilted.",
    "Back view: the same flinch from behind — shoulders hunched, ears flattened, her nine tails puffed up, the staff "
    "tilted."], view=_KVIEW4, use=_KUSEALL))
_SHK['ko'] = dict(n='⑧', th='ท่าล้ม KO (4 มุม)', prio='เสริม',
  use='ตอนตายในโหมดเล่น', attach='ภาพยืน 2.5D ครบ 5 มุม',
  frames='ภาพละ 1 ทิศ · ไม้เท้าตกพื้นข้างตัว',
  box=_kbox("knocked out: lying on the ground, the same pose seen from four sides, 4 frames", 4, '2x2', 50, [
    "Front three-quarter view: she lies flat on her front on the ground, knocked out, her head toward the lower right "
    "resting on her folded arms, eyes closed, ears drooping, her nine tails lying flat and spread behind her; the staff "
    "lies on the ground beside her.",
    "Side view facing right: the same pose — lying flat on her front with her head on the right, eyes closed, the staff on "
    "the ground beside her.",
    "Back three-quarter view: the same pose — lying flat with her head toward the upper right; we see her back, her long "
    "hair spread over her shoulders, the red flower and her nine tails.",
    "Back view: the same pose — lying flat with her head away from us; we see her hair, the red flower, her nine tails and "
    "the soles of her geta."],
    "Draw her at the same scale as standing: if she stood up she would be about half of a frame's height.",
    view=_KVIEW4, use=_KUSEALL,
    staff=("Her staff: " + _KSTAFF.split('Her staff, in every frame: ')[1].split(' Unless a frame')[0] +
           " In this sheet it lies on the ground beside her; she does not hold it.")))
SHEETS['kitsune25'] = dict(
  title='จิ้งจอกเก้าหาง 2.5D (มิโกะเก้าหางโฉมใหม่) — ภาพแผ่นท่าเสริม 8 แผ่น + ภาพท่านั่ง 8 มุม',
  boxHead='## กล่องพรอมต์ (ภาษาอังกฤษ วางทีละกล่อง · ①–⑥ แนบภาพยืน 2.5D มุมเฉียงหน้า · ⑦ ⑧ ⑨ แนบครบ 5 มุม)',
  header="""เจ้าของ 2026-11-28 20:28 "ขอพร้อมเจนรูปสไปร้ท่าพิเศษของจิ้งจอก9หางหน่อย" → ภาพแผ่นท่าเสริมจาก ChatGPT แบบเดียวกับบาสเทต / แมว 2.5D (`tools/sheet_state.py` ตัดเข้าแอตลาสได้ตรงๆ) · ภาพยืน 2.5D ของเจ้าของไม่อยู่ใน repo — เจ้าของแนบเอง

## ทำไมต้องมีท่าเสริม
คลิป 20 ตัว (`KITSUNE25_CLIP_PROMPTS_TH.md`) ให้แค่ ยืน · เดิน · แทงไม้เท้า (ตีปกติ) · ชูไม้เท้าสวด (buff) — ใน `char_kitsune.js` ทุกสกิลยกเว้นตีปกติเรียก `kCast` → `buffAct` = **ท่าชูไม้เท้าสวดท่าเดียวทั้ง 24 สกิล**: Fox Step วาร์ปไปเฉยๆ · ยิงลูกไฟ / ลำแสงจันทร์ · ตั้งเสาไฟ / ประตูโทริอิ / วงจันทร์ · ระเบิดหาง · อัลติ · บัฟ / โล่ หน้าตาเหมือนกันหมด · ไม่มีท่าโดนตี / KO / นั่ง → แบ่งตามท่วงท่า 6 แผ่น + โดนตี + KO + นั่ง

## วิธีใช้
- เปิดแชต ChatGPT ใหม่ 1 แชต · ①–⑥ แนบ**ภาพยืน 2.5D มุมเฉียงหน้า** (หันขวาล่าง · ไม้เท้าอยู่ซ้ายของภาพ) · ⑦ ⑧ ⑨ แนบครบ 5 มุม
- วางทีละกล่อง ได้รูปแล้วค่อยวางกล่องต่อไป · ทำ ①–③ ก่อน (ใช้บ่อยสุด)
- ไม่แนบชีตออกแบบ 2D หรือภาพหน้าโหลด · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT
- มุมเดียวพอ: เกมกลับด้านเองตอนหันซ้าย · ตอนหันขึ้นใช้เฟรมคลิป · ได้แผ่นไหนส่งมาแผ่นนั้น ไม่ต้องรอคลิป

## กติกาในทุกกล่อง
- ลุค / กล้อง / หน้าตาทั้งตัว / พื้นเขียว = บรรทัดเดียวกันทุกกล่อง
- ไม้เท้าเล่มเดียว ยาวเท่าตัว ไม่งอไม่สั้นลง · ปกติถือมือขวา ซ้ายของภาพ · ลูกแก้วชมพูไม่เรืองแสง
- หางเก้าหางทุกเฟรม ติดตัว ไม่บังหัว · ตาเปิดยกเว้นเฟรมที่บอก
- ไม่วาดของที่เกมวาดเอง (ไฟจิ้งจอก กระจก เสา โทริอิ โคม ดาว ลำแสง) → อากาศ / พื้นตรงนั้น 'plain green'""",
  boxes=_SHK,
  fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ตัวแบนเหมือนภาพวาด → `Redo: make her look like the attached 2.5D picture — a 3D game model with rounded volume and soft 3D shading, clean hand-drawn outlines.`
- เฟรมชนกัน / หลุดกรอบ → `Redo: draw her smaller so each frame, including both ears, all nine tails and the whole staff, fits inside its own area with green space around it.`
- ตัวโตไม่เท่ากัน → `Redo: draw her the same size in every frame; when she crouches or kneels she gets lower, not bigger.`
- หางไม่ครบเก้า → `Redo: exactly nine tails in every frame, all attached behind her.`
- ไม้เท้าสั้น / งอ / สองอัน → `Redo: one straight staff as tall as she is in every frame, the same shape as in the picture.`
- หันผิดทาง (①–⑥) → `Redo: every frame faces the lower right, the same view as the attached 2.5D picture.`
- มือสลับข้าง → `Redo: the staff is in her right hand, on the left side of the picture; her free left hand is on the right side.`
- มีเอฟเฟกต์ / ไฟจิ้งจอก / ลูกแก้วเรือง → `Redo: remove every effect — only the shrine maiden and her staff on flat green, the orb plain pink glass.`
- แก้แค่บางเฟรม → ใช้แปรงเลือกเฉพาะเฟรมนั้นใน ChatGPT""",
  sit=dict(n='⑨', th='ท่านั่งพัก (ภาพ 8 มุม)', prio='เสริม', use='นั่งพัก (ปุ่ม Insert / 🧘) + ฟื้น ×2',
    head='## ภาพท่านั่ง (8 มุม)',
    attach='แนบภาพยืน 2.5D ครบ 5 มุม แล้ววางกล่องนี้ · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT',
    box='\n'.join([
      "2.5D game sprite sheet of the nine-tailed fox shrine maiden — kneeling down to rest, the same pose seen from 8 "
      "directions.",
      _KUSEALL, _bpl(_KSTY), _bpl(_BCAM), _KLOOK,
      "Pose (the same in all 8 pictures): she kneels on the ground sitting back on her heels in the formal seiza pose, her "
      "back straight, both hands resting on her lap, eyes calmly half-closed, mouth closed; her staff lies on the ground "
      "beside her right knee, its orb toward her front; her nine tails curl round her like a soft white cushion on the "
      "ground. Exactly nine tails. " + _KSTAFF.split(' Unless a frame')[0].replace('in every frame', 'lying on the ground'),
      "Layout: landscape 1536×1024, 8 pictures in 2 rows of 4, read left to right, top row first. Each picture sits in its "
      "own eighth of the picture, the shrine maiden the same size in every picture, her whole body (both ears, all nine "
      "tails and the whole staff) inside her own area with clear empty space around it — pictures never touch or overlap.",
      "Pictures:", "1. Front view, facing us.", "2. Front three-quarter view, turned toward the lower right.",
      "3. Side view, facing right.", "4. Back three-quarter view, turned toward the upper right.",
      "5. Back view: we see her long hair, the red flower and her nine tails.",
      "6. Back three-quarter view, turned toward the upper left.", "7. Side view, facing left.",
      "8. Front three-quarter view, turned toward the lower left.", _BBG, _KNOFX]),
    fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ภาพชนกัน / หลุดกรอบ → `Redo: draw her smaller so each picture, including all nine tails and the staff, fits inside its own area with green space around it.`
- มุมซ้ำ / ไม่ครบ 8 → `Redo: 8 different directions in this order: front, front three-quarter right, side right, back three-quarter right, back, back three-quarter left, side left, front three-quarter left.`
- ท่าไม่เหมือนกันทุกภาพ → `Redo: the same kneeling pose in all 8 pictures — only the direction changes.`
- แก้บางภาพ → ใช้แปรงเลือกเฉพาะภาพนั้นใน ChatGPT"""),
  footer="""## พอได้รูปแล้วทำต่อยังไง (โน้ตสำหรับแชตที่ทำต่อ)
1. รอแอตลาส 2.5D จากคลิป 20 ตัว (`assets_kitsune.js`, ท้าย `KITSUNE25_CLIP_PROMPTS_TH.md`) · เก็บแผ่นดิบที่ `assets/heroes/kitsune/poses25/<ท่า>.webp` ได้เลย
2. ตัดเป็น state: `python3 -I tools/sheet_state.py tools/clips/kitsune25_<ท่า>.json` (แบบ `bastet25_<ท่า>.json`) · scale = หัว (หน้า + หู) เทียบ idle SE · anchor กลางเท้า · เฟรมลอยของ ① ใช้สะโพกเหนือเท้าต่ำสุด · `sockets` = ลูกแก้วชมพูทุกเฟรม (KIV.from / staffStart อ่าน) · state: `hop` 6 · `throw` 4 · `plant` 4 · `tails` 4 · `sky` 4 · `charm` 4 · `hurt` / `ko` (views แบบ cat25 / bastet25)
3. ไฟล์ใหม่ `kitsune_pose.js` แบบ `bastet_pose.js` (เปลี่ยนแค่เฟรม ความยาว / windup / event เท่าเดิม · ใช้ตอนหัน S SE E SW W · `?kipose=0`): hop = knStep · throw = kaOrb kbBeam kbCrescent kbStar kcWheel kcDisc kcTsukuyomi · plant = kaPillar kaRain kbMirror kbCircle knTorii kcTamamo · tails = kaBurst kaVeil kaLantern kcAwaken · sky = kaInferno kbNight · charm = knWard knBless kbMoonlight kcGrace · hurt / ko แบบ cat_pose.js
4. ท่านั่ง: pics mode → `assets/sit/kitsune25_<8 ทิศ>.webp` + รายการใน `hero_sit.js` + โหลด hero_sit.js ให้จิ้งจอก
5. เช็ก: make() ทุกสกิลที่เปลี่ยน × 8 ทิศ เท่ากับ `?kipose=0` · fxlab hits · herosweep / lostev / combo

## สร้างแล้ว (2026-11-29)
- **ได้มา:** โฟลเดอร์ Drive 'Ninetail' = คลิป 20 ตัว (544² 24 fps พื้นเขียว 5 วิ ชื่อไฟล์เป็นแฮช) + แผ่นท่าครบ 9 แผ่นตามกล่อง ①–⑨ (ชื่อ `file_<แฮช>.png` 1536×1024 → จับคู่กับกล่องจากเนื้อภาพ):

| กล่อง | ไฟล์ | state |
|---|---|---|
| ① กระโดดถอย 6 เฟรม | `file_00000000f94c8207…` | `hop` |
| ② ส่งเวทไปข้างหน้า | `file_00000000f56c8207…` | `throw` |
| ③ กระแทกไม้เท้าลงพื้น | `file_000000004e188211…` | `plant` |
| ④ กางเก้าหาง | `file_000000005b1c8211…` | `tails` |
| ⑤ ชูไม้เท้าเรียกฟ้า | `file_0000000036748211…` | `sky` |
| ⑥ คีบยันต์สวดมนต์ | `file_00000000cc548211…` | `charm` |
| ⑦ โดนตี 4 มุม | `file_00000000b2a48211…` | `hurt` (S + SE = ภาพหน้า, E / NE / N ภาพของมุมนั้น) |
| ⑧ ล้ม KO 4 มุม | `file_00000000ec588207…` | `ko` |
| ⑨ นั่งพัก 8 มุม | `file_0000000087308207…` | ภาพนั่ง `assets/sit/kitsune25_*` (ลำดับตรงที่สั่ง) |

- **สไปรต์ 2.5D:** `assets_kitsune25.js` (prefix KIT) = ตัวหลักของจิ้งจอกแล้ว (`window.KIT25` / `KIT_ART` · `?kit25=0` = ร่างหมาป่าเดิม `assets.js`) · `python -X utf8 -I tools/cliphero.py tools/clips/kitsune25_plan.json assets_kitsune25.js KIT` (ตาราง คลิป → ทิศ / ท่า + เฟรมที่เลี่ยงแสงที่โมเดลแอบใส่ อยู่ใน `_note` ของแผน) · เวลาเฟรมท่าตี / ท่าร่าย / จุด contact / peak = ร่างเดิมทุกทิศ (NE ใช้คลิป NE ของเธอเองบนเวลาของ E) → ทุกสกิลโดน / ปล่อยเวลาเดิม · CHAR_SCALE 1.56 × HERO_K = สูงเท่าร่างเดิม (359 / 230) · socket = ลูกแก้วชมพูทุกเฟรม (ท่าแทง N = ปลายไม้เท้าด้านที่ยื่นออกไป) + liveSocket ขยายตามสเกลใน `installKitsune` · ตีปกติใช้ท่าแทงไม้เท้าของคลิปจริง (เลิกสลับไปเล่นคลิปชูไม้เท้า) · หน้า HUD `assets/heroes/kitsune/face25.webp`
- **ท่าเสริม:** ภาพดิบ `assets/heroes/kitsune/poses25/<ท่า>.webp` · spec `tools/clips/kitsune25_<hop|throw|plant|tails|sky|charm|hurt|ko>.json` (scale .52 = หัวเทียบ idle SE / S · จุดยึด = กลางเกี๊ยะที่เส้นพื้น · เฟรมลอยของ ① วาดลอยจากพื้นนิดหน่อย เพราะ Fox Step เป็นวาร์ป · socket = ลูกแก้วชมพู) → `python -X utf8 -I tools/sheet_state.py tools/clips/kitsune25_<ท่า>.json` **หลัง cliphero ทุกครั้ง** (cliphero เขียนไฟล์ใหม่ทั้งไฟล์) · ใหม่ใน sheet_state.py: `"sockets"` + `"views"` = socket ของแต่ละทิศตามภาพของทิศนั้น (+ nudge)
- **ผูกท่า `kitsune_pose.js`** (เปลี่ยนแค่เฟรม ความยาว / windup / event เท่าเดิม · ท่ามุมเดียวใช้ตอนหัน S SE E SW W · ทิศหลังใช้เฟรมคลิปชูไม้เท้า · `?kitpose=0` = เฟรมคลิปล้วน):

| ท่า | สกิล |
|---|---|
| hop | Fox Step (ย่อ · ถีบตัว · ลอย ก่อนวาร์ป → ลงพื้น · ลุก) |
| throw | Foxfire Orb · Moon Mirror Beam · Crescent Blade · Starfall · Fox Fire Wheel · Full Moon Disc · Tsukuyomi Descends (เฟรม 2 = จังหวะปล่อย) |
| plant | Spirit Flame Pillar · Will-o'-Wisp Rain · Yata Mirror · Lunar Circle · Torii Gate · Tamamo's Sun (เฟรม 2 = ปักไม้เท้าตอนปล่อย) |
| tails | Tail Burst · Foxfire Veil · Fox Lantern Trail · Nine-Tail Awakening (เฟรม 2 = กางหางตอนปล่อย) |
| sky | Nine-Tailed Inferno · Tsukuyomi's Night (ชูไม้เท้าค้างจนปล่อย → ฟาดลงชี้หน้า แล้วยืน) |
| charm | Ofuda Ward · Inari's Blessing · Moonlight Form · Inari's Grace (สวดจนบัฟติด → ปล่อยยันต์) |
| hurt | ท่าโดนตีทุกครั้ง (7 เฟรม รวม 550 ms เท่าร่างเดิม) |
| ko | ตอนตายในโหมดเล่น (#deathov ขึ้นและไม่มี action) |

- **ท่านั่ง ⑨:** `tools/clips/kitsune25_sit.json` (โหมด `pics`, k .52, cx = กลางหัว, fy = เส้นพื้นใต้เข่า) → `assets/sit/kitsune25_<8 ทิศ>.webp` + รายการ kitsune ใน `hero_sit.js` (นั่ง Insert / 🧘 ฟื้น ×2 + สถานะ 'นั่งพัก') · index.html โหลด hero_sit.js ให้จิ้งจอกเมื่อ KIT_ART
- **เช็กแล้ว:** เปิดเกมจริง (python http.server + เบราว์เซอร์ในแอป, โหมดทดสอบ เมืองญี่ปุ่น): โหลดครบ ไม่มี error / 404 ใน console · make() ทั้ง 24 สกิล × 8 ทิศ + ตีปกติ × 8 ทิศ: ความยาว / windup / dur / เวลา event เท่ากันทุกค่าทั้ง 3 แบบ (ท่าเสริม · `?kitpose=0` · ร่างเดิม `?kit25=0`) · ภาพในเกม: ยืน SE, Foxfire Orb ตอนปล่อย (ท่า throw, socket อยู่บนลูกแก้วที่วาด), นั่ง SE, โดนตี E, KO SE · ภาพนั่งเทียบท่ายืนครบ 8 ทิศ (ภาพซ้อนนอกเกม) · แผน + spec สร้างแอตลาสซ้ำได้
- **ยังไม่ได้:** `tools/fxlab.py hits` / herosweep / lostev / combo (ต้องใช้ playwright / Node ซึ่งเครื่องนี้ไม่มี) · หน้าจอมือถือ · ท่าเสริมมุมหลัง (N NE NW ใช้เฟรมคลิป) · ไอคอน / พื้นหลังต้นสกิล / ภาพหน้าโหลด / ภาพพัดหาง 'tails' ใน kitsune_art.js ยังเป็นลุคเก่า · คลิป SE เดินเอียงไปทางมุมข้างนิดหน่อยระหว่างก้าว (ใช้ตามคลิป)""")

# Golden Sheep 2.5D = Golden Sheep Reborn (owner 2026-11-26 22:13 picked design 5 of SHEEP_LOOK_PROMPTS_TH.md and asked for the
# standing views per direction; 22:30 his 5 views in the 2.5D look + 'ขอพร้อมทำอนิเมชั่น รูปยังไม่ต้องทำไร' = prompts only, his
# views are the first frames, not stored in the repo, like cat25 / kitsune25 / bastet25). A complete entry: the flat 'sheep'
# entry describes her old look (long hair, long cape) and its start frames. Re-read against his views: the staff in her right
# hand (S / SE picture-left, E upright in front of her with the orb just in front of her face, NE / N picture-right), the other
# hand relaxed at her side (out of sight in E and NE), NO face at all in NE (only the hair, both horns, the back of the tiara
# and one drooping ear). Lessons kept: 2.5D look, eyes open (her old idle clips kept her eyes shut for long stretches), no
# walking toward the camera, 'Staff swing' without attack words with the orb stopping at knee height and the air round the
# staff empty (the old swings baked swooshes, impact bursts and sparks in every direction), 'Staff raise' instead of 'Spell
# cast' (the old raise clips flashed; the second half of the E one was one long flash), the orb never lighting up or turning
# white (the old clips needed orbPale), a chibi arm lifting the staff only as far as it reaches ('above her head' makes video
# models stretch the arms).
HEROES['sheep25'] = dict(
  title='แกะขนทอง 2.5D (แกะทองโฉมใหม่ แบบโมเดล 3D มองจากด้านบน · Golden Sheep Reborn 2.5D)',
  who='the little sheep priestess in this picture', P='She', p='she', pos='her', weapon='staff',
  look="Keep the exact look of the picture: a stylized 3D game model with soft toon shading and clean dark-brown outlines, "
       "the same colours and the same curly wool, skin, linen, cloth, leather, glass and gold textures — not photorealistic "
       "and not a flat drawing. The camera keeps looking down at her from above at the same angle as in the picture.",
  face="Keep her face exactly as in the picture: the same big blue eyes, the same rosy cheeks and the same gentle little "
       "smile, mouth closed; her eyes stay open the whole time.",
  back_face={'NE': "We see her from behind: the back of her curly pale-pink hair, both golden ram horns from behind, the back "
                   "of her gold laurel tiara and one soft sheep ear hanging down at the right, as in the picture; no part of "
                   "her face shows and her face never turns toward us.",
             'N': "We only see the back of her curly pale-pink hair, both golden ram horns from behind, the back of her gold "
                  "laurel tiara with its small gold point on top and her two soft sheep ears sticking out at the sides, as in "
                  "the picture; her face never turns toward us."},
  keep={d: ("Her big curled golden ram horns, the gold laurel tiara with its blue diamond, her soft pale-pink sheep ears with "
            "the blue diamond earrings, her curly pale-pink hair down to her shoulders, the white drape over her dark purple "
            "top, the gold arm bands and stacked bracelets, the brown belt with its round gold sun buckle, the short white "
            "skirt with the pointed purple-and-gold front panel, the purple cape with its gold key-pattern border, the gold "
            "ankle cuffs with blue diamonds, the brown sandals and the staff with its brown shaft, gold bands, gold point at "
            "the bottom and gold laurel wreath round the deep-blue orb stay exactly the same.") for d in ('S', 'SE')}
       | {'E': ("Her big curled golden ram horn, the gold laurel tiara with its blue diamond, her soft pale-pink sheep ear with "
                "its blue diamond earring, her curly pale-pink hair down to her shoulders, the white drape over her dark purple "
                "top, the gold arm band and stacked bracelets, the brown belt with its gold sun buckle, the short white skirt, "
                "the purple cape with the gold column on its back and its gold key-pattern border, the gold ankle cuff with its "
                "blue diamond, the brown sandals and the staff with its brown shaft, gold bands, gold point at the bottom and "
                "gold laurel wreath round the deep-blue orb stay exactly the same.")}
       | {d: ("Her big curled golden ram horns, the back of her gold laurel tiara, her soft pale-pink sheep ears, her curly "
              "pale-pink hair down to her shoulders, the purple cape with the gold Ionic column between two gold laurel "
              "branches and its gold key-pattern border, the gold arm bands and bracelets, the gold ankle cuffs, the brown "
              "sandals and the staff with its brown shaft, gold bands, gold point at the bottom and gold laurel wreath round "
              "the deep-blue orb stay exactly the same.") for d in ('NE', 'N')},
  spos={'S': 'beside her', 'SE': 'beside her', 'E': 'in front of her, the orb just in front of her face', 'NE': 'beside her',
        'N': 'beside her'},
  blink=", her earrings swing gently and her soft sheep ears flick once",
  vis=" The staff stays visible beside her body during the whole swing, never hidden behind her.",
  fmt={'oarm': {'S': 'her other hand relaxed at her side', 'SE': 'her other hand relaxed at her side',
                'E': 'her other arm out of sight behind her body, as in the picture',
                'NE': 'her other arm out of sight under her cape, as in the picture',
                'N': 'her other arm hanging relaxed at her side'},
       'warm': {'S': 'her other arm swinging a little', 'SE': 'her other arm swinging a little',
                'E': 'her other arm out of sight behind her body', 'NE': 'her other arm out of sight under her cape',
                'N': 'her other arm swinging a little at her side'},
       'bup': {'S': 'beside her head', 'SE': 'beside her head', 'E': 'in front of her', 'NE': 'beside her head',
               'N': 'beside her head'},
       'wsep': {'S': '', 'SE': '', 'E': ',', 'NE': '', 'N': ''},
       'look': (', looking up at the orb', ''),
       'pvis': ('', " The raised staff stays visible beside her head while she holds the pose.")},
  inframe="her whole body, both horns and the whole staff stay inside the frame.",
  nofx="No shadow, no flash, no glow, no light around the orb, no sparkles, no particles, no smoke, no wool tufts, no "
       "feathers, no music notes, no rings or halos, no light trails, no streaks of colour, no motion lines, no magic effects, "
       "no symbols, no text; the blue orb stays a plain deep-blue glass ball and never lights up or turns white.",
  act={
   'idle': "Idle loop of {who}. {facing} She stands in a relaxed pose holding her staff upright {spos}, {oarm}, and breathes "
           "slowly: her curly pale-pink hair, her cape and the hem of her skirt sway a little{blink}. The last frame matches "
           "the first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} She walks in place, like on a treadmill, toward the way she is facing: light, bouncy "
           "little steps (about two steps per second) in her sandals, her staff held upright {spos}{wsep} bobbing a little "
           "with each step, {warm}, her curly hair bouncing and her cape swaying. She does not move across the frame, she does "
           "not come closer to the camera or move away from it, and the ground does not move. The last frame matches the "
           "first frame so the clip loops.",
   'attack': "Staff swing of {who}. {facing} She grips her staff with both hands, lifts it back over her shoulder in a short "
             "wind-up, then swings it down and forward in a fast diagonal arc toward the way she is facing, the orb end "
             "leading, until the orb is low in front of her at about knee height, never touching the ground; she holds that "
             "pose for an instant, then brings the staff back upright {spos}, returns to her starting pose and stands still "
             "for the rest of the clip. The whole swing takes about one second. She does not step forward: her feet stay in "
             "place.{vis} The staff keeps its full length and shape in every frame, and the air around it stays empty and "
             "plain green in every frame. Clean outlines in every frame, no motion blur.",
   'buff': "Staff raise of {who}. {facing} She takes her staff in both hands and lifts it straight up {bup} as far as her "
           "arms reach, no higher, the staff still upright, so the blue orb rises above her horns and points to the "
           "sky{look}; she holds that pose still for about one second, then lowers the staff back {spos}, returns to her "
           "starting pose and stands still for the rest of the clip. Her feet stay in place.{pvis} The whole staff stays "
           "inside the frame and keeps its full length and shape. Clean outlines in every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป — Woolly Hop เล่นเฟรมเดินเร็ว 3 เท่า)',
           'attack': 'เหวี่ยงไม้เท้า (attack · ตีปกติ Crook Combo + Light Ball + Chariot — เฟรมลูกแก้วต่ำหน้าตัว = โดน)',
           'buff': 'ชูไม้เท้า (buff · ฮีล / บัฟ / เพลง / อัลติ — เกมค้างเฟรมชูสุดตอนชาร์จ Light Ball)'},
  start='ภาพยืน 2.5D มุม {d} ที่ได้จาก ChatGPT',
  header="""เจ้าของเลือกแบบ 5 'แกะทองโฉมใหม่' 2026-11-26 22:13 (ขอพรอมต์ภาพยืนทีละทิศ) → 22:30 ส่งภาพยืน 2.5D ครบ 5 มุม + "ขอพร้อมทำอนิเมชั่น รูปยังไม่ต้องทำไร" → ไฟล์นี้ = พรอมต์คลิป 20 ตัวอย่างเดียว · ไม่ได้ตัดภาพตั้งต้น ไม่ได้เก็บภาพยืนไว้ใน repo (ตามที่เจ้าของสั่ง แบบแมว / จิ้งจอก / บาสเทต 2.5D) · เจ้าของแนบภาพยืนของทิศนั้นเป็นเฟรมแรกเอง · หน้าตา + พรอมต์ภาพยืน: `SHEEP_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว: แบบ 5' · **ห้ามใช้ `SHEEP_CLIP_PROMPTS_TH.md` (ชุดแบน ลุคเก่า สั่ง 'not 3D') กับภาพ 2.5D**

## ภาพยืน 2.5D ที่เป็นเฟรมแรก (มาแล้ว 22:30)
- 1254² พื้นเขียว ตัวสูง 55–57 % ของภาพ (ปลายเขาถึงพื้นรองเท้า 685–710 px) ทุกมุมหันขวา ไม่มีสีเขียวบนตัว (จุดเขียวในตัว = ช่องระหว่างไม้เท้ากับตัว / ใต้แขน = พื้นหลังจริง) · ที่ว่างเหนือหัว 353–365 px = 0.50–0.53 เท่าตัว · ซ้าย 345–435 · ขวา 355–435 · ใต้เท้า 188–216 px · ยอดไม้เท้าต่ำกว่าปลายเขา ~0.1 เท่าตัว → ท่าชูไม้เท้าเขียนให้ยก **สุดแขนเท่าที่ถึง ไม่สูงกว่านั้น** (แขนชิบิยกตรงสุดได้แค่ระดับหน้าผาก ลูกแก้วจะเลยเขาขึ้นไป ~0.2 เท่าตัว ยังเหลือที่ว่าง) · ถ้าคลิปไหนหลุดขอบภาพ: ย่อภาพก่อนทำคลิป (`python3 -I tools/dir8cut.py startv <โฟลเดอร์> <ทิศ>=<ภาพ> size=1024 feet=.88 ht=460 clean=0` ทีละมุม)
- ตามที่วาด: **S** ไม้เท้าซ้ายของภาพ (มือขวาของเธอ) มือจับระดับอก ลูกแก้วระดับหน้าข้างหัว มืออีกข้างห้อยข้างตัว (ขวาของภาพ) ผ้าคลุมโผล่สองข้างขอบลายกุญแจทอง ยิ้มอ่อน · **SE** แบบเดียวกัน ตัวหันขวาล่าง · **E** ไม้เท้าตั้งหน้าตัว มือข้างใกล้จับระดับอก ลูกแก้ว + ช่อลอเรลอยู่หน้าใบหน้าพอดี (ใบลอเรลแทบแตะจมูก) แขนอีกข้างมองไม่เห็น ผ้าคลุมหลังตัว (ซ้ายของภาพ) เห็นเสาไอโอนิกทอง · **NE** ไม้เท้าขวาของภาพ มือจับระดับไหล่ ลูกแก้วระดับเขา เห็นหลังผมหยิก เขาสองข้างจากด้านหลัง หลังมงกุฎลอเรล หูแกะห้อยทางขวาข้างเดียว **ไม่เห็นหน้าเลย** แขนอีกข้างถูกผ้าคลุมบัง กระโปรงขาวโผล่ขวาของภาพ · **N** ไม้เท้าขวาของภาพ มือจับเหนือไหล่นิด เขาสองข้าง หลังมงกุฎมียอดทองเล็ก หูแกะยื่นสองข้าง แขนอีกข้างห้อยข้างตัว (ซ้ายของภาพ) ผ้าคลุมเสาไอโอนิก + ช่อลอเรล + ขอบลายกุญแจทอง ยาวเหนือเข่า

## วิธีใช้
แนบภาพยืน 2.5D ของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · เหวี่ยงไม้เท้า · ชูไม้เท้า) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → เหวี่ยง → ชู (สลับได้)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปแกะชุดแรก + หมาป่า / จากัวร์ / แรด / แมว / จิ้งจอก / บาสเทต 2.5D)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ · มุมหลัง (NE, N) 'หน้าไม่หันมา' + สิ่งที่เห็นตามภาพจริง (หลังผมหยิก เขาสองข้าง หลังมงกุฎ หูแกะ) · NE เขียนว่า **ไม่เห็นหน้าเลย** ตามภาพ (บาสเทต / จิ้งจอกยังเห็นขอบแก้ม แกะไม่เห็น)
- ประโยคลุค 2.5D (คีย์ `look`) + กล้องมองลงจากด้านบนมุมเดิม
- **ลืมตาตลอด** อยู่ในประโยคหน้า (คลิปยืนชุดแรกหลับตาเป็นช่วงยาว ต้องเลือกช่วงวนลูปหลบ) · เดิน: **ไม่เข้าหา / ถอยห่างกล้อง**
- เหวี่ยงไม้เท้า: ชื่อท่า 'Staff swing' ไม่ใช้คำ attack / strike · ยกข้ามไหล่แล้วฟาดเฉียงลงไปข้างหน้า หัวลูกแก้วนำ ลูกแก้วหยุดต่ำหน้าตัว **ระดับเข่า ไม่แตะพื้น** ค้างนิด แล้วกลับท่ายืน · อากาศรอบไม้เท้าเป็นเขียวเปล่า (คลิปตีชุดแรกมีโค้งลม ระเบิดกระแทก ประกายติดมาทุกทิศ) · ไม่ก้าว · ไม้เท้ายาวเท่าเดิม · มุมหลังสั่งให้ไม้เท้าเห็นข้างตัวตลอด
- ชูไม้เท้า: ชื่อท่า 'Staff raise' (ไม่ใช้ 'Spell cast' — คลิปร่ายชุดแรกมีแฟลช มุม E ครึ่งหลังเป็นแฟลชทั้งช่วง) · สองมือยกไม้เท้าตั้งตรง **สุดแขนเท่าที่ถึง ไม่สูงกว่านั้น** ลูกแก้วเลยเขาชี้ฟ้า (เขียนว่า 'เหนือหัว' โมเดลจะยืดแขน) · มุมหน้ามองลูกแก้ว · ค้าง ~1 วิ (เกมค้างเฟรมชูสุดตอนชาร์จ Light Ball / ร่าย) · มุมหลังสั่งให้ไม้เท้าเห็นข้างหัว
- ลูกแก้วเป็นแก้วน้ำเงินเข้มเรียบๆ **ไม่สว่าง ไม่กลายเป็นสีขาว** (คลิปชุดแรกลูกแก้วเรืองขาวหลังเหวี่ยงและตอนชูสุด → ตอนตัดต้องใช้ orbPale) · ห้ามปุยขน ขนนก ตัวโน้ต วงแหวน รัศมี เส้นความเร็ว สัญลักษณ์ (เอฟเฟกต์ใส่ในเกม: `sheep_vfx.js`) · ไม่ระบุมือซ้าย / ขวาในตัวคำสั่งท่า (ภาพตั้งต้นบอกเองว่าไม้เท้าอยู่มือไหน)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- `tools/clips/sheep25_plan.json` จาก `sheep_plan.json` (เวลาเฟรม / contact / peak เดิมทุกทิศ) → **ไฟล์ใหม่ `assets_sheep25.js`** (prefix SHE เดิม — โหลดทีละไฟล์) + สวิตช์ `window.SHE25` / `?she25=0` (แบบ JG25 / RH25) + ตาราง MB หน้าโหลด · เช็ก `python3 tools/fxlab.py hits sheep` ก่อน / หลัง (FXSEED + o.sure)
  - attack 12 เฟรม [60×8, 70, 80, 90, 100] contact 8 (480 ms) ทุกทิศ · เฟรม contact = ลูกแก้วต่ำหน้าตัว
  - buff 12 × 80 ms peak 7 ทุกทิศ · เฟรม peak = ชูไม้เท้าสุด
  - walk 8 เฟรม S 146 · SE / E / NE 125 · N 151 ms · idle 12 เฟรม S 118 · SE 125 · E 170 · NE 83 · N 62 ms · hurt 7 × 70 ms (`stateDur`)
- ใครใช้เฟรมไหน (`char_sheep.js`): ตีปกติ Crook Combo (`sSwing`) = attack ตั้งแต่ contact−3 ถึงจบ เร็ว 1.6 × ASPD · Light Ball = ค้างเฟรม peak ของ buff ตลอดชาร์จ แล้วต่อ attack จาก contact (ฟาดปล่อย) · Chariot = contact−1 … contact+1 ซ้ำเร็ว 2 เท่า · Woolly Hop = walk เร็ว 3 เท่า · ฮีล / บัฟ / เพลง / อัลติที่เหลือ (`sBurst` → buffAct) = buff ถึง peak = ปล่อยสกิล
- **socket:** ลูกแก้วน้ำเงินทุกเฟรม (cliphero orbAll) → `sheep_vfx.js` crook() / tip() / headZ · ลูกแก้วสีเดิม orbMask เดิมน่าจะใช้ได้ (`{b 140, br 70, bg 40, g 0, min 90}`) แต่ลูกแก้ว 2.5D มีไฮไลต์ขาว + เงาแบบโมเดล → เช็กทุกแถว · orbFix ตรงที่เหวี่ยงแล้วเบลอ / โดนตัวบัง · orbLerp
- **ขนาด:** `CHAR_SCALE.sheep` 1.57 → ตั้ง cellScale ให้ idle S สูงเท่าเดิม (วัดถึงปลายเขา ไม่รวมยอดไม้เท้า) · `HERO_SIZE.sheep` .598 คงไว้
- **ขนาดในคลิป:** ภาพยืนตัวสูง ~56 % ของภาพ → คลิป 544² ตัวสูง ~305 px · ท่าเหวี่ยงมุมข้าง ไม้เท้าอาจยื่นใกล้ขอบขวา → ดูก่อนตัด
- **หน้า HUD:** ภาพยืนไม่ได้เก็บใน repo (เจ้าของสั่ง) → ตัดหัวจากเฟรมแรกของคลิปยืน S เป็น `assets/heroes/sheep/face25.webp` + window.HUD_FACE ใน installSheep (ร่างเก่าใช้ face.webp) · ภาพหน้าเลือกตัว `select.webp` + `portrait.webp` ยังเป็นลุคเก่า (แบบ 5 ไม่มีชีต) → ตัดจากเฟรมแรกของคลิปยืน SE หรือขอภาพใหญ่จากเจ้าของ
- ยังไม่มี: ท่าเสริมมุมเดียว (แบบจากัวร์ / หมาป่า), ท่านั่ง 8 มุม, ไอคอนสกิล, พื้นหลังผังสกิล · ภาพหน้าโหลด ld1 ld4 ld8 ยังเป็นลุคเก่า""")


# Hyena 2.5D = Painted Jester (owner 2026-11-27 21:25 his design-2 sheet + 'ขอพร้อมทำสไปร้8ทิศหน่อย เป็นแบบ2.5d ด้วย' → the 5
# standing-view boxes of HYENA_LOOK_PROMPTS_TH.md; 2026-11-28 06:53 'ขอพร้อมทำอนอเมชั่นท่าทางหน่อย รูปที่ส่งให้ยังไม่ต้องทำไร'
# = clip prompts only, his views are the first frames, not cut and not stored in the repo). Written straight in the v2
# template (lock first, walk on the spot, no '3D game model', no effect names, lock again at the end) that fixed the turning
# of the bastet25 / kitsune25 v1 clips. The stiletto side of the picture follows what the standing-view boxes asked for
# (S / SE picture-left, E low in front of the thigh, NE / N picture-right); the face paint sides are left to the picture.
# Attack = a quick one-hand thrust from the low hold (no stab / strike / attack words), buff = a magician's showman pose
# (stiletto beside his head blade up, the free hand open), both held still so the game can hold the contact / peak frame.
HEROES['hyena25'] = dict(
  title='ไฮยีน่าโจรสลัดรอยแยก 2.5D (Rift Corsair แบบโมเดล 3D มองจากด้านบน)',
  who='the hyena pirate in this picture', P='He', p='he', pos='his', weapon='dagger',
  v2=dict(
    lock={'S': "Static camera, no camera movement. Front view: the hyena pirate in this picture faces the viewer, exactly "
               "as in the picture, and he keeps facing the viewer in every frame, on the same spot in the middle of the "
               "frame and at the same size.",
          'SE': "Static camera, no camera movement. Three-quarter front view: the hyena pirate in this picture is angled "
                "toward the lower right, exactly as in the picture, and he keeps this same angle in every frame, on the same "
                "spot in the middle of the frame and at the same size.",
          'E': "Static camera, no camera movement. Side view: the hyena pirate in this picture faces right in profile, "
               "exactly as in the picture, and he stays in this same side view in every frame, on the same spot in the "
               "middle of the frame and at the same size.",
          'NE': "Static camera, no camera movement. Three-quarter back view: the hyena pirate in this picture faces away from "
                "the viewer toward the upper right, exactly as in the picture, and he keeps this same angle in every frame, "
                "on the same spot in the middle of the frame and at the same size; we see mostly his back, his mane and his "
                "coat, and only the edge of his cheek and muzzle shows.",
          'N': "Static camera, no camera movement. Back view: the hyena pirate in this picture has his back to the viewer, "
               "exactly as in the picture, and his back stays toward the viewer in every frame, on the same spot in the "
               "middle of the frame and at the same size; his face stays hidden."},
    spos={'S': 'low beside his thigh at the left side of the picture, the blade pointing down',
          'SE': 'low beside his thigh at the left side of the picture, the blade pointing down',
          'E': 'low in front of his thigh, the blade pointing down and a little forward',
          'NE': 'low beside his thigh at the right side of the picture, the blade pointing down',
          'N': 'low beside his thigh at the right side of the picture, the blade pointing down'},
    fmt={'blink': ('; his round ears twitch once', ''),
         'vis': ('', ' His thrusting arm and the dagger stay visible at the side of his body.'),
         'pvis': ('', ' The raised dagger stays visible beside his head.'),
         'thr': {'S': 'straight out in front of him toward the viewer at chest height',
                 'SE': 'out in front of him toward the lower right at chest height',
                 'E': 'straight out in front of him toward the right at chest height',
                 'NE': 'out ahead of him toward the upper right at chest height',
                 'N': 'straight out ahead of him, away from the viewer, at chest height'},
         'sup': {'S': 'up beside his head at the left side of the picture', 'SE': 'up beside his head at the left side of the picture',
                 'E': 'up beside his head', 'NE': 'up beside his head at the right side of the picture',
                 'N': 'up beside his head at the right side of the picture'},
         'oth': {'S': 'up beside his head on the other side', 'SE': 'up beside his head on the other side',
                 'E': 'out in front of his chest', 'NE': 'up beside his head on the other side',
                 'N': 'up beside his head on the other side'}},
    act={
     'idle': "Idle loop: he stands still with a slight swagger and breathes slowly; his dagger stays {spos}, and his other "
             "hand rests relaxed at his side as a loose fist. His spiky mane, the long tails of his coat, the trophy charms "
             "at his hip and his bushy tail sway a little{blink}. The last frame matches the first frame so the clip loops.",
     'walk': "Walk loop on the spot: he walks in place like on a treadmill, with confident steps in his cuffed boots, about "
             "two steps per second. His body bobs a little with each step but stays on the same spot and keeps the same angle "
             "as in the picture. The dagger stays {spos}, and swings a little with his arm. His mane, the coat tails, the "
             "trophy charms and his tail bounce a little. The last frame matches the first frame so the clip loops.",
     'attack': "Quick thrust: he pulls the dagger back beside his hip, then thrusts it {thr}, arm out, elbow still a little "
               "bent, blade pointing forward; he holds that pose for a moment, then brings the dagger back {spos}, and stands "
               "still for the rest of the clip. About one second of motion. His feet stay planted.{vis} The dagger keeps its "
               "shape, and the air around the blade stays plain green. Clean outlines, no motion blur.",
     'buff': "Pirate pose: he raises the dagger {sup}, the blade pointing up, and at the same time lifts his other hand "
             "{oth}, palm open and fingers spread as if showing off a prize; his ears perk up. He holds this pose still for "
             "about one second, then lowers both hands, the dagger goes back {spos}, and he stands still for the rest of the "
             "clip. His feet stay planted.{pvis} The whole dagger stays inside the frame. Clean outlines, no motion blur."},
    keep={d: ("Keep his face as in the picture: a spotted hyena face with a dark brown muzzle and a big black nose, a short "
              "violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small "
              "fang showing; his eyes stay open the whole time. Keep his whole design as in the picture: big round ears with "
              "a gold hoop earring in one ear, the spiky dark-brown mane, tawny fur with dark spots, the knee-long burgundy "
              "coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, the brown chest "
              "strap with a gold buckle, the cream sash, the trophy charms on a gold chain and the brass spyglass at his hip, "
              "dark brown gloves, dark trousers, cuffed brown boots, his bushy banded tail and the violet crystal dagger with "
              "its gold shell guard.") for d in ('S', 'SE')}
         | {'E': "Keep his face as in the picture, seen in profile: his dark brown muzzle and black nose, the violet stripe on "
                 "his muzzle, his amber eye under a strong dark brow and a sly smirk with a small fang showing; his eye stays "
                 "open the whole time. Keep his whole design as in the picture: a big round ear, the spiky dark-brown mane "
                 "down the back of his head, tawny fur with dark spots, the burgundy coat with gold buttons and gold trim, the "
                 "rolled white sleeve and cream forearm wrap, the cream sash, the trophy charms at the front of his hip, dark "
                 "brown gloves, dark trousers, cuffed brown boots, his bushy banded tail behind him and the violet crystal "
                 "dagger with its gold shell guard.",
            'NE': "Keep his whole design as in the picture: the back of his head with both big round spotted ears and the gold "
                  "hoop earring, the spiky dark-brown mane, the edge of his cheek and muzzle, the burgundy coat from behind "
                  "with gold rings at the hem, the brown chest strap with its gold buckle and the belt, the rolled sleeves "
                  "and cream forearm wraps, dark brown gloves, cuffed brown boots, his bushy banded tail and the violet "
                  "crystal dagger with its gold shell guard.",
            'N': "Keep his whole design as in the picture: the back of his head with both big round spotted ears and the gold "
                 "hoop earring, the spiky dark-brown mane, the burgundy coat from behind with gold rings at the hem, the brown "
                 "chest strap with its gold buckle and the belt, the rolled sleeves and cream forearm wraps, dark brown "
                 "gloves, cuffed brown boots, his bushy banded tail and the violet crystal dagger with its gold shell "
                 "guard."},
    look="Same rendering as the picture: soft toon shading with rounded volume and clean dark-brown outlines, the same "
         "colours and textures, seen from above at the same camera angle — not photorealistic, not flat.",
    fx="Plain flat green background, no shadow, only him in the frame. Nothing glows: no light on the blade, no flash, "
       "sparkles, particles, smoke, light trails, motion lines, magic effects or text.",
    end="From the first frame to the last he stays on the same spot, at the same size, seen from the same angle as in the "
        "picture."),
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดินย่ำอยู่กับที่ (walk · วนลูป)',
           'attack': 'แทงมีดเร็ว (attack · ตีปกติ + สกิลกายภาพที่ใช้ท่าตี — เฟรมยื่นสุด = จังหวะโดน)',
           'buff': 'ท่าโจรสลัดอวดของ (buff · สกิลร่าย / หน้ากาก / ร่างเงา / ท่าขโมย — เกมค้างเฟรมชูสุดตอนร่าย)'},
  start='ภาพยืน 2.5D มุม {d} ที่ได้จาก ChatGPT',
  header="""เจ้าของเลือกแบบ 13 'โจรสลัดรอยแยก' 2026-11-28 21:35 แทนตัวตลกแบบ 2 (ชีต `assets/heroes/hyena/sheet_rift_corsair.webp`; พรอมต์ภาพยืน `HYENA_LOOK_PROMPTS_TH.md` หัวข้อ 'เลือกแล้ว: แบบ 13') → **21:56 ส่งภาพยืน 2.5D ครบ 5 มุม + "ขอพร้อมทำอนิเมชั้นขยับหน่อย"** → ไฟล์นี้ (เขียนทับชุดตัวตลกเดิม) · ภาพยืนไม่ได้เก็บใน repo · เจ้าของแนบภาพยืนของทิศนั้นเป็นเฟรมแรกเอง · ตัวละครยังไม่อยู่ในเกม (สกิล: `HYENA_SKILLS_TH.md` · เอฟเฟกต์: `HYENA_FX_PLAN_TH.md`)

ภาพยืนที่ได้ (ตรวจแล้ว): ตัวสูง ~60 % ของภาพ ทุกมุมหันขวา · มีดมือขวาถือต่ำใบชี้ลง: S / SE ซ้ายของภาพ · E ข้างต้นขามือใกล้ · NE / N ขวาของภาพ · ต่างหูทอง: S / SE ขวาของภาพ · NE / N ซ้ายของภาพ · E ไม่เห็น (อยู่หูฝั่งไกล) · โซ่ของที่ระลึก + กล้องส่องทางไกล: S / SE ขวาของภาพ · E หน้าสะโพก · หลังไม่เห็น

## โครงพรอมต์ = แม่แบบ v2 ตั้งแต่ต้น (`build2()` ใน `tools/clip_prompts.py`)
แม่แบบนี้แก้อาการ 'ทิศทางมั่ว เดินหมุน' ของคลิปบาสเทต / จิ้งจอกชุดแรก:
1. `Static camera, no camera movement.` + มุมของทิศนั้นแบบบอกให้ทำ (S keeps facing the viewer in every frame · SE / NE keeps this same angle · E stays in this same side view · N his back stays toward the viewer) + 'on the same spot in the middle of the frame and at the same size' · NE 'we see mostly his back and his mane, and only the edge of his cheek shows' · N 'his face stays hidden'
2. ท่า:
   - ยืน: หายใจ ยืนเก๊กนิดๆ แผงคอ ชายเสื้อโค้ต ของที่ระลึก หาง ไหวเบาๆ · มุมหน้าหูกระดิกครั้งเดียว
   - เดินย่ำอยู่กับที่: treadmill ~2 ก้าว/วิ ตัวอยู่จุดเดิมมุมเดิม มีดถือต่ำฝั่งเดิม
   - แทงมีดเร็ว: ดึงมีดมาข้างสะโพก → แทงไปทางที่หันระดับอก แขนเหยียดแต่ศอกงอนิด → ค้างนิด → มีดกลับถือต่ำ ยืนนิ่ง · ไม่ก้าว · มุมหลังแขนกับมีดโผล่ข้างตัว
   - ท่าโจรสลัดอวดของ: ชูมีดข้างหัวใบชี้ขึ้น + อีกมือแบกางนิ้วข้างหัว (มุมข้าง = มือแบหน้าอก) หูตั้ง ค้าง ~1 วิ · แขนชิบิสั้น → เขียนแค่ 'ข้างหัว' (เขียน 'เหนือหัว' โมเดลจะยืดแขน)
3. หน้า (มุมหน้า: ตาเปิดตลอด ยิ้มเจ้าเล่ห์เห็นเขี้ยว แถบม่วงที่สันจมูก) + ดีไซน์ย่อ (ต่างหู โค้ตแดงเลือดหมู สายคาด ผ้าคาดเอว ของที่ระลึก กล้องส่องทางไกล มีดกั่นเปลือกหอยทอง)
4. ลุค: `Same rendering as the picture: soft toon shading with rounded volume and clean dark-brown outlines … not photorealistic, not flat` (ไม่ใช้คำ '3D game model' — โมเดลวิดีโอชอบทำเป็นคลิปหมุนโชว์)
5. พื้นเขียวเรียบ ไม่มีเงา มีแค่ตัวเขาในภาพ · 'Nothing glows' ห้ามแสงที่ใบมีด แฟลช ประกาย อนุภาค ควัน เส้นแสง เส้นความเร็ว เวทมนตร์ ตัวหนังสือ · ไม่เอ่ยชื่อของในชีต (ร่างเงา คริสตัลรอยแยก) ในประโยคห้าม — เอ่ยแล้วโมเดลอาจวาดออกมา (เอฟเฟกต์ทั้งหมดใส่ในเกม: `hyena_vfx.js`)
6. ย้ำท้าย: `From the first frame to the last he stays on the same spot, at the same size, seen from the same angle as in the picture.`
- ทุกกล่องยาว ~1,700–2,100 ตัวอักษร (ไม่เกิน 2,000) · ท่าตีไม่ใช้คำ stab / strike / attack / slash (ชุดก่อนๆ คำพวกนี้ทำให้โมเดลวาดรอยฟัน / แสงวาบติดมา)

## ฝั่งของมีด (ตรงกับภาพยืนที่ได้แล้ว)
| มุม | มีด (มือขวา) ตอนยืน | ชูมีด (buff) | อีกมือ (buff) |
|---|---|---|---|
| S หน้าตรง | ถือต่ำข้างต้นขา **ซ้ายของภาพ** ใบชี้ลง | ข้างหัว ซ้ายของภาพ | ข้างหัวอีกฝั่ง |
| SE เฉียงหน้า | ถือต่ำข้างต้นขา **ซ้ายของภาพ** | ข้างหัว ซ้ายของภาพ | ข้างหัวอีกฝั่ง |
| E ข้าง | ถือต่ำหน้าต้นขา ใบชี้ลงเฉียงหน้า | ข้างหัว | หน้าอก |
| NE เฉียงหลัง | ถือต่ำข้างต้นขา **ขวาของภาพ** | ข้างหัว ขวาของภาพ | ข้างหัวอีกฝั่ง |
| N หลัง | ถือต่ำข้างต้นขา **ขวาของภาพ** | ข้างหัว ขวาของภาพ | ข้างหัวอีกฝั่ง |

บอกฝั่งผิด = โมเดลหมุนตัวให้มีดไปอยู่ฝั่งที่พรอมต์บอก · ต่างหูไม่ได้ระบุฝั่ง (ยึดตามภาพ)

## วิธีใช้ (สำคัญ)
- **แนบภาพให้ตรงกล่อง**: S = หน้าตรง มองกล้อง · SE = ตัวเอียงไปทางขวาล่าง · E = ข้าง หันขวา · NE = เฉียงหลัง เห็นขอบแก้มนิดเดียว · N = หลังตรง ไม่เห็นหน้า — แนบผิดมุม = โมเดลหมุนตัวไปหามุมที่พรอมต์บอก
- คลิปละ **5 วิ** (ยาวกว่านี้ยิ่งเพี้ยน)
- ถ้าแอปมีช่อง **เฟรมสุดท้าย / end frame**: ใส่ภาพยืนรูปเดียวกันอีกช่อง → คลิปต้องจบท่าเดิม มุมเดิม (กันหมุน + วนลูปเนียน) ใช้ได้ทั้ง 4 ท่า · ถ้าท่าเดินออกมาขยับน้อยไป ลองแบบไม่ใส่
- ถ้าแอปมีปุ่ม **กล้องนิ่ง / fixed camera / static camera**: เปิด
- **ลองทิศ S ก่อน** (ยืน + เดิน) ถ้าโอเคค่อยทำที่เหลือ · ถ้าหมุน / ต่างหู / ของที่ระลึกย้ายที่ / มีดเปลี่ยนรูป: ส่งคลิปที่เพี้ยนมา 1 ตัว
- ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → แทง → ชู
- ถ้าคลิปไหนตัวหลุดขอบภาพ (มีดชูข้างหัว / แขนแทง): ย่อภาพยืนก่อนทำคลิป (`python3 -I tools/dir8cut.py startv <โฟลเดอร์> <ทิศ>=<ภาพ> size=1024 feet=.88 ht=460 clean=0` ทีละมุม) หรือส่งภาพมาให้ย่อ""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- ตัวละครยังไม่มีในเกม: ต้องมี `char_hyena.js` ก่อน (สกิลตาม `HYENA_SKILLS_TH.md`, ตอบคำถามเจ้าของในนั้นก่อน) · คลิปตัดเก็บไว้ก่อนได้
- ตัดด้วย `tools/cliphero.py` + แผนใหม่ `tools/clips/hyena25_plan.json` (ดู `jaguar25_plan.json` / `cat25_plan.json`: frames ช่วงลืมตา, เลี่ยงเฟรมที่โมเดลแอบใส่แสง / รอยวง, perDir, scaleFix, breath) → **ไฟล์ใหม่ `assets_hyena.js`** (prefix ใหม่ เช่น HYN) โหลดเฉพาะ `?char=hyena` + ตาราง MB หน้าโหลด
- **เวลาเฟรม:** ตัวใหม่ยังไม่เคย bench → ใช้เวลาเดียวกับ `assets.js` (มาตรฐานที่ฮีโร่ส่วนใหญ่ถูก bench) แล้วค่อย bench ทีหลัง:
  - attack 12 เฟรม 900 ms · S [80,50,90,50,50,50,70,200,50,50,50,110] contact 6 (370 ms) · SE [50,50,190,70,90,50,50,50,50,50,90,110] contact 4 (360) · E [80,50,50,100,50,120,60,120,50,50,50,120] contact 6 (450) · NE ใช้เวลาของ E (atkRemap {} เพราะมีคลิป NE เอง) · N [110,120,50,50,70,50,120,70,50,50,50,110] contact 6 (450) · เฟรม contact = แขนเหยียดสุด ปลายมีดอยู่หน้าสุด
  - buff 12 เฟรม 1.4 วิ peak 7 · S [170,50,50,230,50,110,390,50,50,50,50,150] · E [70,50,50,50,50,70,170,580,50,50,50,160] · NE [80,60,50,50,50,50,120,160,480,60,60,180] · N [130,50,50,50,50,110,260,450,60,50,50,90] · SE 6 เฟรม [220×6] peak 3 → เฟรม peak = ชูมีดสุด
  - walk 8 × 100 ms · idle 12 เฟรม 2.4 วิ · hurt 7 เฟรม 550 ms
- **socket:** ปลายใบมีดคริสตัลม่วง (head) + โคนใบที่กั่นทอง (grip) ทุกเฟรมของ attack / buff → ใช้ตัวเลือก `blade` ของ cliphero (ทำไว้สำหรับมีดคู่จากัวร์: ใบม่วง / ดำยาวบาง) + `fix` ด้วยตาตรงที่เบลอ · เอฟเฟกต์ใน `hyena_vfx.js` (แทง เส้นด้าย ไพ่ ท่าขโมย) ควรออกจาก socket นี้
- **ขนาด:** วัด `CHAR_SCALE.hyena` ให้ยืนสูงเท่ามาตรฐาน (ถึงปลายหู ไม่รวมแผงคอที่ตั้ง) + เพิ่ม `HERO_SIZE.hyena` (สัดส่วนเท่าแมวโรนิน ~.75 — ถามเจ้าของด้วยเครื่องปรับขนาด)
- **หน้า HUD:** ภาพยืนไม่ได้เก็บใน repo (เจ้าของสั่ง) → ตัดหัวจากเฟรมแรกของคลิปยืน S เป็น `assets/heroes/hyena/face25.webp` + window.HUD_FACE · หน้าเลือกตัว = ภาพใหญ่จากชีต (`tools/bigpose_cut.py` → `select.webp`, SELA + SELV)
- ยังไม่มี: ท่าพิเศษมุมเดียว (ร่างเงาโผล่ ม้วนตัวหลบ ตีลังกา โยนมีด — แบบแมว / จากัวร์), ท่านั่ง 8 มุม, ไอคอนสกิล, พื้นหลังผังสกิล""")

def build2(h, d, a):
    """Compact 'lock first' prompt (H['v2'], owner 2026-11-27: the bastet25 v1 clips turned and walked off in every
    direction): camera + view lock, motion, face / design line, look, effects, the lock again. fmt values are per direction
    dicts or (front, back) tuples like in build()."""
    V = HEROES[h]['v2']; back = d in BACK
    ex = {k: (v[d] if isinstance(v, dict) else v[1 if back else 0]) for k, v in V.get('fmt', {}).items()}
    return ' '.join([V['lock'][d], V['act'][a].format(spos=V['spos'][d], **ex), V['keep'][d], V['look'], V['fx'], V['end']])

# Odin's Raven 2.5D = the owner's raven ARCHER (2026-11-27: 10:58 'อยากได้เป็นแนวนักธนู' + an archer reference picture,
# 11:36 his own design sheet assets/heroes/raven/sheet_archer.webp, 11:39 'ดูเป็นการ์ตูนไปหน่อย' -> a 2.5D SE test box in
# RAVEN_LOOK_PROMPTS_TH.md, 11:51 the 2.5D SE picture = assets/heroes/raven/view25_SE.webp -> the S / E / NE / N view boxes).
# Written on the SE view (start frame raven25_2_SE.png = startv 1024 ht 490 feet .88): re-read the face / back / bow-side lines
# against the other four views when they come, then send their boxes. The bow is in his LEFT hand in every view (the sheet's
# back view has it on the other side); the actions never name a hand (the start frame decides). Attack = an EMPTY bowstring
# drawn to the cheek, held, let go: the game draws the arrows of light (silver, Muninn violet, Huginn frost, Gungnir gold) -
# video models bake flying arrows, streaks and flashes, and a nocked arrow would have to vanish. Buff = the bow lifted only as
# far as the arm reaches (chibi arms get stretched by 'above his head') + wings half open; the game holds the peak for casts,
# Wing Parry holds buff frame 2, Huginn plays buff 0 … peak. Lessons kept: 2.5D look, eyes open, no walking toward the camera,
# no shoot / fire / attack words, plain green air in front of the bow, the blue runes on the bow never glow (they still
# glow a little in the SE picture), no feathers / runes / birds in the air.
HEROES['raven25'] = dict(
  title='อีกาแห่งโอดิน 2.5D (นักธนูอีกา แบบโมเดล 3D มองจากด้านบน · Raven Archer 2.5D)',
  who='the little raven archer in this picture', P='He', p='he', pos='his', weapon='bow',
  look="Keep the exact look of the picture: a stylized 3D game model with soft toon shading and clean thin dark-brown "
       "outlines, the same colours and the same feather, fur, cloth, leather and gold textures — not photorealistic and not "
       "a flat drawing. The camera keeps looking down at him from above at the same angle as in the picture.",
  face="Keep his face exactly as in the picture: the same round golden-yellow eyes under the same cream feather brow "
       "stripes, the same thick dark grey hooked beak, closed, and the same stern, focused look; his eyes stay open the "
       "whole time.",
  back_face={'NE': "We see him mostly from behind: the back of his big spiky crest, the cream fur collar, his folded "
                   "purple-black wings and the red scarf panel with its gold knot emblem; of his face only the edge of his "
                   "cheek and the tip of his beak on the right, as in the picture; his face never turns toward us.",
             'N': "We only see the back of his big spiky crest, the cream fur collar, his folded purple-black wings and the "
                  "red scarf panel hanging down his back, as in the picture; his face never turns toward us."},
  keep={d: ("His big spiky crest with the cream brow stripes, the red scarf, the cream fur collar, the round gold brooch, "
            "the navy tunic with its crossed straps, the belt with its square silver buckle and the three cream feather "
            "charms, the navy skirt with gold knots and its cream fur hem, the quilted bracers with gold bands, his folded "
            "wings, the cream fur bands at his knees, the gold ankle bands, the quiver of arrows on his back and the tall "
            "gold bow with its blue rune marks stay exactly the same.") for d in ('S', 'SE', 'E')}
       | {d: ("His big spiky crest, the cream fur collar, the red scarf panel with its gold knot emblem, his folded "
              "purple-black wings, the quiver of arrows on his back, the cream fur bands at his knees, the gold ankle bands "
              "and the tall gold bow stay exactly the same.") for d in ('NE', 'N')},
  spos={'S': 'upright at his side', 'SE': 'upright at his side', 'E': 'upright in front of him',
        'NE': 'upright at his side', 'N': 'upright at his side'},
  blink=", and he tilts his head a little",
  vis=" The upper half of the bow stays visible above and beside his head while he aims, and so does the elbow of his "
      "drawing arm.",
  fmt={'pvis': (" The raised bow and his half-open wings stay inside the frame.",
                " The raised bow and his half-open wings stay visible and inside the frame while he holds the pose.")},
  inframe="his whole body, his whole crest, the whole bow, the quiver with its arrows and the end of his scarf stay inside "
          "the frame.",
  nofx="No shadow, no flash, no glow, no light around the bow (its blue rune marks stay plain painted lines), no arrow on "
       "the string or in the air, no sparkles, no particles, no smoke, no flying feathers, no runes in the air, no birds, no "
       "light trails, no streaks of colour, no motion lines, no magic effects, no symbols, no text.",
  act={
   'idle': "Idle loop of {who}. {facing} He stands in a calm, ready stance holding his tall gold bow {spos} in one hand, "
           "his other hand relaxed at his side, and breathes slowly: his chest feathers rise and fall, his spiky crest, the "
           "cream feather charms on his belt and the end of his red scarf stir a little{blink}. The last frame matches the "
           "first frame so the clip loops.",
   'walk': "Walk loop of {who}. {facing} He walks in place, like on a treadmill, toward the way he is facing: light, quick "
           "bird steps (about two steps per second) on his taloned feet, the bow held {spos} in one hand and moving along "
           "with him, his crest bouncing a little, the end of his red scarf, the feather charms and his folded wings "
           "swaying. He does not move across the frame, he does not come closer to the camera or move away from it, and the "
           "ground does not move. The last frame matches the first frame so the clip loops.",
   'attack': "Bow draw of {who}. {facing} He raises the bow in front of him, the arm that holds it stretched out toward the "
             "way he is facing and the bow upright, and with his other hand pulls the empty bowstring back to his cheek — "
             "there is no arrow on the string. He holds that full draw perfectly still for a moment, then lets go: the "
             "string snaps back to the bow and his drawing hand springs back a little past his cheek, fingers open. He "
             "holds that pose for an instant, then lowers the bow to hold it {spos} again, returns to his starting pose and "
             "stands still for the rest of the clip. The whole move takes about one and a half seconds. His feet stay in "
             "place.{vis} Nothing leaves the bow: it keeps its size and shape, and the air in front of it stays empty and "
             "plain green in every frame. Clean outlines in every frame, no motion blur.",
   'buff': "Rune call of {who}. {facing} He lifts his bow up high with the hand that holds it, upright, only as far as his "
           "arm reaches, and his folded wings open halfway out behind him; his other hand opens out low beside him, palm up, "
           "and he looks up at the bow. He holds that pose still for about one second, then folds his wings back down, "
           "lowers the bow to hold it {spos} again, returns to his starting pose and stands still for the rest of the clip. "
           "His feet stay on the ground.{pvis} Clean outlines in every frame, no motion blur."},
  dirname={'S': 'หน้าตรง', 'SE': 'เฉียงหน้า หันขวา', 'E': 'ข้าง หันขวา', 'NE': 'เฉียงหลัง หันขวา', 'N': 'หลัง'},
  actname={'idle': 'ยืน (idle · วนลูป)', 'walk': 'เดิน (walk · วนลูป)',
           'attack': 'ง้างธนูปล่อยสาย (attack · ยิงปกติ + สกิลที่ใช้ท่าตี — เฟรมปล่อยสาย = จังหวะโดน · ยิงรัวเกมเล่นช่วงง้างเต็ม → ปล่อย ซ้ำ)',
           'buff': 'ชูธนูกางปีก (buff · บัฟ / ร่ายรูน / ฮูกินน์ / อัลติ — เกมค้างเฟรมชูสุดตอนร่าย · Wing Parry ค้างเฟรมปีกเริ่มกาง)'},
  start='raven25_{n}_{d}.png',
  header="""เจ้าของ 2026-11-27: 10:58 อยากได้อีกาแนวนักธนู → 11:36 ส่งชีตดีไซน์ของตัวเอง (`assets/heroes/raven/sheet_archer.webp`) → 11:39 'ดูเป็นการ์ตูนไปหน่อย' → กล่องภาพ 2.5D มุม SE → 11:51 ส่งภาพ 2.5D มุม SE (`assets/heroes/raven/view25_SE.webp`) → ขอภาพยืนอีก 4 มุมแล้ว (พรอมต์: `RAVEN_LOOK_PROMPTS_TH.md` หัวข้อ 'ภาพยืน 2.5D อีก 4 มุม') · ลุคหอกเดิม / สปรายต์หมาป่าตัวแทนไม่เกี่ยวกับไฟล์นี้

## ลำดับงาน
1. **ภาพยืน 2.5D 5 มุม** — SE มาแล้ว · S / E / NE / N รอภาพ → `assets/heroes/raven/view25_<ทิศ>.webp`
2. **ภาพตั้งต้น** `raven25_<n>_<ทิศ>.png` — ตัดทีละมุม (คำสั่งข้างล่าง) · SE ส่งแล้ว (ไม่เก็บใน repo)
3. **คลิป 20 ตัว** — พรอมต์ในไฟล์นี้ · ทิศ SE ส่งแล้ว · อีก 4 ทิศ: อ่านประโยคหน้า / มุมหลัง / ฝั่งที่ถือธนู เทียบภาพจริงก่อน แก้ที่สคริปต์ รันใหม่ แล้วค่อยส่ง

## ภาพตั้งต้น
- `raven25_<n>_<ทิศ>.png` 1024×1024 · ตัวสูง 490 px (ยอดหงอนถึงปลายกรงเล็บ — ธนูไม่สูงกว่าหงอน) · เท้าที่ 88 % · มุม SE: เหนือหัวว่าง .84 เท่าตัว ซ้าย .65 ขวา .68 (ภาพ 2.5D ของเจ้าของเอง .48 / .45 / .50 — แคบไปสำหรับชูธนูกางปีก) · ในคลิป 480p ตัวสูง ~230 px
```
V=assets/heroes/raven; python3 -I tools/dir8cut.py startv <โฟลเดอร์> SE=$V/view25_SE.webp size=1024 feet=.88 ht=490 clean=0
```
→ start_SE.png → ตั้งชื่อ raven25_2_SE.png · **รันทีละมุม** (S= / E= / NE= / N=) ให้ทุกมุมตัวสูง 490 เท่ากัน (ภาพจาก ChatGPT แต่ละมุมขนาดไม่เท่ากัน) · clean=0 (ไม่มีสีเขียวบนตัว: ช่องระหว่างสายกับคันธนู และระหว่างลูกธนูในกระบอก เป็นพื้นหลังจริง)

## วิธีใช้
แนบภาพตั้งต้นของทิศนั้น + วางพรอมต์ทีละตัว → 4 คลิปต่อทิศ (ยืน · เดิน · ง้างธนู · ชูธนู) · คลิปละ 3–5 วิ · ไม่ต้องทำทิศซ้าย (เกมกลับด้านเอง) · ส่งกลับเรียง S → SE → E → NE → N ทิศละ ยืน → เดิน → ง้าง → ชู (สลับได้)

## กติกาที่อยู่ในทุกพรอมต์ (บทเรียนจากคลิปหมาป่า / จากัวร์ / แรด / แมว / บาสเต็ด / แกะ + พรอมต์นกฮูก)
- ประโยคบอกทิศขึ้นต้นทุกพรอมต์ · มุมหลัง (NE, N) เห็นแค่หลังหงอน ผ้าพันคอแดงห้อยหลัง กระบอกธนู ปีก — หน้าไม่หันมา (NE เห็นขอบแก้ม + ปลายจะงอยปากด้านขวา)
- ประโยคลุค 2.5D (คีย์ `look`) + กล้องมองลงจากด้านบนมุมเดิม · **ลืมตาตลอด** · เดิน: ไม่เข้าหา / ถอยห่างกล้อง
- ตี = ยกธนูเหยียดแขนไปทางที่หัน ดึง**สายเปล่า**ถึงแก้ม (ไม่มีลูกธนูบนสาย — เกมวาดลูกธนูแสงเอง: เงิน / ม่วงมูนิน / ฟ้าฮูกินน์ / ทองกุงนีร์ แบบท่าในชีต) ค้างเล็งนิ่ง ปล่อยสาย มือดีดออก ค้างนิด ลดธนู · ไม่มีอะไรหลุดจากธนู อากาศหน้าธนูเขียวเรียบ (โมเดลชอบใส่ลูกธนูพุ่ง เส้นความเร็ว แฟลช) · ไม่ใช้คำ shoot / fire / attack · มุมหลัง: ครึ่งบนของธนูกับศอกมือที่ดึงสายต้องเห็นข้างหัว
- ร่าย = ชูธนูขึ้นสูง**แค่สุดแขน** (เขียนว่าเหนือหัวโมเดลจะยืดแขนชิบิ) + ปีกกางครึ่ง มือว่างแบต่ำข้างตัว มองธนู ค้าง ~1 วิ
- อักษรรูนสีฟ้าบนธนูเป็นเส้นสีเรียบ ไม่เรืองแสง (ภาพ 2.5D ยังเรืองนิดๆ) · ห้ามขนนกปลิว รูนลอย นก แฟลช เส้นความเร็ว สัญลักษณ์ · ไม่ระบุมือซ้าย / ขวาในตัวคำสั่งท่า (ภาพตั้งต้นบอกเอง: ธนูอยู่มือซ้ายทุกมุม)""",
  footer="""## ตอนคลิปมาถึง (โน้ตสำหรับแชตที่ทำต่อ)
- อีกาตอนนี้ใช้ร่างหมาป่าเก่า `assets.js` เป็นตัวแทน (CHAR_FILTER.raven สีมืด) → **ไฟล์ใหม่ `assets_raven.js`** prefix ใหม่ เช่น `RVN` (ยังไม่มีใครใช้ · char_raven.js ใช้ชื่อ RV / RVC / RB อยู่) โหลดเฉพาะ `?char=raven` แบบ BST_ART / RH_ART + สวิตช์ URL เทียบร่างเก่า · CHAR_FILTER.raven = '' · ตาราง MB หน้าโหลด · `atkRemap {}` (มีคลิป NE จริง แต่ให้แถว NE ใช้เวลาเฟรมของ E แบบหมาป่า 2.5D) · เช็ก `python3 tools/fxlab.py hits raven` ก่อน / หลัง (FXSEED + o.sure)
- **เวลาเฟรมเท่า `assets.js`** (อีกาถูก bench บนร่างนี้):
  - attack 12 เฟรม 900 ms · S [80,50,90,50,50,50,70,200,50,50,50,110] contact 6 (370 ms) · SE [50,50,190,70,90,50,50,50,50,50,90,110] contact 4 (360) · E และ NE [80,50,50,100,50,120,60,120,50,50,50,120] contact 6 (450) · N [110,120,50,50,70,50,120,70,50,50,50,110] contact 6 (450) · **เฟรม contact = ปล่อยสาย** (สายดีดกลับ มือเปิด) · contact−2 / −1 = ง้างเต็มนิ่ง — ยิงรัว `vThrusts` เล่น contact−2 … contact+1 ซ้ำ · นัดเดียวเริ่ม contact−3 · ร่างมูนิน (`munOv` pose 'atk') เล่น contact−2 … +1 · Shadow Swap ต่อจากแถวเดินที่ contact−2
  - buff 12 เฟรม 1.4 วิ peak 7 · S [170,50,50,230,50,110,390,50,50,50,50,150] (1,050 ms) · E [70,50,50,50,50,70,170,580,50,50,50,160] (510) · NE [80,60,50,50,50,50,120,160,480,60,60,180] (460) · N [130,50,50,50,50,110,260,450,60,50,50,90] (700) · SE 6 เฟรม [220×6] peak 3 (660) · เฟรม peak = ชูธนูสุด ปีกกางครึ่ง · **เฟรม 2 = ปีกเริ่มกาง** (Wing Parry ค้างเฟรมนี้ทั้งท่า) · ร่างฮูกินน์เล่นเฟรม 0 … peak ใน 0.5 วิ
  - walk 8 × 100 ms (Raven Dive เล่นแถวเดินเร็ว) · idle 12 เฟรม 2.4 วิ · hurt 7 × 70 ms
- **socket:** ลูกธนูควรออกจากด้ามธนู → จุดด้ามแดง (crimson grip) ทุกเฟรมของ attack / buff (`orbFix` อ่านด้วยตา หรือหาก้อนแดงเข้มที่ไม่ใช่ผ้าพันคอ) · ตอนนี้ `vTip()` = จุดตายตัว 22 px หน้าตัว
- **ขนาด:** `HERO_SIZE.raven` .63 คงไว้ · วัด CHAR_SCALE จากยอดหงอนถึงปลายกรงเล็บ (ธนูไม่สูงกว่าหงอน)
- **หน้า HUD:** ตัดหัวจาก `view25_SE.webp` หรือเฟรมแรกคลิปยืน S → `assets/heroes/raven/face25.webp` + window.HUD_FACE · หน้าเลือกตัวตอนนี้เป็นเงา '?' → ภาพใหญ่ซ้ายของชีต (`tools/bigpose_cut.py` → `tools/select_cut.py`, SELA + SELV raven)
- **ชุดสกิลยังเป็นหอก** (Rune Spear ระยะ 90 · Memory Thrust · Twin Crescent · Shadow Swap · Gungnir Throw / Combo · RvThrust = เส้นแทงหอก) → ตอนใส่สปรายต์: เปลี่ยนเป็นธนู (BASIC_RANGE ระยะยิง · RvThrust → ลูกธนูวิ่ง · ชื่อ / คำอธิบาย / ไอคอน SVG · `tools/skill_shapes.py` · `tools/qa/ranges.py`) แล้ว bench ใหม่ตามบทบาท (A damage / B mage)
- **สีร่างแยก:** มูนิน = ภาพตัวเองโทนม่วงเข้ม (`MUN_FLT`) — ขนอีกาใหม่ม่วงอยู่แล้ว → ปรับให้มูนินเป็นเงาดำขอบม่วงเรือง ให้แยกจากตัวจริง · ฮูกินน์ฟ้าเย็น (`HUG_FLT`) ใช้ได้
- ยังไม่มี: ท่าเสริมมุมเดียว (แบบจากัวร์ / หมาป่า), ท่านั่ง 8 มุม, ไอคอนสกิล (โค้ด SVG), พื้นหลังผังสกิล""")

def build(h, d, a):
    H = HEROES[h]; back = d in BACK
    if 'v2' in H:
        return build2(h, d, a)
    ex = {k: (v[d] if isinstance(v, dict) else v[1 if back else 0]) for k, v in H.get('fmt', {}).items()}
    txt = H['act'][a].format(who=H['who'], facing=facing(d, H['P'], H['p'], H['pos']), spos=H['spos'][d],
                             blink='' if back else H['blink'], vis=H['vis'] if back else '', **ex)
    face = H['back_face'][d] if back else H['face']
    return ' '.join([txt, face, H['keep'][d], tail(H['P'], H['pos'], H['weapon'], H.get('nofx'), H.get('inframe'), H.get('look'))])

def doc(h):
    H = HEROES[h]
    out = ['# %s — พรอมต์คลิปท่า 20 ตัว (image-to-video)' % H['title'], '',
           '_ไฟล์นี้สร้างจาก `python3 tools/clip_prompts.py %s` — แก้ข้อความที่สคริปต์แล้วรันใหม่ อย่าแก้ไฟล์นี้ตรงๆ_' % h, '',
           H['header'], '']
    for n, d in enumerate(DIRS, 1):
        st = H['start'] if isinstance(H['start'], dict) else dict.fromkeys(('idle', 'walk', 'attack', 'buff'), H['start'])
        files = list(dict.fromkeys(st[a].format(n=n, d=d) for a in ('idle', 'walk', 'attack', 'buff')))
        out += ['## %d. %s — %s · แนบ %s' % (n, d, H['dirname'][d], ' / '.join('`%s`' % f for f in files)), '']
        for a in ('idle', 'walk', 'attack', 'buff'):
            out += [H['actname'][a] + (' · แนบ `%s`' % st[a].format(n=n, d=d) if len(files) > 1 else ''), '```', build(h, d, a), '```', '']
    out += [H['footer'], '']
    return '\n'.join(out)

def pbuild(h, k):
    """One extra-pose clip prompt: the hero's face / keep / look / no-effect lines unless the clip replaces them."""
    H, X = HEROES[h], POSES[h]['clips'][k]; d = X.get('d', 'SE'); back = d in BACK
    ex = {kk: (v[d] if isinstance(v, dict) else v[1 if back else 0]) for kk, v in H.get('fmt', {}).items()}
    ex.update(X.get('fmt', {}))
    txt = X['text'].format(who=H['who'], facing=facing(d, H['P'], H['p'], H['pos']), spos=H['spos'][d], **ex)
    face = X.get('face') or (H['back_face'][d] if back else H['face'])
    return ' '.join([txt, face, X.get('keep') or H['keep'][d],
                     tail(H['P'], H['pos'], H['weapon'], X.get('nofx') or H.get('nofx'), X.get('inframe') or H.get('inframe'),
                          H.get('look'), X.get('stay'))])

def pdoc(h):
    P = POSES[h]; C = P['clips']; S = P.get('still')
    rows = [(c['n'], c['th'], c['use'], c['prio']) for c in C.values()] + ([(S['n'], S['th'], S['use'], S['prio'])] if S else [])
    out = ['# %s' % P['title'], '',
           '_ไฟล์นี้สร้างจาก `python3 tools/clip_prompts.py %s poses` — แก้ข้อความที่สคริปต์แล้วรันใหม่ อย่าแก้ไฟล์นี้ตรงๆ_' % h, '',
           P['header'], '', '## ลำดับ', '', '| # | ท่า | ใช้กับ | ความสำคัญ |', '|---|---|---|---|']
    out += ['| %s | %s | %s | %s |' % r for r in rows]
    out += ['', P['clipsHead'], '']
    for k, c in C.items():
        out += ['### %s %s' % (c['n'], c['th']), 'ใช้กับ %s · เกมใช้เฟรม: %s' % (c['use'], c['frames']), '', '```', pbuild(h, k), '```', '']
    if P.get('clipFix'):
        out += [P['clipFix'], '']
    if S:
        out += [S['head'], '', '### %s %s' % (S['n'], S['th']), 'ใช้กับ %s · %s' % (S['use'], S['attach']), '', '```', S['box'], '```', '',
                S['fixes'], '']
    out += [P['footer'], '']
    return '\n'.join(out)

def sdoc(h):
    P = SHEETS[h]; B = P['boxes']; S = P.get('sit')
    rows = [(b['n'], b['th'], b['use'], b['prio']) for b in B.values()] + ([(S['n'], S['th'], S['use'], S['prio'])] if S else [])
    out = ['# %s' % P['title'], '',
           '_ไฟล์นี้สร้างจาก `python3 tools/clip_prompts.py %s sheets` — แก้ข้อความที่สคริปต์แล้วรันใหม่ อย่าแก้ไฟล์นี้ตรงๆ_' % h, '',
           P['header'], '', '## ลำดับ', '', '| # | แผ่น | ใช้กับ | ความสำคัญ |', '|---|---|---|---|']
    out += ['| %s | %s | %s | %s |' % r for r in rows]
    out += ['', P.get('boxHead', '## กล่องพรอมต์ (ภาษาอังกฤษ วางทีละกล่อง · แนบรูปที่ 1 ทุกกล่อง)'), '']
    for k, b in B.items():
        out += ['### %s %s' % (b['n'], b['th']), 'ใช้กับ %s · เกมใช้เฟรม: %s' % (b['use'], b['frames'])]
        out += (['แนบ: ' + b['attach']] if b.get('attach') else []) + ['', '```', b['box'], '```', '']
    out += [P['fixes'], '']
    if S:
        out += [S['head'], '', '### %s %s' % (S['n'], S['th']), 'ใช้กับ %s · %s' % (S['use'], S['attach']), '', '```', S['box'], '```', '',
                S['fixes'], '']
    out += [P['footer'], '']
    return '\n'.join(out)

# ---- Golden Sheep 2.5D extra pose sheets (owner 2026-11-28 22:15 'ขอพร้อมท่าเสริมของแกะ'): ChatGPT picture sheets like the
# kitsune's / Bastet's. In char_sheep.js the basic attack is sSwing (the staff-swing clip) and almost every skill is sBurst →
# buffAct = the ONE 'staff raise' clip (27 actives); Woolly Hop plays the walk row ×3, Light Ball holds the raise peak and then
# the swing contact, Sun Chariot replays three swing contacts. One-view gesture sheets (front three-quarter, staff in her RIGHT
# hand on the LEFT of the picture as in her 2.5D SE view) + hurt / KO in 4 views + sit in 8. Things the game draws itself
# (light balls, beams, golden thread, wool shields, columns, notes, sirens, the ram, the cauldron's brew, the Fleece) are never
# named: the air / ground stays plain green.
_SSTY = ("Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered "
         "with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in "
         "2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin "
         "bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, "
         "glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her "
         "chibi proportions exactly as in the picture.")
_SLOOK = ("Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a "
          "gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small "
          "blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A "
          "white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun "
          "buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her "
          "hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold "
          "ankle cuffs with blue diamonds and brown sandals.")
_SSTAFF = ("Her staff, in every frame: a brown wooden staff about as tall as she is, with gold bands and a short gold point at "
           "the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always "
           "the same size and shape, never bent and never shorter; never a second staff. Unless a frame says otherwise she "
           "holds it in her RIGHT hand.")
_SRULE = ("Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.")
_SVIEW = ("View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face "
          "turned toward the lower right of the picture. Her RIGHT hand with the staff is on the LEFT side of the picture; "
          "her free LEFT hand is on the right side of the picture.")
_SVIEW4 = _KVIEW4
_SUSE = ("Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows "
         "exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. "
         "Copy her look and the rendering exactly, but not the standing pose.")
_SUSEALL = _KUSEALL
_SNOFX = ("No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no "
          "hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, "
          "no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose "
          "alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.")
def _sbox(what, n, grid, pct, frames, after='', view=_SVIEW, use=_SUSE, staff=None, nofx=_SNOFX):
    lay = ("Layout: landscape 1536×1024, " + _GRID25[grid] % n + ", the sheep girl the same size in every frame — when she "
           "crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her "
           "feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: "
           "standing up straight, from her horn tips to her sandals, she would be only about %d%% of a frame's height." % pct)
    sty, cam = (_bpl(_SSTY), _bpl(_BCAM)) if use is _SUSEALL else (_SSTY, _BCAM)
    L = ["2.5D game sprite sheet of the little golden sheep priestess — %s." % what, use, sty, cam, _SLOOK,
         staff or _SSTAFF, _SRULE, view, lay, 'Frames:'] + ['%d. %s' % (i + 1, f) for i, f in enumerate(frames)]
    if after:
        L.append(after)
    return '\n'.join(L + [_BBG, nofx])
_SHS = {}
_SHS['hop'] = dict(n='①', th='ท่ากระโดดตัวฟู (6 เฟรม)', prio='สำคัญ',
  use='Woolly Hop — ตอนนี้ใช้แถวเดินเร่ง ×3 แล้วไถลไป',
  frames='1 ย่อ → 2 ถีบตัว → 3–4 ลอย → 5 ลงพื้น → 6 ลุก · กระโดดไปข้างหน้าแบบลูกแกะ',
  box=_sbox("a bouncy lamb-like hop forward, 6 frames", 6, '2x3', 45, [
    "Crouch to spring: knees bent deep, body low and leaning forward, the staff held upright against her chest in both "
    "hands, eyes toward the lower right.",
    "Take-off: legs pushing off the ground, her body springing up and forward, the staff lifting with her, her cape and "
    "curly hair swinging down.",
    "Rising: in the air with both knees tucked up like a jumping lamb, the staff held upright in front of her, her cape and "
    "hair floating up, a happy little smile.",
    "Top of the hop: still in the air, legs tucked, the staff held out to the side in her right hand for balance, her free "
    "left arm out to the other side.",
    "Landing: landed lightly on both feet in a small crouch, the bottom of the staff touching the ground beside her, her "
    "cape settling.",
    "Rising from the landing: straightening up into her calm standing pose, the staff upright in her right hand."],
    "Frames 2 to 4 are in the air (feet off the ground): draw them the same size as the other frames and in the middle of "
    "their own frames — the game moves her across the ground itself. She hops forward the way she faces; she does not turn "
    "around and does not do a flip."))
_SHS['point'] = dict(n='②', th='ท่าชี้ไม้เท้าปล่อยเวท (4 เฟรม)', prio='สำคัญ',
  use='Light Ball · Sunbeam of Apollo · Radiant Echo · Golden Thread · Hex of Weakness · Golden Ram · Dream Shatter',
  frames='1 รวมพลังที่ลูกแก้ว (ค้างได้ตอนชาร์จ Light Ball) → 2 ชี้ไม้เท้าไปหน้า (= จังหวะปล่อย) → 3 ค้าง → 4 กลับท่ายืน',
  box=_sbox("pointing her staff forward to send a spell, 4 frames", 4, '2x2', 50, [
    "Gathering: the staff held upright close in front of her chest in both hands, the orb at her eye height, eyes on the "
    "orb, a determined little look; she can hold this pose.",
    "Release: the staff pointed forward toward the lower right with both hands, the orb farthest forward at chest height, "
    "weight on her front foot, her cape and hair swinging forward.",
    "The same release pose a moment later, almost identical — only her hair and cape moved slightly — so frames 2 and 3 "
    "can be held.",
    "Recovering: the staff coming back upright in her right hand, her left hand lowering, standing calm again."],
    "The air in front of the orb stays plain green: nothing leaves it."))
_SHS['plant'] = dict(n='③', th='ท่าปักไม้เท้าลงพื้น (4 เฟรม)', prio='สำคัญ',
  use='Sanctuary · Purifying Light · Blessed Rain · Sleep (กล่อมมังกร) · Thread of Fate',
  frames='1 ยกไม้เท้า → 2 ปักปลายไม้เท้าลงพื้น (= จังหวะวงเวทเกิด) → 3 ค้าง → 4 ยกกลับ',
  box=_sbox("planting the bottom of her staff on the ground to set a holy circle there, 4 frames", 4, '2x2', 50, [
    "Lifting: the staff raised upright in both hands, the gold point at the bottom lifted off the ground in front of her, "
    "chin up.",
    "Planting: the bottom of the staff set firmly on the ground in front of her feet, both hands on the staff, knees "
    "slightly bent, eyes closed in prayer, her cape spreading out behind her.",
    "The same planting pose a moment later, almost identical — so frames 2 and 3 can be held.",
    "Rising: standing up straight again, the staff upright in her right hand, eyes open."],
    "The ground where the staff touches stays plain green: no cracks, no circle, nothing comes out of it."))
_SHS['sing'] = dict(n='④', th='ท่าร้องเพลง (4 เฟรม)', prio='สำคัญ',
  use='Healing Hymn · Lullaby · War Song · Siren call · Charm · Chorus of Sirens',
  frames='1 สูดหายใจ มือแตะอก → 2–3 ร้องเพลง (= จังหวะเวทเกิด สลับได้) → 4 จบเพลง',
  box=_sbox("singing a song, 4 frames", 4, '2x2', 50, [
    "Breathing in: her free left hand on her chest, head tilted back a little, eyes half-closed, mouth closed, the staff "
    "upright in her right hand.",
    "Singing: mouth open in a round singing 'O', eyes closed, head tilted to one side, her free left arm opened out to the "
    "side with the palm up, the staff upright beside her, her cape swaying.",
    "Singing on: the same song a moment later — head tilted to the other side, mouth open, her left hand swaying gently in "
    "front of her chest — so frames 2 and 3 can loop.",
    "Ending the song: mouth closed in a gentle smile, eyes open, a small bow of the head, the left hand back at her side."],
    "Only her voice: no music notes, no sound waves, nothing coming out of her mouth."))
_SHS['throw'] = dict(n='⑤', th='ท่าขว้างหม้อยา (4 เฟรม)', prio='ดี',
  use="Medea's Cauldron (ขว้างหม้อยาเดือด)",
  frames='1 ง้างมือซ้ายไปหลัง → 2 ขว้างไปหน้า (= จังหวะปล่อย) → 3 ตามแขน → 4 กลับท่ายืน',
  box=_sbox("an underarm throw with her free hand, 4 frames", 4, '2x2', 50, [
    "Wind-up: her free left hand swung back low behind her hip, holding nothing, body twisted back a little, the staff "
    "upright in her right hand, eyes toward the lower right.",
    "Throw: her left arm swung forward and up in an underarm throw toward the lower right, the hand open at shoulder "
    "height, weight on her front foot, her cape swinging.",
    "Follow-through: the left arm still reaching forward, the hand open, leaning forward a little.",
    "Recovering: standing calm again, the left hand back at her side."],
    "Her hand is empty in every frame: the game draws the thrown pot itself. The air in front of her stays plain green."))
_SHS['bless'] = dict(n='⑥', th='ท่ากอดขนแกะให้พร (4 เฟรม)', prio='ดี',
  use='ฮีล / โล่ / บัฟ: Divine Channel · Fleece Shield · Aegis of Athena · Hand of Asclepius · Hermes · Golden Shearing',
  frames='1 กอดไม้เท้าห่อตัว → 2 กางแขนเปิดตัว (= จังหวะบัฟติด) → 3 ค้าง → 4 กลับท่ายืน',
  box=_sbox("a blessing: hugging herself, then opening wide, 4 frames", 4, '2x2', 50, [
    "Gathering: she hugs the upright staff against her chest with both arms, eyes closed, shoulders raised, knees slightly "
    "bent, her cape wrapped round her.",
    "Opening: both arms opened wide to the sides, the staff upright in her right hand out to the side, her free left palm "
    "open, chest up, eyes open with a bright smile, her cape and hair flaring outward.",
    "The same open pose a moment later, almost identical — so frames 2 and 3 can be held.",
    "Settling: the arms coming down, the staff upright in her right hand, standing calm."]))
_SHS['sky'] = dict(n='⑦', th='ท่าชูไม้เท้าเรียกฟ้า (4 เฟรม)', prio='ดี',
  use='อัลติ: Blessing of Olympus · Fleece of Colchis',
  frames='1 เงยหน้า → 2–3 ชูไม้เท้าค้าง → 4 ลดไม้เท้าชี้หน้า แล้วกลับท่ายืน',
  box=_sbox("a sky call: raising her staff to the heavens, 4 frames", 4, '2x2', 45, [
    "Looking up: chin raised toward the sky, the staff starting to rise in both hands in front of her.",
    "Calling: the staff lifted straight up in both hands as far as her arms reach, the orb above her horns pointing at the "
    "sky, standing tall on her toes, her cape and hair lifting.",
    "The same calling pose a moment later, almost identical — so frames 2 and 3 can be held.",
    "Bringing it down: the staff lowering forward to point toward the lower right, body leaning forward a little."],
    "The space above her stays plain green except for the staff."))
_SHS['hurt'] = dict(n='⑧', th='ท่าโดนตี (4 มุม)', prio='เสริม',
  use='ทุกครั้งที่โดนตี', attach='ภาพยืน 2.5D ครบ 5 มุม',
  frames='ภาพละ 1 ทิศ: 1 เฉียงหน้า = S + SE · 2 ข้าง = E · 3 เฉียงหลัง = NE · 4 หลัง = N',
  box=_sbox("a hit reaction: the same flinch seen from four sides, 4 frames", 4, '2x2', 50, [
    "Front three-quarter view: she flinches back from a hit coming from the lower right — leaning back, eyes squeezed shut, "
    "mouth open in a small cry, ears flattened, her free left arm raised in front of her face, the staff knocked back in her "
    "right hand.",
    "Side view facing right: the same flinch — leaning back to the left, eyes squeezed shut, her arm raised in front of her "
    "face, the staff knocked back.",
    "Back three-quarter view: the same flinch seen from behind — her curly hair, both horns, the cape with the gold column, "
    "shoulders hunched, the staff tilted.",
    "Back view: the same flinch from behind — shoulders hunched, ears flattened, the cape, the staff tilted."],
    view=_SVIEW4, use=_SUSEALL))
_SHS['ko'] = dict(n='⑨', th='ท่าล้ม KO (4 มุม)', prio='เสริม',
  use='ตอนตายในโหมดเล่น', attach='ภาพยืน 2.5D ครบ 5 มุม',
  frames='ภาพละ 1 ทิศ · ไม้เท้าตกพื้นข้างตัว',
  box=_sbox("knocked out: lying on the ground, the same pose seen from four sides, 4 frames", 4, '2x2', 50, [
    "Front three-quarter view: she lies flat on her front on the ground, knocked out, her head toward the lower right "
    "resting on her folded arms, eyes closed (dizzy little swirl-shut eyes are fine), ears drooping; the staff lies on the "
    "ground beside her.",
    "Side view facing right: the same pose — lying flat on her front with her head on the right, eyes closed, the staff on "
    "the ground beside her.",
    "Back three-quarter view: the same pose — lying flat with her head toward the upper right; we see her back, the cape "
    "with the gold column, her horns and curly hair.",
    "Back view: the same pose — lying flat with her head away from us; we see her hair, horns, the cape and the soles of "
    "her sandals."],
    "Draw her at the same scale as standing: if she stood up she would be about half of a frame's height.",
    view=_SVIEW4, use=_SUSEALL,
    staff=("Her staff: " + _SSTAFF.split('Her staff, in every frame: ')[1].split(' Unless a frame')[0] +
           " In this sheet it lies on the ground beside her; she does not hold it.")))
SHEETS['sheep25'] = dict(
  title='แกะขนทอง 2.5D (แกะทองโฉมใหม่) — ภาพแผ่นท่าเสริม 9 แผ่น + ภาพท่านั่ง 8 มุม',
  boxHead='## กล่องพรอมต์ (ภาษาอังกฤษ วางทีละกล่อง · ①–⑦ แนบภาพยืน 2.5D มุมเฉียงหน้า · ⑧ ⑨ ⑩ แนบครบ 5 มุม)',
  header="""เจ้าของ 2026-11-28 22:15 "ขอพร้อมท่าเสริมของแกะ" → ภาพแผ่นท่าเสริมจาก ChatGPT แบบเดียวกับจิ้งจอก / บาสเทต / แมว 2.5D (`tools/sheet_state.py` ตัดเข้าแอตลาสได้ตรงๆ) · ภาพยืน 2.5D ของเจ้าของไม่อยู่ใน repo — เจ้าของแนบเอง

## ทำไมต้องมีท่าเสริม
คลิป 20 ตัว (`SHEEP25_CLIP_PROMPTS_TH.md`) ให้แค่ ยืน · เดิน · ฟาดไม้เท้า (ตีปกติ) · ชูไม้เท้า (buff) — ใน `char_sheep.js` เกือบทุกสกิลเป็น `sBurst` → `buffAct` = **ท่าชูไม้เท้าท่าเดียว 27 สกิล**: ลำแสง ด้ายทอง ร้องเพลง วงศักดิ์สิทธิ์ โล่ขนแกะ ขว้างหม้อ อัลติ หน้าตาเหมือนกันหมด · Woolly Hop ใช้แถวเดินเร่ง · ไม่มีท่าโดนตี / KO / นั่ง → แบ่งตามท่วงท่า 7 แผ่น + โดนตี + KO + นั่ง

## วิธีใช้
- เปิดแชต ChatGPT ใหม่ 1 แชต · ①–⑦ แนบ**ภาพยืน 2.5D มุมเฉียงหน้า** (หันขวาล่าง · ไม้เท้าอยู่ซ้ายของภาพ) · ⑧ ⑨ ⑩ แนบครบ 5 มุม
- วางทีละกล่อง ได้รูปแล้วค่อยวางกล่องต่อไป · ทำ ①–④ ก่อน (ใช้บ่อยสุด)
- ไม่แนบชีตออกแบบเก่าหรือภาพหน้าโหลด · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT
- มุมเดียวพอ: เกมกลับด้านเองตอนหันซ้าย · ตอนหันขึ้นใช้เฟรมคลิป · ได้แผ่นไหนส่งมาแผ่นนั้น ไม่ต้องรอคลิป

## กติกาในทุกกล่อง
- ลุค / กล้อง / หน้าตาทั้งตัว / พื้นเขียว = บรรทัดเดียวกันทุกกล่อง
- ไม้เท้าเล่มเดียว ยาวเท่าตัว ไม่งอไม่สั้นลง · ปกติถือมือขวา ซ้ายของภาพ · ลูกแก้วฟ้าเข้มไม่เรืองแสง
- เขาแกะ / มงกุฎ / หูอยู่บนหัวทุกเฟรม · ตาเปิดยกเว้นเฟรมที่บอก
- ไม่วาดของที่เกมวาดเอง (ลูกแสง ลำแสง ด้ายทอง โน้ตเพลง ขนแกะลอย เสาหิน ไซเรน แกะทอง หม้อยา) → อากาศ / พื้นตรงนั้น 'plain green'""",
  boxes=_SHS,
  fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ตัวแบนเหมือนภาพวาด → `Redo: make her look like the attached 2.5D picture — a 3D game model with rounded volume and soft 3D shading, clean hand-drawn outlines.`
- เฟรมชนกัน / หลุดกรอบ → `Redo: draw her smaller so each frame, including both horns and the whole staff, fits inside its own area with green space around it.`
- ตัวโตไม่เท่ากัน → `Redo: draw her the same size in every frame; when she crouches or kneels she gets lower, not bigger.`
- ไม้เท้าสั้น / งอ / สองอัน → `Redo: one straight staff about as tall as she is in every frame, the same shape as in the picture.`
- หันผิดทาง (①–⑦) → `Redo: every frame faces the lower right, the same view as the attached 2.5D picture.`
- มือสลับข้าง → `Redo: the staff is in her right hand, on the left side of the picture; her free left hand is on the right side.`
- หัวโต / ตัวป้อมเกิน → `Redo: keep her body proportions exactly as in the attached picture.`
- มีเอฟเฟกต์ / โน้ตเพลง / ลูกแก้วเรือง → `Redo: remove every effect — only the sheep girl and her staff on flat green, the orb plain deep-blue glass.`
- แก้แค่บางเฟรม → ใช้แปรงเลือกเฉพาะเฟรมนั้นใน ChatGPT""",
  sit=dict(n='⑩', th='ท่านั่งพัก (ภาพ 8 มุม)', prio='เสริม', use='นั่งพัก (ปุ่ม Insert / 🧘) + ฟื้น ×2',
    head='## ภาพท่านั่ง (8 มุม)',
    attach='แนบภาพยืน 2.5D ครบ 5 มุม แล้ววางกล่องนี้ · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT',
    box='\n'.join([
      "2.5D game sprite sheet of the little golden sheep priestess — sitting down to rest, the same pose seen from 8 "
      "directions.",
      _SUSEALL, _bpl(_SSTY), _bpl(_BCAM), _SLOOK,
      "Pose (the same in all 8 pictures): she sits on the ground with her legs folded to one side, her back straight, both "
      "hands resting on her lap, eyes calmly half-closed, a gentle smile; her staff lies on the ground beside her right "
      "side, its orb toward her front; her cape spread on the ground behind her. " +
      _SSTAFF.split(' Unless a frame')[0].replace('in every frame', 'lying on the ground'),
      "Layout: landscape 1536×1024, 8 pictures in 2 rows of 4, read left to right, top row first. Each picture sits in its "
      "own eighth of the picture, the sheep girl the same size in every picture, her whole body (both horns and the whole "
      "staff) inside her own area with clear empty space around it — pictures never touch or overlap.",
      "Pictures:", "1. Front view, facing us.", "2. Front three-quarter view, turned toward the lower right.",
      "3. Side view, facing right.", "4. Back three-quarter view, turned toward the upper right.",
      "5. Back view: we see her curly hair, both horns and the cape with the gold column.",
      "6. Back three-quarter view, turned toward the upper left.", "7. Side view, facing left.",
      "8. Front three-quarter view, turned toward the lower left.", _BBG, _SNOFX]),
    fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ภาพชนกัน / หลุดกรอบ → `Redo: draw her smaller so each picture, including both horns and the staff, fits inside its own area with green space around it.`
- มุมซ้ำ / ไม่ครบ 8 → `Redo: 8 different directions in this order: front, front three-quarter right, side right, back three-quarter right, back, back three-quarter left, side left, front three-quarter left.`
- ท่าไม่เหมือนกันทุกภาพ → `Redo: the same sitting pose in all 8 pictures — only the direction changes.`
- แก้บางภาพ → ใช้แปรงเลือกเฉพาะภาพนั้นใน ChatGPT"""),
  footer="""## พอได้รูปแล้วทำต่อยังไง (โน้ตสำหรับแชตที่ทำต่อ)
1. รอแอตลาส 2.5D จากคลิป 20 ตัว (`assets_sheep25.js`, ท้าย `SHEEP25_CLIP_PROMPTS_TH.md`) · เก็บแผ่นดิบที่ `assets/heroes/sheep/poses25/<ท่า>.webp` ได้เลย
2. ตัดเป็น state: `python3 -I tools/sheet_state.py tools/clips/sheep25_<ท่า>.json` (แบบ `bastet25_<ท่า>.json`) · scale = หัว (หน้า + เขา) เทียบ idle SE · anchor กลางเท้า · เฟรมลอยของ ① ใช้สะโพกเหนือเท้าต่ำสุด · `sockets` = ลูกแก้วฟ้าทุกเฟรม (`sheep_vfx.js` crook() / tip() อ่าน) · state: `hop` 6 · `point` 4 · `plant` 4 · `sing` 4 · `throw` 4 · `bless` 4 · `sky` 4 · `hurt` / `ko` (views แบบ cat25 / bastet25)
3. ไฟล์ใหม่ `sheep_pose.js` แบบ `bastet_pose.js` (เปลี่ยนแค่เฟรม ความยาว / windup / event เท่าเดิม · ใช้ตอนหัน S SE E SW W · `?shpose=0`): hop = snHop · point = snLight (เฟรม 1 ค้างตอนชาร์จ แทน hold buff peak) saSun saEcho sbThread sbHex sbRam sbShatter · plant = saSanct saPurify saRain sbSleep sbFate · sing = saHymn sbLullaby sbSong sbSiren scCharm scSirens · throw = sbCauldron · bless = snChannel saShield saAegis saHand saHermes scShearing · sky = saOlympus sbColchis · hurt / ko แบบ cat_pose.js · ไม่เปลี่ยน: ตีปกติ (sSwing) · Sun Chariot (เล่นจังหวะฟาด 3 รอบ) · Woolly Cloud (ตัวหายในเมฆ)
4. ท่านั่ง: pics mode → `assets/sit/sheep25_<8 ทิศ>.webp` + รายการใน `hero_sit.js` + โหลด hero_sit.js ให้แกะ
5. เช็ก: make() ทุกสกิลที่เปลี่ยน × 8 ทิศ เท่ากับ `?shpose=0` · fxlab hits · herosweep / lostev / combo

## สร้างแล้ว (2026-11-29)
- **ได้มา (โฟลเดอร์ Drive 'Sheep'):** คลิป 20 ตัว (544×544 24 fps พื้นเขียว 124 เฟรม ชื่อไฟล์เป็นรหัส) + ภาพ 23 ภาพ = แผ่นท่า 10 แผ่นครบทุกกล่อง ①–⑩ + แผ่นสัตว์ 3 แผ่น + ภาพเอฟเฟกต์ 10 ภาพ (ของ `SHEEP_FX4_PROMPTS_TH.md`)
- **แอตลาส 2.5D:** `assets_sheep25.js` (prefix SHE, 5.17 MB) เป็นค่าเริ่มต้นของแกะ (`window.SHE25` · `?sheep25=0` หรือ `?she25=0` = สไปรต์แบนเดิม) = `python -X utf8 -I tools/cliphero.py tools/clips/sheep25_plan.json assets_sheep25.js SHE` **แล้วค่อย** รัน spec ท่าทั้ง 9 + ท่านั่ง (cliphero เขียนทับทั้งไฟล์ ท่าเสริมหาย) · แถวตี / บัฟ / เดิน / โดนตี ใช้จำนวนเฟรมและเวลาเท่าแอตลาสแบนทุกค่า (ตี 12 เฟรม contact 8 = 480 ms · บัฟ 12×80 peak 7 · เดิน 8 เฟรม — Woolly Hop เล่นแถวเดิน ×3 · โดนตี 7×70) → เวลาโดน / ปล่อยของทุกสกิลเท่าเดิม · ยืน 12 เฟรมจากลูปธรรมชาติ · เลือกเฟรมหลบแสงที่ติดมากับคลิป (ลูกแก้วกลายเป็นสีขาว + รัศมี/ประกายในคลิปบัฟและคลิปยืนทุกทิศ · แสงระเบิดขาว / เศษแสง / รอยเบลอในคลิปตี) → ไม่มีแสงติดในแอตลาส · CHAR_SCALE.sheep คงเดิม 1.57 (ปลายเขา idle 228 px = ความสูงมงกุฎของตัวแบน) · หน้า HUD `assets/heroes/sheep/face25.webp`

| ทิศ | ยืน (idle) | เดิน (walk) | ตี (attack) | บัฟ (buff) |
|---|---|---|---|---|
| S | 04f093cb | 09b7d567 | 1e1ecfd2 | b9462929 |
| SE | 002ed67f | e3494627 | 176d9b62 | 29192130 |
| E | eb18c448 | 9ec46139 | 62882457 | dcae8eaf |
| NE | 3368cbbb | 0df798e9 | b5a4bac7 | ac3b2827 |
| N | 3c7eb9fd | fcbf5e47 | 718fd62c | 47c4554c |

- **แผ่นท่า → กล่อง** (ภาพดิบ `assets/heroes/sheep/poses25/<ท่า>.webp` · spec `tools/clips/sheep25_<ท่า>.json` · scale .52–.595 ตามความสูงยืนของแต่ละแผ่นเทียบ idle SE · จุดยึด = เท้า (ไม่รวมปลายไม้เท้าทอง) · เฟรมลอยของ ① = สะโพกเหนือเท้าต่ำสุด · socket = ลูกแก้วฟ้าทุกเฟรม):

| ไฟล์ | กล่อง | state | ใช้กับ (sheep_pose.js) |
|---|---|---|---|
| file_…2a3c82119a73 | ① กระโดดตัวฟู 6 | hop | Woolly Hop |
| file_…9e508211be72 | ② ชี้ไม้เท้า 4 | point | Light Ball (เฟรม 1 ค้างตอนชาร์จ) · Sunbeam of Apollo · Radiant Echo · Golden Thread · Hex of Weakness · Golden Ram · Dream Shatter |
| file_…9cd08207a58b | ③ ปักไม้เท้า 4 | plant | Sanctuary · Purifying Light · Blessed Rain · Dragon's Sleep · Thread of Fate |
| file_…262082118a17 | ④ ร้องเพลง 4 | sing | Healing Hymn · Lullaby · War Song · Siren's Call · Charm · Chorus of Sirens |
| file_…57fc8211b8e6 | ⑤ ขว้างหม้อยา 4 | throw | Medea's Cauldron |
| file_…59d48211bbf3 | ⑥ กอดไม้เท้าให้พร 4 | bless | Divine Channel · Fleece Shield · Aegis of Athena · Hand of Asclepius · Hermes' Sandals · Golden Shearing |
| file_…3a4482118851 | ⑦ ชูไม้เท้าเรียกฟ้า 4 | sky | Blessing of Olympus · Fleece of Colchis |
| file_…84148211b15f | ⑧ โดนตี 4 มุม | hurt | ทุกครั้งที่โดนตี (S/SE ภาพหน้า · E · NE · N) |
| file_…35b08211a496 | ⑨ ล้ม KO 4 มุม | ko | ตอนตายในโหมดเล่น |
| file_…090c8211b272 | ⑩ ท่านั่ง 8 มุม | (ภาพแยก) | นั่งพัก `assets/sit/sheep25_<8 ทิศ>.webp` + `hero_sit.js` (k .555) |

- **`sheep_pose.js`** (ใหม่ โหลดหลัง sheep_vfx.js เฉพาะ SHE25 · `?shpose=0` = เฟรมคลิปล้วน): เปลี่ยนแค่เฟรม — ความยาว seq / windup / dur / event เท่าเดิมทุกค่า · ท่ามุมเดียวใช้ตอนหัน S SE E SW W · หันหลัง (N NE NW) ใช้เฟรมคลิป · ไม่เปลี่ยน: ตีปกติ · Sun Chariot · Woolly Cloud · หม้อยายังบินออกจากลูกแก้ว (ไม่ใช่มือซ้าย)
- **ใหม่ใน sheet_state.py:** ใช้ `"views"` คู่กับ `"sockets"` แล้วแต่ละทิศได้ socket ของภาพตัวเอง (+ nudge) · spec เก่าไม่มีคู่นี้ ผลเหมือนเดิม
- **เช็กแล้ว:** make() 27 สกิล × 8 ทิศ (25 สกิลที่ใช้ท่าเสริม + Sun Chariot / Woolly Cloud · Dream Shatter / Thread of Fate / Charm ต้องมีเป้า ยังไม่ได้ลอง): ความยาว seq / windup / dur เท่ากับ `?sheep25=0` ทุกค่า · socket อยู่บนลูกแก้วทุกเฟรมคลิป (ยกเว้น 4 เฟรมที่ลูกแก้วถูกบัง = ค่ากลาง) · ในเกม (โหมดทดสอบ เมืองไอโอเนีย): ยืน 8 ทิศ · ท่าเสริมระหว่างร่าย · โดนตี 8 ทิศ · KO 8 ทิศ · นั่ง 8 ทิศ · ไม่มี error ใน console นอกจากไอคอนแกะ 64 ไฟล์ที่ยังไม่มี (เดิม)
- **ยังไม่ได้:** fxlab hits / herosweep / lostev / combo (ต้องใช้ playwright / Node ที่เครื่องนี้ไม่มี — เวลาเท่าเดิมโดยโครงสร้าง) · เช็กบนมือถือ · ภาพหน้าเลือกตัว / portrait ยังเป็นลุคเก่า · ท่าเสริมมุมหลัง · รอเจ้าของดู""")

# ---- Hyena pirate (Rift Corsair) 2.5D extra pose sheets (owner 2026-11-29 08:48 'ขอพร้อมท่าพิเศษไฮยีน่าหน่อย'): ChatGPT picture
# sheets like the sheep's / kitsune's. The hero is not built yet (HYENA_SKILLS_TH.md): his 20 clips give only idle / walk / a
# dagger thrust / a 'pirate pose' raise, so these sheets cover the skill gestures (backflip, bite, knife fan, paint throw,
# cackle, shadow call …). One view (front three-quarter, dagger in his RIGHT hand on the LEFT of the picture as in his 2.5D SE
# view) + hurt / KO in 4 views + sit in 8. Things the game draws itself (shadow doubles, thrown knives, paint, masks, the
# mirror mask, cards, confetti, darkness) are never named: the air / ground stays plain green.
_HSTY = ("Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered "
         "with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in "
         "2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin "
         "bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, "
         "brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his "
         "chibi proportions exactly as in the picture.")
_HCAM = "Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion."
_HBG = "Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him."
_HLOOK = ("His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark "
          "brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong "
          "dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT "
          "ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over "
          "a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a "
          "brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his "
          "LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.")
_HDAG = ("His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold "
         "grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says "
         "otherwise he holds it in his RIGHT hand.")
_HRULE = ("His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says "
          "otherwise.")
_HVIEW = ("View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face "
          "turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; "
          "his free LEFT hand is on the right side of the picture.")
_HVIEW4 = _KVIEW4
_HUSE = ("Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) "
         "shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other "
         "sides. Copy his look and the rendering exactly, but not the standing pose.")
_HUSEALL = ("Use the attached pictures: they show him standing, seen from five sides, exactly as he looks and how he is "
            "rendered from each side — copy his look and the rendering exactly, but not the standing pose.")
_HNOFX = ("No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying "
          "knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion "
          "lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and "
          "his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No "
          "green anywhere on him.")
def _hpl(t):
    return t.replace('the attached picture', 'the attached pictures')
def _hbox(what, n, grid, pct, frames, after='', view=_HVIEW, use=_HUSE, dag=None):
    lay = ("Layout: landscape 1536×1024, " + _GRID25[grid] % n + ", the hyena pirate the same size in every frame — when he "
           "crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails "
           "and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw "
           "him small: standing up straight, from his ear tips to his boots, he would be only about %d%% of a frame's height."
           % pct)
    sty, cam = (_hpl(_HSTY), _hpl(_HCAM)) if use is _HUSEALL else (_HSTY, _HCAM)
    L = ["2.5D game sprite sheet of the young hyena pirate — %s." % what, use, sty, cam, _HLOOK, dag or _HDAG, _HRULE, view,
         lay, 'Frames:'] + ['%d. %s' % (i + 1, f) for i, f in enumerate(frames)]
    if after:
        L.append(after)
    return '\n'.join(L + [_HBG, _HNOFX])
_HYS = {}
_HYS['flip'] = dict(n='①', th='ท่าตีลังกาข้ามหัว (6 เฟรม)', prio='สำคัญ',
  use='Backflip Stab · Mirror Flip (C) · Switcheroo (โผล่หลังเป้า)',
  frames='1 ย่อ → 2 ถีบตัว → 3–4 ตีลังกากลางอากาศ → 5 ลงพื้นหลังเป้า แทงลง (= จังหวะโดน) → 6 ลุก',
  box=_hbox("a backflip over the enemy's head that lands in a downward stab, 6 frames", 6, '2x3', 40, [
    "Crouch to spring: knees bent deep, body low and leaning forward, the dagger held low and back in his right hand, a "
    "sly grin, eyes toward the lower right.",
    "Take-off: legs pushing off the ground, his body springing up and forward, both arms swinging up, his coat tails and "
    "tail swinging down.",
    "Flipping, upside down: high in the air, curled into a tight forward somersault, knees tucked, the dagger held close to "
    "his chest, coat tails flying.",
    "Coming out of the flip: still in the air, body turning upright again, legs reaching down, the dagger raised in his "
    "right hand with the blade pointing down.",
    "Landing stab: landed in a low crouch on one knee, driving the dagger straight down in front of him with both hands, "
    "the blade pointing at the ground but not touching it, his coat spread out behind him.",
    "Rising: standing up into a cocky stance, the dagger low beside his thigh again, a smirk."],
    "Frames 2 to 4 are in the air (feet off the ground): draw them the same size as the other frames and in the middle of "
    "their own frames — the game moves him across the ground itself. He flips forward the way he faces."))
_HYS['dash'] = dict(n='②', th='ท่าพุ่งแทง (4 เฟรม)', prio='สำคัญ',
  use='Mocking Stab (พุ่งสั้นๆ) · Laughing Execution · Curtain Call · Ambush (โผล่จากเงา)',
  frames='1 เอนตัวพุ่ง → 2 ก้าวยาวกลางพุ่ง → 3 แทงสุดแขน (= จังหวะโดน) → 4 เบรกไถล',
  box=_hbox("a low dash that ends in a long stab, 4 frames", 4, '2x2', 45, [
    "Dash start: leaning far forward, low to the ground, the dagger held back by his right hip, his free left arm swung "
    "forward for balance, coat tails trailing.",
    "Mid-dash: a long low stride, one boot off the ground, body nearly level, coat tails and tail streaming out behind.",
    "The stab: arm fully stretched forward toward the lower right at chest height, the violet blade pointing straight "
    "ahead, front knee deeply bent, back leg straight.",
    "Sliding stop: boots skidding to a stop in a crouch, the dagger pulled back to his chest, a wicked grin."],
    "The air around the blade stays plain green."))
_HYS['bite'] = dict(n='③', th='ท่างับกระดูก (4 เฟรม)', prio='สำคัญ',
  use='Bone-Crusher Bite · Marrow Feast',
  frames='1 ง้างหัว อ้าปาก → 2 พุ่งงับ (= จังหวะโดน) → 3 กัดค้าง สะบัด → 4 ถอยเลียปาก',
  box=_hbox("a savage hyena bite, 4 frames", 4, '2x2', 50, [
    "Wind-up: head pulled back, jaws open wide showing all his teeth, eyes narrowed, shoulders hunched forward, both arms "
    "spread a little, the dagger in his right hand.",
    "The bite: lunging forward with his whole upper body, head thrust out toward the lower right, jaws snapping shut at "
    "chest height of an enemy in front of him.",
    "Holding the bite: jaws clamped shut, head tilted and twisting to one side as if shaking his prey, ears pinned back.",
    "Pulling back: stepping back with a satisfied grin, licking his lips, the dagger low beside his thigh."],
    "The space in front of his jaws stays plain green: nothing is in his mouth."))
_HYS['fan'] = dict(n='④', th='ท่าโยนมีดเป็นพัด (4 เฟรม)', prio='สำคัญ',
  use='Knife Juggle · Returning Knives (รับมีดคืน)',
  frames='1 ง้างแขนไขว้ → 2 สะบัดโยนเป็นพัด (= จังหวะปล่อย) → 3 ตามแขน → 4 รับมีดคืนมือ',
  box=_hbox("flinging a fan of knives forward from both hands, 4 frames", 4, '2x2', 50, [
    "Wind-up: both arms crossed in front of his chest, the dagger in his right hand, his empty left hand flat beside it, "
    "body twisted, eyes on the lower right.",
    "The fling: both arms sweeping open forward and out to the sides in a wide fan toward the lower right, hands at "
    "shoulder height, fingers spread, a big showman grin.",
    "Follow-through: both arms still reaching wide, leaning forward on his front foot, coat tails swinging.",
    "Catching: his right hand snapping up beside his head to catch the dagger by the grip, blade up, a smug look."],
    "Only his own dagger exists: the game draws the thrown knives itself. The air in front of him stays plain green."))
_HYS['throw'] = dict(n='⑤', th='ท่าขว้างหม้อสี (4 เฟรม)', prio='สำคัญ',
  use='Scorn Mask (ปาหม้อสี) · Sleepy Mask (ระเบิดสี) · Feint Troupe (ส่งร่างไปจุด)',
  frames='1 ง้างมือซ้ายเหนือไหล่ → 2 ขว้าง (= จังหวะปล่อย) → 3 ตามแขน → 4 กลับท่ายืน',
  box=_hbox("an overarm throw with his free left hand, 4 frames", 4, '2x2', 50, [
    "Wind-up: his free left hand raised back high behind his shoulder, holding nothing, body leaning back, the dagger low "
    "in his right hand, eyes aiming at the lower right.",
    "Throw: his left arm whipped forward overarm toward the lower right, the hand open at head height, weight on his "
    "front foot, his coat tails swinging.",
    "Follow-through: the left arm reaching forward and down, leaning forward, a cheeky wink.",
    "Recovering: standing in his cocky stance again, the left hand back at his side."],
    "His hand is empty in every frame: the game draws the thrown pot itself. The air in front of him stays plain green."))
_HYS['brush'] = dict(n='⑥', th='ท่าปาดพู่กัน (4 เฟรม)', prio='ดี',
  use='Weeping Mask (ปาดพัดหน้า) · Thousand Faces (สาดสีรอบตัว)',
  frames='1 ง้างแขนซ้ายข้ามอก → 2–3 กวาดแขนเป็นพัดหน้า (= จังหวะโดน) → 4 หมุนข้อมือจบ',
  box=_hbox("a wide sweeping swipe of his free hand like a painter's brush stroke, 4 frames", 4, '2x2', 50, [
    "Wind-up: his free left hand reaching across his chest to his right shoulder, fingers together like holding a brush, "
    "body twisted, the dagger low in his right hand.",
    "The sweep: his left arm sweeping out in a wide flat arc in front of him toward the lower right, at chest height.",
    "End of the sweep: the left arm stretched out wide to the side, palm out, body turned with it, coat tails flaring.",
    "Flourish: a flick of the left wrist and a little bow of the head, like an artist finishing a painting."],
    "His hand holds nothing: the game draws the brush stroke itself. The air in front of him stays plain green."))
_HYS['laugh'] = dict(n='⑦', th='ท่าหัวเราะคิกคัก (4 เฟรม)', prio='ดี',
  use="Hyena's Cackle · Voice Mimic (เรียกมอน) · Last Laugh · Killing Joke (มุกปิดฉาก)",
  frames='1 สูดหายใจ → 2–3 หัวเราะลั่น (= จังหวะออก สลับได้) → 4 เช็ดน้ำตาขำ',
  box=_hbox("a loud hyena cackle, 4 frames", 4, '2x2', 50, [
    "Breathing in: shoulders raised, chest puffed, mouth closed in a sly grin, eyes squinting.",
    "Cackling: head thrown back, jaws wide open in a big hyena laugh, eyes squeezed shut, his free left hand on his belly, "
    "the dagger waving loosely in his right hand.",
    "Cackling on: bent forward laughing, head down, shoulders shaking, the left hand slapping his knee — so frames 2 and 3 "
    "can loop.",
    "Wiping a tear: standing up again, wiping one eye with the back of his left glove, still grinning."],
    "Only his voice: no sound waves, no laugh text, nothing coming out of his mouth."))
_HYS['steal'] = dict(n='⑧', th='ท่าจ้องลอกท่า (4 เฟรม)', prio='ดี',
  use='Mimic (จ้อง 0.6 วิแล้วลอกท่า) · Mirror Mask (ยกมือบังหน้า) · Evil Eye / Pack Encircle (จ้องเป้า)',
  frames='1 ทำกรอบมือจ้อง (ค้างได้ตอนจ้อง) → 2 คว้า (= จังหวะลอก) → 3 ดึงกลับแนบอก → 4 ยิ้มเยาะ',
  box=_hbox("stealing an enemy's move: staring, grabbing, pocketing, 4 frames", 4, '2x2', 50, [
    "Staring: his free left hand held up in front of his face with the thumb and finger making a little frame, one eye "
    "narrowed looking through it toward the lower right, body still; he can hold this pose.",
    "Grab: his left arm snapping forward toward the lower right, fingers closing into a fist as if snatching something "
    "out of the air.",
    "Pocketing: the closed left fist pulled back against his chest beside the trophy chain, a smug look.",
    "Gloating: chin up, a wide sly grin showing his fang, the left hand opening beside his face, the dagger low in his "
    "right hand."],
    "His hand is empty in every frame: the game draws what he steals and the mirror mask itself."))
_HYS['shadow'] = dict(n='⑨', th='ท่าเรียกเงา / จมเงา (4 เฟรม)', prio='ดี',
  use='Shadow Troupe · Shadow Melt · Rift Carnival · Pack Encircle (เรียกคณะเงา)',
  frames='1 ย่อแตะพื้น → 2 มือกดพื้น (= จังหวะเงาลุก / จมลง) → 3 ลุกยกมือ → 4 กางแขนแนะนำคณะ',
  box=_hbox("calling up his own shadow from the ground, 4 frames", 4, '2x2', 50, [
    "Crouching: down on one knee, his free left hand reaching toward the ground in front of him, head low, the dagger "
    "low behind him.",
    "Pressing: his left palm flat on the ground, fingers spread, leaning over it, a sly grin; he can hold this pose.",
    "Rising: standing up and lifting the left hand slowly upward, palm up, as if pulling something up out of the ground.",
    "Presenting: both arms opened wide like a ringmaster presenting his troupe, chest out, a big showman grin."],
    "The ground under his hand stays plain green: no shadow, no hole, nothing rises out of it."))
_HYS['bow'] = dict(n='⑩', th='ท่าโค้งคำนับ (4 เฟรม)', prio='ดี',
  use='อัลติ: Curtain Call (ปิดฉาก) · Grand Medley (เปิดเวที) · Standing Ovation / Standing Encore',
  frames='1 ยืดตัว → 2–3 โค้งคำนับลึก (= จบอัลติ) → 4 เงยหน้ายิ้ม',
  box=_hbox("a theatrical showman's bow, 4 frames", 4, '2x2', 50, [
    "Presenting: standing tall, the dagger raised beside his head in his right hand, the left arm swept out wide, chin up.",
    "Bowing: a deep bow from the waist, his right hand with the dagger pressed to his chest, his left arm swept out to the "
    "side and back, one foot stepped behind the other.",
    "The same bow a moment later, almost identical — only his coat tails and tail settled — so frames 2 and 3 can be held.",
    "Rising: coming up from the bow with a cheeky wink and a grin, the dagger low beside his thigh."]))
_HYS['hurt'] = dict(n='⑪', th='ท่าโดนตี (4 มุม)', prio='เสริม',
  use='ทุกครั้งที่โดนตี', attach='ภาพยืน 2.5D ครบ 5 มุม',
  frames='ภาพละ 1 ทิศ: 1 เฉียงหน้า = S + SE · 2 ข้าง = E · 3 เฉียงหลัง = NE · 4 หลัง = N',
  box=_hbox("a hit reaction: the same flinch seen from four sides, 4 frames", 4, '2x2', 50, [
    "Front three-quarter view: he flinches back from a hit coming from the lower right — leaning back, eyes squeezed shut, "
    "teeth gritted, ears pinned back, his free left arm raised in front of his face, the dagger knocked back in his right "
    "hand.",
    "Side view facing right: the same flinch — leaning back to the left, eyes squeezed shut, his arm raised in front of his "
    "face, the dagger knocked back.",
    "Back three-quarter view: the same flinch seen from behind — his mane, both round ears, the burgundy coat, shoulders "
    "hunched, the dagger tilted.",
    "Back view: the same flinch from behind — shoulders hunched, ears pinned back, the coat and tail, the dagger tilted."],
    view=_HVIEW4, use=_HUSEALL))
_HYS['ko'] = dict(n='⑫', th='ท่าล้ม KO (4 มุม)', prio='เสริม',
  use='ตอนตายในโหมดเล่น', attach='ภาพยืน 2.5D ครบ 5 มุม',
  frames='ภาพละ 1 ทิศ · มีดตกพื้นข้างตัว',
  box=_hbox("knocked out: lying on the ground, the same pose seen from four sides, 4 frames", 4, '2x2', 50, [
    "Front three-quarter view: he lies flat on his back on the ground, knocked out, his head toward the lower right, eyes "
    "closed (dizzy little swirl-shut eyes are fine), tongue poking out, arms and legs spread; the dagger lies on the ground "
    "beside his right hand.",
    "Side view facing right: the same pose — lying flat on his back with his head on the right, eyes closed, the dagger on "
    "the ground beside him.",
    "Back three-quarter view: the same pose — lying flat with his head toward the upper right; we see his mane, ears, the "
    "coat and his boots.",
    "Back view: the same pose — lying flat with his head away from us; we see the soles of his boots, the coat and his "
    "tail."],
    "Draw him at the same scale as standing: if he stood up he would be about half of a frame's height.",
    view=_HVIEW4, use=_HUSEALL,
    dag=("His dagger: " + _HDAG.split('His dagger, in every frame: ')[1].split(' Unless a frame')[0] +
         " In this sheet it lies on the ground beside him; he does not hold it.")))
SHEETS['hyena25'] = dict(
  title='ไฮยีน่าโจรสลัดรอยแยก 2.5D — ภาพแผ่นท่าเสริม 12 แผ่น + ภาพท่านั่ง 8 มุม',
  boxHead='## กล่องพรอมต์ (ภาษาอังกฤษ วางทีละกล่อง · ①–⑩ แนบภาพยืน 2.5D มุมเฉียงหน้า · ⑪ ⑫ ⑬ แนบครบ 5 มุม)',
  header="""เจ้าของ 2026-11-29 08:48 "ขอพร้อมท่าพิเศษไฮยีน่าหน่อย" → ภาพแผ่นท่าเสริมจาก ChatGPT แบบเดียวกับแกะ / จิ้งจอก / บาสเทต 2.5D (`tools/sheet_state.py` ตัดเข้าแอตลาสได้ตรงๆ) · ภาพยืน 2.5D ของเจ้าของไม่อยู่ใน repo — เจ้าของแนบเอง

## ทำไมต้องมีท่าเสริม
คลิป 20 ตัว (`HYENA25_CLIP_PROMPTS_TH.md`) ให้แค่ ยืน · เดิน · แทงมีด (ตีปกติ) · ท่าโจรสลัดอวดของ (buff) — แต่สกิลใน `HYENA_SKILLS_TH.md` มีทั้งตีลังกาข้ามหัว งับ โยนมีดเป็นพัด ขว้างหม้อสี ปาดพู่กัน หัวเราะ จ้องลอกท่า เรียกเงา โค้งคำนับ → ถ้าไม่มีแผ่นพวกนี้ ทุกท่าจะใช้ท่าอวดของท่าเดียว · ตัวละครยังไม่มีในเกม ทำภาพเก็บไว้ก่อนได้

## วิธีใช้
- เปิดแชต ChatGPT ใหม่ 1 แชต · ①–⑩ แนบ**ภาพยืน 2.5D มุมเฉียงหน้า** (หันขวาล่าง · มีดอยู่ซ้ายของภาพ) · ⑪ ⑫ ⑬ แนบครบ 5 มุม
- วางทีละกล่อง ได้รูปแล้วค่อยวางกล่องต่อไป · ทำ ①–⑤ ก่อน (สำคัญสุด)
- ไม่แนบชีตตัวตลกแบบ 2 · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT
- มุมเดียวพอ: เกมกลับด้านเองตอนหันซ้าย · ตอนหันขึ้นใช้เฟรมคลิป

## กติกาในทุกกล่อง
- ลุค / กล้อง / หน้าตาทั้งตัว / พื้นเขียว = บรรทัดเดียวกันทุกกล่อง
- มีดเล่มเดียว ใบคริสตัลม่วง กั่นทองรูปเปลือกหอย ไม่งอไม่ยาวขึ้น · ปกติถือมือขวา ซ้ายของภาพ · ใบมีดไม่เรืองแสง
- ต่างหูหูซ้าย · ของที่ระลึก + กล้องส่องทางไกลสะโพกซ้าย · ไม่มีถัง ไม่มีหมวก
- ไม่วาดของที่เกมวาดเอง (ร่างเงา มีดที่โยน หม้อสี รอยพู่กัน หน้ากาก หน้ากากกระจก ไพ่ พลุ ความมืด) → อากาศ / พื้นตรงนั้น 'plain green'""",
  boxes=_HYS,
  fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ตัวแบนเหมือนภาพวาด → `Redo: make him look like the attached 2.5D picture — a 3D game model with rounded volume and soft 3D shading, clean hand-drawn outlines.`
- เฟรมชนกัน / หลุดกรอบ → `Redo: draw him smaller so each frame, including both ears, the tail and the dagger, fits inside its own area with green space around it.`
- ตัวโตไม่เท่ากัน → `Redo: draw him the same size in every frame; when he crouches or kneels he gets lower, not bigger.`
- มีดสองเล่ม / ยาวเป็นดาบ → `Redo: one short dagger with a violet crystal blade and a gold shell guard in every frame, the same size as in the picture.`
- หันผิดทาง (①–⑩) → `Redo: every frame faces the lower right, the same view as the attached 2.5D picture.`
- มือสลับข้าง → `Redo: the dagger is in his right hand, on the left side of the picture; his free left hand is on the right side.`
- มีร่างเงา / มีดลอย / สีกระเด็น → `Redo: remove every effect and every extra object — only the hyena pirate and his one dagger on flat green.`
- หน้าเหมือนหมา / หมาป่า → `Redo: keep his spotted hyena face exactly as in the picture: big round ears, dark short muzzle, big black nose, the violet stripe on the muzzle.`
- แก้แค่บางเฟรม → ใช้แปรงเลือกเฉพาะเฟรมนั้นใน ChatGPT""",
  sit=dict(n='⑬', th='ท่านั่งพัก (ภาพ 8 มุม)', prio='เสริม', use='นั่งพัก (ปุ่ม Insert / 🧘) + ฟื้น ×2',
    head='## ภาพท่านั่ง (8 มุม)',
    attach='แนบภาพยืน 2.5D ครบ 5 มุม แล้ววางกล่องนี้ · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT',
    box='\n'.join([
      "2.5D game sprite sheet of the young hyena pirate — sitting down to rest, the same pose seen from 8 directions.",
      _HUSEALL, _hpl(_HSTY), _hpl(_HCAM), _HLOOK,
      "Pose (the same in all 8 pictures): he sits on the ground cross-legged and leans back a little, relaxed, his free left "
      "hand resting on his knee, a lazy sly smile, eyes half-closed; he spins the dagger lazily upright on his right "
      "fingertip in front of him; his coat spread on the ground behind him, his tail curled round beside him. " +
      _HDAG.split(' Unless a frame')[0],
      "Layout: landscape 1536×1024, 8 pictures in 2 rows of 4, read left to right, top row first. Each picture sits in its "
      "own eighth of the picture, the hyena pirate the same size in every picture, his whole body (both ears, the tail and "
      "the dagger) inside his own area with clear empty space around it — pictures never touch or overlap.",
      "Pictures:", "1. Front view, facing us.", "2. Front three-quarter view, turned toward the lower right.",
      "3. Side view, facing right.", "4. Back three-quarter view, turned toward the upper right.",
      "5. Back view: we see his mane, both round ears, the burgundy coat and his tail.",
      "6. Back three-quarter view, turned toward the upper left.", "7. Side view, facing left.",
      "8. Front three-quarter view, turned toward the lower left.", _HBG, _HNOFX]),
    fixes="""แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ภาพชนกัน / หลุดกรอบ → `Redo: draw him smaller so each picture, including both ears, the tail and the dagger, fits inside its own area with green space around it.`
- มุมซ้ำ / ไม่ครบ 8 → `Redo: 8 different directions in this order: front, front three-quarter right, side right, back three-quarter right, back, back three-quarter left, side left, front three-quarter left.`
- ท่าไม่เหมือนกันทุกภาพ → `Redo: the same sitting pose in all 8 pictures — only the direction changes.`
- แก้บางภาพ → ใช้แปรงเลือกเฉพาะภาพนั้นใน ChatGPT"""),
  footer="""## พอได้รูปแล้วทำต่อยังไง (โน้ตสำหรับแชตที่ทำต่อ)
1. ต้องมี `char_hyena.js` + แอตลาส 2.5D จากคลิป 20 ตัว (`assets_hyena.js`, ท้าย `HYENA25_CLIP_PROMPTS_TH.md`) ก่อน · เก็บแผ่นดิบที่ `assets/heroes/hyena/poses25/<ท่า>.webp` ได้เลย
2. ตัดเป็น state: `python3 -I tools/sheet_state.py tools/clips/hyena25_<ท่า>.json` (แบบ `bastet25_<ท่า>.json`) · scale = หัว (หน้า + หู) เทียบ idle SE · anchor กลางเท้า · เฟรมลอยของ ① ใช้สะโพกเหนือเท้าต่ำสุด · `sockets` = ปลายใบมีดม่วง (head) + กั่น (grip) ทุกเฟรมที่เห็นมีด · state: `flip` 6 · `dash` 4 · `bite` 4 · `fan` 4 · `throw` 4 · `brush` 4 · `laugh` 4 · `steal` 4 · `shadow` 4 · `bow` 4 · `hurt` / `ko` (views แบบ cat25 / bastet25)
3. ไฟล์ใหม่ `hyena_pose.js` แบบ `bastet_pose.js` (เปลี่ยนแค่เฟรม ความยาว / windup / event เท่าเดิม · ใช้ตอนหัน S SE E SW W · `?hypose=0`): flip = yaFlip yxFlip ynSwitch · dash = yaMock yaExec yaUlt (ช่วงพุ่ง) + ตีครั้งแรกตอนโผล่จาก yaMelt · bite = yaBite · fan = yaJuggle · throw = ybScorn ybSleep ybFeint · brush = ybWeep yxFaces · laugh = ynCackle ynVoice yxJoke · steal = ybMimic (เฟรม 1 ค้างตอนจ้อง 0.6 วิ) ybMirror yxPack · shadow = ynTroupe yaMelt yxCarnival · bow = ท้าย yaUlt + ybUlt · hurt / ko แบบ cat_pose.js · ไม่เปลี่ยน: ตีปกติ (แทงมีด) · ปุ่มท่าขโมย (เล่นท่าอวดของ / แทง ตามชนิด)
4. ท่านั่ง: pics mode → `assets/sit/hyena25_<8 ทิศ>.webp` + รายการใน `hero_sit.js` + โหลด hero_sit.js ให้ไฮยีน่า
5. เช็ก: make() ทุกสกิลที่เปลี่ยน × 8 ทิศ เท่ากับ `?hypose=0` · fxlab hits · herosweep / lostev / combo

## สร้างแล้ว (2026-11-29) — ตัดภาพเตรียมไว้ ตัวละครยังไม่อยู่ในเกม
- **ได้มา:** โฟลเดอร์ Google Drive 'Hyeena' = คลิป 20 ตัว (544×544 24 fps 124 เฟรม พื้นเขียว ชื่อไฟล์เป็นรหัส) + แผ่นท่า 13 แผ่นบนพื้นเขียว (ครบ ①–⑬) + ภาพเอฟเฟกต์ 6 ภาพที่ดูเหมือนพื้นดำ (จริงๆ เป็น PNG โปร่งใสอยู่แล้ว) · **ยังไม่ได้ทำ:** `char_hyena.js` · ต้นสกิล · ต่อเข้า `index.html` · `hyena_pose.js` · รายการใน `hero_sit.js` (รอถามเจ้าของก่อน)
- **แอตลาส:** `assets_hyena25.js` (prefix `HYN`, 5.1 MB, cell 720×540 pivot 360,470, สูง 230 perDir) = `python -X utf8 -I tools/cliphero.py tools/clips/hyena25_plan.json assets_hyena25.js HYN` แล้วรันแผ่นท่าทุกแผ่นซ้ำ (cliphero เขียนทั้งไฟล์ใหม่) · จำนวนเฟรม / เวลา **ลอกจากจากัวร์ 2.5D** (`jaguar25_plan.json`: ฮีโร่มีดมือเดียวสายเร็ว = เวลาของ `assets.js` ที่ท้าย `HYENA25_CLIP_PROMPTS_TH.md` สั่งไว้): ตี 12 เฟรม 900 ms contact 6 (SE 4) · buff 12 เฟรม 1.4 วิ peak 7 (SE 6×220 peak 3) · เดิน 8×100 · ยืน 12×200 · โดนตี 7 เฟรม 550 ms · socket = ปลายใบมีดคริสตัลจริง (`blade` + `fix` ด้วยตา 6 เฟรม)
- **คลิป → ทิศ / ท่า** (จัดกลุ่มด้วยเฟรมแรกที่เหมือนกัน · ทุกคลิปหันขวา):

| ทิศ | ยืน | เดิน | ตี (แทง) | buff (อวดของ) |
|---|---|---|---|---|
| S | 04cd951d | c88299ab | e1f4bd4e | 7f356195 |
| SE | 61a3f9ba | de9dbc43 | 9f3089a1 | 61427d8d |
| E | a3059b97 | 0055e032 | f5f36e9d | 9ccd0cf7 |
| NE | fdd0a699 | c7efdefe | 8b9298e3 | 410707f3 |
| N | fc6e0395 | d72c8943 | 2e05f8fd | ecbea820 |

- **เลี่ยงแสงที่โมเดลแอบใส่:** ตี NE ดาวชมพูที่ปลายมีด 16–21 · buff SE ดาวแฉกเหลืองใหญ่ 11–29 · buff NE เส้นวงสีขาว / รัศมี 5–23 (ช่วงยกมีดใช้ช่วงลดมีดเล่นย้อนแทน) · รอยเบลอตอนเหวี่ยงทุกทิศ → แถวตีกระโดดจากเฟรมง้างสุดท้ายที่สะอาดไปเฟรมแทงที่ชัด · ตี S หันเฉียงตอนแทง · ตี N แทงไปทางซ้ายของภาพ (โมเดลวิดีโอเลือกเอง เก็บไว้)
- **แผ่น → กล่อง → state** (ภาพดิบ `assets/heroes/hyena/poses25/<state>.webp` · spec `tools/clips/hyena25_<state>.json` · scale .49 = ตัวยืนบนแผ่น 2×2 สูง 460–478 px เทียบ idle 230 · ① .596 เพราะแผ่น 2×3 วาดตัวเล็กกว่า):

| ไฟล์ (file_0000…) | กล่อง | state | เฟรม |
|---|---|---|---|
| fce0 | ① ตีลังกาข้ามหัว | `flip` | 6 (2–4 ลอย: จุดยึด = สะโพก / จุดต่ำสุด) |
| a9c8 | ② พุ่งแทง | `dash` | 4 |
| 4510 | ③ งับกระดูก | `bite` | 4 |
| 41e8 | ④ โยนมีดเป็นพัด | `fan` | 4 |
| 5834 | ⑤ ขว้างหม้อสี | `throw` | 4 |
| 598c | ⑥ ปาดพู่กัน | `brush` | 4 |
| 192c | ⑦ หัวเราะคิกคัก | `laugh` | 4 |
| d8f0 | ⑧ จ้องลอกท่า | `steal` | 4 |
| 36c4 | ⑨ เรียกเงา / จมเงา | `shadow` | 4 |
| 8db8 | ⑩ โค้งคำนับ | `bow` | 4 |
| a910 | ⑪ โดนตี 4 มุม | `hurt` (แทนแถวจากคลิป · views S+SE / E / NE / N) | 7 |
| a0c4 | ⑫ ล้ม KO 4 มุม (มุมข้างวาดหัวไว้ซ้าย) | `ko` (views) | 1 |
| 43ec | ⑬ นั่งพัก 8 ภาพ | `assets/sit/hyena25_<8 ทิศ>.webp` (โหมด pics) | — |

- **ท่านั่ง:** ChatGPT วาด S, SE, E, NE, N แล้ว **NE ซ้ำ** (หันหลังมากขึ้นนิด) ตรงที่ควรเป็น NW, แล้ว W, SW → ภาพที่ 6 กลับด้านเป็น NW (`"mirror"` แบบ cat25_sit) · ค่า k .44 (ความกว้างหัวเทียบ idle) ยังต้องเช็กในเกม · รายการที่พิมพ์ออกมา: `{dir:'assets/sit/hyena25_',k:0.44,cx:{S:0.498,SE:0.482,E:0.556,NE:0.544,N:0.498,NW:0.544,W:0.47,SW:0.522},fy:{S:1.0,SE:1.0,E:0.997,NE:0.997,N:0.997,NW:0.997,W:0.997,SW:1.0}}` — ยังไม่ได้ใส่ `hero_sit.js`
- **หน้า HUD:** `assets/heroes/hyena/face25.webp` (172×172, หัวจากเฟรมแรกของคลิปยืน S)
- **ภาพเอฟเฟกต์** (`assets/fx/hyena/hx_<ชื่อ>.webp` · เป็น PNG โปร่งใสจริงอยู่แล้ว ใช้ alpha เดิม ไม่ต้องแยกพื้นดำ): 3b98 พื้นเวทีวงรีดาวเข็มทิศ = `hx_stage` (แทน `ring('stage')`) · 6854 กระจกตัวตลก = `hx_mirror` (`hyMirror`) · cd78 หัวหัวเราะ = `hx_laugh` (`hyHead`) · b694 หัวคำราม = `hx_jaw_open` · e8bc หัวแยกเขี้ยว = `hx_jaw_closed` (`hyJawU` / `hyJawL`; ทั้งคู่ตัดกรอบเดียวกัน) · d760 เจ้าโรงละครในวังวนม่วง = `hx_spirit` · **ยังไม่ได้วาดแทนชิ้นโค้ดใน `hyena_vfx.js`** (แกลเลอรี `hyena_fx.html` แค่โชว์ภาพในหัวข้อพับได้ + ใช้เฟรมยืน E ของแอตลาสใหม่ `standin25_E.webp` เป็นตัวแทนบนเวที · ยังไม่ได้ส่งขึ้น artifact)
- **เช็กแล้ว:** ดูภาพทุกแถวของแอตลาสวางบนจุดเท้า + socket · พรีวิวแผ่นท่าทุกแผ่นข้าง idle (ขนาดหัวเท่ากัน ไม่มีเฟรมชนขอบ cell) · ภาพนั่ง 8 ทิศ · ภาพเอฟเฟกต์บนพื้นขาว / เขียว / ดำ · แกลเลอรีเปิดผ่าน http.server: 45 เอฟเฟกต์รันครบไม่มี error · **ยังไม่ได้:** เล่นในเกมจริง (ยังไม่มีตัวละคร) · fxlab / herosweep · ขนาด `CHAR_SCALE.hyena` / `HERO_SIZE.hyena`""")

if __name__ == '__main__':
    h = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'sheets':
        if len(sys.argv) > 3 and sys.argv[3] == 'print':
            for k, b in SHEETS[h]['boxes'].items():
                print('==', k, len(b['box'])); print(b['box'])
            if SHEETS[h].get('sit'):
                print('== sit', len(SHEETS[h]['sit']['box'])); print(SHEETS[h]['sit']['box'])
        else:
            root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            p = os.path.join(root, '%s_POSE_PROMPTS_TH.md' % h.upper())
            open(p, 'w', encoding='utf-8').write(sdoc(h)); print('wrote', p)
    elif len(sys.argv) > 2 and sys.argv[2] == 'poses':
        if len(sys.argv) > 3 and sys.argv[3] == 'print':
            for k in POSES[h]['clips']:
                print('==', k, len(pbuild(h, k))); print(pbuild(h, k))
            if POSES[h].get('still'):
                print('== still', len(POSES[h]['still']['box'])); print(POSES[h]['still']['box'])
        else:
            root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            p = os.path.join(root, '%s_POSE_CLIP_PROMPTS_TH.md' % h.upper())
            open(p, 'w', encoding='utf-8').write(pdoc(h)); print('wrote', p)
    elif len(sys.argv) > 2 and sys.argv[2] == 'print':
        for d in DIRS:
            for a in ('idle', 'walk', 'attack', 'buff'):
                print('==', d, a, len(build(h, d, a))); print(build(h, d, a))
    else:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        p = os.path.join(root, '%s_CLIP_PROMPTS_TH.md' % h.upper())
        open(p, 'w', encoding='utf-8').write(doc(h)); print('wrote', p)
