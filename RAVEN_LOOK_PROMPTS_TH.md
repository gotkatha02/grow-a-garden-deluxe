# อีกาแห่งโอดิน (Odin's Raven): ลุคนักธนู ในลุค 2.5D (2026-11-27 10:58)

เจ้าของ: "ช่วยทำดีไซน์ของอีกาให้หน่อย อยากได้เป็นแนวนักธนูแบบรูปที่แนบไป ขอเป็นคอนเซปอาร์ตก่อน ขอพรอมต์ไปให้ chat gpt ทำรูป" + รูปตัวอย่าง 1 รูป (ไม่ได้เก็บใน repo — ไม่ใช่งานของเกม)
→ เขียนแบบเดียวตามแนวที่ขอ: **"Allfather's Archer" (นักธนูแห่งโอดิน)** วาดตรงเป็น**ลุค 2.5D** เหมือนบาสเทต มิโกะ แมวเนโกะมาตะ หมาป่า (ไม่ต้องวาดสองรอบ) · กล่องพรอมต์ส่งในแชตแล้ว · ฉบับอ่านบนมือถือ (Claude Doc): https://claude.ai/artifact/MT5f5MHzv4bP4a1CQrYS3P

**กติกาพรอมต์ (2026-11-25):** กล่องจบในตัว (สไตล์ + กติกา + แบบชีต + ดีไซน์อยู่ในกล่องเดียว) · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT

## รูปตัวอย่างที่เจ้าของแนบมา (ดูแล้วเห็นอะไร)
- ชีต 1536×1024 พื้นเขียว 8 ท่า: หน้า · เฉียงหน้าขวา · ข้างขวา · หลัง · หลังเฉียง · เฉียงหน้าซ้าย · ง้างยิง (ลูกธนูหัวฟ้าเรือง) · ย่อตัวยิง — ลุคแบน ยังไม่ใช่ 2.5D
- **หน้าเป็นเหยี่ยว ไม่ใช่อีกา:** จะงอยงุ้มแหลม แถบขาวเหนือตา ขนกรมท่า ตาเหลือง
- **ชุดเกือบเหมือนนกฮูก (Snowy Owl Reborn) ของเรา:** เสื้อกรมท่าขอบครีมลายปม ปกขนครีม เข็มกลัดกลมทองกลางอก + ขนนกห้อย เข็มขัดหนังน้ำตาล 2 เส้น ผ้าคลุมขนนกยาวถึงข้อเท้า รองเท้าเกราะ
- **ส่วนที่เท่ เก็บไว้:** ผ้าพันคอแดงยาวปลิว · ธนูทอง · ซองลูกธนูบนหลัง · ตาทองดุ · หงอนแหลมลู่หลัง · ท่าง้างสายเต็ม
- → **อย่าแนบรูปนี้ให้ ChatGPT** (มันจะลอกหน้าเหยี่ยว + ชุดนกฮูกกลับมา) ส่วนที่ชอบเขียนลงกล่องแล้ว

## เปลี่ยนเป็นนักธนูกระทบอะไรบ้าง
- **สกิลตอนนี้เป็นหอกทั้งชุด** (`char_raven.js`, RAVEN_SKILLS_TH.md, หน้าเลือกตัว r 'Rune Lancer' · 'อีกาของโอดินถือหอกรูน'): Rune Spear (ตีปกติแทง ระยะ 90) · Memory Thrust · Twin Crescent · Shadow Swap · Gungnir Throw · Memories of Valhalla (หอกวิญญาณ) · Gungnir Combo · Gungnir, Spear of Odin → **ยังไม่เปลี่ยน รอเจ้าของยืนยันธนู** แล้วค่อย: เปลี่ยนชื่อ / คำอธิบาย / เอฟเฟกต์โค้ด (หอกแทง → ลูกธนู), BASIC_RANGE, bench ใหม่ (`ONLY=raven python3 tools/qa/build_matrix.py 3`) · กลไก (ความทรงจำ รูน ฮูกินจุดร่ายที่สอง มูนินซ้ำ) ใช้ต่อได้ทั้งหมด
- **ดีไซน์รองรับไว้แล้ว:** ปลายธนูเป็นใบมีดทอง (สกิลกวาด / ปัด / สลับตัว ฟันด้วยธนูได้) · ลูกธนูหัวใบหอกทอง 1 ลูกในซอง (กุงนีร์)
- **สไปรต์:** ตอนนี้ยืมหมาป่า (`assets.js` ย้อมเข้ม CHAR_FILTER) → ลุคนี้ = คลิปใหม่ 20 อัน → `assets_raven.js` (prefix ใหม่) · ร่างแยกมูนิน / ฮูกินวาดจากเฟรมของตัวเอง (MUN_FLT / HUG_FLT) → เปลี่ยนตามเอง
- **สีเอฟเฟกต์ในโค้ด (RVC):** ทอง `#ffd36a` = ตัวเอง · ม่วง `#b48cff` = มูนิน · ฟ้า `#7fd8ff` = ฮูกิน → บนตัวอีกาห้ามม่วง / ฟ้าน้ำแข็ง (ไม่งั้นกลืนกับร่างแยก)
- **ขนาด:** `HERO_SIZE.raven` .63 (เกมย่อเอง) — ดีไซน์ไม่ต้องวาดตัวเล็ก สัดส่วนเท่าแมวโรนินในภาพแนบ
- **ภาพหน้าเลือกตัว:** ตอนนี้เงา '?' (ไม่มี `assets/heroes/raven/`) → ภาพใหญ่ของชีตที่เลือกใช้ทำได้เลย

## กติกา (อยู่ในกล่องแล้ว)
- **ลุค 2.5D + สัดส่วน** เหมือน 4 ตัวใน `hero25_lineup2_ref.jpg` · ผู้ชาย → เทียบ**แมวโรนิน** ~3.5 หัว (ไม่นับหงอน) ตัวเพรียวนักกีฬา ไม่ใช่ตุ๊กตากลม ไม่ใช่ผู้ใหญ่ตัวสูง
- **อีกาจริง ไม่ใช่เหยี่ยว:** ปากหนาดำเงา ปลายโค้งลงนิดเดียว ขนแข็งคลุมโคนปาก ขนคอแหลมฟู **ไม่มีแถบขาวเหนือตา** ตาทองหรี่คม หงอนแหลมลู่หลังขนาดราวหัว
- (กติกาเดิม 2026-11-22 22:57 ยังใช้) หัว ปาก ตาทั้งสองข้างเห็นตลอด ห้ามหมวก ฮู้ด หน้ากาก หมวกเกราะ ปกสูง · ไม่ฟูเป็นก้อน · ของห้อยน้อย · ห้ามเขียว (คลิปตัดพื้นเขียว)
- **ธนูรีเคิร์ฟในมือซ้ายทุกมุม** (ง้างสายมือขวา) สูงราวตัว ไม่สะพายหลัง อยู่ในภาพทั้งคัน · ซองธนูบนหลัง
- **ปีกพับแนบหลัง** ปลายแหลมถึงหลังเข่า ไม่กว้างกว่าไหล่ แขนแยกจากปีก · **ขาเกล็ดดำ กรงเล็บดำ ไม่ใส่รองเท้า**
- **ไม่ซ้ำนกฮูก** (ห้ามกรมท่า ปกขนครีม เข็มกลัดกลมกลางอก) · **ไม่ดำ-ทองล้วน** (อนูบิส) · ไม่ซ้ำ 4 ตัวในภาพแนบ + จากัวร์ สิงโต ลิง แอคโซลอทล์ แรด · ไม่ลอกตัวละครอีกาจากเกม / หนัง / อนิเมะ
- **ห้ามตัวอักษร:** รูน = ขีดตรงง่ายๆ ไม่ใช่ตัวอักษรจริง
- **ชีต:** ซ้าย = ภาพใหญ่ง้างสุดสายเล็งไปขวา · ขวาบน = หน้า / ข้างหันขวา / หลัง ยืนเฉย ธนูตั้งมือซ้าย · ขวาล่าง = ยิงความทรงจำ (มูนินเงาควันม่วงยิงตามช้ากว่านิดหนึ่ง ลูกธนูเงาม่วงตามลูกทอง) + ยิงรูน (ลูกธนูรูนฟ้า ฮูกินแสงฟ้าครึ่งตัวหลังไหล่ขวายิงพร้อมกัน)

## ดีไซน์: Allfather's Archer (นักธนูแห่งโอดิน)
นักธนูประจำฟ้าเหนือของโอดิน: อีกาดำเงาตาทองคม ผ้าพันคอแดงเข้มยาวปลิว ธนูปีกอีกาดำ-ทองปลายใบมีด

| ส่วน | ดีไซน์ |
|---|---|
| หัว | หงอนขนแหลมลู่หลังขนาดราวหัว · ปากหนาดำเงา ขนแข็งคลุมโคนปาก · ขนคอแหลมฟู · ตาทองหรี่คม ขอบตาเข้ม |
| ปีก | ปีกดำพับบนหลังเหมือนเสื้อคลุมขนนกเพรียว ปลายแหลมถึงหลังเข่า · แขนแยก มือขนดำ |
| ชุด | โค้ตหนังสีเทาหินยาวกลางต้นขา คอวี ผ่าหน้าและข้าง ขอบทองเส้นเดียว · กางเกงเทาถ่านถึงใต้เข่า |
| ผ้าพันคอ | แดงเข้ม พันสองรอบ ต่ำพอให้เห็นปากทั้งหมด ชายยาว 2 เส้นปลิวไปหลัง (ส่วนที่ขยับตอนยิง) |
| เกราะ / มือ | บ่าซ้าย (แขนถือธนู) เหล็กเข้มรูปขนนกซ้อน 3 ชั้น ขอบทอง · ปลอกแขนหนังดำขอบทองแขนซ้าย · ถุงมือนักธนูนิ้วขาดมือขวา |
| สาย / เข็มขัด | สายหนังดำคาดอกจากไหล่ขวาลงสะโพกซ้าย (หิ้วซอง) · เข็มขัดดำ หัวเข็มขัดทองกลมรูปอีกาสองตัวบินวนกัน (ฮูกิน + มูนิน) |
| ธนู | รีเคิร์ฟสูงราวตัว มือซ้าย · กิ่งไม้ลงรักดำแกะเป็นปีกอีกากาง ขนนกซ้อน ขอบทอง · ปลายสองข้างเป็นใบมีดทองโค้งสั้น · ด้ามพันแดง การ์ดทองกลม · สายเงิน · รอยรูนแกะ ไม่เรือง · ขนอีกา 1 เส้น + ลูกปัดทองห้อยใต้ด้าม |
| ซองธนู | หนังดำขอบทองบนหลัง ปากซองเหนือไหล่ขวา · ลูกธนูหางขนอีกาดำ ปลายทอง · ลูกยาวหัวทองรูปใบหอก 1 ลูก (กุงนีร์) โผล่สูงกว่าอัน |
| ขา | ขาเกล็ดดำใต้เข่า กรงเล็บดำ พันผ้าแดงบางที่ข้อเท้า ไม่ใส่รองเท้า |
| ท่าภาพใหญ่ | ง้างธนูสุดสาย เล็งไปขวา ลูกธนูปลายทอง ตาหรี่ตามลูกธนู ขากางมั่น ชายผ้าพันคอ + ปลายปีกปลิวไปหลัง |

| สี | Hex | ตรงไหน |
|---|---|---|
| ดำอีกา | #16161E | ขน ปาก กรงเล็บ |
| ประกายน้ำเงินเหล็ก | #3E5576 | ไฮไลต์ขน (ไม่ม่วง) |
| ทองตา | #F2B230 | ตา |
| เทาหิน | #5B6270 | โค้ต |
| เทาถ่าน | #33343B | กางเกง |
| แดงเข้ม | #A3202E | ผ้าพันคอ ด้ามธนู ผ้าพันข้อเท้า |
| ทอง | #E0A93A | ขอบธนู ใบมีด หัวเข็มขัด ขอบเกราะ |
| เหล็กเข้ม | #6F7887 | บ่าซ้าย |
| หนังดำ | #24201F | สายคาด ซองธนู ถุงมือ |
| เอฟเฟกต์ (ท่าแอ็กชันเท่านั้น) | #FFD36A / #B48CFF / #7FD8FF | ลูกธนูตัวเอง / มูนิน / ฮูกิน (= RVC ในโค้ด) |

## วิธีใช้
1. เปิดแชต ChatGPT **ใหม่**
2. แนบ **`tools/ref/hero25_lineup2_ref.jpg` รูปเดียว** (ส่งในแชตแล้ว) · **ไม่แนบรูปนักธนูตัวอย่าง** · ไม่แนบชีตอีกา v1 (หมวกปีกกว้างจะกลับมา)
3. ส่งกล่องด้านล่าง ข้อความเดียวได้ 1 ภาพ
4. ยังไม่ตรง → ประโยคแก้ภาพ (ต่อท้ายแล้วส่งในแชตเดิม) · แก้แค่บางจุด → ใช้แปรงเลือกจุดใน ChatGPT (สั่งแก้ทั้งภาพมันวาดใหม่หมด) · ส่งภาพกลับมาให้ดู

ประโยคแก้ภาพ:
- หน้าออกเหยี่ยว / อินทรี → `He is a RAVEN, not a hawk or an eagle: a thick glossy black beak with only a slight curve at the tip, bristly feathers over the base of the beak, shaggy spiky throat feathers, and no white or pale stripe over his eyes.`
- ชุดคล้ายนกฮูก → `Remove the navy cloth, the cream fur collar and the round chest brooch: his coat is slate-grey leather and his scarf is deep crimson.`
- ปีกเป็นก้อน / ยาวถึงพื้น → `Make his folded wings slim and pointed, ending at the backs of his knees and never wider than his shoulders - not a big round feather cloak.`
- ธนูผิดมือ / สะพายหลัง / ล้นกรอบ → `His bow is always in his LEFT hand, never on his back, and the whole bow stays inside the picture.`
- ผ้าพันคอ / ปกบังปาก → `The scarf sits low on his neck: his whole beak, both eyes and his head always show - no hat, no hood, no high collar.`
- ตัวกลมเหมือนตุ๊กตา → `Give him exactly the proportions of the grey cat ronin in the attached image: about three and a half heads tall, a slim athletic body - not a round plush toy.`
- ตัวสูงเหมือนผู้ใหญ่ → `Make him as chibi as the cat ronin in the attached image: a bigger head and a compact body - not a tall adult.`
- ลายเส้นไม่เหมือนตัวอื่น → `Render him exactly like the four heroes in the attached image: the same outline weight, the same soft cel shading, rim light and glossy gold - as if the same artist drew him.`
- ร่างแยกหาย / สีผิด → `In the two action poses: a half-transparent smoky VIOLET shadow double copies his shot from right behind him, and a small half-transparent glowing FROST-BLUE double floats behind his right shoulder; the hero himself has no violet and no frost blue.`
- มีสีเขียว → `Remove every green: no green, teal, mint, jade, olive or lime anywhere.`
- มีตัวอักษร → `Remove every letter or written symbol: rune marks are only simple straight strokes.`
- อยากได้ตัวเมีย → `Make the hero female - a young raven archer girl - and keep the cool look and everything else.`
- อยากลองโทนเงิน → `Same hero, but with an ash-white scarf and ankle wraps, and a silver bow with silver blades and silver fittings instead of crimson and gold.`

### กล่องพรอมต์ — ชีตดีไซน์ "Allfather's Archer" · แนบ `hero25_lineup2_ref.jpg`
```
Character design sheet for ONE hero of my cute cartoon fantasy MMORPG (animal heroes from Norse, Greek, Egyptian, Japanese and Aztec myths).

STYLE: the game's 2.5D look, exactly like the attached image (four heroes of my game already drawn in this look: a white cat priestess with a floating book, a white fox shrine maiden with a staff, a grey cat ronin with two tails and a white wolf warrior with a greataxe). Stylized 3D-looking game characters with solid volume, rendered like hand-drawn art: clean dark-brown outlines around the silhouette and the main shapes, soft cel shading in 2-3 tones that follows the forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, glossy painted highlights on gold, steel and lacquer. Matte painted textures that read clearly: glossy black feathers, soft leather, wool cloth, lacquered wood, dark steel and gold (not chrome). Bright, warm, saturated colours. Not photorealistic, not glossy plastic, not a flat drawing and not a painting. Every figure on the sheet is seen from slightly above, about 30 degrees, with no perspective distortion. Copy ONLY the look, the outline weight, the finish and the BODY PROPORTIONS of those four heroes, not their designs, faces or colours. The grey cat ronin shows exactly how a male hero of my game is proportioned: this hero must have the same proportions, but must not look like him.

THE HERO: Odin's Raven, the rune archer of the Norse lands - one of the two ravens of Odin, the one-eyed king of the gods, now a hero who fights with a bow from a middle distance. He never fights alone: two doubles of himself copy him. Muninn (memory) is a dark violet shadow of him that follows one beat behind and repeats his shots; he can store his best shots in Muninn's memory and replay them all at once when a boss lets its guard down. Huginn (thought) is a small double of glowing frost-blue light, half his size, that floats behind his right shoulder, flies off to perch wherever he sends it and shoots rune arrows from there; runes gather around Huginn and burst. His skills: a golden spear-headed arrow that flies through every enemy in a line (Gungnir), a swap of places with his own shadow, sweeps with the blades of his bow, a storm of icy runes, a thread of runes between him and Huginn, a rain of spirit arrows from the heroes of Valhalla, and Odin's eye that marks his enemies. He must look COOL, sharp and heroic - the hero players pick to outsmart a boss with perfect timing - while staying cute in the game's style:
- a real RAVEN, not a hawk, a falcon or an eagle: a raven's head with glossy blue-black feathers; a crest of long spiky feathers swept back from his brow like a wild hairstyle, about as big as his head and never hiding his eyes; a strong, thick, glossy black beak with only a slight downward curve at the tip (not a hawk's sharp hook) and bristly black feathers over the base of the beak; shaggy spiky throat feathers under the beak like a real raven; NO white or pale stripe over the eyes; fierce narrowed gold eyes with dark rims under angled feather brows - confident, never sleepy
- his head, his whole beak and both eyes are always fully visible: no hat, no hood, no mask, no helmet and no high collar
- the SAME BODY PROPORTIONS as the grey cat ronin in the attached image: about three and a half heads tall from the top of his head to his soles (the crest not counted), a big head, a short torso, slim but strong arms and legs, drawn as tall as the cat ronin. A young athletic hero - not a round plush toy or mascot and not a tall adult
- his own black wings are folded on his back like a sleek feathered cape: long slim feathers that end in sharp points at the backs of his knees, never wider than his shoulders; he has separate arms with black feathered hands that hold the bow
- below the knees he has black scaly raven legs with strong black talons instead of feet - no shoes
- his ONE weapon is a big recurve BOW, always in his LEFT hand in every view (he draws the string with his right hand), never on his back, about as tall as he is and always fully inside the picture; its shape and colours are given in the design below. On his back he carries a slim quiver of arrows with black raven-feather fletching
- only a few dangling items; something that moves when he shoots (his scarf tails)
- big clear colour blocks that read at a small size: the black feathers, one main cloth colour, one accent colour and gold; no tiny busy patterns all over - at most one thin border band
- his doubles have fixed colours in the game - smoky violet for Muninn and glowing frost blue for Huginn - so there is no violet and no frost blue on the hero himself: he must stand out from his doubles
- no green anywhere on him (the game's animation clips are cut on a green screen): no green, teal, mint, jade, olive or lime
- clearly different from my other heroes, above all the other Norse bird hero - a snowy owl crossbowman (white feathers with dark speckles, a navy-blue shoulder cape with cream zigzags, a cream fur collar, a round snowflake brooch, brown leather belts and big brown boots, a wooden crossbow) - so no navy, no cream fur collar and no round chest brooch; also the four heroes in the attached image (the snow-white cat priestess, the white fox shrine maiden in white and crimson, the grey cat ronin in plum with a golden straw cloak, the white wolf warrior in navy with a crimson fur-lined cape and a greataxe), a black jackal warrior in black and gold with a chain flail (so he is not only black and gold), a golden jaguar dancer girl, a white lion wrestler, a snow monkey monk, a pink axolotl water mage and a woolly rhino
- an original design, not based on any raven or crow character from a game, film, anime or book
- no letters or words anywhere: rune marks are only simple straight strokes, never real letters; other patterns are only simple feather shapes, knots and stripes

SHEET: ONE wide image 1536x1024 on a plain soft cream background. No text, no labels, no names, no logo, no watermark.
LEFT HALF - the hero large, full body, three-quarter front view, in the pose given below. TOP RIGHT - a small turnaround of the same hero standing neutral, the bow upright in his left hand: front, side facing right, back, all the same height. BOTTOM RIGHT - two small action poses of the same hero side by side: a memory shot (he looses a gold-glowing arrow to the right, and right behind him a half-transparent double of smoky violet shadow - Muninn, the same silhouette, outfit and bow in simplified form - shoots the same arrow a moment later, a violet shadow arrow following the gold one, a few black feathers drifting) and a rune shot (he draws a frost-blue glowing rune arrow, and behind his right shoulder a small half-transparent double of glowing frost-blue light - Huginn, half his size - shoots the same rune arrow with him, a few simple rune marks floating around Huginn).
Keep the hero identical in every view, with the same proportions in every figure. This is a new, separate design: reuse nothing from earlier pictures in this chat.

THE DESIGN - "Allfather's Archer": Odin's sharp-eyed ranger of the northern skies - a sleek black raven archer with a long crimson scarf, the picture players should see when they hear 'Odin's raven with a bow'. Glossy blue-black feathers with a cool steel-blue sheen (never violet), fierce gold eyes, a glossy black beak and black talons. A wide deep-crimson scarf wound twice round his neck, low enough that the whole beak shows, its two long tails fluttering behind him. A short fitted ranger coat of slate-grey leather that ends at mid-thigh, open in a V at the chest and split at the front and sides for running, with one thin gold border; dark charcoal trousers that end just below the knee; thin crimson cloth wraps around his ankles above the talons. A black leather strap runs across his chest from the right shoulder to the left hip and holds the quiver; a black belt with a round gold buckle showing two ravens circling each other (Huginn and Muninn). On his LEFT shoulder (his bow arm) a dark-steel shoulder guard shaped like three overlapping feathers with a gold rim; a black leather bracer with a gold rim on his left forearm and a fingerless black archer's glove on his right hand. His bow: a big recurve bow whose two limbs are shaped like a raven's spread wings - black lacquered wood carved with overlapping feathers and edged with gold, each limb tip ending in a short curved gold blade - with a crimson-wrapped grip, a small round gold guard, a thin silver string and a few carved rune strokes along the limbs that do not glow; one black raven feather with a gold bead hangs under the grip. His quiver: slim black leather with gold rims, its top above his right shoulder, black-fletched arrows with gold nocks and one longer arrow with a golden spear-shaped head (Gungnir) standing taller than the rest. Colours: glossy black, slate grey and deep crimson, with gold - no navy, no cream fur, not only black and gold. Pose: drawing his bow at full draw, aiming toward the right side of the picture with a gold-tipped arrow on the string, his gold eyes narrowed along the arrow, legs braced wide, his scarf tails and wing tips swept back by the wind.
```

## ขั้นต่อไป (หลังลุคผ่าน)
1. ภาพใหญ่ → ภาพหน้าเลือกตัว: `python3 -I tools/bigpose_cut.py SHEET OUT.png` → `python3 -I tools/select_cut.py assets/heroes raven=<png>` → `assets/heroes/raven/select.webp` + ใส่ 'raven' ใน SELA (char_create.js) แทนเงา '?' · เก็บชีตเป็น `assets/heroes/raven/sheet_archer.webp`
2. ภาพยืน 2.5D 5 มุมบนพื้นเขียว แบบ KITSUNE_LOOK_PROMPTS_TH.md 'เลือกแล้ว': SE ก่อน (แนบชีต + `style_ref_wolf25.jpg` = `assets/heroes/wolf/view25_SE.webp`) แล้ว S / E / NE / N (แนบภาพ SE ที่ได้ + ชีต) · ธนูมือซ้ายทุกมุม ยืนถือธนูต่ำข้างตัว (ท่าเริ่มของคลิปยิง)
3. `HEROES['raven25']` ใน `tools/clip_prompts.py` (attack = ดึงลูกธนูจากซอง ง้างสายแล้วปล่อย ค้างท่าปล่อย · buff = ยกธนูตั้งตรงหน้า ค้าง ~1 วิ · ไม่มีเอฟเฟกต์ในคลิป) → 20 คลิป → `tools/cliphero.py` → `assets_raven.js` (เวลาเฟรมคัดลอกจากเฟรมหมาป่าที่ใช้อยู่ → จังหวะโดนเท่าเดิม) + CHAR_SCALE + หน้า HUD + socket ปลายลูกธนู
4. ถ้ายืนยันธนู: สกิลหอก → ธนู (ชื่อ คำอธิบาย เอฟเฟกต์โค้ด BASIC_RANGE) แล้ว bench ใหม่

## ชีตใหม่ของเจ้าของ + ภาพ 2.5D มุมแรก (2026-11-27 11:36)

เจ้าของส่งชีตใหม่ + "สัดส่วนนี้มันเข้าได้กับเกมและตัวอื่นไหม ในกราฟฟิก2.5d" → 11:39 "มันดูเป็นการ์ตูนไปหน่อย ถ้าเทียบกับตัวอื่น" · เก็บไว้ที่ `assets/heroes/raven/sheet_archer.webp` (ไม่ได้มาจากกล่อง Allfather's Archer ด้านบน: ชุดตามรูปนักธนูตัวอย่าง · ฮูกินวาดเป็นนกสีฟ้าตัวเล็ก ไม่ใช่ร่างแยกครึ่งตัว)

หน้าตาตามที่วาด: ขนดำอมม่วงเข้ม · หงอนขนแหลมใหญ่ลู่ขึ้นหลัง · ขีดขาวครีมเหนือตาเหมือนคิ้ว · ตาเหลืองทอง · ปากงุ้มเทาเข้ม · ปกขนครีม + ผ้าพันคอแดงผูกที่คอ ชายยาวปลิวไปหลัง (ด้านหลังเป็นผืนแดงยาวมีลายปมทอง) · เข็มกลัดทองกลมลายปมที่อกขวา + สายหนังน้ำตาลไขว้อก · เสื้อโค้ตกรมท่ายาวถึงเข่า ลายปมทองที่ชายหน้า ขอบขนครีม · เข็มขัดหนังน้ำตาล 2 เส้น หัวเข็มขัดเงินสี่เหลี่ยม + ขนนกครีมปลายทองห้อย · แขนขนดำ ปลอกแขนเกล็ดเข้ม + กำไลทอง มือเทาเข้ม · ปีกดำพับเป็นผ้าคลุมถึงเข่า · ขนครีมพันใต้เข่า ขาเกล็ดดำ กำไลข้อเท้าทอง กรงเล็บดำใหญ่ · ธนูรีเคิร์ฟทอง กิ่งกรมท่ามีรอยรูนฟ้า (ในชีตเรืองแสง) ด้ามพันแดง มือซ้าย · ซองธนูหนังน้ำตาลขอบทองบนไหล่ขวา ลูกธนูหางขนครีม · ไม่มีสีเขียว

วัดสัดส่วน = ปลายหู / หงอน / เขา ถึงคาง เทียบความสูงถึงเท้า (บอร์ดเทียบส่งในแชตแล้ว; สร้างด้วย /home/claude/work/ravenprop/py/board.py ไม่อยู่ใน repo):

| ตัว | หัว 1 : สูง |
|---|---|
| บาสเทต 2.5D | 3.2 |
| มิโกะ 2.5D | 3.1 |
| แมวเนโกะมาตะ 2.5D | 3.1 |
| **อีกา ชีตใหม่ (หน้าตรง แบน)** | **2.8** |
| หมาป่า 2.5D | 4.2 |
| แรด 2.5D | 3.8 |

สรุป: สัดส่วนอยู่ในกลุ่มชิบิ ใกล้แมว / มิโกะ แต่หัว + หงอนใหญ่กว่านิด และพอเป็นมุมกล้องมองจากบน หัวจะดูใหญ่ขึ้นอีก → หงอนเล็กลงไม่สูงเกินหน้า ขาและตัวยาวขึ้นนิด ปีกเพรียวแนบตัว · ที่ดู "การ์ตูนกว่า" ไม่ได้มาจากสัดส่วนเป็นหลัก แต่มาจากการลงเส้นลงสี: เส้นหนาเข้มรอบทุกขนนก · สีเรียบ 2 โทน · หงอน / ปีกเป็นแท่งแหลมแบน · ตากลมโต · ภาพหน้าตรงแบน ไม่มีปริมาตร / แสงขอบ / มุมกล้องจากบน (ชีตของบาสเทต แมว มิโกะ ก็แบนแบบนี้ ลุค 2.5D มาตอนวาดภาพยืนทีละมุม)

ข้อสังเกต (คงไว้ตามที่เจ้าของเลือก): ชุดยังคล้ายนกฮูก (ปกขนครีม เข็มกลัดกลมกลางอก เข็มขัดหนังน้ำตาล เสื้อกรมท่าลายปม) และขีดขาวเหนือตาแบบเหยี่ยว · รูนฟ้าบนธนู = สีของฮูกิน (ในภาพยืนสั่งไม่ให้เรือง)

### กล่อง 2.5D มุม SE (ทดสอบลุค · ส่งก่อน) · แนบ 2 รูป: ชีตอีกา (`raven_ref_sheet.jpg`) + `hero25_lineup2_ref.jpg`
แชต ChatGPT ใหม่ · ส่งในแชตแล้ว
```
Redraw the raven archer from the first attached picture (his design sheet) as a 2.5D game character: the same character, outfit, colours and bow, standing calmly, but rendered like a stylized 3D game model seen from the fixed camera of a top-down MMORPG - exactly the rendering style, camera and body proportions of the four heroes in the second attached picture (a white cat priestess, a white fox shrine maiden, a grey cat ronin and a white wolf warrior). Use the second picture ONLY as the example of this look and of how big a hero's head is compared with his body; do not copy their designs, faces or colours.

The look: a real 3D model with solid volume and depth - rounded forms that clearly turn in space (his head and beak, the feather crest, the folded wings, his arms, the coat, his legs, the bow and the quiver) - rendered with a toon shader that imitates hand-drawn art: clean THIN dark-brown outlines only around the silhouette and the main shapes (no thick black cartoon outline around every feather), soft cel shading in 2-3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, and a thin bright rim light along the edges. Matte painted textures that read clearly: layered soft black feathers with a deep purple sheen and fine painted feather detail (not flat spikes), soft cream fur, navy wool cloth, brown leather, and gold with soft painted highlights (not chrome). Warm, slightly retro storybook colours like the heroes in the second picture. It must look like a 3D model like them, not a flat 2D cartoon sticker - but not photorealistic, not glossy plastic and not a painting.

Proportions - make him match the heroes in the second picture, above all the grey cat ronin: about three heads tall counting his crest (his head with the crest is about a third of his height). Compared with the design sheet, his head and crest are a little smaller, his body and legs a little longer, and his folded wings slimmer, close to his body and never wider than his shoulders. The crest stays spiky and swept back, but is no taller than his face. His eyes are a little smaller than in the sheet, with detailed golden irises, dark pupils and a small highlight - sharp and confident, not big round cartoon eyes.

Camera: looking down at him from about 30 degrees above, with no perspective distortion (no fisheye): we see a little of the top of his head, his crest and his shoulders, and his feet are slightly foreshortened - the same camera as in the second picture.

View: FRONT THREE-QUARTER view - turned toward the RIGHT side of the picture, facing down and to the right, like the heroes in the second picture. He stands straight with his feet a little apart. The bow stands upright in his LEFT hand on the RIGHT side of the picture, its lower tip a little above the ground, with no arrow on the string. His right hand hangs relaxed at his side. The quiver shows above his right shoulder. Both eyes open, a calm, focused look, beak closed.

His look, nothing added and nothing left out (as in the design sheet): a raven with very dark purple-black feathers; a big crest of long spiky feathers swept up and back; a short cream-white stripe above each eye like an eyebrow; golden-yellow eyes; a strong dark grey hooked beak. A cream fur collar round his neck and shoulders, and a red scarf tied at his throat with two long ends flowing behind him; at the back the scarf hangs down as a wide red panel with a gold knot emblem. A round gold brooch with a knot pattern on his right chest, and brown leather straps crossing his chest. A navy-blue coat to the knees with gold knot patterns on its lower front panels and a cream fur hem; two brown leather belts with a square silver buckle, and a few cream feather charms with gold caps hanging from the belt. Dark feathered arms with dark scaly bracers and gold bands, dark grey hands. His folded black wings hang behind him like a feathered cloak down to his knees. Cream fur leg warmers below the knees, dark scaly legs with gold ankle bands, and big black talons. His bow: a gold recurve bow with dark navy limbs inlaid with blue rune marks, a red-wrapped grip with gold bands and pointed gold tips, and a thin string. His quiver: brown leather with gold bands on his back, arrows with cream feather fletching.

ONE square picture with only this one raven on a plain flat pure green background (#00FF00): no gradient, no floor, no shadow under him, no other views, no text, no logo, no frame. Leave lots of empty green space for animation: from the top of his crest to his talons he fills only about HALF of the picture's height, standing a little below the middle, with wide empty green space above his head and on both sides; the whole bow, the crest and the quiver stay well inside the picture. No green anywhere on him. No glow: the blue rune marks on the bow are plain painted blue, not glowing. No arrows flying, no feathers flying, no sparkles, no motion lines, no effects.
```

ประโยคแก้ภาพ (ส่งต่อในแชตเดิม):
- ยังดูแบน / การ์ตูน → `Make him look like a 3D toon-shaded game model exactly like the heroes in the second picture: thinner dark-brown outlines, soft shading that follows the forms, a rim light and painted feather texture - not a flat cartoon drawing.`
- หัว / หงอนยังใหญ่ → `Make his head and crest smaller so that he is about three heads tall, like the grey cat ronin in the second picture.`
- ตัวสูงเกิน / เหมือนผู้ใหญ่ → `Keep him chibi like the grey cat ronin: a big head and a compact body - not a tall adult.`
- ตาโตกลมแบบการ์ตูน → `Make his eyes smaller and sharper, with detailed golden irises like the grey cat ronin's eyes.`
- ธนูผิดมือ / ล้นกรอบ → `The bow is in his LEFT hand on the right side of the picture, and the whole bow stays inside the picture.`
- อยากให้ต่างจากนกฮูก (ไม่บังคับ) → `Replace the cream fur collar with a collar of short black raven feathers, and the round chest brooch with a small gold clasp shaped like two ravens.`
- อยากได้หน้าอีกาแท้ ไม่ใช่เหยี่ยว (ไม่บังคับ) → `Remove the cream stripes above his eyes and make his beak thick with only a slight curve at the tip, like a real raven.`
- แก้แค่บางจุด → ใช้แปรงเลือกเฉพาะจุดใน ChatGPT

ต่อจากนี้: มุม SE ผ่าน → มุม S / E / NE / N (แนบภาพ SE ที่ได้ + ชีต) → `raven25` ใน tools/clip_prompts.py → 20 คลิป → assets_raven.js · สกิลยังเป็นหอก (ดูหัวข้อด้านบน)

## ภาพ 2.5D มุม SE มาแล้ว → ภาพยืน 2.5D อีก 4 มุม (2026-11-27 11:51)

เจ้าของส่งภาพ 2.5D มุม SE จากกล่องข้างบน (ไม่มีข้อความ) → เก็บเป็น `assets/heroes/raven/view25_SE.webp` (1254² พื้นเขียว q92)

### ตรวจภาพ
- ตัวสูง 743 px = 59 % ของภาพ (ยอดหงอน y 358 ถึงปลายกรงเล็บ y 1101) · เหนือหัวว่าง .48 เท่าตัว · ซ้าย .45 · ขวา .50 · ใต้เท้า 152 px
- **สัดส่วน ~3 หัวนับหงอน** (หัวรวมหงอน ~250 px) — ใกล้แมว / บาสเตด / มิโกะ 2.5D แล้ว (ชีตแบนเดิม 2.8)
- ลุค 2.5D ผ่าน: เส้นขอบบางลง ขนนกมีลายระบาย มีแสงขอบ เงาตามรูปทรง — ไม่ใช่สติกเกอร์แบนแบบชีตแล้ว
- ไม่มีสีเขียวบนตัว (เขียวในกรอบตัวมีแค่ช่องระหว่างสายกับคันธนู และระหว่างลูกธนูในกระบอก = พื้นหลังจริง)
- ธนูมือซ้าย (ขวาของภาพ) · กระบอกธนูเหนือไหล่ขวา (ซ้ายของภาพ) · เข็มกลัดอกขวา · ผ้าแดงลายปมทองปลิวหลังฝั่งซ้ายของภาพ · ปีกพับเป็นเสื้อคลุมขนนก — ตรงชีต
- จุดเล็ก: **อักษรรูนบนธนูยังเรืองแสงนิดๆ** (สั่งในคลิปว่าไม่เรือง) · **ขนม่วงใกล้สีร่างมูนิน** (MUN_FLT ม่วงเข้ม) → แก้ในโค้ดตอนใส่สปรายต์ (มูนิน = เงาดำขอบม่วง) ไม่ต้องแก้รูป

### วิธีใช้
แชต ChatGPT เดิมที่ทำภาพ 2.5D · **ทุกกล่องแนบ 2 รูป: ภาพ 2.5D มุม SE ที่ได้ + ชีตดีไซน์** (`raven_ref_sheet.jpg` หรือชีตเดิมของเจ้าของ) · ส่งทีละกล่อง · ชีตใช้ดูแค่ตำแหน่งธนู / กระบอก / ผ้า / ปีก ของมุมนั้น (มุมหลังของชีตถือธนูผิดข้าง — กล่อง N บอกให้ทำตามคำ ไม่ใช่ตามชีต) · ได้แล้วเก็บเป็น `assets/heroes/raven/view25_<ทิศ>.webp`

ฝั่งที่ถือธนู (มือซ้ายทุกมุม): S ขวาของภาพ · SE ขวาของภาพ · E อยู่หน้าตัว (มือข้างไกล) · NE ซ้ายของภาพข้างตัว · N ซ้ายของภาพ · กระบอกธนู: เหนือไหล่ขวา = S / SE ซ้ายของภาพ · E หลังตัวซ้ายของภาพ · NE / N ขวาของภาพ

### มุม S — หน้าตรง · แนบ 2 รูป: ภาพ 2.5D มุม SE ที่ได้ + ชีตดีไซน์
```
Draw the same 2.5D raven archer as in the attached 2.5D picture, now seen from another direction: FRONT view. Use the attached 2.5D picture for exactly how he must look, and the attached design sheet only to check where his bow, quiver, scarf and wings go in this view (the front view in the top row of the sheet) — do not copy the sheet's flat drawing style.

The look, exactly as in the 2.5D picture: a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art — clean thin dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, and matte painted textures (layered feathers with fine painted detail, soft fur in clumps, woven cloth, leather, gold with soft painted highlights (not chrome)). Warm, slightly retro storybook colours. Not photorealistic, not glossy plastic, not a flat 2D drawing. The same chibi proportions — about three heads tall counting his crest — the same crest and the same face as in the 2.5D picture, and the same size in the picture.

Camera: exactly the same as in the 2.5D picture — looking down at him from about 30 degrees above with no perspective distortion, so we see a little of the top of his head and shoulders and his feet are slightly foreshortened.

View: FRONT view — he faces us directly, standing straight and relaxed with his weight on both feet, his beak pointing toward us and a little down, both golden eyes looking at us. The bow stands upright on the RIGHT side of the picture in his LEFT hand, held at his side at chest height with the string toward his body, its lower tip near the ground beside his foot. His right hand hangs at his side as a loose fist on the LEFT side of the picture. The gold-banded top of the quiver and the cream arrow fletching stick up above his right shoulder on the LEFT side of the picture. The round gold brooch is on his right chest, on the left side of the picture. The end of his red scarf flutters out behind him on the left side of the picture, and the purple-black tips of his folded wings show behind his hips on both sides.

His look, nothing added and nothing left out: a raven archer, a chibi bird warrior. Deep purple-black feathers (dark plum-violet with darker shading) on his head, wings and thighs; a big spiky crest of long feathers swept up and back from the top of his head; two cream-white feather brow stripes in a sharp V over his eyes; round golden-yellow eyes with dark pupils and a stern, focused frown; a thick dark grey hooked beak with its mouth closed. A red scarf wrapped round his neck; its long end hangs down his back as a red cloth panel with a gold knot emblem. A shaggy cream fur collar over his shoulders with a layer of purple feathers under it, and a round gold brooch with a knot pattern on his right chest. A deep navy tunic with two brown leather straps crossing on his chest, a brown belt with a square silver buckle, small brown pouches at both hips, three cream feather charms with small gold beads hanging from the belt in front, and a navy skirt to mid-thigh with gold knot patterns and a shaggy cream fur hem. Brown diamond-quilted leather bracers with gold bands at the wrists, and dark grey bird hands. Big purple-black wings folded down his back like a feathered cloak to the backs of his knees. Puffy cream fur bands at his knees, dark scaly shins, V-shaped gold ankle bands and dark grey bird feet with black curved talons. In his LEFT hand a tall gold recurve bow almost as tall as he is: a gold frame with dark navy limb panels carrying plain blue rune marks, a crimson-wrapped grip with gold bands, curled gold tips with small spikes and a thin pale string, with no arrow on it. On his back a brown leather quiver with gold bands, slung over his right shoulder and full of arrows with cream feather fletching.

ONE square picture with only this one raven on a plain flat pure green background (#00FF00): no gradient, no floor, no shadow under him, no other views, no text, no logo, no frame. Leave lots of empty green space for animation: from the top of his crest to the tips of his talons he fills a little more than HALF of the picture's height — the same size as in the attached 2.5D picture — standing a little below the middle, with wide empty green space above his head and on both sides; the whole bow, the quiver with its arrows, his crest and the end of his scarf well inside the picture. No green anywhere on him: the feathers are purple-black, the coat deep navy, the scarf red, the fur cream. The gold does not shine and the blue rune marks on the bow do not glow: they are plain painted blue lines. No glow around him, no flying feathers, no arrows in flight, no runes in the air, no sparkles, no motion lines, no effects.
```

### มุม E — ข้าง หันขวา · แนบ 2 รูป: ภาพ 2.5D มุม SE ที่ได้ + ชีตดีไซน์
```
Draw the same 2.5D raven archer as in the attached 2.5D picture, now seen from another direction: SIDE view facing RIGHT. Use the attached 2.5D picture for exactly how he must look, and the attached design sheet only to check where his bow, quiver, scarf and wings go in this view (the side view in the top row of the sheet) — do not copy the sheet's flat drawing style.

The look, exactly as in the 2.5D picture: a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art — clean thin dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, and matte painted textures (layered feathers with fine painted detail, soft fur in clumps, woven cloth, leather, gold with soft painted highlights (not chrome)). Warm, slightly retro storybook colours. Not photorealistic, not glossy plastic, not a flat 2D drawing. The same chibi proportions — about three heads tall counting his crest — the same crest and the same face as in the 2.5D picture, and the same size in the picture.

Camera: exactly the same as in the 2.5D picture — looking down at him from about 30 degrees above with no perspective distortion, so we see a little of the top of his head and shoulders and his feet are slightly foreshortened.

View: SIDE view facing RIGHT — we see him from his right side, standing straight and relaxed. Of his head we see one golden eye with its cream brow stripe, his hooked beak pointing to the right and his spiky crest swept back to the left. His LEFT hand, the far one, holds the bow upright a little in front of his chest, so the whole bow stands in front of him on the right side of the picture, its lower tip just above the ground in front of his talons. His near right arm hangs at his side with its quilted bracer, the hand a loose fist. The round gold brooch shows at the front of his chest. The quiver sits on his back on the left side of the picture, its gold-banded top and the cream arrow fletching sticking up behind his shoulder. The long end of his red scarf hangs down behind him on the left, over his folded purple-black wings, which cover his back down to the backs of his knees. His talons point to the right.

His look, nothing added and nothing left out: a raven archer, a chibi bird warrior. Deep purple-black feathers (dark plum-violet with darker shading) on his head, wings and thighs; a big spiky crest of long feathers swept up and back from the top of his head; two cream-white feather brow stripes in a sharp V over his eyes; round golden-yellow eyes with dark pupils and a stern, focused frown; a thick dark grey hooked beak with its mouth closed. A red scarf wrapped round his neck; its long end hangs down his back as a red cloth panel with a gold knot emblem. A shaggy cream fur collar over his shoulders with a layer of purple feathers under it, and a round gold brooch with a knot pattern on his right chest. A deep navy tunic with two brown leather straps crossing on his chest, a brown belt with a square silver buckle, small brown pouches at both hips, three cream feather charms with small gold beads hanging from the belt in front, and a navy skirt to mid-thigh with gold knot patterns and a shaggy cream fur hem. Brown diamond-quilted leather bracers with gold bands at the wrists, and dark grey bird hands. Big purple-black wings folded down his back like a feathered cloak to the backs of his knees. Puffy cream fur bands at his knees, dark scaly shins, V-shaped gold ankle bands and dark grey bird feet with black curved talons. In his LEFT hand a tall gold recurve bow almost as tall as he is: a gold frame with dark navy limb panels carrying plain blue rune marks, a crimson-wrapped grip with gold bands, curled gold tips with small spikes and a thin pale string, with no arrow on it. On his back a brown leather quiver with gold bands, slung over his right shoulder and full of arrows with cream feather fletching.

ONE square picture with only this one raven on a plain flat pure green background (#00FF00): no gradient, no floor, no shadow under him, no other views, no text, no logo, no frame. Leave lots of empty green space for animation: from the top of his crest to the tips of his talons he fills a little more than HALF of the picture's height — the same size as in the attached 2.5D picture — standing a little below the middle, with wide empty green space above his head and on both sides; the whole bow, the quiver with its arrows, his crest and the end of his scarf well inside the picture. No green anywhere on him: the feathers are purple-black, the coat deep navy, the scarf red, the fur cream. The gold does not shine and the blue rune marks on the bow do not glow: they are plain painted blue lines. No glow around him, no flying feathers, no arrows in flight, no runes in the air, no sparkles, no motion lines, no effects.
```

### มุม NE — เฉียงหลัง หันขวา · แนบ 2 รูป: ภาพ 2.5D มุม SE ที่ได้ + ชีตดีไซน์
```
Draw the same 2.5D raven archer as in the attached 2.5D picture, now seen from another direction: BACK THREE-QUARTER view facing up and to the RIGHT. Use the attached 2.5D picture for exactly how he must look, and the attached design sheet only to check where his bow, quiver, scarf and wings go in this view (between the side view and the back view in the top row of the sheet) — do not copy the sheet's flat drawing style.

The look, exactly as in the 2.5D picture: a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art — clean thin dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, and matte painted textures (layered feathers with fine painted detail, soft fur in clumps, woven cloth, leather, gold with soft painted highlights (not chrome)). Warm, slightly retro storybook colours. Not photorealistic, not glossy plastic, not a flat 2D drawing. The same chibi proportions — about three heads tall counting his crest — the same crest and the same face as in the 2.5D picture, and the same size in the picture.

Camera: exactly the same as in the 2.5D picture — looking down at him from about 30 degrees above with no perspective distortion, so we see a little of the top of his head and shoulders and his feet are slightly foreshortened.

View: BACK THREE-QUARTER view — he is turned away from us, facing up and to the RIGHT, standing straight and relaxed. We see mostly his back: his purple-black wings folded down his back like a feathered cloak to the backs of his knees, the long end of his red scarf hanging down his back as a red cloth panel with a gold knot emblem, and the brown quiver on his upper back, its gold-banded top and the cream arrow fletching sticking up above his right shoulder on the right side of the picture. His own right side is nearer to us. Of his head we see the back of his big spiky crest and, on the right, the edge of his cheek with the tip of his hooked beak pointing up and to the right — not his eyes and not his face. The bow is in his LEFT hand, held upright at his left side on the LEFT side of the picture, so most of it shows beside his body; only his hand and the grip are hidden behind his wing. His right hand hangs at his side on the right.

His look, nothing added and nothing left out: a raven archer, a chibi bird warrior. Deep purple-black feathers (dark plum-violet with darker shading) on his head, wings and thighs; a big spiky crest of long feathers swept up and back from the top of his head; two cream-white feather brow stripes in a sharp V over his eyes; round golden-yellow eyes with dark pupils and a stern, focused frown; a thick dark grey hooked beak with its mouth closed. A red scarf wrapped round his neck; its long end hangs down his back as a red cloth panel with a gold knot emblem. A shaggy cream fur collar over his shoulders with a layer of purple feathers under it, and a round gold brooch with a knot pattern on his right chest. A deep navy tunic with two brown leather straps crossing on his chest, a brown belt with a square silver buckle, small brown pouches at both hips, three cream feather charms with small gold beads hanging from the belt in front, and a navy skirt to mid-thigh with gold knot patterns and a shaggy cream fur hem. Brown diamond-quilted leather bracers with gold bands at the wrists, and dark grey bird hands. Big purple-black wings folded down his back like a feathered cloak to the backs of his knees. Puffy cream fur bands at his knees, dark scaly shins, V-shaped gold ankle bands and dark grey bird feet with black curved talons. In his LEFT hand a tall gold recurve bow almost as tall as he is: a gold frame with dark navy limb panels carrying plain blue rune marks, a crimson-wrapped grip with gold bands, curled gold tips with small spikes and a thin pale string, with no arrow on it. On his back a brown leather quiver with gold bands, slung over his right shoulder and full of arrows with cream feather fletching.

ONE square picture with only this one raven on a plain flat pure green background (#00FF00): no gradient, no floor, no shadow under him, no other views, no text, no logo, no frame. Leave lots of empty green space for animation: from the top of his crest to the tips of his talons he fills a little more than HALF of the picture's height — the same size as in the attached 2.5D picture — standing a little below the middle, with wide empty green space above his head and on both sides; the whole bow, the quiver with its arrows, his crest and the end of his scarf well inside the picture. No green anywhere on him: the feathers are purple-black, the coat deep navy, the scarf red, the fur cream. The gold does not shine and the blue rune marks on the bow do not glow: they are plain painted blue lines. No glow around him, no flying feathers, no arrows in flight, no runes in the air, no sparkles, no motion lines, no effects.
```

### มุม N — หลัง · แนบ 2 รูป: ภาพ 2.5D มุม SE ที่ได้ + ชีตดีไซน์
```
Draw the same 2.5D raven archer as in the attached 2.5D picture, now seen from another direction: BACK view. Use the attached 2.5D picture for exactly how he must look, and the attached design sheet only to check where his bow, quiver, scarf and wings go in this view (the back view in the top row of the sheet) — do not copy the sheet's flat drawing style.

The look, exactly as in the 2.5D picture: a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art — clean thin dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, and matte painted textures (layered feathers with fine painted detail, soft fur in clumps, woven cloth, leather, gold with soft painted highlights (not chrome)). Warm, slightly retro storybook colours. Not photorealistic, not glossy plastic, not a flat 2D drawing. The same chibi proportions — about three heads tall counting his crest — the same crest and the same face as in the 2.5D picture, and the same size in the picture.

Camera: exactly the same as in the 2.5D picture — looking down at him from about 30 degrees above with no perspective distortion, so we see a little of the top of his head and shoulders and his feet are slightly foreshortened.

View: BACK view — his back faces us directly, standing straight and relaxed. We see the back of his big spiky crest (no face, no eyes, no beak), the cream fur collar from behind, his purple-black wings folded down his back like a feathered cloak to the backs of his knees, the long end of his red scarf hanging down the middle of his back as a red cloth panel with a gold knot emblem, and the brown quiver on his upper back, its gold-banded top and the cream arrow fletching sticking up above his right shoulder on the RIGHT side of the picture. The bow is in his LEFT hand, and from behind that is the LEFT side of the picture: it stands upright beside him on the left, fully visible. (The back view on the design sheet has the bow on the other side — follow these words, not the sheet.) His right hand hangs at his side on the right. Below his wings we see the cream fur bands at his knees, his scaly shins with the gold ankle bands and the backs of his talons.

His look, nothing added and nothing left out: a raven archer, a chibi bird warrior. Deep purple-black feathers (dark plum-violet with darker shading) on his head, wings and thighs; a big spiky crest of long feathers swept up and back from the top of his head; two cream-white feather brow stripes in a sharp V over his eyes; round golden-yellow eyes with dark pupils and a stern, focused frown; a thick dark grey hooked beak with its mouth closed. A red scarf wrapped round his neck; its long end hangs down his back as a red cloth panel with a gold knot emblem. A shaggy cream fur collar over his shoulders with a layer of purple feathers under it, and a round gold brooch with a knot pattern on his right chest. A deep navy tunic with two brown leather straps crossing on his chest, a brown belt with a square silver buckle, small brown pouches at both hips, three cream feather charms with small gold beads hanging from the belt in front, and a navy skirt to mid-thigh with gold knot patterns and a shaggy cream fur hem. Brown diamond-quilted leather bracers with gold bands at the wrists, and dark grey bird hands. Big purple-black wings folded down his back like a feathered cloak to the backs of his knees. Puffy cream fur bands at his knees, dark scaly shins, V-shaped gold ankle bands and dark grey bird feet with black curved talons. In his LEFT hand a tall gold recurve bow almost as tall as he is: a gold frame with dark navy limb panels carrying plain blue rune marks, a crimson-wrapped grip with gold bands, curled gold tips with small spikes and a thin pale string, with no arrow on it. On his back a brown leather quiver with gold bands, slung over his right shoulder and full of arrows with cream feather fletching.

ONE square picture with only this one raven on a plain flat pure green background (#00FF00): no gradient, no floor, no shadow under him, no other views, no text, no logo, no frame. Leave lots of empty green space for animation: from the top of his crest to the tips of his talons he fills a little more than HALF of the picture's height — the same size as in the attached 2.5D picture — standing a little below the middle, with wide empty green space above his head and on both sides; the whole bow, the quiver with its arrows, his crest and the end of his scarf well inside the picture. No green anywhere on him: the feathers are purple-black, the coat deep navy, the scarf red, the fur cream. The gold does not shine and the blue rune marks on the bow do not glow: they are plain painted blue lines. No glow around him, no flying feathers, no arrows in flight, no runes in the air, no sparkles, no motion lines, no effects.
```

### ประโยคแก้ภาพ (ส่งต่อในแชตเดิม · แก้แค่บางจุดใช้แปรงเลือกเฉพาะจุด)
- ธนูผิดมือ (มักเกิดกับมุมหลัง) → `The bow must be in his LEFT hand: in this view that is the LEFT side of the picture. Keep everything else exactly the same.`
- มุมหลังเห็นหน้า / ตา → `Turn him away from us: no eyes and no front of his face, only the back of his crest (in the three-quarter back view only the tip of his beak shows on the right).`
- ตัวใหญ่ / เล็กไม่เท่ามุม SE → `Make him the same size as in the attached 2.5D picture: a little more than half of the picture's height, with wide green space above him and on both sides.`
- อักษรรูนบนธนูเรืองแสง → `The blue rune marks on the bow are plain painted blue lines: no glow and no light around them.`
- ลุคแบนลง / หัวใหญ่ขึ้น → `Keep exactly the 2.5D look and proportions of the attached 2.5D picture: the same size of head and crest, painted feather detail, thin outlines and soft shading.`
- กระบอกธนู / ผ้าแดงหลังหาย → `Add the brown quiver of cream-fletched arrows over his right shoulder and the red scarf panel with the gold knot emblem hanging down his back, exactly as in the attached 2.5D picture.`

### คลิป 20 ตัว
`RAVEN25_CLIP_PROMPTS_TH.md` = `python3 tools/clip_prompts.py raven25` · ภาพตั้งต้น `raven25_<n>_<ทิศ>.png` (startv 1024² ht 490 feet .88 ทีละมุม) · **มุม SE ส่งแล้ว** (ภาพตั้งต้น SE: เหนือหัว .84 ซ้าย .65 ขวา .68 เท่าตัว) · อีก 4 มุม: อ่านประโยคหน้า / มุมหลัง / ฝั่งธนูเทียบภาพจริงก่อน แล้วค่อยส่ง
- ตี = ง้าง**สายเปล่า**ถึงแก้ม ค้าง ปล่อย (ไม่มีลูกธนูบนสาย: เกมวาดลูกธนูแสงสีตามสายเอง) · ร่าย = ชูธนูแค่สุดแขน + ปีกกางครึ่ง (Wing Parry ค้างเฟรม 2 = ปีกเริ่มกาง)
- **ชุดสกิลยังเป็นหอก** — ตอนใส่สปรายต์เปลี่ยนเป็นธนู (ระยะยิง เส้นแทง → ลูกธนู ชื่อ คำอธิบาย) แล้ว bench ใหม่ (รายละเอียดท้าย `RAVEN25_CLIP_PROMPTS_TH.md`)
