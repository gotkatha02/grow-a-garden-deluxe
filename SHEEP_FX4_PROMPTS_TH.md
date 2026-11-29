# พรอมต์เอฟเฟกต์สกิลแกะทองคำ 2.5D (แพ็ก 4)

เจ้าของขอ 2026-11-29 10:49 'ขอพร้อมทำเอฟเฟคสกิลของแกะ'. ตอนนี้เอฟเฟกต์แกะเป็นชิ้น SVG (sheep_art.js → KTA). แพ็กนี้ = ภาพวาด 2.5D ไปแทนชิ้นที่ใหญ่/เด่น: สัตว์ 3 ตัว (แผ่นท่าบนพื้นเขียว) + ภาพเอฟเฟกต์ 10 ภาพ (พื้นใส). ส่วนโค้ง ประกาย ขนปลิว โน้ต ด้าย วงลายกรีก ยังเป็นโค้ดเหมือนเดิม (ตามจังหวะโดน + เปลี่ยนสีตามเจม).

**วิธีใช้:** แชต ChatGPT ใหม่ แนบภาพยืน 2.5D มุมเฉียงหน้า (SE) ของแกะทุกกล่อง วางทีละกล่อง เริ่มที่ S1 แกะทองคำ

## แผ่นท่าสัตว์ (พื้นเขียว)
### S1 แกะทองคำ (วิ่งชน) — Golden Ram (B) · แทน SVG ram
```
Make ONE sprite sheet of a summoned spirit creature for my 2.5D fantasy MMORPG (Ragnarok 3 style).

THE CREATURE: the GOLDEN RAM spirit: a big four-legged ram made of shining golden fleece (thick curly gold wool), large curled ivory-gold horns, small gold hooves, glowing pale-gold eyes, a soft golden glow on the wool edges. Strong and noble, about as tall as the hero. A real animal on four legs.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

CAMERA: the same game camera as the hero — about 30 degrees from above. The creature is seen from the SIDE, running toward the RIGHT in every frame.

SHEET: ONE 1536×1024 image, 2 rows. Every frame in its own equal-size cell with empty space around it; lowest point on the same baseline within a row; nothing cropped, nothing overlapping another frame. The SAME creature in every frame — identical design, colours and size, never redesigned between frames.
Row 1 — GALLOP, 6 frames: a full looping gallop cycle, legs alternating, wool bouncing, head low with horns forward.
Row 2 — CHARGE HIT + VANISH, 4 frames: 1) head-butt at full reach, horns forward, 2) the body starts to come apart into loose golden wool tufts, 3) mostly loose wool tufts in the shape of the ram, 4) only a few golden wool tufts left.

Background: SOLID FLAT PURE GREEN (#00FF00) — no gradient, no ground, no cast shadow. NEVER use green on the creature: anything that would be green (leaves, scales) is drawn gold, sky blue or lavender instead. No text, no labels, no numbers, no borders, no motion lines, no dust clouds, no magic effects floating around it (small glows ON the body, like glowing eyes, are fine).
```

### S2 ไซเรน — Siren's Call · Chorus of Sirens (C) · แทน SVG siren
```
Make ONE sprite sheet of a summoned spirit creature for my 2.5D fantasy MMORPG (Ragnarok 3 style).

THE CREATURE: a SIREN of Greek myth: a small spirit with the upper body of a pretty girl and the lower body and wings of a bird — lavender-grey feathered wings, a feathered bird tail instead of legs, bird feet with small talons, long wavy violet hair, a gold circlet, a small gold lyre held in her hands, calm closed-mouth smile. Slightly see-through violet glow at the edges. She FLOATS in the air, about the size of the hero.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

CAMERA: the same game camera as the hero — about 30 degrees from above. The creature is front three-quarter view facing DOWN-RIGHT (south-east) in every frame, floating about half her height above the frame's bottom line.

SHEET: ONE 1536×1024 image, 2 rows. Every frame in its own equal-size cell with empty space around it; lowest point on the same baseline within a row; nothing cropped, nothing overlapping another frame. The SAME creature in every frame — identical design, colours and size, never redesigned between frames.
Row 1 — FLOAT, 4 frames: hovering, wings beating slowly (up, middle, down, middle), hair drifting.
Row 2 — SING, 4 frames: 1) takes a breath, 2) mouth open singing, plucking the lyre, wings spread, 3) singing louder leaning forward, 4) back to the float pose.

Background: SOLID FLAT PURE GREEN (#00FF00) — no gradient, no ground, no cast shadow. NEVER use green on the creature: anything that would be green (leaves, scales) is drawn gold, sky blue or lavender instead. No text, no labels, no numbers, no borders, no motion lines, no dust clouds, no magic effects floating around it (small glows ON the body, like glowing eyes, are fine).
```

### S3 มังกรคอลคิสหลับ — Dragon's Sleep (B) · แทน SVG dragon
```
Make ONE sprite sheet of a summoned spirit creature for my 2.5D fantasy MMORPG (Ragnarok 3 style).

THE CREATURE: the sleeping COLCHIAN DRAGON that guarded the Golden Fleece: a big serpent-like dragon curled up asleep in a ring, sky-blue and lavender scales (NOT green), a cream belly, small folded wings, a spiky golden crest, eyes peacefully closed, a little smile. Cute and sleepy, about twice the hero's width when curled.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

CAMERA: the same game camera as the hero — about 30 degrees from above. The creature is seen from about 30 degrees above in three-quarter view, facing DOWN-RIGHT.

SHEET: ONE 1536×1024 image, 2 rows. Every frame in its own equal-size cell with empty space around it; lowest point on the same baseline within a row; nothing cropped, nothing overlapping another frame. The SAME creature in every frame — identical design, colours and size, never redesigned between frames.
Row 1 — SLEEP BREATHING, 4 frames: curled up asleep — breathe in (body swells a little), hold, breathe out (body sinks a little), rest; the tail tip twitches once.
Row 2 — WAKE AND FADE, 3 frames: 1) half-opens one eye sleepily, 2) yawns with the mouth open, 3) curls up tight again, sleeping.

Background: SOLID FLAT PURE GREEN (#00FF00) — no gradient, no ground, no cast shadow. NEVER use green on the creature: anything that would be green (leaves, scales) is drawn gold, sky blue or lavender instead. No text, no labels, no numbers, no borders, no motion lines, no dust clouds, no magic effects floating around it (small glows ON the body, like glowing eyes, are fine).
```

## ภาพเอฟเฟกต์ (พื้นใส)
### P1 พิณทอง (แทน `lyre`) — Healing Hymn · War Song
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: a golden LYRE of Apollo: a classic Greek lyre with two curved golden arms like ram horns, a crossbar, a small tortoise-shell sound box, seven thin strings, tiny laurel leaves of gold on the arms, a deep-blue gem in the middle.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen from the front, standing upright.

FORMAT: ONE object only, centred, about 55% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P2 โล่อีจิส (แทน `aegis`) — Aegis of Athena
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: the AEGIS of Athena: a round Greek hoplite shield of polished gold with a bronze rim, a Greek key pattern band around the edge, and in the middle a calm carved face of the gorgon Medusa with gentle stone-grey snake hair (NOT green), a soft holy shine.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen from the front, facing the viewer, slightly tilted.

FORMAT: ONE object only, centred, about 60% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P3 เสาไอโอนิก (แทน `column`) — Sanctuary (6 ต้นผุดขึ้น)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: a white marble IONIC COLUMN: a fluted white marble pillar with an Ionic capital (two scroll curls at the top), a square base, small gold bands, a few soft cracks and chips, a gentle glow on the top.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen from about 30 degrees above in three-quarter view, the base flat at the bottom.

FORMAT: ONE object only, centred, tall, about 75% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P4 คทาแอสคลีปิอุส (แทน `rod`) — Hand of Asclepius
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: the ROD OF ASCLEPIUS: a straight wooden staff with a single golden serpent (gold scales, NOT green) coiled up around it and its head resting at the top, small gold laurel leaves tied near the top, soft holy glow.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen from the front, standing upright, the bottom end pointed.

FORMAT: ONE object only, centred, about 70% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P5 มงกุฎลอเรลทอง (แทน `crownL`) — Blessing of Olympus (ULT A)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: a golden LAUREL CROWN: a wreath of gold laurel leaves open at the front with two tied ribbon ends of white, a few tiny gold berries, a soft gold shine.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen from the front and a little from above, as if floating over a head.

FORMAT: ONE object only, centred, about 60% of the picture width, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P6 ขนแกะทองคำ (แทน `fleece`) — Fleece of Colchis (ULT B)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: the GOLDEN FLEECE: a whole shining ram's fleece of thick curly gold wool spread out flat in the air like a cloth hanging from an invisible branch, the curled horned head shape at the top, legs hanging at the sides, glittering gold edges.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen from the front, hanging in the air.

FORMAT: ONE object only, centred, about 70% of the picture width, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P7 หม้อยาเมเดีย (แทน `cauldron`) — Medea's Cauldron
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: MEDEA'S CAULDRON: a small round bronze cauldron on three short legs with two ring handles, a Greek key band around its belly, bubbling violet-pink potion inside with a few bubbles at the top (no smoke).

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen from about 30 degrees above in three-quarter view.

FORMAT: ONE object only, centred, about 50% of the picture width, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P8 ล้อรถม้าสุริยะ (แทน `sunWheel`) — Sun Chariot (C)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: the wheel of the SUN CHARIOT: a big golden chariot wheel with eight spokes, a sun face in the hub, flame-shaped rays of orange and gold around the rim.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen straight from the side so the wheel is a full circle.

FORMAT: ONE object only, centred, about 65% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P9 ดวงอาทิตย์อพอลโล (แทน `sun`) — Sunbeam of Apollo · Light Ball
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: a small SUN of Apollo: a glowing golden-orange sun disc with a calm sun face and short sharp straight rays around it, a white-hot centre.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen from the front.

FORMAT: ONE object only, centred, about 55% of the picture width, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P10 เมฆขนแกะ (แทน `cloud`) — Blessed Rain · Woolly Cloud
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (a sheep-girl priestess of Greek myth).

THE PICTURE: a WOOLLY CLOUD: a fluffy cloud made of soft curly cream-and-gold sheep's wool, puffy rounded lumps, a sleepy little face, gold sparkle edges, flat bottom.

LOOK: render it like my attached 2.5D hero picture (a sheep-girl priestess of Greek myth with curled golden ram horns, pale-pink curly hair and a staff with a deep-blue orb) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (wool, gold, marble, bronze). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Greek myth, bright and warm, gentle and holy. No letters anywhere (no Greek letters) — only simple shapes (key pattern, laurel leaves, stars, sun rays).

VIEW: seen from the front, a little from below.

FORMAT: ONE object only, centred, about 65% of the picture width, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

## แก้ภาพ
- ถ้าแกะทองเป็นแกะครีมธรรมดา: `Make the ram's wool shining gold, not cream.`
- ถ้าไซเรนมีขาคน: `Keep her lower body a feathered bird body with bird feet, no human legs.`
- ถ้ามังกรออกสีเขียว: `Change every green scale to sky blue and lavender.`
- ถ้าพื้นใสเป็นตาราง: `Make the background really transparent, not a drawn checkerboard.`
- ถ้ามีตัวอักษร: `Remove every letter and symbol that looks like writing.`

## แผนต่อเข้าเกม (เมื่อภาพมา)
- แผ่นท่า → ตัดด้วย tools/monsheet2.py (โหมด W/A) หรือ sheet_state-style → assets/fx/sheep/sm_ram|siren|dragon.webp · SBolt ram วาดเฟรมวิ่ง + ท่าชน/สลาย · ไซเรน (Siren's Call, Chorus) เล่นลอย/ร้อง · มังกร Dragon's Sleep เล่นหายใจวนจนหมดเวลาหลับ แล้วเฟรมแถว 2
- ภาพเอฟเฟกต์ → assets/fx/sheep/sx_<svg>.webp แล้วต่อผ่าน window.KPIC[svgName] ใน cat_vfx.js art() แบบจากัวร์ (SVG วาดแทนจนกว่าภาพโหลด)
- สวิตช์ ?shpic=0 = SVG เดิม · เวลาโดน (fxlab hits) ต้องเท่าเดิม

## สร้างแล้ว (2026-11-29)
- **ได้มา (โฟลเดอร์ Drive 'Sheep'):** แผ่นสัตว์ 3 แผ่นบนพื้นเขียว + ภาพเอฟเฟกต์ 10 ภาพ ครบทุกกล่อง · ภาพเอฟเฟกต์มาเป็น **PNG พื้นใสจริง** (โปรแกรมที่ไม่โชว์ความใสจะเห็นเป็นพื้นดำ) → ไม่ต้องลบพื้นดำ

| ไฟล์ที่ได้ | กล่อง | ชิ้น SVG ที่แทน | ไฟล์ในเกม |
|---|---|---|---|
| 73341E35 | P1 พิณทอง | `lyre` | `assets/fx/sheep/sx_lyre.webp` |
| 88C661D5 | P2 โล่อีจิส | `aegis` | `sx_aegis.webp` |
| 35565FE0 | P3 เสาไอโอนิก | `column` | `sx_column.webp` |
| 2EFD66EF | P4 คทาแอสคลีปิอุส | `rod` | `sx_rod.webp` |
| D4CE4B19 | P5 มงกุฎลอเรล (`crownL`) | `wreath` (ชื่อจริงใน sheep_art.js) | `sx_crownL.webp` |
| D9A381E6 | P6 ขนแกะทองคำ | `fleece` | `sx_fleece.webp` |
| AEE9E2CF | P7 หม้อยาเมเดีย | `cauldron` | `sx_cauldron.webp` |
| CED9BD55 | P8 ล้อรถม้าสุริยะ | `sunWheel` | `sx_sunWheel.webp` |
| FB1F9466 | P9 ดวงอาทิตย์อพอลโล | `sun` | `sx_sun.webp` |
| 95828731 | P10 เมฆขนแกะ | `cloud` | `sx_cloud.webp` |
| 1573B7D5 | S1 แกะทองคำ (วิ่ง 6 + ชน/สลาย 4) | `ram` | `sm_ram.webp` |
| 512A5330 | S2 ไซเรน (ลอย 4 + ร้อง 4) | `siren` | `sm_siren.webp` |
| 7774550B | S3 มังกรคอลคิส (หายใจ 4 + ตื่น/ขดกลับ 3) | `dragon` | `sm_dragon.webp` |

- **ตัดภาพ:** `python -X utf8 -I tools/fx_pic_cut.py IN.png assets/fx/sheep/sx_<ชื่อ>.webp` (ใหม่: ตัดขอบ · แสงฟุ้งรอบตัวจางลงเหลือ ×.75 ห่างจากตัว — แสงไม่จัดตามที่เจ้าของชอบ · ด้านยาว 512 · ถ้าวันหลังภาพมาบนพื้นดำจริงจะแยกแสงออกจากพื้นดำให้เอง) · แผ่นสัตว์ `python -X utf8 -I tools/fx_sheet_cut.py assets/fx/sheep/raw/<ตัว>_sheet.webp assets/fx/sheep/sm_<ตัว>.webp rows=6,4 …` (ใหม่: ลบพื้นเขียว · แบ่งแถว/เฟรม · ขนแกะที่หลุดอยู่กับเฟรมของมัน · เส้นพื้นเดียวกันทั้งแถว · `rownorm` ปรับแถวที่วาดโตกว่า · พิมพ์ box เทียบ SVG) · แผ่นดิบเก็บที่ `assets/fx/sheep/raw/`
- **ต่อเข้าเกม (`sheep_vfx.js`):** ภาพ 10 ภาพผ่าน `window.KPIC` (art() ของ cat_vfx.js แบบจากัวร์) — ขนาด จุดยึด การหมุน การกลับด้าน และจังหวะเท่าชิ้น SVG เดิม (box = ตัว SVG ที่วัดในเบราว์เซอร์จับคู่กับตัวภาพ) · สัตว์ 3 ตัววาดด้วย `smArt()` เป็นเฟรม: **แกะทองคำ** วิ่งเป็นเฟรม (14 เฟรม/วิ เงาตามจาง) แล้วเล่นท่าชน + สลายเป็นขนแกะตรงที่วิ่งสุด · **Siren's Call** ลอยก่อน แล้วร้อง (หายใจ · ร้องสลับ 2 เฟรม · กลับท่าลอยตอนจาง) · **Chorus of Sirens** ลอยวนรอบตัว คนละจังหวะ · **Dragon's Sleep** หายใจวนตลอดเวลาหลับ แล้วลืมตาครึ่งหนึ่ง / หาว / ขดกลับตอนหมดเวลา (Z ลอยจากหัวทางขวา) · แสงเรืองรอบชิ้นลดลง (ไม่จัด) · เวลาโดนไม่เปลี่ยน (แก้แค่การวาด) · `?shpic=0` = SVG เดิมทั้งหมด
- **เช็กแล้ว:** ในเกม (โหมดทดสอบ): ภาพทุกภาพโหลด · แกะทองวิ่ง · ไซเรนร้อง / ลอยวน · มังกรหายใจ + หาว · โล่ · คทา · มงกุฎ · ขนแกะทองลอยเหนือหัว · เมฆฝน / เมฆขนแกะ · หม้อยาบิน / ตกพื้น · ล้อสุริยะ · เสาวงศักดิ์สิทธิ์ · พิณ · ดวงอาทิตย์ · ไม่มี error ใหม่ใน console
- **ยังไม่ได้:** fxlab hits (ต้องใช้ playwright — เวลาไม่เปลี่ยนเพราะแก้แค่การวาด) · เช็กบนมือถือ · รอเจ้าของดู
