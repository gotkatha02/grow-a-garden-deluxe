# อีกาของโอดิน ลุคใหม่ 2.5D

## ดีไซน์ใหม่แบบ 2.5D (2026-11-29)

เจ้าของ 'ขอพร้อมทำอีกาใหม่' → 5 แบบ วาดเป็นลุค 2.5D เลย ทุกกล่องแนบ tools/ref/hero25_lineup2_ref.jpg · อีกายังใช้สไปรต์หมาป่าเป็นตัวแทนอยู่ (ยังไม่มีสไปรต์ของตัวเอง) · บทเรียนจากชีท v1 (2026-11-22): หมวกปีกกว้างบังหัว ผ้าคลุมขนฟูจนตัวกลม สีม่วง/น้ำเงินกลืนกับร่างแยก → ทุกแบบ: หัว จะงอยปาก ตาเห็นตลอด ไม่มีหมวก/ฮู้ด ตัวเพรียว สีตัดเป็นแดง/ทอง/เงิน หอกมือขวา ไม่มีนกเกาะไหล่ (ฮูกิน/มูนินเกมวาดจากเฟรมตัวเอง)

ถ้าเลือกแล้ว: ภาพยืน 5 ทิศ 2.5D → คลิป 20 ตัว (`raven25` ใน tools/clip_prompts.py) → assets_raven25.js (atlas แยก ไม่แตะ assets.js) ใช้เวลาเฟรมของ assets.js (ตีหอก contact S 370 · SE 360 · E/N 450 ms, NE ใช้แถว E · buff peak S 1,050 · E 510 · NE 460 · N 700 · SE 6 เฟรม 660) → CHAR_SCALE.raven / HUD face / select picture

### 1. Sky Lancer (แนะนำ)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: Odin's RAVEN as a young warrior (male), about 3.5 heads tall like the grey cat ronin of the reference, a slim, angular, upright body (never a round feather ball). A real raven head: glossy blue-black feathers, a heavy hooked black beak, a spiky swept-back feather crest, shaggy throat feathers, sharp narrowed eyes and a confident look. Wings folded on his back as a slim feather cape that ends above the knees; separate arms with feathered hands; scaly dark legs with claws. Head, beak and eyes ALWAYS visible: no hat, no hood, no high collar, no mask.

DESIGN: an open silver helm shaped like two swept-back wings around his crest (the top of the head and the face stay free), a dark-steel chest plate with a raven-wing emblem, a long crimson scarf flowing behind, dark leather bracers with silver bands, dark grey leggings, steel-capped boots on the claws. Spear: dark ash shaft with gold rune bands and a bright steel leaf blade. Sharp and heroic, a diving sky knight.

RULES: he holds ONE long rune spear in his RIGHT hand in every view (as tall as he is, a straight leaf-shaped blade; never a staff, sword or bow); his left hand is empty. He does NOT have a bird on his shoulder and no other animal is with him. Few dangling things, big clear colour blocks, outfit no longer than the knee. Keep violet and frost blue OFF his body (the game uses those colours for his magic copies); accents in crimson, gold, silver, bone white or dark steel. Must not look like the white snowy owl hero, the white wolf hero or a wizard. No green anywhere. Runes are simple angular marks, never real letters or words. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, spear in his right hand in all three. Right: two small action poses: (A) a spear thrust, with a see-through violet copy of himself just behind him repeating the same thrust a moment later; (B) his left hand raised with a circle of glowing angular rune marks, and a smaller see-through frost-blue copy of himself hovering beside his shoulder casting the same spell. No text, no logo, no watermark.
```

### 2. Shadow Hunter

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: Odin's RAVEN as a young warrior (male), about 3.5 heads tall like the grey cat ronin of the reference, a slim, angular, upright body (never a round feather ball). A real raven head: glossy blue-black feathers, a heavy hooked black beak, a spiky swept-back feather crest, shaggy throat feathers, sharp narrowed eyes and a confident look. Wings folded on his back as a slim feather cape that ends above the knees; separate arms with feathered hands; scaly dark legs with claws. Head, beak and eyes ALWAYS visible: no hat, no hood, no high collar, no mask.

DESIGN: a thin scar across his left eye, an ash-white scarf wrapped high round the neck (the beak stays free), a charcoal leather jerkin with crossed belts and a few small pouches, crimson sash, dark wrapped forearms, soft boots. Spear: black shaft with a crescent hook under the blade, wrapped with crimson cord. Stealthy, low, a hunter's crouch in the big pose.

RULES: he holds ONE long rune spear in his RIGHT hand in every view (as tall as he is, a straight leaf-shaped blade; never a staff, sword or bow); his left hand is empty. He does NOT have a bird on his shoulder and no other animal is with him. Few dangling things, big clear colour blocks, outfit no longer than the knee. Keep violet and frost blue OFF his body (the game uses those colours for his magic copies); accents in crimson, gold, silver, bone white or dark steel. Must not look like the white snowy owl hero, the white wolf hero or a wizard. No green anywhere. Runes are simple angular marks, never real letters or words. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, spear in his right hand in all three. Right: two small action poses: (A) a spear thrust, with a see-through violet copy of himself just behind him repeating the same thrust a moment later; (B) his left hand raised with a circle of glowing angular rune marks, and a smaller see-through frost-blue copy of himself hovering beside his shoulder casting the same spell. No text, no logo, no watermark.
```

### 3. One-Eyed Rune King (ธีมโอดิน)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: Odin's RAVEN as a young warrior (male), about 3.5 heads tall like the grey cat ronin of the reference, a slim, angular, upright body (never a round feather ball). A real raven head: glossy blue-black feathers, a heavy hooked black beak, a spiky swept-back feather crest, shaggy throat feathers, sharp narrowed eyes and a confident look. Wings folded on his back as a slim feather cape that ends above the knees; separate arms with feathered hands; scaly dark legs with claws. Head, beak and eyes ALWAYS visible: no hat, no hood, no high collar, no mask.

DESIGN: a thin gold circlet across the brow, his left eye covered by a small round gold eye-plate (Odin's lost eye), a short feather mantle over the shoulders lined with deep burgundy, a bone-white tunic with gold angular trim, a wide belt with three small carved rune stones, gold arm rings. Spear: gold-capped shaft carved with rune marks, a broad steel blade (Gungnir). Proud and regal.

RULES: he holds ONE long rune spear in his RIGHT hand in every view (as tall as he is, a straight leaf-shaped blade; never a staff, sword or bow); his left hand is empty. He does NOT have a bird on his shoulder and no other animal is with him. Few dangling things, big clear colour blocks, outfit no longer than the knee. Keep violet and frost blue OFF his body (the game uses those colours for his magic copies); accents in crimson, gold, silver, bone white or dark steel. Must not look like the white snowy owl hero, the white wolf hero or a wizard. No green anywhere. Runes are simple angular marks, never real letters or words. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, spear in his right hand in all three. Right: two small action poses: (A) a spear thrust, with a see-through violet copy of himself just behind him repeating the same thrust a moment later; (B) his left hand raised with a circle of glowing angular rune marks, and a smaller see-through frost-blue copy of himself hovering beside his shoulder casting the same spell. No text, no logo, no watermark.
```

### 4. Twin Soul (ผูกกับสกิลร่างแยก)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: Odin's RAVEN as a young warrior (male), about 3.5 heads tall like the grey cat ronin of the reference, a slim, angular, upright body (never a round feather ball). A real raven head: glossy blue-black feathers, a heavy hooked black beak, a spiky swept-back feather crest, shaggy throat feathers, sharp narrowed eyes and a confident look. Wings folded on his back as a slim feather cape that ends above the knees; separate arms with feathered hands; scaly dark legs with claws. Head, beak and eyes ALWAYS visible: no hat, no hood, no high collar, no mask.

DESIGN: his outfit is split in two halves: the right half trimmed in polished silver (thought), the left half in warm gold (memory); a dark charcoal sleeveless tunic, one silver shoulder guard on the right, one gold shoulder guard on the left, a crimson waist wrap, dark wrapped legs. Spear: two-tone shaft, silver on top and gold below, with a steel blade. Calm and focused.

RULES: he holds ONE long rune spear in his RIGHT hand in every view (as tall as he is, a straight leaf-shaped blade; never a staff, sword or bow); his left hand is empty. He does NOT have a bird on his shoulder and no other animal is with him. Few dangling things, big clear colour blocks, outfit no longer than the knee. Keep violet and frost blue OFF his body (the game uses those colours for his magic copies); accents in crimson, gold, silver, bone white or dark steel. Must not look like the white snowy owl hero, the white wolf hero or a wizard. No green anywhere. Runes are simple angular marks, never real letters or words. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, spear in his right hand in all three. Right: two small action poses: (A) a spear thrust, with a see-through violet copy of himself just behind him repeating the same thrust a moment later; (B) his left hand raised with a circle of glowing angular rune marks, and a smaller see-through frost-blue copy of himself hovering beside his shoulder casting the same spell. No text, no logo, no watermark.
```

### 5. Rune Maiden (แบบหญิง)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: Odin's RAVEN as a young warrior GIRL, about 3.5 heads tall like the grey cat ronin of the reference, a slim, angular, upright body (never a round feather ball). A real raven head: glossy blue-black feathers, a heavy hooked black beak, a spiky swept-back feather crest, shaggy throat feathers, sharp narrowed eyes and a confident look. Wings folded on her back as a slim feather cape that ends above the knees; separate arms with feathered hands; scaly dark legs with claws. Head, beak and eyes ALWAYS visible: no hat, no hood, no high collar, no mask.

DESIGN: a raven GIRL with long glossy black head feathers swept back like hair and a small silver feather clip. A short crimson tunic dress over a dark steel scale vest, a bone-white sash, silver bracers, knee-high dark boots, a short feather cape. Spear: slim silver shaft with crimson ribbons and a steel leaf blade. Elegant and fierce.

RULES: she holds ONE long rune spear in her RIGHT hand in every view (as tall as she is, a straight leaf-shaped blade; never a staff, sword or bow); her left hand is empty. She does NOT have a bird on her shoulder and no other animal is with her. Few dangling things, big clear colour blocks, outfit no longer than the knee. Keep violet and frost blue OFF her body (the game uses those colours for her magic copies); accents in crimson, gold, silver, bone white or dark steel. Must not look like the white snowy owl hero, the white wolf hero or a wizard. No green anywhere. Runes are simple angular marks, never real letters or words. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, spear in her right hand in all three. Right: two small action poses: (A) a spear thrust, with a see-through violet copy of herself just behind her repeating the same thrust a moment later; (B) her left hand raised with a circle of glowing angular rune marks, and a smaller see-through frost-blue copy of herself hovering beside her shoulder casting the same spell. No text, no logo, no watermark.
```

### ผสม

```
Mix: copy the attached reference look (hero25_lineup2_ref.jpg). The same young raven warrior, about 3.5 heads tall, slim, head / beak / eyes always visible, no hat, one rune spear in his RIGHT hand, no bird on his shoulder, no violet or frost blue on his body, no green, no letters. Take the head and colours of design [n] and the outfit of design [m]. One picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, spear in his right hand in all three. Right: two small action poses: (A) a spear thrust, with a see-through violet copy of himself just behind him repeating the same thrust a moment later; (B) his left hand raised with a circle of glowing angular rune marks, and a smaller see-through frost-blue copy of himself hovering beside his shoulder casting the same spell. No text, no logo, no watermark.
```

### บรรทัดแก้

- มีหมวก/ฮู้ดบังหัว: `Remove the hat / hood: the raven head, crest, beak and eyes must be fully visible.`
- ตัวกลมเป็นก้อนขน: `Make the body slim and angular like the grey cat ronin of the reference; the wing cape is slim and ends above the knees.`
- มีนกเกาะไหล่: `Remove the bird on his shoulder; no animal is with him.`
- ชุดสีม่วง/ฟ้า: `Change any violet or frost-blue parts of his outfit to crimson, gold or silver.`
- หอกกลายเป็นไม้เท้า: `The weapon is a long spear with a straight steel leaf blade, held in his right hand.`
