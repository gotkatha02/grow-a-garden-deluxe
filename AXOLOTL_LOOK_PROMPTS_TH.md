# แอกโซลอเติล ลุคใหม่ 2.5D

## ดีไซน์ใหม่แบบ 2.5D (2026-11-29)

เจ้าของ 'ขอพร้อมทำแอคเซอชอทใหม่ด้วย' → 5 แบบ วาดเป็นลุค 2.5D เลย (เหมือนแมว จิ้งจอก บาสเตท แกะ ฮิปโป) ทุกกล่องแนบ tools/ref/hero25_lineup2_ref.jpg (แบบ 5 แนบ ax_old_ref.jpg = assets/heroes/axolotl/select.webp ด้วย) · ทุกแบบคงสิ่งที่เกมใช้: ลูกแก้วน้ำลอยเหนือฝ่ามือซ้าย (ซ็อกเก็ตของสไปรต์ ทุกสกิลยิงออกจากตรงนี้) · เหงือกขน 6 เส้นเห็นตลอด · ตัวเล็ก (HERO_SIZE .567) · ห้ามสีเขียว · ไม่เหมือนจากัว จระเข้ ฮิปโป

ถ้าเลือกแล้ว: ภาพยืน 5 ทิศ 2.5D → คลิป 20 ตัว (`axolotl25` ใน tools/clip_prompts.py) → assets_axolotl25.js ใช้เวลาเฟรมเดียวกับ tools/clips/axolotl_plan.json + ซ็อกเก็ตลูกแก้ว (cliphero 'orb') → ไอคอน / พื้นหลังต้นไม้ยังเป็นลุคเก่า

### 1. Lake Blossom Priest (แนะนำ)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: a cute young AXOLOTL boy, a water priest and healer — one of the smallest heroes of the game: about 3.5 heads tall like the grey cat ronin of the reference, a slim small body, a big round axolotl head with a wide gentle smile, big round eyes, a small flat snout, and on each side of the head THREE big feathery gill fronds that always stay visible (they are his signature). Smooth soft skin, a short flat tail with a soft fin edge. Cute and kind, but in the 3D look of the reference — not a flat cartoon.

DESIGN: pale pink skin with rosy-pink gill fronds (darker pink tips), big violet eyes, a calm little smile. A small gold flower circlet with one sky-blue stone on the forehead, a short white tunic with a sky-blue stepped wave border, a pink sash tied in a bow, short sky-blue shorts, gold wrist and ankle bands, bare feet. Clean, light and bright — a cuter, simpler version of a pink water priest.

RULES: he holds ONE round WATER ORB floating just above his open LEFT palm in every view (clear sky-blue water with a little swirl inside; it never glows and has no rays) — his spells shoot from it. No staff, no wand, no weapon. Head, face and all six gill fronds always visible: only a small headpiece, never a hood, hat or big headdress. Outfit short (knee length or above), few dangling things, big clear colour blocks. Aztec / Xochimilco style (floating gardens, canals, flowers) but NOT like the jaguar girl, the crocodile or the hippo heroes. No green anywhere: water and turquoise lean to sky blue, any leaves are sky blue, gold or pink. No letters, no glyph writing (only simple shapes: stepped frets, waves, flowers, spirals). Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, the water orb over his left palm in all three. Right: two small action poses: (A) the orb thrust forward shooting a straight jet of high-pressure water; (B) both hands raised as a pink water lotus opens under his feet and a dome of water forms around him. No text, no logo, no watermark.
```

### 2. Canal Gardener (สวนลอยน้ำโชชิมิลโก)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: a cute young AXOLOTL boy, a water priest and healer — one of the smallest heroes of the game: about 3.5 heads tall like the grey cat ronin of the reference, a slim small body, a big round axolotl head with a wide gentle smile, big round eyes, a small flat snout, and on each side of the head THREE big feathery gill fronds that always stay visible (they are his signature). Smooth soft skin, a short flat tail with a soft fin edge. Cute and kind, but in the 3D look of the reference — not a flat cartoon.

DESIGN: lavender-pink skin with coral gill fronds, a tiny woven flower wreath of orange marigolds and pink flowers between the fronds, a short coral tunic with white zigzags, a sky-blue apron with small pockets, a little woven reed basket of flowers at his hip, short rolled trousers, reed sandals. Cheerful and sunny.

RULES: he holds ONE round WATER ORB floating just above his open LEFT palm in every view (clear sky-blue water with a little swirl inside; it never glows and has no rays) — his spells shoot from it. No staff, no wand, no weapon. Head, face and all six gill fronds always visible: only a small headpiece, never a hood, hat or big headdress. Outfit short (knee length or above), few dangling things, big clear colour blocks. Aztec / Xochimilco style (floating gardens, canals, flowers) but NOT like the jaguar girl, the crocodile or the hippo heroes. No green anywhere: water and turquoise lean to sky blue, any leaves are sky blue, gold or pink. No letters, no glyph writing (only simple shapes: stepped frets, waves, flowers, spirals). Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, the water orb over his left palm in all three. Right: two small action poses: (A) the orb thrust forward shooting a straight jet of high-pressure water; (B) both hands raised as a pink water lotus opens under his feet and a dome of water forms around him. No text, no logo, no watermark.
```

### 3. Moon Pool Oracle (สาย B ฮีล)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: a cute young AXOLOTL boy, a water priest and healer — one of the smallest heroes of the game: about 3.5 heads tall like the grey cat ronin of the reference, a slim small body, a big round axolotl head with a wide gentle smile, big round eyes, a small flat snout, and on each side of the head THREE big feathery gill fronds that always stay visible (they are his signature). Smooth soft skin, a short flat tail with a soft fin edge. Cute and kind, but in the 3D look of the reference — not a flat cartoon.

DESIGN: a rare golden-white axolotl with pale gold gill fronds and soft gold freckles on the cheeks. A short pearl-white robe with a sky-blue cape that flows like water down to the hips, a gold crescent clip between the fronds, a string of round pearls across the chest, gold anklets. Calm and graceful.

RULES: he holds ONE round WATER ORB floating just above his open LEFT palm in every view (clear sky-blue water with a little swirl inside; it never glows and has no rays) — his spells shoot from it. No staff, no wand, no weapon. Head, face and all six gill fronds always visible: only a small headpiece, never a hood, hat or big headdress. Outfit short (knee length or above), few dangling things, big clear colour blocks. Aztec / Xochimilco style (floating gardens, canals, flowers) but NOT like the jaguar girl, the crocodile or the hippo heroes. No green anywhere: water and turquoise lean to sky blue, any leaves are sky blue, gold or pink. No letters, no glyph writing (only simple shapes: stepped frets, waves, flowers, spirals). Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, the water orb over his left palm in all three. Right: two small action poses: (A) the orb thrust forward shooting a straight jet of high-pressure water; (B) both hands raised as a pink water lotus opens under his feet and a dome of water forms around him. No text, no logo, no watermark.
```

### 4. Tide Lance Kid (สาย A ยิงน้ำแรง)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: a cute young AXOLOTL boy, a water priest and healer — one of the smallest heroes of the game: about 3.5 heads tall like the grey cat ronin of the reference, a slim small body, a big round axolotl head with a wide gentle smile, big round eyes, a small flat snout, and on each side of the head THREE big feathery gill fronds that always stay visible (they are his signature). Smooth soft skin, a short flat tail with a soft fin edge. Cute and kind, but in the 3D look of the reference — not a flat cartoon.

DESIGN: a dark-blue axolotl with deep indigo skin and bright pink gill fronds, a determined grin. A short sky-blue quilted cotton armour top, a red-and-gold stepped fret kilt, a small gold shoulder plate on his right shoulder, sky-blue wrist guards, a red headband tied between the fronds. Sporty and brave.

RULES: he holds ONE round WATER ORB floating just above his open LEFT palm in every view (clear sky-blue water with a little swirl inside; it never glows and has no rays) — his spells shoot from it. No staff, no wand, no weapon. Head, face and all six gill fronds always visible: only a small headpiece, never a hood, hat or big headdress. Outfit short (knee length or above), few dangling things, big clear colour blocks. Aztec / Xochimilco style (floating gardens, canals, flowers) but NOT like the jaguar girl, the crocodile or the hippo heroes. No green anywhere: water and turquoise lean to sky blue, any leaves are sky blue, gold or pink. No letters, no glyph writing (only simple shapes: stepped frets, waves, flowers, spirals). Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, the water orb over his left palm in all three. Right: two small action poses: (A) the orb thrust forward shooting a straight jet of high-pressure water; (B) both hands raised as a pink water lotus opens under his feet and a dome of water forms around him. No text, no logo, no watermark.
```

### 5. Tide Priest Reborn (ลุคเดิมทำใหม่)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: a cute young AXOLOTL boy, a water priest and healer — one of the smallest heroes of the game: about 3.5 heads tall like the grey cat ronin of the reference, a slim small body, a big round axolotl head with a wide gentle smile, big round eyes, a small flat snout, and on each side of the head THREE big feathery gill fronds that always stay visible (they are his signature). Smooth soft skin, a short flat tail with a soft fin edge. Cute and kind, but in the 3D look of the reference — not a flat cartoon.

DESIGN: his current look (second attached picture, ax_old_ref.jpg) redrawn in the 3D look of the reference and made cleaner: pink skin and fluffy pink gill fronds, violet eyes; the tall gold headdress becomes a SMALL gold band with one sky-blue stone (the fronds stay free); a short cream-and-sky-blue tunic to the knee with a stepped border instead of the long robe and baggy trousers; one gold-and-sky-blue sash panel at the front; gold wrist and ankle bands; brown sandals; fewer tassels. Any teal in the old picture becomes sky blue.

RULES: he holds ONE round WATER ORB floating just above his open LEFT palm in every view (clear sky-blue water with a little swirl inside; it never glows and has no rays) — his spells shoot from it. No staff, no wand, no weapon. Head, face and all six gill fronds always visible: only a small headpiece, never a hood, hat or big headdress. Outfit short (knee length or above), few dangling things, big clear colour blocks. Aztec / Xochimilco style (floating gardens, canals, flowers) but NOT like the jaguar girl, the crocodile or the hippo heroes. No green anywhere: water and turquoise lean to sky blue, any leaves are sky blue, gold or pink. No letters, no glyph writing (only simple shapes: stepped frets, waves, flowers, spirals). Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, the water orb over his left palm in all three. Right: two small action poses: (A) the orb thrust forward shooting a straight jet of high-pressure water; (B) both hands raised as a pink water lotus opens under his feet and a dome of water forms around him. No text, no logo, no watermark.
```

### ผสม

```
Mix: copy the attached reference look (hero25_lineup2_ref.jpg). The same cute axolotl water priest boy, about 3.5 heads tall, six feathery gill fronds always visible, water orb floating over his LEFT palm. Take the colours of design [n] and the outfit of design [m]. one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, the water orb over his left palm in all three. Right: two small action poses: (A) the orb thrust forward shooting a straight jet of high-pressure water; (B) both hands raised as a pink water lotus opens under his feet and a dome of water forms around him. No text, no logo, no watermark.
```

### บรรทัดแก้

- เหงือกหาย / น้อยกว่า 6: `Redraw only the head: three big feathery gill fronds on EACH side of the head, always visible.`
- อยากได้เป็นผู้หญิง: `Make the hero a girl, about 3.5 heads tall like the two heroines on the left of the reference.`
- ลูกแก้วเรืองแสง: `The water orb is plain clear water, no glow, no rays, no sparkles.`
- ตัวเหมือนตุ๊กตากลม: `Keep the slim proportions of the grey cat ronin of the reference, about 3.5 heads tall.`
- มีสีเขียว: `Remove all green: water leans to sky blue, leaves become sky blue or pink.`
