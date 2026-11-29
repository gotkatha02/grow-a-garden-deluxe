# ไฮยีน่าโจรสลัดรอยแยก 2.5D — ภาพแผ่นท่าเสริม 12 แผ่น + ภาพท่านั่ง 8 มุม

_ไฟล์นี้สร้างจาก `python3 tools/clip_prompts.py hyena25 sheets` — แก้ข้อความที่สคริปต์แล้วรันใหม่ อย่าแก้ไฟล์นี้ตรงๆ_

เจ้าของ 2026-11-29 08:48 "ขอพร้อมท่าพิเศษไฮยีน่าหน่อย" → ภาพแผ่นท่าเสริมจาก ChatGPT แบบเดียวกับแกะ / จิ้งจอก / บาสเทต 2.5D (`tools/sheet_state.py` ตัดเข้าแอตลาสได้ตรงๆ) · ภาพยืน 2.5D ของเจ้าของไม่อยู่ใน repo — เจ้าของแนบเอง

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
- ไม่วาดของที่เกมวาดเอง (ร่างเงา มีดที่โยน หม้อสี รอยพู่กัน หน้ากาก หน้ากากกระจก ไพ่ พลุ ความมืด) → อากาศ / พื้นตรงนั้น 'plain green'

## ลำดับ

| # | แผ่น | ใช้กับ | ความสำคัญ |
|---|---|---|---|
| ① | ท่าตีลังกาข้ามหัว (6 เฟรม) | Backflip Stab · Mirror Flip (C) · Switcheroo (โผล่หลังเป้า) | สำคัญ |
| ② | ท่าพุ่งแทง (4 เฟรม) | Mocking Stab (พุ่งสั้นๆ) · Laughing Execution · Curtain Call · Ambush (โผล่จากเงา) | สำคัญ |
| ③ | ท่างับกระดูก (4 เฟรม) | Bone-Crusher Bite · Marrow Feast | สำคัญ |
| ④ | ท่าโยนมีดเป็นพัด (4 เฟรม) | Knife Juggle · Returning Knives (รับมีดคืน) | สำคัญ |
| ⑤ | ท่าขว้างหม้อสี (4 เฟรม) | Scorn Mask (ปาหม้อสี) · Sleepy Mask (ระเบิดสี) · Feint Troupe (ส่งร่างไปจุด) | สำคัญ |
| ⑥ | ท่าปาดพู่กัน (4 เฟรม) | Weeping Mask (ปาดพัดหน้า) · Thousand Faces (สาดสีรอบตัว) | ดี |
| ⑦ | ท่าหัวเราะคิกคัก (4 เฟรม) | Hyena's Cackle · Voice Mimic (เรียกมอน) · Last Laugh · Killing Joke (มุกปิดฉาก) | ดี |
| ⑧ | ท่าจ้องลอกท่า (4 เฟรม) | Mimic (จ้อง 0.6 วิแล้วลอกท่า) · Mirror Mask (ยกมือบังหน้า) · Evil Eye / Pack Encircle (จ้องเป้า) | ดี |
| ⑨ | ท่าเรียกเงา / จมเงา (4 เฟรม) | Shadow Troupe · Shadow Melt · Rift Carnival · Pack Encircle (เรียกคณะเงา) | ดี |
| ⑩ | ท่าโค้งคำนับ (4 เฟรม) | อัลติ: Curtain Call (ปิดฉาก) · Grand Medley (เปิดเวที) · Standing Ovation / Standing Encore | ดี |
| ⑪ | ท่าโดนตี (4 มุม) | ทุกครั้งที่โดนตี | เสริม |
| ⑫ | ท่าล้ม KO (4 มุม) | ตอนตายในโหมดเล่น | เสริม |
| ⑬ | ท่านั่งพัก (ภาพ 8 มุม) | นั่งพัก (ปุ่ม Insert / 🧘) + ฟื้น ×2 | เสริม |

## กล่องพรอมต์ (ภาษาอังกฤษ วางทีละกล่อง · ①–⑩ แนบภาพยืน 2.5D มุมเฉียงหน้า · ⑪ ⑫ ⑬ แนบครบ 5 มุม)

### ① ท่าตีลังกาข้ามหัว (6 เฟรม)
ใช้กับ Backflip Stab · Mirror Flip (C) · Switcheroo (โผล่หลังเป้า) · เกมใช้เฟรม: 1 ย่อ → 2 ถีบตัว → 3–4 ตีลังกากลางอากาศ → 5 ลงพื้นหลังเป้า แทงลง (= จังหวะโดน) → 6 ลุก

```
2.5D game sprite sheet of the young hyena pirate — a backflip over the enemy's head that lands in a downward stab, 6 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 6 frames in 2 rows of 3, read left to right, top row first. Each frame sits in its own sixth of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 40% of a frame's height.
Frames:
1. Crouch to spring: knees bent deep, body low and leaning forward, the dagger held low and back in his right hand, a sly grin, eyes toward the lower right.
2. Take-off: legs pushing off the ground, his body springing up and forward, both arms swinging up, his coat tails and tail swinging down.
3. Flipping, upside down: high in the air, curled into a tight forward somersault, knees tucked, the dagger held close to his chest, coat tails flying.
4. Coming out of the flip: still in the air, body turning upright again, legs reaching down, the dagger raised in his right hand with the blade pointing down.
5. Landing stab: landed in a low crouch on one knee, driving the dagger straight down in front of him with both hands, the blade pointing at the ground but not touching it, his coat spread out behind him.
6. Rising: standing up into a cocky stance, the dagger low beside his thigh again, a smirk.
Frames 2 to 4 are in the air (feet off the ground): draw them the same size as the other frames and in the middle of their own frames — the game moves him across the ground itself. He flips forward the way he faces.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ② ท่าพุ่งแทง (4 เฟรม)
ใช้กับ Mocking Stab (พุ่งสั้นๆ) · Laughing Execution · Curtain Call · Ambush (โผล่จากเงา) · เกมใช้เฟรม: 1 เอนตัวพุ่ง → 2 ก้าวยาวกลางพุ่ง → 3 แทงสุดแขน (= จังหวะโดน) → 4 เบรกไถล

```
2.5D game sprite sheet of the young hyena pirate — a low dash that ends in a long stab, 4 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 45% of a frame's height.
Frames:
1. Dash start: leaning far forward, low to the ground, the dagger held back by his right hip, his free left arm swung forward for balance, coat tails trailing.
2. Mid-dash: a long low stride, one boot off the ground, body nearly level, coat tails and tail streaming out behind.
3. The stab: arm fully stretched forward toward the lower right at chest height, the violet blade pointing straight ahead, front knee deeply bent, back leg straight.
4. Sliding stop: boots skidding to a stop in a crouch, the dagger pulled back to his chest, a wicked grin.
The air around the blade stays plain green.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ③ ท่างับกระดูก (4 เฟรม)
ใช้กับ Bone-Crusher Bite · Marrow Feast · เกมใช้เฟรม: 1 ง้างหัว อ้าปาก → 2 พุ่งงับ (= จังหวะโดน) → 3 กัดค้าง สะบัด → 4 ถอยเลียปาก

```
2.5D game sprite sheet of the young hyena pirate — a savage hyena bite, 4 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Wind-up: head pulled back, jaws open wide showing all his teeth, eyes narrowed, shoulders hunched forward, both arms spread a little, the dagger in his right hand.
2. The bite: lunging forward with his whole upper body, head thrust out toward the lower right, jaws snapping shut at chest height of an enemy in front of him.
3. Holding the bite: jaws clamped shut, head tilted and twisting to one side as if shaking his prey, ears pinned back.
4. Pulling back: stepping back with a satisfied grin, licking his lips, the dagger low beside his thigh.
The space in front of his jaws stays plain green: nothing is in his mouth.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ④ ท่าโยนมีดเป็นพัด (4 เฟรม)
ใช้กับ Knife Juggle · Returning Knives (รับมีดคืน) · เกมใช้เฟรม: 1 ง้างแขนไขว้ → 2 สะบัดโยนเป็นพัด (= จังหวะปล่อย) → 3 ตามแขน → 4 รับมีดคืนมือ

```
2.5D game sprite sheet of the young hyena pirate — flinging a fan of knives forward from both hands, 4 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Wind-up: both arms crossed in front of his chest, the dagger in his right hand, his empty left hand flat beside it, body twisted, eyes on the lower right.
2. The fling: both arms sweeping open forward and out to the sides in a wide fan toward the lower right, hands at shoulder height, fingers spread, a big showman grin.
3. Follow-through: both arms still reaching wide, leaning forward on his front foot, coat tails swinging.
4. Catching: his right hand snapping up beside his head to catch the dagger by the grip, blade up, a smug look.
Only his own dagger exists: the game draws the thrown knives itself. The air in front of him stays plain green.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ⑤ ท่าขว้างหม้อสี (4 เฟรม)
ใช้กับ Scorn Mask (ปาหม้อสี) · Sleepy Mask (ระเบิดสี) · Feint Troupe (ส่งร่างไปจุด) · เกมใช้เฟรม: 1 ง้างมือซ้ายเหนือไหล่ → 2 ขว้าง (= จังหวะปล่อย) → 3 ตามแขน → 4 กลับท่ายืน

```
2.5D game sprite sheet of the young hyena pirate — an overarm throw with his free left hand, 4 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Wind-up: his free left hand raised back high behind his shoulder, holding nothing, body leaning back, the dagger low in his right hand, eyes aiming at the lower right.
2. Throw: his left arm whipped forward overarm toward the lower right, the hand open at head height, weight on his front foot, his coat tails swinging.
3. Follow-through: the left arm reaching forward and down, leaning forward, a cheeky wink.
4. Recovering: standing in his cocky stance again, the left hand back at his side.
His hand is empty in every frame: the game draws the thrown pot itself. The air in front of him stays plain green.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ⑥ ท่าปาดพู่กัน (4 เฟรม)
ใช้กับ Weeping Mask (ปาดพัดหน้า) · Thousand Faces (สาดสีรอบตัว) · เกมใช้เฟรม: 1 ง้างแขนซ้ายข้ามอก → 2–3 กวาดแขนเป็นพัดหน้า (= จังหวะโดน) → 4 หมุนข้อมือจบ

```
2.5D game sprite sheet of the young hyena pirate — a wide sweeping swipe of his free hand like a painter's brush stroke, 4 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Wind-up: his free left hand reaching across his chest to his right shoulder, fingers together like holding a brush, body twisted, the dagger low in his right hand.
2. The sweep: his left arm sweeping out in a wide flat arc in front of him toward the lower right, at chest height.
3. End of the sweep: the left arm stretched out wide to the side, palm out, body turned with it, coat tails flaring.
4. Flourish: a flick of the left wrist and a little bow of the head, like an artist finishing a painting.
His hand holds nothing: the game draws the brush stroke itself. The air in front of him stays plain green.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ⑦ ท่าหัวเราะคิกคัก (4 เฟรม)
ใช้กับ Hyena's Cackle · Voice Mimic (เรียกมอน) · Last Laugh · Killing Joke (มุกปิดฉาก) · เกมใช้เฟรม: 1 สูดหายใจ → 2–3 หัวเราะลั่น (= จังหวะออก สลับได้) → 4 เช็ดน้ำตาขำ

```
2.5D game sprite sheet of the young hyena pirate — a loud hyena cackle, 4 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Breathing in: shoulders raised, chest puffed, mouth closed in a sly grin, eyes squinting.
2. Cackling: head thrown back, jaws wide open in a big hyena laugh, eyes squeezed shut, his free left hand on his belly, the dagger waving loosely in his right hand.
3. Cackling on: bent forward laughing, head down, shoulders shaking, the left hand slapping his knee — so frames 2 and 3 can loop.
4. Wiping a tear: standing up again, wiping one eye with the back of his left glove, still grinning.
Only his voice: no sound waves, no laugh text, nothing coming out of his mouth.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ⑧ ท่าจ้องลอกท่า (4 เฟรม)
ใช้กับ Mimic (จ้อง 0.6 วิแล้วลอกท่า) · Mirror Mask (ยกมือบังหน้า) · Evil Eye / Pack Encircle (จ้องเป้า) · เกมใช้เฟรม: 1 ทำกรอบมือจ้อง (ค้างได้ตอนจ้อง) → 2 คว้า (= จังหวะลอก) → 3 ดึงกลับแนบอก → 4 ยิ้มเยาะ

```
2.5D game sprite sheet of the young hyena pirate — stealing an enemy's move: staring, grabbing, pocketing, 4 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Staring: his free left hand held up in front of his face with the thumb and finger making a little frame, one eye narrowed looking through it toward the lower right, body still; he can hold this pose.
2. Grab: his left arm snapping forward toward the lower right, fingers closing into a fist as if snatching something out of the air.
3. Pocketing: the closed left fist pulled back against his chest beside the trophy chain, a smug look.
4. Gloating: chin up, a wide sly grin showing his fang, the left hand opening beside his face, the dagger low in his right hand.
His hand is empty in every frame: the game draws what he steals and the mirror mask itself.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ⑨ ท่าเรียกเงา / จมเงา (4 เฟรม)
ใช้กับ Shadow Troupe · Shadow Melt · Rift Carnival · Pack Encircle (เรียกคณะเงา) · เกมใช้เฟรม: 1 ย่อแตะพื้น → 2 มือกดพื้น (= จังหวะเงาลุก / จมลง) → 3 ลุกยกมือ → 4 กางแขนแนะนำคณะ

```
2.5D game sprite sheet of the young hyena pirate — calling up his own shadow from the ground, 4 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Crouching: down on one knee, his free left hand reaching toward the ground in front of him, head low, the dagger low behind him.
2. Pressing: his left palm flat on the ground, fingers spread, leaning over it, a sly grin; he can hold this pose.
3. Rising: standing up and lifting the left hand slowly upward, palm up, as if pulling something up out of the ground.
4. Presenting: both arms opened wide like a ringmaster presenting his troupe, chest out, a big showman grin.
The ground under his hand stays plain green: no shadow, no hole, nothing rises out of it.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ⑩ ท่าโค้งคำนับ (4 เฟรม)
ใช้กับ อัลติ: Curtain Call (ปิดฉาก) · Grand Medley (เปิดเวที) · Standing Ovation / Standing Encore · เกมใช้เฟรม: 1 ยืดตัว → 2–3 โค้งคำนับลึก (= จบอัลติ) → 4 เงยหน้ายิ้ม

```
2.5D game sprite sheet of the young hyena pirate — a theatrical showman's bow, 4 frames.
Use the attached picture: the 2.5D picture of him in a front three-quarter view (turned toward the lower right) shows exactly how he looks and how he is rendered; if more pictures of him are attached, they show him from other sides. Copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: every frame shows him from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. His RIGHT hand with the dagger is on the LEFT side of the picture; his free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Presenting: standing tall, the dagger raised beside his head in his right hand, the left arm swept out wide, chin up.
2. Bowing: a deep bow from the waist, his right hand with the dagger pressed to his chest, his left arm swept out to the side and back, one foot stepped behind the other.
3. The same bow a moment later, almost identical — only his coat tails and tail settled — so frames 2 and 3 can be held.
4. Rising: coming up from the bow with a cheeky wink and a grin, the dagger low beside his thigh.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ⑪ ท่าโดนตี (4 มุม)
ใช้กับ ทุกครั้งที่โดนตี · เกมใช้เฟรม: ภาพละ 1 ทิศ: 1 เฉียงหน้า = S + SE · 2 ข้าง = E · 3 เฉียงหลัง = NE · 4 หลัง = N
แนบ: ภาพยืน 2.5D ครบ 5 มุม

```
2.5D game sprite sheet of the young hyena pirate — a hit reaction: the same flinch seen from four sides, 4 frames.
Use the attached pictures: they show him standing, seen from five sides, exactly as he looks and how he is rendered from each side — copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached pictures — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached pictures — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. Unless a frame says otherwise he holds it in his RIGHT hand.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: the four frames are the SAME pose seen from four directions, all from the same camera, in this order: 1. front three-quarter view, turned toward the lower right; 2. side view, facing right; 3. back three-quarter view, turned away from us toward the upper right; 4. back view.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Front three-quarter view: he flinches back from a hit coming from the lower right — leaning back, eyes squeezed shut, teeth gritted, ears pinned back, his free left arm raised in front of his face, the dagger knocked back in his right hand.
2. Side view facing right: the same flinch — leaning back to the left, eyes squeezed shut, his arm raised in front of his face, the dagger knocked back.
3. Back three-quarter view: the same flinch seen from behind — his mane, both round ears, the burgundy coat, shoulders hunched, the dagger tilted.
4. Back view: the same flinch from behind — shoulders hunched, ears pinned back, the coat and tail, the dagger tilted.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

### ⑫ ท่าล้ม KO (4 มุม)
ใช้กับ ตอนตายในโหมดเล่น · เกมใช้เฟรม: ภาพละ 1 ทิศ · มีดตกพื้นข้างตัว
แนบ: ภาพยืน 2.5D ครบ 5 มุม

```
2.5D game sprite sheet of the young hyena pirate — knocked out: lying on the ground, the same pose seen from four sides, 4 frames.
Use the attached pictures: they show him standing, seen from five sides, exactly as he looks and how he is rendered from each side — copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached pictures — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached pictures — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
His dagger: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger. In this sheet it lies on the ground beside him; he does not hold it.
His earring, mane and trophy charms stay where they are in every frame. His eyes are open unless a frame says otherwise.
View: the four frames are the SAME pose seen from four directions, all from the same camera, in this order: 1. front three-quarter view, turned toward the lower right; 2. side view, facing right; 3. back three-quarter view, turned away from us toward the upper right; 4. back view.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the hyena pirate the same size in every frame — when he crouches, kneels or lies down he gets lower, never bigger — his whole body (both ears, his tail, the coat tails and the dagger) inside his own frame with clear empty green space around it; frames never touch or overlap. Draw him small: standing up straight, from his ear tips to his boots, he would be only about 50% of a frame's height.
Frames:
1. Front three-quarter view: he lies flat on his back on the ground, knocked out, his head toward the lower right, eyes closed (dizzy little swirl-shut eyes are fine), tongue poking out, arms and legs spread; the dagger lies on the ground beside his right hand.
2. Side view facing right: the same pose — lying flat on his back with his head on the right, eyes closed, the dagger on the ground beside him.
3. Back three-quarter view: the same pose — lying flat with his head toward the upper right; we see his mane, ears, the coat and his boots.
4. Back view: the same pose — lying flat with his head away from us; we see the soles of his boots, the coat and his tail.
Draw him at the same scale as standing: if he stood up he would be about half of a frame's height.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ตัวแบนเหมือนภาพวาด → `Redo: make him look like the attached 2.5D picture — a 3D game model with rounded volume and soft 3D shading, clean hand-drawn outlines.`
- เฟรมชนกัน / หลุดกรอบ → `Redo: draw him smaller so each frame, including both ears, the tail and the dagger, fits inside its own area with green space around it.`
- ตัวโตไม่เท่ากัน → `Redo: draw him the same size in every frame; when he crouches or kneels he gets lower, not bigger.`
- มีดสองเล่ม / ยาวเป็นดาบ → `Redo: one short dagger with a violet crystal blade and a gold shell guard in every frame, the same size as in the picture.`
- หันผิดทาง (①–⑩) → `Redo: every frame faces the lower right, the same view as the attached 2.5D picture.`
- มือสลับข้าง → `Redo: the dagger is in his right hand, on the left side of the picture; his free left hand is on the right side.`
- มีร่างเงา / มีดลอย / สีกระเด็น → `Redo: remove every effect and every extra object — only the hyena pirate and his one dagger on flat green.`
- หน้าเหมือนหมา / หมาป่า → `Redo: keep his spotted hyena face exactly as in the picture: big round ears, dark short muzzle, big black nose, the violet stripe on the muzzle.`
- แก้แค่บางเฟรม → ใช้แปรงเลือกเฉพาะเฟรมนั้นใน ChatGPT

## ภาพท่านั่ง (8 มุม)

### ⑬ ท่านั่งพัก (ภาพ 8 มุม)
ใช้กับ นั่งพัก (ปุ่ม Insert / 🧘) + ฟื้น ×2 · แนบภาพยืน 2.5D ครบ 5 มุม แล้ววางกล่องนี้ · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT

```
2.5D game sprite sheet of the young hyena pirate — sitting down to rest, the same pose seen from 8 directions.
Use the attached pictures: they show him standing, seen from five sides, exactly as he looks and how he is rendered from each side — copy his look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached pictures — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (short spotted fur, a spiky mane, wool cloth, leather, brass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep his chibi proportions exactly as in the picture.
Camera: the same as in the attached pictures — looking down at him from about 30 degrees above, with no perspective distortion.
His look (nothing added and nothing left out): a young spotted hyena pirate with tawny fur and dark spots, a dark brown muzzle and a big black nose, a short violet stripe across the bridge of his muzzle, amber eyes under strong dark brows, a sly smirk with one small fang; big round ears with cream insides and a gold hoop earring in his LEFT ear; a spiky dark-brown mane. A knee-long burgundy pirate coat with gold buttons and gold trim, rolled sleeves over a white shirt, cream forearm wraps, a brown chest strap from his right shoulder to his left hip with a gold buckle, a brown belt with a cream sash knotted at the front, a gold chain with small trophy charms and a brass spyglass at his LEFT hip, dark brown gloves, dark trousers, cuffed brown boots and a bushy tail with dark bands. No barrel, no hat.
Pose (the same in all 8 pictures): he sits on the ground cross-legged and leans back a little, relaxed, his free left hand resting on his knee, a lazy sly smile, eyes half-closed; he spins the dagger lazily upright on his right fingertip in front of him; his coat spread on the ground behind him, his tail curled round beside him. His dagger, in every frame: one dagger with a straight violet crystal blade, a gold scallop-shell guard and a gold grip — always the same size and shape, never bent, never longer; never a second dagger.
Layout: landscape 1536×1024, 8 pictures in 2 rows of 4, read left to right, top row first. Each picture sits in its own eighth of the picture, the hyena pirate the same size in every picture, his whole body (both ears, the tail and the dagger) inside his own area with clear empty space around it — pictures never touch or overlap.
Pictures:
1. Front view, facing us.
2. Front three-quarter view, turned toward the lower right.
3. Side view, facing right.
4. Back three-quarter view, turned toward the upper right.
5. Back view: we see his mane, both round ears, the burgundy coat and his tail.
6. Back three-quarter view, turned toward the upper left.
7. Side view, facing left.
8. Front three-quarter view, turned toward the lower left.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under him.
No effects at all: no glow, no light on the blade, no shadows rising from the ground, no copies of him, no flying knives, no paint splashes, no masks, no cards, no confetti, no sparkles, no smoke, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the hyena pirate and his dagger; show the movement with the pose alone. The violet blade is plain crystal and never lights up. No green anywhere on him.
```

แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ภาพชนกัน / หลุดกรอบ → `Redo: draw him smaller so each picture, including both ears, the tail and the dagger, fits inside its own area with green space around it.`
- มุมซ้ำ / ไม่ครบ 8 → `Redo: 8 different directions in this order: front, front three-quarter right, side right, back three-quarter right, back, back three-quarter left, side left, front three-quarter left.`
- ท่าไม่เหมือนกันทุกภาพ → `Redo: the same sitting pose in all 8 pictures — only the direction changes.`
- แก้บางภาพ → ใช้แปรงเลือกเฉพาะภาพนั้นใน ChatGPT

## พอได้รูปแล้วทำต่อยังไง (โน้ตสำหรับแชตที่ทำต่อ)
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
- **เช็กแล้ว:** ดูภาพทุกแถวของแอตลาสวางบนจุดเท้า + socket · พรีวิวแผ่นท่าทุกแผ่นข้าง idle (ขนาดหัวเท่ากัน ไม่มีเฟรมชนขอบ cell) · ภาพนั่ง 8 ทิศ · ภาพเอฟเฟกต์บนพื้นขาว / เขียว / ดำ · แกลเลอรีเปิดผ่าน http.server: 45 เอฟเฟกต์รันครบไม่มี error · **ยังไม่ได้:** เล่นในเกมจริง (ยังไม่มีตัวละคร) · fxlab / herosweep · ขนาด `CHAR_SCALE.hyena` / `HERO_SIZE.hyena`
- **ต่อเข้าเกมแล้ว (2026-11-29 'สร้างไฮยีน่าเลย'):** `char_hyena.js` ใช้แอตลาสนี้เป็นสไปรต์ (CHAR_SCALE 1.57 × HERO_SIZE .75) · `hyena_pose.js` สลับเฟรมตามตารางด้านบน (`?hypose=0` = เฟรมคลิป) · นั่ง = รายการ hyena ใน `hero_sit.js` (k .44 เทียบตัวยืนแล้ว หัวขนาดใกล้กัน) · KO ตอนหน้าต่างตาย
