# effects/ — เอฟเฟกต์สกิลจากแชทที่ทำเอฟเฟกต์

อัปโหลด 2026-12-19 · หน้ารายการ: https://gotkatha02.github.io/grow-a-garden-deluxe/effects/

ทั้งหมด **36 ชุด** (35 ฮีโร่ + ท่ารวมพลังขบวนการ) · **156 หน้าเอฟเฟกต์** · คิทต้นฉบับคำต่อคำ **17 ตัว**

## ไฟล์ในแต่ละโฟลเดอร์

- `effects/<id>/basic.html` `skill.html` `ult.html` `talent.html` — เปิดเดี่ยวได้ เล่นท่านั้นวนเอง มีแผงปรับแต่ง (⚙) และปุ่มท่าอื่นครบ กดปุ่มท่าใดก็ได้เพื่อหยุดการเล่นวน
- `effects/<id>/hero.js` — ทุกอย่างที่หน้าต้องใช้: เอนจินเอฟเฟกต์ + โค้ดตัวละคร + รูปสไปรต์ (ฝังในไฟล์) หน้าท่าทั้ง 4 ใช้ไฟล์นี้ร่วมกันด้วย path แบบ relative
- `effects/<id>/KIT.md` — prompt/คิทที่เจ้าของส่งในแชทเอฟเฟกต์ **คัดลอกคำต่อคำ** (มีครบเฉพาะตัวที่ส่งเป็นไฟล์แนบ)
- `effects/<id>/KIT_FROM_EFFECT.md` — ใช้แทนเมื่อ **ไม่มีต้นฉบับ** ชื่อท่าตรงตามหน้าเอฟเฟกต์ ส่วนคำอธิบายอ่านจากโค้ด **ไม่ใช่คิทต้นฉบับ**
- `owl_witch/` มี `hurt.html` `death.html` `buff.html` เพิ่ม (ท่าเจ็บ ท่าตาย ท่าบัฟ จากคลิปวิดีโอ)
- `squad_finisher/` ใช้ `lamps.html` (จุดตะเกียงทีละดวง) `finisher.html` (Sequence A · Squad Finisher) `mecha.html` (Sequence B · Five-Color Combine หุ่นยนต์รวมร่าง)

## ตาราง

| ฮีโร่ | id | ไฟล์ | เวอร์ชัน | ขาด / ไม่แน่ใจ |
|---|---|---|---|---|
| แดง ด้วงกว่าง | `red` | basic.html, skill.html, ult.html, talent.html, hurt.html, death.html, buff.html, hero.js, KIT.md | 2026-12-19 · ผ่านเช็กรอบสุดท้าย | - |
| น้ำเงิน ด้วงคีม | `blue` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | - |
| เขียว ตั๊กแตน | `green` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | - |
| เหลือง หิ่งห้อย | `yellow` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| ท่ารวมพลัง / หุ่นยนต์ขบวนการ | `squad_finisher` | lamps.html, finisher.html, mecha.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สีชมพูไม่มีหน้าเอฟเฟกต์แยก (อยู่ในท่ารวมพลังเท่านั้น) |
| แม่มดนกฮูก | `owl_witch` | basic.html, skill.html, ult.html, talent.html, hurt.html, death.html, buff.html, hero.js, KIT.md | 2026-12-19 · ล่าสุด มีท่าจากคลิปวิดีโอ (เจ้าของยังไม่ได้ยืนยันเวอร์ชันนี้) | สาย "สายแผล" เดาจากกลไกในโค้ด |
| หมีเบส | `bear_bass` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายส่งไม้" เดาจากกลไกในโค้ด |
| แมงป่อง | `scorpion` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายแผล" เดาจากกลไกในโค้ด |
| ฟีนิกซ์ | `phoenix` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายมงกุฎ" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| หมาป่า | `wolf` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายมงกุฎ" เดาจากกลไกในโค้ด |
| ปลากัด | `betta` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายรับแทน" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| เสือ | `tiger` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายทุบเกราะ" เดาจากกลไกในโค้ด |
| นางฟ้าแมลงปอ | `dragonfly_fairy` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายแผล" เดาจากกลไกในโค้ด |
| ยีราฟ | `giraffe` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายทุบเกราะ" เดาจากกลไกในโค้ด |
| ไฮยีน่า | `hyena` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายแผล" เดาจากกลไกในโค้ด |
| กัปตันปลาหมึก | `octopus_captain` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายส่งไม้" เดาจากกลไกในโค้ด |
| หงส์ | `swan` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายส่งไม้" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| สาวลูกไม้ | `lace_lady` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายมงกุฎ" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| กระทิง | `bull` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายรับแทน" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| ด้วงคีม (ตัวเดี่ยว) | `stag_beetle` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายทุบเกราะ" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| ไข่มุก | `pearl` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายรับแทน" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| ซามูไรนกกระเรียน | `crane_samurai` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่รู้ว่าอยู่สายไหน; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| เทนงุอีกา | `crow_tengu` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายทุบเกราะ" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| นักปราชญ์นกฮูก | `owl_sage` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายทุบเกราะ + สายแผล" เดาจากกลไกในโค้ด |
| คิตสึเนะ | `kitsune` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | สาย "สายมงกุฎ" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| ซามูไรวัว | `ox_samurai` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | สาย "สายรับแทน" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| ค้างคาว | `bat` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | สาย "สายแผล" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| แมงกะพรุน | `jellyfish` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | สาย "สายรับแทน" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| แกะสว่าน | `drill_ram` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | สาย "สายทุบเกราะ" เดาจากกลไกในโค้ด |
| นกยูง | `peacock` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | สาย "สายส่งไม้" เดาจากกลไกในโค้ด |
| แรด | `rhino` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | สาย "สายทุบเกราะ" เดาจากกลไกในโค้ด |
| ตัวนิ่ม | `armadillo` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | สาย "สายรับแทน" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| แมงมุม | `spider` | basic.html, skill.html, ult.html, talent.html, hurt.html, death.html, buff.html, hero.js, KIT.md | 2026-12-19 · ผ่านเช็กรอบสุดท้าย | สาย "สายแผล" เดาจากกลไกในโค้ด |
| สิงโต | `lion` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT_FROM_EFFECT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | ไม่มีคิทต้นฉบับคำต่อคำ (มีแค่ KIT_FROM_EFFECT.md); สาย "สายมงกุฎ" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| เสือขาว | `white_tiger` | basic.html, skill.html, ult.html, talent.html, counter.html, hurt.html, death.html, buff.html, hero.js, KIT.md | 2026-12-19 · ผ่านเช็กรอบสุดท้าย | สาย "สายรับแทน" เดาจากกลไกในโค้ด; บางท่าไม่มีจังหวะโดนศัตรู (ฮีล / โล่ / บัฟ หรือคิดดาเมจทางอื่น) |
| ฉลาม | `shark` | basic.html, skill.html, ult.html, talent.html, hero.js, KIT.md | 2026-12-18 · ผ่านเช็กรอบสุดท้าย | สาย "สายแผล + สายส่งไม้" เดาจากกลไกในโค้ด |

## ยังไม่มีในแชทนี้

- **ชมพู ผีเสื้อ** (`pink`) — มีอยู่ในท่ารวมพลังของขบวนการเท่านั้น ยังไม่มีหน้าเอฟเฟกต์ของตัวเอง
- **สไนเปอร์หญิง** (`sniper_f`) — ไม่ได้ทำในแชทเอฟเฟกต์นี้
- **สไนเปอร์ชาย** (`sniper_m`) — ไม่ได้ทำในแชทเอฟเฟกต์นี้
- **นักดาบชาย** (`swordsman`) — ไม่ได้ทำในแชทเอฟเฟกต์นี้
- **ศัตรู / บอส** — แชทนี้ไม่ได้ทำเอฟเฟกต์ของศัตรู จึงยังไม่มี `effects/enemies/`

## หมายเหตุ

- **คิทที่หาย:** ต้นฉบับของ `squad_finisher`, `bear_bass`, `scorpion`, `phoenix`, `wolf`, `betta`, `tiger`, `dragonfly_fairy`, `giraffe`, `hyena`, `octopus_captain`, `swan`, `lace_lady`, `bull`, `stag_beetle`, `pearl`, `crow_tengu`, `owl_sage`, `lion` พิมพ์ไว้ในแชทเอฟเฟกต์โดยตรง ไม่ได้อยู่ในไฟล์ จึงคัดลอกคำต่อคำไม่ได้ ไฟล์ `KIT_FROM_EFFECT.md` ของตัวเหล่านี้เก็บชื่อท่าและจังหวะจากโค้ดไว้ให้แทน และมีป้ายเตือนว่าไม่ใช่ต้นฉบับ
- **สาย (line) ใน effects.json:** คิทไม่ได้เขียนชื่อสายไว้ ค่าใน `line` จึงเดาจากกลไกในคิทและโค้ด (แผล → สายแผล, สัญญาณ/โจมตีต่อเนื่อง → สายส่งไม้, เกราะ/เศษเกราะ → สายทุบเกราะ, มงกุฎ → สายมงกุฎ, ความแค้น/คุ้มกัน → สายรับแทน) ยกเว้นทีมขบวนการ ให้เช็กกับ DESIGN_TH.md ก่อนใช้
- **effects.json:** `duration_s` คือความยาวท่าทั้งหมด และ `hit_times_s` คือวินาทีที่ท่าโดนศัตรู (นับจากเริ่มท่า) วัดที่ความเร็วเวลา 1x ค่าตั้งต้นของแผงปรับแต่ง รวมช่วง hit-stop แล้ว ถ้าไม่มีการโดนศัตรู (ฮีล โล่ บัฟ) หรือท่าคิดดาเมจทางอื่น ค่าจะเป็น `[]` ฟิลด์ที่เพิ่มจากที่สั่ง: `name_en`, `kit`, `kit_original`, `version` และ slot `hurt` `death` `buff` `lamps`
- **กล้องสั่น:** หน้าเอฟเฟกต์มีกล้องสั่นตามที่สั่งตอนทำ แต่ CLAUDE.md บอกว่าในฉากต่อสู้ไม่มีจอสั่น ตอนเอาไปใช้ให้ตั้ง "Camera shake" เป็น 0 ในแผงปรับแต่ง (หรือ `P.shake=0`)
- **เอนจิน:** `owl_witch/hero.js` ใช้เอนจินรุ่นใหม่ที่เล่นท่าจากคลิปวิดีโอได้ (ส่วน 16 HERO SPRITE ANIMATION) ตัวอื่นใช้เอนจินรุ่นก่อน ส่วนอื่นเหมือนกัน
- ค่าที่ปรับในแผงจะจำไว้ในเบราว์เซอร์แยกตามฮีโร่ (localStorage) ปุ่ม "รีเซ็ตค่า" / "Reset values" คืนค่าตั้งต้น
