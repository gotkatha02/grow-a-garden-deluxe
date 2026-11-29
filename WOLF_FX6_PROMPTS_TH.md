# พรอมต์เอฟเฟกต์สกิลหมาป่า ชุด 6 (2.5D)

เจ้าของขอ 2026-11-29 11:08: 'ขอเอฟเฟคสกิลของหมาป่าต่อ'

## ทำไมชุดนี้

เอฟเฟกต์หมาป่าส่วนใหญ่เป็นโค้ด v5 แล้ว (wolf_vfx5.js) + ภาพ n01–n05 ของ 2026-11-26.
ยังเหลือภาพวาดแบบเก่า (การ์ตูนแบนเส้นหนา) ที่ยังขึ้นในเกม:

| ภาพเก่า | สกิล | ทำอะไรต่อ |
|---|---|---|
| w23_mjolnir | Ragnarok's Judgment | ภาพใหม่ n06 |
| w53_valhalla_gate | Valhalla's Wrath | ภาพใหม่ n07 |
| w48_exec_mark | Executioner (ฆ่าได้) | ภาพใหม่ n08 |
| w50_armor_icon | Armor Break (ป้ายบนหัวศัตรู) | ภาพใหม่ n09 |
| w56–w59 ฟันทองแดง 4 มุม, w54 ระเบิดลง, w37 หลุม + wr หิน | Valhalla's Wrath | ทำเป็นโค้ดแบบ v5 (ไม่ต้องเจน) |
| w47_exec_cut | Executioner (ฟันลง) | โค้ดแบบ v5 |

## วิธีใช้

- เปิดแชต ChatGPT ใหม่ แนบ `wolf25_ref_SE.jpg` (ภาพยืน 2.5D ของหมาป่า) กับทุกกล่อง; n08 แนบ `tools/ref/wolf25_axe_ref.jpg` เพิ่ม
- วางทีละกล่อง กล่องละ 1 ภาพ พื้นหลังใส

## กล่อง

### n06_mjolnir — ค้อนมยอลเนียร์ตกจากฟ้า

ใช้กับ: Ragnarok's Judgment (B ult) · แทน w23_mjolnir · แนบ: ภาพยืน 2.5D ของหมาป่า (view25_SE)

```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who uses it is attached (a white wolf warrior of Norse myth).

THE PICTURE: MJOLNIR, the hammer of Thor, FALLING from the sky HEAD-FIRST to smash the ground. A big short-handled war hammer: a heavy rectangular hammer head of frosted silver steel with ice-blue knotwork and a carved wolf head on each face, square striking faces; a short handle wrapped in dark brown leather with gold bands and a gold ring at the end. Bright ice-blue lightning crackles tightly around the hammer head (close to it, not spreading out), a little frost on the edges. Heavy and powerful.

LOOK: render it like my attached 2.5D hero picture (a white wolf warrior of Norse myth with a crimson cape and a big greataxe) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (steel, gold, carved wood, bone, leather). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Norse myth, bold and heroic. No letters anywhere (no runes that read as words) — only simple carved shapes: knotwork, wolf heads, zigzags, angular rune-like marks.

VIEW: upright: the HAMMER HEAD AT THE BOTTOM (the striking face pointing straight down at the ground) and the handle pointing straight UP; seen from the front, slightly from above

FORMAT: ONE object only, centred, a tall portrait picture, the hammer filling about 70% of the height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no characters, no text, no frame.
```

### n07_valhalla_gate — ประตูวัลฮัลลา

ใช้กับ: Valhalla's Wrath (A ult) · แทน w53_valhalla_gate · แนบ: ภาพยืน 2.5D ของหมาป่า

```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who uses it is attached (a white wolf warrior of Norse myth).

THE PICTURE: the GATE OF VALHALLA opening behind the hero: a tall arched gateway of carved golden wood and gold metal, two thick posts topped with snarling golden wolf heads, knotwork carvings and small round shields along the arch, a crimson banner with a gold wolf head hanging on each post. The doorway is filled with bright warm golden light (soft, not white-hot), a few small golden feathers drifting in it, soft golden clouds at the foot of the posts.

LOOK: render it like my attached 2.5D hero picture (a white wolf warrior of Norse myth with a crimson cape and a big greataxe) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (steel, gold, carved wood, bone, leather). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Norse myth, bold and heroic. No letters anywhere (no runes that read as words) — only simple carved shapes: knotwork, wolf heads, zigzags, angular rune-like marks.

VIEW: seen from the FRONT, slightly from above; the gate stands upright on a FLAT BASE at the bottom (the foot of the posts in a straight line)

FORMAT: ONE object only, centred, taller than wide, the gate filling about 75% of the height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no characters, no text, no frame.
```

### n08_exec_mark — ตราประหาร (ศัตรูตาย)

ใช้กับ: Executioner kill mark · แทน w48_exec_mark · แนบ: ภาพยืน 2.5D + ภาพขวาน wolf25_axe_ref.jpg

```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who uses it is attached (a white wolf warrior of Norse myth).

THE PICTURE: an EXECUTION MARK emblem that pops up over a slain enemy: a white wolf skull with dark eye holes glowing crimson, two crossed greataxes behind it exactly like the attached axe (long crimson haft, one silver crescent blade with a wolf head on it, a pointed spike at the bottom), a jagged crimson ring behind them, a few small crimson flame wisps at the edges. Fierce and readable at small size.

LOOK: render it like my attached 2.5D hero picture (a white wolf warrior of Norse myth with a crimson cape and a big greataxe) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (steel, gold, carved wood, bone, leather). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Norse myth, bold and heroic. No letters anywhere (no runes that read as words) — only simple carved shapes: knotwork, wolf heads, zigzags, angular rune-like marks.

VIEW: facing the viewer straight on, like a badge

FORMAT: ONE object only, centred, square, the emblem filling about 70% of the picture, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no characters, no text, no frame.
```

### n09_armor_badge — ป้ายเกราะแตก

ใช้กับ: Armor Break mark over enemies · แทน w50_armor_icon · แนบ: ภาพยืน 2.5D ของหมาป่า

```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who uses it is attached (a white wolf warrior of Norse myth).

THE PICTURE: a BROKEN ARMOUR mark that floats over an enemy whose armour is cracked: a small round Norse shield of dark steel with a silver rim and a silver knotwork boss, split by one jagged crack from top to bottom, one chunk breaking away from the edge with two small steel shards flying off. Steel grey and silver only, with a thin ice-blue line glowing inside the crack. Simple, bold, readable at very small size.

LOOK: render it like my attached 2.5D hero picture (a white wolf warrior of Norse myth with a crimson cape and a big greataxe) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (steel, gold, carved wood, bone, leather). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Norse myth, bold and heroic. No letters anywhere (no runes that read as words) — only simple carved shapes: knotwork, wolf heads, zigzags, angular rune-like marks.

VIEW: facing the viewer, tilted a little

FORMAT: ONE object only, centred, square, the shield filling about 65% of the picture, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no characters, no text, no frame.
```

## แก้ภาพ

- ค้อนหัวไม่ลง → `The hammer head must be at the BOTTOM and the handle must point straight UP — it is falling head-first.`
- ประตูเอียง/เห็นด้านข้าง → `Show the gate straight from the front, both posts the same height, the base in one straight line.`
- มีตัวละครโผล่ → `Remove every character — only the object.`
- พื้นหลังเป็นตาราง/สีขาว → `Make the background really transparent (alpha), not a checkerboard and not white.`
- ลายเส้นหนาแบบการ์ตูนแบน → `Make it a stylized 3D game look like the attached hero: rounded volume, soft toon shading, thin outlines.`
- มีตัวอักษร → `Remove all letters and readable runes; keep only knotwork and simple carved shapes.`

## พอได้ภาพแล้ว

- ตัด/เก็บเป็น assets/fx/wolf/<ชื่อ>.webp (ภาพพื้นใสจริงใช้ได้เลย ถ้าเป็นลายตารางใช้ tools/checker_key.py)
- เพิ่มในตาราง WP ของ wolf_fx.js (ขนาด + จุดยึด): mjolnir จุดยึด = หน้าค้อนล่าง, gate = กลางฐาน, mark/badge = กลาง
- `?wpic=0` = ภาพเก่า; เวลาโดนต้องเท่าเดิม (fxlab hits)
