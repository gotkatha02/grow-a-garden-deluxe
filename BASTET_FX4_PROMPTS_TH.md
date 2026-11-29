# บาสเตต (ธิดาแห่งรา 2.5D) — พรอมต์ภาพเอฟเฟกต์สกิล + ตัวซัมม่อน

เจ้าของสั่ง 2026-11-29: "ขอพร้อมทำเอฟเฟคสกิล บาสเตท รวมถึงตัวซัมม่อนด้วย" — ตอนนี้เอฟเฟกต์ของเธอเป็น SVG ทั้งหมด (bastet_art.js, v3 2026-11-23) ส่วนตัวผู้รับใช้ (BaMinion) เป็นภาพ SVG นิ่งที่โค้ดโยก ไม่มีท่าเดิน/ตี — ชุดนี้เปลี่ยนเป็นภาพวาดลุค 2.5D เดียวกับตัวละครใหม่ของเธอ

## วิธีส่ง
- แชต ChatGPT ใหม่ 1 แชต แนบ **ภาพยืน 2.5D มุมเฉียงหน้า (SE) ของบาสเตต** ทุกกล่อง (เป็นตัวอย่างลุค)
- วางทีละกล่อง ได้รูปแล้วค่อยวางกล่องต่อไป · ทุกกล่องครบในตัว (สไตล์ + กล้อง + พื้นหลังอยู่ในกล่อง)
- ตัวซัมม่อน = แผ่นสไปรต์ 5 แถวบนพื้นเขียว (แบบมอนสเตอร์ 2.5D) · เอฟเฟกต์ = ภาพเดี่ยวพื้นใส
- ตาชั่งมาอัตไม่ต้องเจน — ใช้ภาพของอนูบิส (assets/fx/anubis/an_sc_*) ได้เลย

## ตัวซัมม่อน (แผ่นสไปรต์ 5 แถว: ยืน 4 · เดิน 4 · ตี 5 · โดน 2 · สลายเป็นทราย 5)
แถว 5 เล่นย้อนกลับเป็นท่าโผล่จากพื้นได้ด้วย

### S1 มัมมี่รับใช้ — Raise Mummy (bbMummy + Bandage Lash)
```
Make ONE sprite sheet of a summoned servant for my 2.5D fantasy MMORPG (Ragnarok 3 style).

THE CREATURE: a small servant MUMMY raised by the cat priestess: a chibi humanoid fully wrapped in cream-beige linen bandages with loose ends fluttering, slightly hunched, long arms, two glowing turquoise eyes in a dark gap between the bandages, a small gold collar with one turquoise bead. Cute but creepy, about the height of the hero.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

CAMERA: the same game camera as the hero — about 30 degrees from above, three-quarter view. The creature is facing DOWN-RIGHT (south-east) in every frame.

SHEET: ONE 1536×1024 image, 5 rows. The SAME creature in every frame — identical design, colours and size, never redesigned between frames. Every frame in its own equal-size cell with empty space around it; feet (or lowest point) on the same baseline within a row; nothing cropped, nothing overlapping another frame.
Row 1 — IDLE, 4 frames: calm breathing — neutral, body rises slightly, neutral, body sinks slightly with one small detail moving.
Row 2 — WALK, 4 frames: a slow shambling walk with arms half raised, alternating legs, one loose bandage swinging
Row 3 — ATTACK, 5 frames: a two-armed overhead bandage-fist slam downward — 1) ready, 2) wind-up, 3) strike at full reach toward down-right, 4) follow-through, 5) back to ready.
Row 4 — HURT, 2 frames: 1) hit from the front, head and body jerk back, 2) recoiling, about to recover.
Row 5 — VANISH, 5 frames: 1) starts crumbling, 2) the bandages loosen and slip down, 3) the body collapses into sand, 4) a heap of sand with bandages, 5) a small low heap of sand and two bandage strips. Frame 5 = only a small low heap left on the ground. (The game also plays this row backwards when the servant rises out of the ground, so frame 1 must be the normal standing pose.)

Background: SOLID FLAT PURE GREEN (#00FF00) — no gradient, no ground, no cast shadow. NEVER use green on the creature: anything that would be green is drawn turquoise, sky blue or gold instead. No text, no labels, no numbers, no borders, no motion lines, no dust clouds, no magic effects floating around it (small glows ON the body, like glowing eyes, are fine).
```

### S2 มัมมี่นักรบ — Army of the Duat (กองทัพ 10 ตัว) · ตอนจบอัลติ B
```
Make ONE sprite sheet of a summoned servant for my 2.5D fantasy MMORPG (Ragnarok 3 style).

THE CREATURE: a MUMMY WARRIOR of the Duat army: a chibi humanoid wrapped in cream linen bandages, a dented bronze cap helmet, a small round bronze shield on the left arm and a curved bronze khopesh sword in the right hand, glowing turquoise eyes, a short dark-blue kilt. A bit sturdier than a plain mummy, about the height of the hero.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

CAMERA: the same game camera as the hero — about 30 degrees from above, three-quarter view. The creature is facing DOWN-RIGHT (south-east) in every frame.

SHEET: ONE 1536×1024 image, 5 rows. The SAME creature in every frame — identical design, colours and size, never redesigned between frames. Every frame in its own equal-size cell with empty space around it; feet (or lowest point) on the same baseline within a row; nothing cropped, nothing overlapping another frame.
Row 1 — IDLE, 4 frames: calm breathing — neutral, body rises slightly, neutral, body sinks slightly with one small detail moving.
Row 2 — WALK, 4 frames: a steady marching walk, shield in front, alternating legs
Row 3 — ATTACK, 5 frames: a fast diagonal khopesh slash from the upper right down to the lower left, shield held close — 1) ready, 2) wind-up, 3) strike at full reach toward down-right, 4) follow-through, 5) back to ready.
Row 4 — HURT, 2 frames: 1) hit from the front, head and body jerk back, 2) recoiling, about to recover.
Row 5 — VANISH, 5 frames: 1) staggers, 2) drops the khopesh, 3) collapses into sand, 4) sand heap with the shield and helmet on it, 5) a small low heap of sand with the bronze helmet on top. Frame 5 = only a small low heap left on the ground. (The game also plays this row backwards when the servant rises out of the ground, so frame 1 must be the normal standing pose.)

Background: SOLID FLAT PURE GREEN (#00FF00) — no gradient, no ground, no cast shadow. NEVER use green on the creature: anything that would be green is drawn turquoise, sky blue or gold instead. No text, no labels, no numbers, no borders, no motion lines, no dust clouds, no magic effects floating around it (small glows ON the body, like glowing eyes, are fine).
```

### S3 ฟาโรห์มัมมี่ — Mummy Lord (bcLord, C)
```
Make ONE sprite sheet of a summoned servant for my 2.5D fantasy MMORPG (Ragnarok 3 style).

THE CREATURE: a MUMMY LORD, a pharaoh mummy: a tall chibi humanoid (about 1.5 times the hero) wrapped in linen, wearing a shining gold death mask with lapis-blue stripes and a blue-and-gold striped nemes headcloth, a gold broad collar, crook and flail crossed over the chest, glowing gold eyes behind the mask, a torn royal blue cape. Majestic and frightening.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

CAMERA: the same game camera as the hero — about 30 degrees from above, three-quarter view. The creature is facing DOWN-RIGHT (south-east) in every frame.

SHEET: ONE 1536×1024 image, 5 rows. The SAME creature in every frame — identical design, colours and size, never redesigned between frames. Every frame in its own equal-size cell with empty space around it; feet (or lowest point) on the same baseline within a row; nothing cropped, nothing overlapping another frame.
Row 1 — IDLE, 4 frames: calm breathing — neutral, body rises slightly, neutral, body sinks slightly with one small detail moving.
Row 2 — WALK, 4 frames: a slow royal gliding walk, cape swaying, crook and flail held crossed
Row 3 — ATTACK, 5 frames: raises the crook and flail together and slams them down in front — 1) ready, 2) wind-up, 3) strike at full reach toward down-right, 4) follow-through, 5) back to ready.
Row 4 — HURT, 2 frames: 1) hit from the front, head and body jerk back, 2) recoiling, about to recover.
Row 5 — VANISH, 5 frames: 1) the mask cracks, 2) bends forward, 3) collapses into golden sand, 4) sand heap with the gold mask, 5) a small low heap of sand with the gold mask lying on it. Frame 5 = only a small low heap left on the ground. (The game also plays this row backwards when the servant rises out of the ground, so frame 1 must be the normal standing pose.)

Background: SOLID FLAT PURE GREEN (#00FF00) — no gradient, no ground, no cast shadow. NEVER use green on the creature: anything that would be green is drawn turquoise, sky blue or gold instead. No text, no labels, no numbers, no borders, no motion lines, no dust clouds, no magic effects floating around it (small glows ON the body, like glowing eyes, are fine).
```

### S4 เงาอนูบิส — Anubis Shade (bbAnubis + Pack)
```
Make ONE sprite sheet of a summoned servant for my 2.5D fantasy MMORPG (Ragnarok 3 style).

THE CREATURE: the ANUBIS SHADE: a sleek four-legged black jackal spirit (a real animal on four legs, not a humanoid), smoky black body that fades into wisps of dark smoke at the tail and paws, a gold collar with a turquoise gem, tall pointed ears, glowing turquoise eyes. Graceful and fast, about knee to waist height of the hero.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

CAMERA: the same game camera as the hero — about 30 degrees from above, three-quarter view. The creature is facing DOWN-RIGHT (south-east) in every frame.

SHEET: ONE 1536×1024 image, 5 rows. The SAME creature in every frame — identical design, colours and size, never redesigned between frames. Every frame in its own equal-size cell with empty space around it; feet (or lowest point) on the same baseline within a row; nothing cropped, nothing overlapping another frame.
Row 1 — IDLE, 4 frames: calm breathing — neutral, body rises slightly, neutral, body sinks slightly with one small detail moving.
Row 2 — WALK, 4 frames: a quick loping trot on four legs, smoke trailing from the paws
Row 3 — ATTACK, 5 frames: a leaping bite forward, jaws wide open — 1) ready, 2) wind-up, 3) strike at full reach toward down-right, 4) follow-through, 5) back to ready.
Row 4 — HURT, 2 frames: 1) hit from the front, head and body jerk back, 2) recoiling, about to recover.
Row 5 — VANISH, 5 frames: 1) the smoke flares, 2) the body thins into smoke, 3) mostly smoke with the collar falling, 4) a small swirl of smoke over the gold collar on the ground, 5) only the gold collar lying on the ground. Frame 5 = only a small low heap left on the ground. (The game also plays this row backwards when the servant rises out of the ground, so frame 1 must be the normal standing pose.)

Background: SOLID FLAT PURE GREEN (#00FF00) — no gradient, no ground, no cast shadow. NEVER use green on the creature: anything that would be green is drawn turquoise, sky blue or gold instead. No text, no labels, no numbers, no borders, no motion lines, no dust clouds, no magic effects floating around it (small glows ON the body, like glowing eyes, are fine).
```

### S5 สคารับทอง — Scarab Swarm (bbScarab, 6 ตัว)
```
Make ONE sprite sheet of a summoned servant for my 2.5D fantasy MMORPG (Ragnarok 3 style).

THE CREATURE: a GOLDEN SCARAB: a shiny gold sacred beetle the size of a cat, rounded gold shell with a turquoise stripe down the middle, small turquoise wings that come out from under the shell, six short legs, two tiny glowing eyes. It FLIES low above the ground in every frame.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

CAMERA: the same game camera as the hero — about 30 degrees from above, three-quarter view. The creature is facing DOWN-RIGHT (south-east) in every frame, flying about half its height above the frame's bottom line.

SHEET: ONE 1536×1024 image, 5 rows. The SAME creature in every frame — identical design, colours and size, never redesigned between frames. Every frame in its own equal-size cell with empty space around it; feet (or lowest point) on the same baseline within a row; nothing cropped, nothing overlapping another frame.
Row 1 — IDLE, 4 frames: calm breathing — neutral, body rises slightly, neutral, body sinks slightly with one small detail moving.
Row 2 — WALK, 4 frames: flying forward, the turquoise wings beating (up, middle, down, middle), legs tucked
Row 3 — ATTACK, 5 frames: a fast diving ram with the horned head forward — 1) ready, 2) wind-up, 3) strike at full reach toward down-right, 4) follow-through, 5) back to ready.
Row 4 — HURT, 2 frames: 1) hit from the front, head and body jerk back, 2) recoiling, about to recover.
Row 5 — VANISH, 5 frames: 1) wings stop, 2) drops down, 3) lands on its back, 4) the gold shell cracks, 5) only small gold shell pieces on the ground. Frame 5 = only a small low heap left on the ground. (The game also plays this row backwards when the servant rises out of the ground, so frame 1 must be the normal standing pose.)

Background: SOLID FLAT PURE GREEN (#00FF00) — no gradient, no ground, no cast shadow. NEVER use green on the creature: anything that would be green is drawn turquoise, sky blue or gold instead. No text, no labels, no numbers, no borders, no motion lines, no dust clouds, no magic effects floating around it (small glows ON the body, like glowing eyes, are fine).
```

## ภาพเอฟเฟกต์ (ภาพเดี่ยวพื้นใส)

### P1 แมวดำแห่งลางร้าย (กระโจน) — Black Cat Omen (ทุกจังหวะที่ 4) · Cat's Grace (แทนชิ้น SVG `catL`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: a sleek BLACK CAT of ill omen pouncing forward, front paws reaching out with claws, a thin gold collar with a small turquoise gem, glowing gold eyes, violet shadow wisps trailing from its tail. A real cat on four legs, mid-leap.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: side view, the cat leaping toward the RIGHT.

FORMAT: ONE object only, centred, the cat filling about half the picture width, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P2 แมวดำนั่ง (ตัวล่อ) — Shadow Cat (เงาแมวล่อศัตรู) (แทนชิ้น SVG `catS`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: a BLACK CAT sitting upright and calm like an Egyptian cat statue, tail curled around its paws, thin gold collar with a turquoise gem, glowing gold eyes, a faint violet shadow haze around its edges.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: front three-quarter view facing the lower right, seen from about 30 degrees above, flat bottom.

FORMAT: ONE object only, centred, the cat filling about half the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P3 เสาโอเบลิสก์ — Temple Obelisk (แทนชิ้น SVG `obelisk`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: a sandstone OBELISK: a tall four-sided pillar of warm sandstone with a shining gold pyramid cap, simple carved bands of eye, ankh and zigzag symbols (no writing), small cracks and chips, a square stone base. Standing straight up.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: seen from about 30 degrees above in three-quarter view, the base flat at the bottom.

FORMAT: ONE object only, centred, tall, filling about 70% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P4 ดวงตาฟาโรห์บนฟ้า — Curse of the Pharaoh (อัลติ A) (แทนชิ้น SVG `eye`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: the giant EYE OF THE PHARAOH (wedjat eye) floating in the sky: a huge stylized Egyptian eye with a lapis-blue painted outline and the classic curl and tear mark below, a glowing violet iris, gold lid edges, faint violet curse smoke around it. Wide open and menacing.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: seen straight from the front, as if hanging in the sky above the battlefield.

FORMAT: ONE object only, centred, about 70% of the picture width, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P5 งูเห่ายักษ์อาเปป — Mark of Apep → Apep Awakens (แทนชิ้น SVG `apepBig`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: APEP the chaos serpent rising out of the ground: a giant black-violet cobra bursting upward, hood spread wide with violet zigzag markings, mouth wide open with two long fangs, glowing violet eyes, scales with a violet sheen. Only the front part of the body rises from a cracked dark hole; the rest is under the ground.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: front three-quarter view facing the lower right, seen from about 30 degrees above, the hole flat at the bottom.

FORMAT: ONE object only, centred, the cobra filling about 75% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P6 ดวงอาทิตย์แดงของเซคเมท — Sekhmet's Plague Sun (C) (แทนชิ้น SVG `sunR`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: SEKHMET'S PLAGUE SUN: a burning red-orange sun ball with the fierce roaring face of a lioness goddess in its middle (mane made of flames), cracked molten surface, a ring of short flame rays. Falling, so the flames stream upward behind it.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: seen from the front, slightly from above.

FORMAT: ONE object only, centred, about 60% of the picture width, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P7 วิญญาณเทพีบาสเตตยักษ์ — Avatar of Bastet (C) (แทนชิ้น SVG `bastet`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: the giant golden SPIRIT OF THE GODDESS BASTET: the head and shoulders of a serene, majestic cat goddess made of glowing golden light, tall cat ears, almond eyes with black kohl lines, a gold broad collar, a gold sun disc with a small rearing cobra above her head; slightly see-through at the bottom edge where she fades into golden mist.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: front view, she would float behind the hero.

FORMAT: ONE object only, centred, about 70% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P8 ประตูสุสานดูอัต — Army of the Duat (อัลติ B) · Duat Gate (แทนชิ้น SVG `gate`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: the GATE OF THE DUAT, an Egyptian temple pylon gateway: two tall sandstone towers with sloping sides and a lintel on top with a gold winged sun disc, the doorway between them filled with a glowing turquoise portal of the underworld, small cracks, a stone step at the bottom.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: front three-quarter view, seen from about 30 degrees above, the base flat at the bottom.

FORMAT: ONE object only, centred, about 75% of the picture width, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P9 คทาและแส้ของโอซิริส — Judgment of Osiris (C) (แทนชิ้น SVG `osiris`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: the regalia of OSIRIS floating: a gold-and-lapis crook and a gold flail crossed in an X under the white atef crown (tall white crown with two curled gold feathers at its sides), soft green-gold holy light around them. No person, only the objects.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: seen from the front.

FORMAT: ONE object only, centred, about 60% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P10 อัมมิตผู้กลืนวิญญาณ (อ้าปาก) — ตอนจบ Army of the Duat (+Ammit) (แทนชิ้น SVG `ammit`)
```
Make ONE skill-effect picture for my 2.5D fantasy MMORPG (Ragnarok 3 style). The hero who casts it is attached (Bastet, a white cat priestess with a gold sun disc).

THE PICTURE: AMMIT the devourer of the dead leaping up out of the ground: crocodile head with the jaws OPEN wide, a lion's mane and front legs, a hippo-like body; sand-brown crocodile scales, a golden mane, glowing turquoise eyes, a gold collar. Only the front half bursts out of a cracked sandy hole.

LOOK: render it like my attached 2.5D hero picture (Bastet, a white cat priestess with a gold sun disc) — a stylized 3D game look painted by hand: solid rounded 3D volume, soft toon shading in 2–3 tones that follows the forms, one warm key light from the upper left, a soft cool rim light on the shadow side, thin clean dark-brown outlines, matte painted textures (linen, gold, stone, fur). Not a flat 2D cartoon, no thick outlines, not photorealistic, not glossy plastic, not pixel art. Egyptian myth, bright and warm, cute-but-dangerous. No hieroglyph writing and no letters anywhere — only simple shapes (eyes, ankhs, scarabs, zigzags, sun discs).

VIEW: front three-quarter view facing the lower right, seen from about 30 degrees above, the hole flat at the bottom.

FORMAT: ONE object only, centred, filling about 70% of the picture height, with wide empty space on every side so nothing touches the edge. TRANSPARENT PNG background (real transparency, not a drawn checkerboard, not white). No ground, no cast shadow, no scenery, no other characters, no text, no frame.
```

### P10b อัมมิต หุบปาก (brush-edit ในแชตเดิม)
```
Brush-edit (select ONLY the jaws of Ammit in the last picture): close the crocodile jaws firmly shut with the teeth showing along the edge, as if it has just bitten. Keep everything else exactly the same — same head position, mane, colours and size.
```

## แก้ภาพที่ได้
- พื้นหลังไม่ใส / เป็นตาราง → `Redo with a real transparent background, no checkerboard.`
- มีตัวหนังสือ / อักษรอียิปต์ → `Remove all writing and hieroglyphs, keep only simple shapes.`
- ตัวซัมม่อนมีสีเขียว → `Recolour every green part turquoise or gold, the background stays pure green.`
- แถวไม่ครบ → `Redo with exactly 5 rows: 4 idle, 4 walk, 5 attack, 2 hurt, 5 vanish frames, each frame in its own cell.`
- ตัวซัมม่อนเปลี่ยนหน้าตาระหว่างเฟรม → `Keep the creature identical in every frame, only the pose changes.`

## ใส่เข้าเกม (ตอนภาพมา)
- ตัวซัมม่อน: ตัดด้วย `tools/monsheet2.py <sheet> assets/fx/bastet/sm_<kind>.webp W` (kind = mummy warrior lord jackal scarab) → BaMinion วาดเฟรมจากแผ่นแทน SVG (idle ตอนยืน, walk ตอนเดิน, attack ตรงจังหวะดาเมจ, hurt ตอนรับดาเมจแทน, vanish ตอนหมดเวลา / ย้อนตอนเกิด) · สวิตช์ `?bapic=0` = SVG เดิม
- เอฟเฟกต์: ตัดด้วย `tools/glow_cut.py` หรือ trim ธรรมดาถ้าใสจริง → `assets/fx/bastet/bx_<svg>.webp` → ผูกผ่าน `window.KPIC[<svg name>]` (cat_vfx.js art(), เหมือนจากัว) ใน bastet_vfx.js — box = ตำแหน่งกล่อง SVG ในภาพ วัดตอนตัด
- เวลาโดน/ดาเมจต้องเท่าเดิม (fxlab hits FXSEED=7 + sure hits เทียบ ?bapic=0)

## สร้างแล้ว (2026-11-29 · โฟลเดอร์ไดรฟ์ 'Basted effect' 25 ไฟล์)

### ตัวซัมม่อน → `assets/fx/bastet/sm_<kind>.webp` (ตัดด้วย `tools/summonsheet.py` ตัวใหม่)
| ไฟล์ในไดรฟ์ | ตัว | ไฟล์ในเกม | ความสูงในเกม |
|---|---|---|---|
| 1795924198917.jpg | S1 มัมมี่รับใช้ (bbMummy) | sm_mummy.webp | 48 |
| 1795924203974.jpg | S2 มัมมี่นักรบ (bbArmy) | sm_warrior.webp | 54 |
| 1795924210907.jpg | S3 ฟาโรห์มัมมี่ (bcLord) | sm_lord.webp | 78 |
| 1795924225807.jpg | S4 เงาอนูบิส (bbAnubis) | sm_jackal.webp | 32 |
| 1795924229844.jpg | S5 สคารับทอง (bbScarab) | sm_scarab.webp | 15 (ลอยสูง 26) |

- ไม่ใช้ monsheet2: โหมด W ตัดปลายผ้าพันแผลที่ไม่มีเส้นขอบ และแถวที่ชนกันทำให้ดาบ/แส้ของฟาโรห์หลุดไปแถว "โดน" → summonsheet.py ใช้ตัวคีย์เขียวแบบเดียวกัน แต่แยกเฟรมตามชิ้นที่ติดกัน (เฟรมที่ชนกันถูกผ่าตรงเส้นที่ว่างที่สุด, เช็กจำนวนเฟรม 4/4/5/2/5)
- สคารับ: อัญมณีบนหัวมาเป็นสีเขียวอ่อน → `turq=1` เปลี่ยนเป็นเทอร์ควอยซ์ก่อนคีย์ (ไม่งั้นกลายเป็นสีเทา)
- ในเกม (bastet_vfx.js ส่วน 6): โผล่ = แถวสลายเล่นย้อน 0.4 วิ · ง้างเมื่อศัตรูอยู่ในระยะและคูลดาวน์ < 0.16 วิ · ท่าตี/ตามแรง/กลับ 0.3 วิ นับจาก atk() (เฟรมฟาด = จังหวะดาเมจเดิม) · โดน 0.3 วิ ตอนรับดาเมจแทน · เดินตามระยะที่เดินจริง · ยืน · หมดเวลา = เล่นแถวสลายแล้วจาง (ฝุ่นทราย/ผ้า/ควันเท่าเดิม) · `?bapic=0` = SVG เดิม

### ภาพเอฟเฟกต์ → `assets/fx/bastet/bx_<ชิ้น>.webp` (ตัดด้วย `tools/paper_cut.py` ตัวใหม่) ผูกผ่าน `window.KPIC`
| ไฟล์ในไดรฟ์ | พื้นหลัง | ชิ้น SVG | ไฟล์ในเกม |
|---|---|---|---|
| 1795924235986.jpg | ขาว | catL แมวดำกระโจน (Black Cat Omen · Cat's Grace) | bx_catL.webp |
| 1795924240103.jpg | ขาว | catS แมวดำนั่ง (Shadow Cat) | bx_catS.webp |
| 1795924242950.jpg | ขาว | obelisk เสาโอเบลิสก์ | bx_obelisk.webp |
| 1795924250633.jpg | ขาว | eye ดวงตาฟาโรห์ | bx_eye.webp |
| 1795924255089.jpg | ขาว | apepBig งูอาเปป | bx_apepBig.webp |
| 1795924257641.jpg | ขาว | sunR ดวงอาทิตย์เซคเมท | bx_sunR.webp |
| file_00000000c1848207a63b950a7e9de277.png | ใสจริง | bastet วิญญาณเทพีบาสเตต | bx_bastet.webp |
| file_0000000037bc8207bcf05c098417ec15.png | ใสจริง | gate ประตูดูอัต | bx_gate.webp |
| file_00000000707c8211af56217eb6fc9928.png | ใสจริง | osiris คทา+แส้+มงกุฎ | bx_osiris.webp |
| file_00000000ca348207a7c8f8eacaff2052.png | ใสจริง | ammit อัมมิต **อ้าปาก** | bx_ammit.webp |
| file_00000000360c8211a88a4797b88e11a8.png | ดำ | อัมมิต **หุบปาก** (brush edit) | bx_ammitC.webp |

- พื้นขาว/ดำ: ทำโปร่งใสแบบ color-to-alpha เฉพาะส่วนนอกตัว (ควัน เปลวไฟ ไอ) ส่วนตัวที่มีเส้นขอบ/สีทึบคงทึบ 100% → เล็บสีครีม ตาขาว หินทรายไม่หาย · ตาฟาโรห์ใช้ `softhue=250,335 pockets=0 solid=.45` (ควันม่วงรอบม่านตาม่วง) · ดวงอาทิตย์ `solid=.5` · อัมมิตหุบปากใช้กรอบตัดเดียวกับตัวอ้าปาก
- กล่อง (box) วัดให้ "ตัว" ในภาพทับ "ตัว" ของ SVG เดิม: ขนาด/จุดยึด/การหมุน/กลับด้าน/เวลาเหมือนเดิมทุกอย่าง
- อัมมิต: โผล่มาอ้าปาก แล้วเปลี่ยนเป็นภาพหุบปากตรงจังหวะงับ (t ≥ 0.13 วิ เหมือน SVG)
- ปรับเฉพาะภาพ (ไม่แตะเกมเพลย์): ดวงอาทิตย์ภาพวาดไม่หมุน · วิญญาณบาสเตตลดแสงบวก ×0.3 · แสงประตูดูอัต ×0.35 · ประกายตาฟาโรห์ย้ายมาที่ม่านตาในภาพ · แมวเงาไม่มีแสงตาเพิ่ม · Cat's Grace ใช้เงาทองจากภาพแมว · แฟลร์ตอนอัมมิตโผล่เล็กลง (ไม่ให้แสงกลบภาพ)
- `?bapic=0` = ชิ้น SVG + ตัวซัมม่อน SVG เดิม

### แผ่นท่า 2.5D 9 ไฟล์ (PNG ในโฟลเดอร์เดียวกัน)
- ทั้ง 9 ไฟล์ = แผ่นเดิมที่ใส่ไปแล้ว 2026-11-27 (ต่างจาก poses25/*.webp แค่ ~1/255 = บีบอัดไฟล์) → ไม่ได้เปลี่ยนอะไร
- ยังไม่มีแผ่น ⑤ ท่าชูฟ้า (อัลติ baPharaoh bcSekhmet bcAvatar) → อัลติยังใช้แถวคลิปชูหนังสือเหมือนเดิม

### ตรวจแล้ว / ยังไม่ได้ตรวจ
- ตรวจในเกม (ห้องเทส, เคเมท): ภาพ/แผ่นโหลดครบ, ซัมม่อน 5 ตัวโผล่-ยืน-ง้าง-ตี-สลายถูก, กองทัพ+ประตู+อัมมิตอ้า→หุบ, อาเปป, โอซิริส, ตาฟาโรห์, ดวงอาทิตย์, โอเบลิสก์, วิญญาณบาสเตต, แมวดำกระโจน, แมวเงา · ใช้ทุกสกิลไม่มี error · `?bapic=0` ใช้ SVG เดิมได้
- ยังไม่ได้รัน: tools/fxlab.py hits / sure hits (ต้องใช้ playwright) — ไม่ได้แตะโค้ดเกมเพลย์ (แก้แค่การวาด) เวลาดาเมจจึงเท่าเดิม
