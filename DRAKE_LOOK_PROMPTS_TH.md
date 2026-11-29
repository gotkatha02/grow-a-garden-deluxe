# Forgeborn Drake ลุคใหม่ 2.5D

เจ้าของ 2026-11-29 23:00 'มังกร drake' (ต่อจาก 'ขอพร้อมทำมังกรใหม่' — หมายถึงมังกรหลอม drake ไม่ใช่มังกรฟ้า) → 5 แบบ วาดเป็นลุค 2.5D เลย ทุกกล่องแนบ tools/ref/hero25_lineup2_ref.jpg (แบบ 5 แนบ drake_old_ref.jpg = assets/heroes/drake/sheet_hero.webp เป็นรูปที่ 2 ด้วย) · เปลี่ยนแค่ร่างคน (อัศวิน) ก่อน ร่างมังกร Magma / Mountain (ภาพ 8 ทิศ) ทำทีหลังให้เข้ากับแบบที่เลือก · ทุกแบบ: หัว เขา ตาเห็นตลอด ไม่มีหมวกปิดหน้า · ดาบใหญ่มือขวา (Forgeborn Blade) · ไม่มีปีก ไม่มีโล่ · ไม่มีหนวดมังกร (ไม่ให้เหมือนมังกรฟ้า) · ไม่มีสีเขียว · ท่า A ฟันดาบลาวาแตก · ท่า B ปักดาบหินผุด

ถ้าเลือกแล้ว: ภาพยืน 5 ทิศ 2.5D → `drake25` ใน tools/clip_prompts.py → assets_drake25.js ใช้เวลาเฟรมของ assets_drake.js (DRK = เวลาเฟรมของ assets.js, statichero timing=) → HUD face / select / portrait ใหม่ → ร่างมังกร 2 ร่างเจนใหม่ให้เข้ากัน

### 1. Etna Forge Knight (แนะนำ)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: a young DRAKE knight (male) — a dragon-kin warrior from the forge of Hephaestus under Mount Etna — about 3.5 heads tall like the grey cat ronin of the reference, a strong upright knight's body (broad shoulders, never round, never a giant). A real dragon face: a short strong snout, small fangs, fierce bright eyes, a pair of curved horns swept back, a short spiky mane, scales on the face, arms and legs, a long thick tail with a spade tip. Head, horns and eyes ALWAYS visible: no closed helmet, no hood, no mask (an open circlet or small horn guards are fine).

DESIGN: deep crimson scales with a warm cream belly and jaw, ember-orange mane, dark bronze horns. Burnished BRONZE plate on the chest, shoulders and shins with dark leather straps between the plates; thin glowing ember lines in the seams of the armour (soft, not bright); a short charcoal tabard to the knee with an orange anvil-and-flame emblem; dark leather gloves. Sword: a broad forged blade of dark steel with a bright orange heat line along the edge (not glowing), a bronze cross-guard shaped like two small dragon wings, a red wrapped grip. Proud and fiery, a forge knight.

RULES: he holds ONE big straight two-handed SWORD (a forged greatsword, about as tall as he is) in his RIGHT hand in every view; his left hand is empty or a fist. No shield, no hammer, no axe, no spear. No wings. Outfit no longer than the knee; a cape, if any, ends above the knees. Big clear colour blocks, few dangling things. The sword never glows in the standing poses. Must not look like the blue Eastern dragon monk (no whiskers, no fists-only fighter), the white wolf with the greataxe, the white lion, or the grey rhino. No green anywhere. No letters, no Greek letters. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose with the sword. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, sword in his right hand in all three. Right: two small action poses: (A) a heavy sword swing with glowing lava cracks bursting from the ground where the blade lands; (B) the sword planted point-down in the ground while sharp rock spikes erupt around him. No text, no logo, no watermark.
```

### 2. Hephaestus Smith-Warrior

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: a young DRAKE knight (male) — a dragon-kin warrior from the forge of Hephaestus under Mount Etna — about 3.5 heads tall like the grey cat ronin of the reference, a strong upright knight's body (broad shoulders, never round, never a giant). A real dragon face: a short strong snout, small fangs, fierce bright eyes, a pair of curved horns swept back, a short spiky mane, scales on the face, arms and legs, a long thick tail with a spade tip. Head, horns and eyes ALWAYS visible: no closed helmet, no hood, no mask (an open circlet or small horn guards are fine).

DESIGN: rust-red scales, short black mane, horns with gold rings. Bare scaly arms with thick bronze bracers, a sleeveless dark-brown leather smith's coat over a short chain-mail shirt, a heavy leather apron-skirt to the knee with riveted bronze plates, a tool belt with small tongs, soot smudges on the snout, iron-shod boots. Sword: a thick, slightly rough forged blade with hammer marks, a pommel shaped like a small hammer head. A grinning hard-working craftsman who fights.

RULES: he holds ONE big straight two-handed SWORD (a forged greatsword, about as tall as he is) in his RIGHT hand in every view; his left hand is empty or a fist. No shield, no hammer, no axe, no spear. No wings. Outfit no longer than the knee; a cape, if any, ends above the knees. Big clear colour blocks, few dangling things. The sword never glows in the standing poses. Must not look like the blue Eastern dragon monk (no whiskers, no fists-only fighter), the white wolf with the greataxe, the white lion, or the grey rhino. No green anywhere. No letters, no Greek letters. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose with the sword. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, sword in his right hand in all three. Right: two small action poses: (A) a heavy sword swing with glowing lava cracks bursting from the ground where the blade lands; (B) the sword planted point-down in the ground while sharp rock spikes erupt around him. No text, no logo, no watermark.
```

### 3. Mountain Warden (สาย B)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: a young DRAKE knight (male) — a dragon-kin warrior from the forge of Hephaestus under Mount Etna — about 3.5 heads tall like the grey cat ronin of the reference, a strong upright knight's body (broad shoulders, never round, never a giant). A real dragon face: a short strong snout, small fangs, fierce bright eyes, a pair of curved horns swept back, a short spiky mane, scales on the face, arms and legs, a long thick tail with a spade tip. Head, horns and eyes ALWAYS visible: no closed helmet, no hood, no mask (an open circlet or small horn guards are fine).

DESIGN: crimson scales with patches of dark basalt-grey stone plates growing on the shoulders, forearms and tail like armour, amber eyes, horns of grey stone. Basalt-grey and crimson armour, a short slate cape ending at the waist, a wide stone belt, rough rock pauldrons. Sword: a broad stone-grey blade carved with simple angular mountain marks, a gold hilt. Calm and immovable, a guardian of the mountain.

RULES: he holds ONE big straight two-handed SWORD (a forged greatsword, about as tall as he is) in his RIGHT hand in every view; his left hand is empty or a fist. No shield, no hammer, no axe, no spear. No wings. Outfit no longer than the knee; a cape, if any, ends above the knees. Big clear colour blocks, few dangling things. The sword never glows in the standing poses. Must not look like the blue Eastern dragon monk (no whiskers, no fists-only fighter), the white wolf with the greataxe, the white lion, or the grey rhino. No green anywhere. No letters, no Greek letters. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose with the sword. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, sword in his right hand in all three. Right: two small action poses: (A) a heavy sword swing with glowing lava cracks bursting from the ground where the blade lands; (B) the sword planted point-down in the ground while sharp rock spikes erupt around him. No text, no logo, no watermark.
```

### 4. Magma Paladin (สาย A)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters.

HERO: a young DRAKE knight (male) — a dragon-kin warrior from the forge of Hephaestus under Mount Etna — about 3.5 heads tall like the grey cat ronin of the reference, a strong upright knight's body (broad shoulders, never round, never a giant). A real dragon face: a short strong snout, small fangs, fierce bright eyes, a pair of curved horns swept back, a short spiky mane, scales on the face, arms and legs, a long thick tail with a spade tip. Head, horns and eyes ALWAYS visible: no closed helmet, no hood, no mask (an open circlet or small horn guards are fine).

DESIGN: bright red scales, flame-orange mane swept back like fire, black horns. OBSIDIAN-black plate armour with thin orange lava cracks painted along the edges (soft, not glowing), a short crimson half-cape on the left shoulder only, gold trim lines, black boots with red claws. Sword: a black obsidian blade with a molten orange core line down the middle (not glowing), gold cross-guard. Fierce and bold.

RULES: he holds ONE big straight two-handed SWORD (a forged greatsword, about as tall as he is) in his RIGHT hand in every view; his left hand is empty or a fist. No shield, no hammer, no axe, no spear. No wings. Outfit no longer than the knee; a cape, if any, ends above the knees. Big clear colour blocks, few dangling things. The sword never glows in the standing poses. Must not look like the blue Eastern dragon monk (no whiskers, no fists-only fighter), the white wolf with the greataxe, the white lion, or the grey rhino. No green anywhere. No letters, no Greek letters. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose with the sword. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, sword in his right hand in all three. Right: two small action poses: (A) a heavy sword swing with glowing lava cracks bursting from the ground where the blade lands; (B) the sword planted point-down in the ground while sharp rock spikes erupt around him. No text, no logo, no watermark.
```

### 5. Forgeborn Reborn (แบบเดิมทำใหม่)

```
STYLE: copy the look of the attached reference picture (hero25_lineup2_ref.jpg) exactly — soft toon-shaded 3D volume, one clear light from the upper left, a gentle rim light, thin clean hand-drawn outlines, bright warm colours, seen from slightly above like a top-down game camera. Not flat 2D, not realistic, not painterly. Copy only the rendering and the finish from the reference, not its characters. Picture 2 (drake_old_ref.jpg) = his current design.

HERO: a young DRAKE knight (male) — a dragon-kin warrior from the forge of Hephaestus under Mount Etna — about 3.5 heads tall like the grey cat ronin of the reference, a strong upright knight's body (broad shoulders, never round, never a giant). A real dragon face: a short strong snout, small fangs, fierce bright eyes, a pair of curved horns swept back, a short spiky mane, scales on the face, arms and legs, a long thick tail with a spade tip. Head, horns and eyes ALWAYS visible: no closed helmet, no hood, no mask (an open circlet or small horn guards are fine).

DESIGN: redraw the CURRENT Forgeborn Drake (picture 2 = his old 8-view sheet) in this 2.5D look and tidy it: red scales with a cream face and belly, flame-orange mane, curved red-and-white horns, white-silver plate armour with gold trim, a deep crimson cape SHORTENED to end above the knees with the gold flame emblem, a crimson front panel with the gold flame emblem, his broad white-silver sword with a gold cross-guard and a red gem. Use picture 2 only for his design and colours, not for its flat style.

RULES: he holds ONE big straight two-handed SWORD (a forged greatsword, about as tall as he is) in his RIGHT hand in every view; his left hand is empty or a fist. No shield, no hammer, no axe, no spear. No wings. Outfit no longer than the knee; a cape, if any, ends above the knees. Big clear colour blocks, few dangling things. The sword never glows in the standing poses. Must not look like the blue Eastern dragon monk (no whiskers, no fists-only fighter), the white wolf with the greataxe, the white lion, or the grey rhino. No green anywhere. No letters, no Greek letters. Original design, not from any existing game or film.

SHEET: one picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose with the sword. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, sword in his right hand in all three. Right: two small action poses: (A) a heavy sword swing with glowing lava cracks bursting from the ground where the blade lands; (B) the sword planted point-down in the ground while sharp rock spikes erupt around him. No text, no logo, no watermark.
```

### ผสม

```
Mix: copy the attached reference look (hero25_lineup2_ref.jpg). The same young drake knight, about 3.5 heads tall, strong, head / horns / eyes always visible, no closed helmet, one big two-handed sword in his RIGHT hand, no wings, no shield, no whiskers, no green, no letters. Take the head and colours of design [n] and the armour and sword of design [m]. One picture 1536×1024 on a plain light cream background. Left: a big lively full-body pose with the sword. Middle: a turnaround of the same hero standing — front, side facing RIGHT, back — all the same size, sword in his right hand in all three. Right: two small action poses: (A) a heavy sword swing with glowing lava cracks bursting from the ground where the blade lands; (B) the sword planted point-down in the ground while sharp rock spikes erupt around him. No text, no logo, no watermark.
```

### บรรทัดแก้

- มีหมวกปิดหน้า: `Remove the closed helmet: the dragon head, horns and eyes must be fully visible.`
- มีปีก: `Remove the wings; he has no wings.`
- ถือดาบมือซ้าย: `He holds the sword in his RIGHT hand in every view.`
- มีหนวดมังกร / เหมือนมังกรฟ้า: `No long whiskers; a short strong snout like a drake.`
- ตัวใหญ่หรืออ้วนเกินไป: `Make him about 3.5 heads tall like the grey cat ronin of the reference, strong but not bulky.`
- ผ้าคลุมยาวลากพื้น: `Shorten the cape so it ends above the knees.`
- อยากได้แบบหญิง: `Make the hero a drake knight GIRL, same outfit and sword.`

## ร่างมังกร 2.5D (2026-11-29)

รอบนี้ทำร่างมังกรของอัศวิน 2 ร่าง: Magma Drake (สาย A) กับ Mountain Drake (สาย B) ร่างละ 2 แบบ แต่ละกล่องมีภาพ 1 ชีต
- แนบ hero25_lineup2_ref.jpg ทุกกล่อง ถ้าเลือกแบบอัศวินแล้ว ให้แนบชีตอัศวินที่ได้เป็นภาพที่ 2 จะได้หน้ากับสีตรงกัน
- ถ้าอยากให้คล้ายร่างเดิม แนบ drake_old_magma_ref.jpg หรือ drake_old_mountain_ref.jpg (= assets/heroes/drake/sheet_magma / sheet_mountain) ด้วย
- ได้แบบที่ชอบแล้ว ใช้กล่อง V ในแชทเดิม (แนบชีตที่ได้) เพื่อให้ได้ภาพ 8 ทิศบนพื้นเขียว จากนั้นตัดด้วย `python3 -I tools/dir8cut.py pics <sheet> assets/heroes/drake/<magma|mountain>_ S=0,SE=1,E=2,NE=3,N=4,NW=5,W=6,SW=7` → zdDrawDragon ใช้ได้ทันที (ชื่อไฟล์เดิม)

### M1 Magma Drake — Etna Wings (แนะนำ, สาย A)
```
STYLE: match the attached picture of game heroes exactly: a 2.5D game look = a toon-shaded 3D model rendered to look hand-drawn, thin dark-brown outlines, 2-3 soft cel tones with a gentle rim light from the upper left, painted texture on scales and stone, bright and warm. Not flat 2D, not realistic, not painterly smoke. Camera slightly above, like a top-down RPG.

HERO: this is the dragon form of a dragon-kin knight from the forge of Hephaestus (Greek myth). If a second picture of the knight is attached, the dragon must clearly be HIM: the same horn shape, the same eye colour, the same face markings and the same main colours, and one piece of his armour stays fused onto the dragon (a pauldron or the chest plate with his emblem). He fights with a greatsword as a knight, but the dragon has NO sword.

DESIGN: Magma Drake. Deep crimson-red scales, dark basalt-brown plates along the back with small orange-hot seams painted in (painted colour, not glowing), cream-gold belly plates, bronze claws, bronze horn rings. Two medium bat-like wings folded half open, the wing skin orange fading to red, bronze wing claws. Long tail ending in a spade of dark basalt. A bronze chest plate with a round gold emblem (his knight emblem) hangs on his chest. Fierce narrowed yellow-orange eyes.

RULES: a heavy four-legged dragon, about twice as tall as the knight, chunky and powerful, readable at small size. Head, horns and both eyes always visible. Short strong snout, no long whiskers, no mane of hair (not an Eastern dragon). No rider, no saddle. Nothing glows: no fire, no smoke, no sparks, no light around the body (the game adds those). No green anywhere on the dragon. No letters or writing.

SHEET: one 1536x1024 picture on a plain cream background. Left: a big pose (three-quarter view facing the lower right, roaring, one front paw raised). Right: a turnaround of the same dragon standing calmly: front, side facing RIGHT, back. Same size and the same design in every figure.
```

### M2 Magma Drake — Obsidian Crawler (สาย A)
```
STYLE: match the attached picture of game heroes exactly: a 2.5D game look = a toon-shaded 3D model rendered to look hand-drawn, thin dark-brown outlines, 2-3 soft cel tones with a gentle rim light from the upper left, painted texture on scales and stone, bright and warm. Not flat 2D, not realistic, not painterly smoke. Camera slightly above, like a top-down RPG.

HERO: this is the dragon form of a dragon-kin knight from the forge of Hephaestus (Greek myth). If a second picture of the knight is attached, the dragon must clearly be HIM: the same horn shape, the same eye colour, the same face markings and the same main colours, and one piece of his armour stays fused onto the dragon (a pauldron or the chest plate with his emblem). He fights with a greatsword as a knight, but the dragon has NO sword.

DESIGN: Magma Drake without wings. Glossy black obsidian scales cracked into big plates, with deep orange-red rock showing in the cracks (painted colour, not glowing). Ridge of tall black obsidian crystal spikes down the spine, bronze rings on the horns and on the front ankles, his bronze knight pauldron fused on the left shoulder. Low, wide, prowling body like a big lizard, thick tail ending in a crystal club. Amber eyes.

RULES: a heavy four-legged dragon, about twice as tall as the knight, chunky and powerful, readable at small size. Head, horns and both eyes always visible. Short strong snout, no long whiskers, no mane of hair (not an Eastern dragon). No rider, no saddle. Nothing glows: no fire, no smoke, no sparks, no light around the body (the game adds those). No green anywhere on the dragon. No letters or writing.

SHEET: one 1536x1024 picture on a plain cream background. Left: a big pose (three-quarter view facing the lower right, roaring, one front paw raised). Right: a turnaround of the same dragon standing calmly: front, side facing RIGHT, back. Same size and the same design in every figure.
```

### T1 Mountain Drake — Basalt Titan (แนะนำ, สาย B)
```
STYLE: match the attached picture of game heroes exactly: a 2.5D game look = a toon-shaded 3D model rendered to look hand-drawn, thin dark-brown outlines, 2-3 soft cel tones with a gentle rim light from the upper left, painted texture on scales and stone, bright and warm. Not flat 2D, not realistic, not painterly smoke. Camera slightly above, like a top-down RPG.

HERO: this is the dragon form of a dragon-kin knight from the forge of Hephaestus (Greek myth). If a second picture of the knight is attached, the dragon must clearly be HIM: the same horn shape, the same eye colour, the same face markings and the same main colours, and one piece of his armour stays fused onto the dragon (a pauldron or the chest plate with his emblem). He fights with a greatsword as a knight, but the dragon has NO sword.

DESIGN: Mountain Drake. A slow armoured earth dragon with NO wings. Body of slate-purple stone scales, a back covered with big sandstone-tan rock plates like a mountain ridge, cream-tan claws and horn tips. Thick round legs like pillars with wide gold ankle bands carved with a Greek key pattern, a gold collar with a round gold emblem on the chest. Short heavy tail. Calm, stern golden eyes. Like a walking mountain, sturdy and wide.

RULES: a heavy four-legged dragon, about twice as tall as the knight, chunky and powerful, readable at small size. Head, horns and both eyes always visible. Short strong snout, no long whiskers, no mane of hair (not an Eastern dragon). No rider, no saddle. Nothing glows: no fire, no smoke, no sparks, no light around the body (the game adds those). No green anywhere on the dragon. No letters or writing.

SHEET: one 1536x1024 picture on a plain cream background. Left: a big pose (three-quarter view facing the lower right, roaring, one front paw raised). Right: a turnaround of the same dragon standing calmly: front, side facing RIGHT, back. Same size and the same design in every figure.
```

### T2 Mountain Drake — Marble Guardian (สาย B)
```
STYLE: match the attached picture of game heroes exactly: a 2.5D game look = a toon-shaded 3D model rendered to look hand-drawn, thin dark-brown outlines, 2-3 soft cel tones with a gentle rim light from the upper left, painted texture on scales and stone, bright and warm. Not flat 2D, not realistic, not painterly smoke. Camera slightly above, like a top-down RPG.

HERO: this is the dragon form of a dragon-kin knight from the forge of Hephaestus (Greek myth). If a second picture of the knight is attached, the dragon must clearly be HIM: the same horn shape, the same eye colour, the same face markings and the same main colours, and one piece of his armour stays fused onto the dragon (a pauldron or the chest plate with his emblem). He fights with a greatsword as a knight, but the dragon has NO sword.

DESIGN: Mountain Drake with NO wings, like a living temple guardian statue. White and warm-grey marble scales with fine grey veins, bronze plates on the shoulders and forehead, a broken Ionic column top grown into the back as a hump, short ivory horns with bronze caps, a bronze chest plate with his knight emblem. Stocky body, legs like temple columns, short tail. Steady amber eyes.

RULES: a heavy four-legged dragon, about twice as tall as the knight, chunky and powerful, readable at small size. Head, horns and both eyes always visible. Short strong snout, no long whiskers, no mane of hair (not an Eastern dragon). No rider, no saddle. Nothing glows: no fire, no smoke, no sparks, no light around the body (the game adds those). No green anywhere on the dragon. No letters or writing.

SHEET: one 1536x1024 picture on a plain cream background. Left: a big pose (three-quarter view facing the lower right, roaring, one front paw raised). Right: a turnaround of the same dragon standing calmly: front, side facing RIGHT, back. Same size and the same design in every figure.
```

### V ภาพ 8 ทิศ (หลังเลือกแบบแล้ว ใช้ได้ทั้ง 2 ร่าง)
```
STYLE: match the attached picture of game heroes exactly: a 2.5D game look = a toon-shaded 3D model rendered to look hand-drawn, thin dark-brown outlines, 2-3 soft cel tones with a gentle rim light from the upper left, painted texture on scales and stone, bright and warm. Not flat 2D, not realistic, not painterly smoke. Camera slightly above, like a top-down RPG.

8 VIEWS: one 1536x1024 picture on a plain flat green background (#00FF00), no shadow on the ground. The SAME dragon as in the attached design sheet, standing calmly, drawn 8 times at exactly the same size, all with feet on the same baseline, with clear space between them. Top row from left to right: 1 front (facing the viewer), 2 front three-quarter facing the lower right, 3 side facing right, 4 back three-quarter facing the upper right. Bottom row from left to right: 5 back (facing away), 6 back three-quarter facing the upper left, 7 side facing left, 8 front three-quarter facing the lower left. Every view shows the whole body, head to tail tip. No green on the dragon.

RULES: a heavy four-legged dragon, about twice as tall as the knight, chunky and powerful, readable at small size. Head, horns and both eyes always visible. Short strong snout, no long whiskers, no mane of hair (not an Eastern dragon). No rider, no saddle. Nothing glows: no fire, no smoke, no sparks, no light around the body (the game adds those). No green anywhere on the dragon. No letters or writing.
```

### บรรทัดแก้
```
Keep everything the same, but remove all glow, fire and smoke around the dragon.
Keep everything the same, but make the dragon bigger and heavier, twice the height of the knight.
Keep everything the same, but replace any green on the dragon with bronze.
Keep everything the same, but put his knight emblem plate on the chest so it is clearly the same hero.
```
