# แกะขนทอง 2.5D (แกะทองโฉมใหม่) — ภาพแผ่นท่าเสริม 9 แผ่น + ภาพท่านั่ง 8 มุม

_ไฟล์นี้สร้างจาก `python3 tools/clip_prompts.py sheep25 sheets` — แก้ข้อความที่สคริปต์แล้วรันใหม่ อย่าแก้ไฟล์นี้ตรงๆ_

เจ้าของ 2026-11-28 22:15 "ขอพร้อมท่าเสริมของแกะ" → ภาพแผ่นท่าเสริมจาก ChatGPT แบบเดียวกับจิ้งจอก / บาสเทต / แมว 2.5D (`tools/sheet_state.py` ตัดเข้าแอตลาสได้ตรงๆ) · ภาพยืน 2.5D ของเจ้าของไม่อยู่ใน repo — เจ้าของแนบเอง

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
- ไม่วาดของที่เกมวาดเอง (ลูกแสง ลำแสง ด้ายทอง โน้ตเพลง ขนแกะลอย เสาหิน ไซเรน แกะทอง หม้อยา) → อากาศ / พื้นตรงนั้น 'plain green'

## ลำดับ

| # | แผ่น | ใช้กับ | ความสำคัญ |
|---|---|---|---|
| ① | ท่ากระโดดตัวฟู (6 เฟรม) | Woolly Hop — ตอนนี้ใช้แถวเดินเร่ง ×3 แล้วไถลไป | สำคัญ |
| ② | ท่าชี้ไม้เท้าปล่อยเวท (4 เฟรม) | Light Ball · Sunbeam of Apollo · Radiant Echo · Golden Thread · Hex of Weakness · Golden Ram · Dream Shatter | สำคัญ |
| ③ | ท่าปักไม้เท้าลงพื้น (4 เฟรม) | Sanctuary · Purifying Light · Blessed Rain · Sleep (กล่อมมังกร) · Thread of Fate | สำคัญ |
| ④ | ท่าร้องเพลง (4 เฟรม) | Healing Hymn · Lullaby · War Song · Siren call · Charm · Chorus of Sirens | สำคัญ |
| ⑤ | ท่าขว้างหม้อยา (4 เฟรม) | Medea's Cauldron (ขว้างหม้อยาเดือด) | ดี |
| ⑥ | ท่ากอดขนแกะให้พร (4 เฟรม) | ฮีล / โล่ / บัฟ: Divine Channel · Fleece Shield · Aegis of Athena · Hand of Asclepius · Hermes · Golden Shearing | ดี |
| ⑦ | ท่าชูไม้เท้าเรียกฟ้า (4 เฟรม) | อัลติ: Blessing of Olympus · Fleece of Colchis | ดี |
| ⑧ | ท่าโดนตี (4 มุม) | ทุกครั้งที่โดนตี | เสริม |
| ⑨ | ท่าล้ม KO (4 มุม) | ตอนตายในโหมดเล่น | เสริม |
| ⑩ | ท่านั่งพัก (ภาพ 8 มุม) | นั่งพัก (ปุ่ม Insert / 🧘) + ฟื้น ×2 | เสริม |

## กล่องพรอมต์ (ภาษาอังกฤษ วางทีละกล่อง · ①–⑦ แนบภาพยืน 2.5D มุมเฉียงหน้า · ⑧ ⑨ ⑩ แนบครบ 5 มุม)

### ① ท่ากระโดดตัวฟู (6 เฟรม)
ใช้กับ Woolly Hop — ตอนนี้ใช้แถวเดินเร่ง ×3 แล้วไถลไป · เกมใช้เฟรม: 1 ย่อ → 2 ถีบตัว → 3–4 ลอย → 5 ลงพื้น → 6 ลุก · กระโดดไปข้างหน้าแบบลูกแกะ

```
2.5D game sprite sheet of the little golden sheep priestess — a bouncy lamb-like hop forward, 6 frames.
Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. Copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Her staff, in every frame: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff. Unless a frame says otherwise she holds it in her RIGHT hand.
Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.
View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. Her RIGHT hand with the staff is on the LEFT side of the picture; her free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 6 frames in 2 rows of 3, read left to right, top row first. Each frame sits in its own sixth of the picture, the sheep girl the same size in every frame — when she crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: standing up straight, from her horn tips to her sandals, she would be only about 45% of a frame's height.
Frames:
1. Crouch to spring: knees bent deep, body low and leaning forward, the staff held upright against her chest in both hands, eyes toward the lower right.
2. Take-off: legs pushing off the ground, her body springing up and forward, the staff lifting with her, her cape and curly hair swinging down.
3. Rising: in the air with both knees tucked up like a jumping lamb, the staff held upright in front of her, her cape and hair floating up, a happy little smile.
4. Top of the hop: still in the air, legs tucked, the staff held out to the side in her right hand for balance, her free left arm out to the other side.
5. Landing: landed lightly on both feet in a small crouch, the bottom of the staff touching the ground beside her, her cape settling.
6. Rising from the landing: straightening up into her calm standing pose, the staff upright in her right hand.
Frames 2 to 4 are in the air (feet off the ground): draw them the same size as the other frames and in the middle of their own frames — the game moves her across the ground itself. She hops forward the way she faces; she does not turn around and does not do a flip.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

### ② ท่าชี้ไม้เท้าปล่อยเวท (4 เฟรม)
ใช้กับ Light Ball · Sunbeam of Apollo · Radiant Echo · Golden Thread · Hex of Weakness · Golden Ram · Dream Shatter · เกมใช้เฟรม: 1 รวมพลังที่ลูกแก้ว (ค้างได้ตอนชาร์จ Light Ball) → 2 ชี้ไม้เท้าไปหน้า (= จังหวะปล่อย) → 3 ค้าง → 4 กลับท่ายืน

```
2.5D game sprite sheet of the little golden sheep priestess — pointing her staff forward to send a spell, 4 frames.
Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. Copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Her staff, in every frame: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff. Unless a frame says otherwise she holds it in her RIGHT hand.
Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.
View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. Her RIGHT hand with the staff is on the LEFT side of the picture; her free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the sheep girl the same size in every frame — when she crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: standing up straight, from her horn tips to her sandals, she would be only about 50% of a frame's height.
Frames:
1. Gathering: the staff held upright close in front of her chest in both hands, the orb at her eye height, eyes on the orb, a determined little look; she can hold this pose.
2. Release: the staff pointed forward toward the lower right with both hands, the orb farthest forward at chest height, weight on her front foot, her cape and hair swinging forward.
3. The same release pose a moment later, almost identical — only her hair and cape moved slightly — so frames 2 and 3 can be held.
4. Recovering: the staff coming back upright in her right hand, her left hand lowering, standing calm again.
The air in front of the orb stays plain green: nothing leaves it.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

### ③ ท่าปักไม้เท้าลงพื้น (4 เฟรม)
ใช้กับ Sanctuary · Purifying Light · Blessed Rain · Sleep (กล่อมมังกร) · Thread of Fate · เกมใช้เฟรม: 1 ยกไม้เท้า → 2 ปักปลายไม้เท้าลงพื้น (= จังหวะวงเวทเกิด) → 3 ค้าง → 4 ยกกลับ

```
2.5D game sprite sheet of the little golden sheep priestess — planting the bottom of her staff on the ground to set a holy circle there, 4 frames.
Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. Copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Her staff, in every frame: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff. Unless a frame says otherwise she holds it in her RIGHT hand.
Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.
View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. Her RIGHT hand with the staff is on the LEFT side of the picture; her free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the sheep girl the same size in every frame — when she crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: standing up straight, from her horn tips to her sandals, she would be only about 50% of a frame's height.
Frames:
1. Lifting: the staff raised upright in both hands, the gold point at the bottom lifted off the ground in front of her, chin up.
2. Planting: the bottom of the staff set firmly on the ground in front of her feet, both hands on the staff, knees slightly bent, eyes closed in prayer, her cape spreading out behind her.
3. The same planting pose a moment later, almost identical — so frames 2 and 3 can be held.
4. Rising: standing up straight again, the staff upright in her right hand, eyes open.
The ground where the staff touches stays plain green: no cracks, no circle, nothing comes out of it.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

### ④ ท่าร้องเพลง (4 เฟรม)
ใช้กับ Healing Hymn · Lullaby · War Song · Siren call · Charm · Chorus of Sirens · เกมใช้เฟรม: 1 สูดหายใจ มือแตะอก → 2–3 ร้องเพลง (= จังหวะเวทเกิด สลับได้) → 4 จบเพลง

```
2.5D game sprite sheet of the little golden sheep priestess — singing a song, 4 frames.
Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. Copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Her staff, in every frame: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff. Unless a frame says otherwise she holds it in her RIGHT hand.
Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.
View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. Her RIGHT hand with the staff is on the LEFT side of the picture; her free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the sheep girl the same size in every frame — when she crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: standing up straight, from her horn tips to her sandals, she would be only about 50% of a frame's height.
Frames:
1. Breathing in: her free left hand on her chest, head tilted back a little, eyes half-closed, mouth closed, the staff upright in her right hand.
2. Singing: mouth open in a round singing 'O', eyes closed, head tilted to one side, her free left arm opened out to the side with the palm up, the staff upright beside her, her cape swaying.
3. Singing on: the same song a moment later — head tilted to the other side, mouth open, her left hand swaying gently in front of her chest — so frames 2 and 3 can loop.
4. Ending the song: mouth closed in a gentle smile, eyes open, a small bow of the head, the left hand back at her side.
Only her voice: no music notes, no sound waves, nothing coming out of her mouth.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

### ⑤ ท่าขว้างหม้อยา (4 เฟรม)
ใช้กับ Medea's Cauldron (ขว้างหม้อยาเดือด) · เกมใช้เฟรม: 1 ง้างมือซ้ายไปหลัง → 2 ขว้างไปหน้า (= จังหวะปล่อย) → 3 ตามแขน → 4 กลับท่ายืน

```
2.5D game sprite sheet of the little golden sheep priestess — an underarm throw with her free hand, 4 frames.
Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. Copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Her staff, in every frame: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff. Unless a frame says otherwise she holds it in her RIGHT hand.
Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.
View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. Her RIGHT hand with the staff is on the LEFT side of the picture; her free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the sheep girl the same size in every frame — when she crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: standing up straight, from her horn tips to her sandals, she would be only about 50% of a frame's height.
Frames:
1. Wind-up: her free left hand swung back low behind her hip, holding nothing, body twisted back a little, the staff upright in her right hand, eyes toward the lower right.
2. Throw: her left arm swung forward and up in an underarm throw toward the lower right, the hand open at shoulder height, weight on her front foot, her cape swinging.
3. Follow-through: the left arm still reaching forward, the hand open, leaning forward a little.
4. Recovering: standing calm again, the left hand back at her side.
Her hand is empty in every frame: the game draws the thrown pot itself. The air in front of her stays plain green.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

### ⑥ ท่ากอดขนแกะให้พร (4 เฟรม)
ใช้กับ ฮีล / โล่ / บัฟ: Divine Channel · Fleece Shield · Aegis of Athena · Hand of Asclepius · Hermes · Golden Shearing · เกมใช้เฟรม: 1 กอดไม้เท้าห่อตัว → 2 กางแขนเปิดตัว (= จังหวะบัฟติด) → 3 ค้าง → 4 กลับท่ายืน

```
2.5D game sprite sheet of the little golden sheep priestess — a blessing: hugging herself, then opening wide, 4 frames.
Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. Copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Her staff, in every frame: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff. Unless a frame says otherwise she holds it in her RIGHT hand.
Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.
View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. Her RIGHT hand with the staff is on the LEFT side of the picture; her free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the sheep girl the same size in every frame — when she crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: standing up straight, from her horn tips to her sandals, she would be only about 50% of a frame's height.
Frames:
1. Gathering: she hugs the upright staff against her chest with both arms, eyes closed, shoulders raised, knees slightly bent, her cape wrapped round her.
2. Opening: both arms opened wide to the sides, the staff upright in her right hand out to the side, her free left palm open, chest up, eyes open with a bright smile, her cape and hair flaring outward.
3. The same open pose a moment later, almost identical — so frames 2 and 3 can be held.
4. Settling: the arms coming down, the staff upright in her right hand, standing calm.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

### ⑦ ท่าชูไม้เท้าเรียกฟ้า (4 เฟรม)
ใช้กับ อัลติ: Blessing of Olympus · Fleece of Colchis · เกมใช้เฟรม: 1 เงยหน้า → 2–3 ชูไม้เท้าค้าง → 4 ลดไม้เท้าชี้หน้า แล้วกลับท่ายืน

```
2.5D game sprite sheet of the little golden sheep priestess — a sky call: raising her staff to the heavens, 4 frames.
Use the attached picture: the 2.5D picture of her in a front three-quarter view (turned toward the lower right) shows exactly how she looks and how she is rendered; if more pictures of her are attached, they show her from other sides. Copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached picture — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached picture — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Her staff, in every frame: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff. Unless a frame says otherwise she holds it in her RIGHT hand.
Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.
View: every frame shows her from the same front three-quarter view as the attached 2.5D picture — body and face turned toward the lower right of the picture. Her RIGHT hand with the staff is on the LEFT side of the picture; her free LEFT hand is on the right side of the picture.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the sheep girl the same size in every frame — when she crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: standing up straight, from her horn tips to her sandals, she would be only about 45% of a frame's height.
Frames:
1. Looking up: chin raised toward the sky, the staff starting to rise in both hands in front of her.
2. Calling: the staff lifted straight up in both hands as far as her arms reach, the orb above her horns pointing at the sky, standing tall on her toes, her cape and hair lifting.
3. The same calling pose a moment later, almost identical — so frames 2 and 3 can be held.
4. Bringing it down: the staff lowering forward to point toward the lower right, body leaning forward a little.
The space above her stays plain green except for the staff.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

### ⑧ ท่าโดนตี (4 มุม)
ใช้กับ ทุกครั้งที่โดนตี · เกมใช้เฟรม: ภาพละ 1 ทิศ: 1 เฉียงหน้า = S + SE · 2 ข้าง = E · 3 เฉียงหลัง = NE · 4 หลัง = N
แนบ: ภาพยืน 2.5D ครบ 5 มุม

```
2.5D game sprite sheet of the little golden sheep priestess — a hit reaction: the same flinch seen from four sides, 4 frames.
Use the attached pictures: they show her standing, seen from five sides, exactly as she looks and how she is rendered from each side — copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached pictures — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached pictures — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Her staff, in every frame: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff. Unless a frame says otherwise she holds it in her RIGHT hand.
Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.
View: the four frames are the SAME pose seen from four directions, all from the same camera, in this order: 1. front three-quarter view, turned toward the lower right; 2. side view, facing right; 3. back three-quarter view, turned away from us toward the upper right; 4. back view.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the sheep girl the same size in every frame — when she crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: standing up straight, from her horn tips to her sandals, she would be only about 50% of a frame's height.
Frames:
1. Front three-quarter view: she flinches back from a hit coming from the lower right — leaning back, eyes squeezed shut, mouth open in a small cry, ears flattened, her free left arm raised in front of her face, the staff knocked back in her right hand.
2. Side view facing right: the same flinch — leaning back to the left, eyes squeezed shut, her arm raised in front of her face, the staff knocked back.
3. Back three-quarter view: the same flinch seen from behind — her curly hair, both horns, the cape with the gold column, shoulders hunched, the staff tilted.
4. Back view: the same flinch from behind — shoulders hunched, ears flattened, the cape, the staff tilted.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

### ⑨ ท่าล้ม KO (4 มุม)
ใช้กับ ตอนตายในโหมดเล่น · เกมใช้เฟรม: ภาพละ 1 ทิศ · ไม้เท้าตกพื้นข้างตัว
แนบ: ภาพยืน 2.5D ครบ 5 มุม

```
2.5D game sprite sheet of the little golden sheep priestess — knocked out: lying on the ground, the same pose seen from four sides, 4 frames.
Use the attached pictures: they show her standing, seen from five sides, exactly as she looks and how she is rendered from each side — copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached pictures — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached pictures — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Her staff: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff. In this sheet it lies on the ground beside her; she does not hold it.
Her horns, tiara and ears stay on her head in every frame. Her eyes are open unless a frame says otherwise.
View: the four frames are the SAME pose seen from four directions, all from the same camera, in this order: 1. front three-quarter view, turned toward the lower right; 2. side view, facing right; 3. back three-quarter view, turned away from us toward the upper right; 4. back view.
Layout: landscape 1536×1024, 4 frames in a 2×2 grid read like a book (top-left, top-right, bottom-left, bottom-right). Each frame sits in its own quarter of the picture, the sheep girl the same size in every frame — when she crouches, kneels or lies down she gets lower, never bigger — her whole body (both horns, the whole staff and her feet) inside her own frame with clear empty green space around it; frames never touch or overlap. Draw her small: standing up straight, from her horn tips to her sandals, she would be only about 50% of a frame's height.
Frames:
1. Front three-quarter view: she lies flat on her front on the ground, knocked out, her head toward the lower right resting on her folded arms, eyes closed (dizzy little swirl-shut eyes are fine), ears drooping; the staff lies on the ground beside her.
2. Side view facing right: the same pose — lying flat on her front with her head on the right, eyes closed, the staff on the ground beside her.
3. Back three-quarter view: the same pose — lying flat with her head toward the upper right; we see her back, the cape with the gold column, her horns and curly hair.
4. Back view: the same pose — lying flat with her head away from us; we see her hair, horns, the cape and the soles of her sandals.
Draw her at the same scale as standing: if she stood up she would be about half of a frame's height.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ตัวแบนเหมือนภาพวาด → `Redo: make her look like the attached 2.5D picture — a 3D game model with rounded volume and soft 3D shading, clean hand-drawn outlines.`
- เฟรมชนกัน / หลุดกรอบ → `Redo: draw her smaller so each frame, including both horns and the whole staff, fits inside its own area with green space around it.`
- ตัวโตไม่เท่ากัน → `Redo: draw her the same size in every frame; when she crouches or kneels she gets lower, not bigger.`
- ไม้เท้าสั้น / งอ / สองอัน → `Redo: one straight staff about as tall as she is in every frame, the same shape as in the picture.`
- หันผิดทาง (①–⑦) → `Redo: every frame faces the lower right, the same view as the attached 2.5D picture.`
- มือสลับข้าง → `Redo: the staff is in her right hand, on the left side of the picture; her free left hand is on the right side.`
- หัวโต / ตัวป้อมเกิน → `Redo: keep her body proportions exactly as in the attached picture.`
- มีเอฟเฟกต์ / โน้ตเพลง / ลูกแก้วเรือง → `Redo: remove every effect — only the sheep girl and her staff on flat green, the orb plain deep-blue glass.`
- แก้แค่บางเฟรม → ใช้แปรงเลือกเฉพาะเฟรมนั้นใน ChatGPT

## ภาพท่านั่ง (8 มุม)

### ⑩ ท่านั่งพัก (ภาพ 8 มุม)
ใช้กับ นั่งพัก (ปุ่ม Insert / 🧘) + ฟื้น ×2 · แนบภาพยืน 2.5D ครบ 5 มุม แล้ววางกล่องนี้ · ห้ามแนบไฟล์ .md นี้ให้ ChatGPT

```
2.5D game sprite sheet of the little golden sheep priestess — sitting down to rest, the same pose seen from 8 directions.
Use the attached pictures: they show her standing, seen from five sides, exactly as she looks and how she is rendered from each side — copy her look and the rendering exactly, but not the standing pose.
Style: the same 2.5D look as the attached pictures — a stylized 3D game model with solid volume and depth, rendered with a toon shader that imitates hand-drawn art: clean dark-brown hand-drawn-looking outlines, soft cel shading in 2–3 tones that follows the 3D forms, one warm key light from the upper left with a soft cool shadow side, a thin bright rim light along the edges, matte painted textures (soft curly wool hair, smooth horns, linen, cloth, leather, glass and gold with soft painted highlights). Not photorealistic, not glossy plastic, not a flat 2D drawing. Keep her chibi proportions exactly as in the picture.
Camera: the same as in the attached pictures — looking down at her from about 30 degrees above, with no perspective distortion.
Her look (nothing added and nothing left out): a little sheep priestess girl with big blue eyes, rosy cheeks and a gentle little smile; big curled golden ram horns close to the sides of her head; a gold laurel tiara with a small blue diamond; soft pale-pink sheep ears with blue diamond earrings; curly pale-pink hair down to her shoulders. A white drape over a dark purple top, gold arm bands and stacked gold bracelets, a brown belt with a round gold sun buckle, a short white skirt above the knee with a pointed purple-and-gold front panel, a purple cape down to her hips with a gold key-pattern border and a gold Ionic column between two gold laurel branches on its back, gold ankle cuffs with blue diamonds and brown sandals.
Pose (the same in all 8 pictures): she sits on the ground with her legs folded to one side, her back straight, both hands resting on her lap, eyes calmly half-closed, a gentle smile; her staff lies on the ground beside her right side, its orb toward her front; her cape spread on the ground behind her. Her staff, lying on the ground: a brown wooden staff about as tall as she is, with gold bands and a short gold point at the bottom; its head is a gold laurel wreath round a deep-blue glass orb with a small blue gem under it — always the same size and shape, never bent and never shorter; never a second staff.
Layout: landscape 1536×1024, 8 pictures in 2 rows of 4, read left to right, top row first. Each picture sits in its own eighth of the picture, the sheep girl the same size in every picture, her whole body (both horns and the whole staff) inside her own area with clear empty space around it — pictures never touch or overlap.
Pictures:
1. Front view, facing us.
2. Front three-quarter view, turned toward the lower right.
3. Side view, facing right.
4. Back three-quarter view, turned toward the upper right.
5. Back view: we see her curly hair, both horns and the cape with the gold column.
6. Back three-quarter view, turned toward the upper left.
7. Side view, facing left.
8. Front three-quarter view, turned toward the lower left.
Background: flat solid pure green #00FF00 everywhere, no gradient, no floor, no shadow under her.
No effects at all: no glow, no light around the orb, no sparkles, no wool tufts, no feathers, no music notes, no hearts, no rings or halos, no light beams, no magic circles, no motion lines, no speed lines, no dust, no symbols, no text, no numbers and no frame borders — only the sheep girl and her staff; show the movement with the pose alone. The blue orb is plain deep-blue glass and never lights up or turns white. No green anywhere on her.
```

แก้รูป (ส่งต่อท้ายในแชตเดิม):
- ภาพชนกัน / หลุดกรอบ → `Redo: draw her smaller so each picture, including both horns and the staff, fits inside its own area with green space around it.`
- มุมซ้ำ / ไม่ครบ 8 → `Redo: 8 different directions in this order: front, front three-quarter right, side right, back three-quarter right, back, back three-quarter left, side left, front three-quarter left.`
- ท่าไม่เหมือนกันทุกภาพ → `Redo: the same sitting pose in all 8 pictures — only the direction changes.`
- แก้บางภาพ → ใช้แปรงเลือกเฉพาะภาพนั้นใน ChatGPT

## พอได้รูปแล้วทำต่อยังไง (โน้ตสำหรับแชตที่ทำต่อ)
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
- **ยังไม่ได้:** fxlab hits / herosweep / lostev / combo (ต้องใช้ playwright / Node ที่เครื่องนี้ไม่มี — เวลาเท่าเดิมโดยโครงสร้าง) · เช็กบนมือถือ · ภาพหน้าเลือกตัว / portrait ยังเป็นลุคเก่า · ท่าเสริมมุมหลัง · รอเจ้าของดู
