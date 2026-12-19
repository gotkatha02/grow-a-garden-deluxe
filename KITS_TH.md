# ชุดสกิลของฮีโร่ทุกตัว

อัปเดต 2026-12-19 · ไฟล์นี้คือชุดสกิลที่ใช้จริง

- **17 ตัวที่มีต้นฉบับ** ใช้ไฟล์ `effects/<id>/KIT.md` (ห้ามเขียนทับ) ปรับแค่จุดที่ไม่เข้ากับระบบรอบ ดูหัวข้อ "แปลงเข้าระบบรอบ"
- **19 ชุดที่ไม่มีต้นฉบับ** คิดใหม่จากสิ่งที่หน้าเอฟเฟกต์โชว์ (เป้า จำนวนฮิต ข้อความที่เด้ง ปุ่มทดสอบ) ใส่ตัวเลขแบบ HSR เจ้าของเลือกให้ทำแบบนี้เมื่อ 2026-12-19
- ดูเอฟเฟกต์ของแต่ละตัว: https://gotkatha02.github.io/grow-a-garden-deluxe/effects/

## กรอบกลาง

ตัวเลขทุกตัวเป็นค่าที่สกิลเลเวลสูงสุด ดาเมจคิดจาก ATK ของคนใช้ ฮีลและโล่คิดจาก HP สูงสุดของคนที่ได้รับ

| ท่า | ใช้อะไร | ดาเมจมาตรฐาน |
|---|---|---|
| ตีธรรมดา | ฟรี ได้พลังงาน +20 | 1 ตัว 100% |
| สกิล | พลังงานตัวเอง 30 | 1 ตัว 240% · เป้า 180% กับตัวข้างๆ 70% · ทุกตัว 100% |
| อัลติ | แต้มทีม 3 | 1 ตัว 450% · เป้า 320% กับตัวข้างๆ 160% · ทุกตัว 200% (ซัพพอร์ต 140%) |
| ตีตาม | ไม่ใช้ตา ไม่ใช้พลังงาน | 60–120% |

- ในต้นแบบ 100% ATK ประมาณ 12% ของเลือดลูกน้อง (ค่า .12 ในโค้ด)
- ถูกตีได้พลังงาน +10 · แต้มทีมที่ได้จากพรสวรรค์รวมกันไม่เกิน 1 แต้มต่อรอบ
- **ตัวหลัก** คือฮีโร่ 1 ตัวที่ผู้เล่นติดดาวไว้ก่อนเข้าด่าน ของที่ชุดสกิลบอกว่า "ไปที่ตัวหลัก" (เศษเกราะ ความแค้น สัญญาณ) ไปที่ตัวนี้ และมงกุฎเริ่มด่านบนตัวนี้

### กติกาของแต่ละสาย

- **แผล** ติดบนศัตรู อยู่ 3 รอบ ความสุก 1–3 สุก +1 ทุกจบรอบ และจากท่าที่เร่งสุก ทำดาเมจตอนเริ่มช่วงศัตรู 30 / 45 / 60% ATK ของคนติด ตามความสุก ฮีโร่แต่ละตัวมีแผลชนิดของตัวเอง ต่างชนิดติดซ้อนกันได้
- **เก็บเกี่ยว** ระเบิดแผลทิ้ง ทำดาเมจ 60% × ความสุก คิดจาก ATK ของคนเก็บเกี่ยว
- **สัญญาณ** ไอคอนโน้ตสายฟ้าที่ส่งให้เพื่อน คนที่ได้รับ "ตีตาม" ทันทีด้วยท่าตีตามของตัวเอง ถ้าไม่มีใช้ตีธรรมดา 80%
- **เกราะ** ลูกน้อง 60 · หัวหน้า 120 · บอส 300 · ตีธรรมดาลด 10 สกิลลด 20 อัลติลด 30 ตัวในสายทุบเกราะลดได้มากกว่านี้ตามที่เขียนในชุดสกิล
- **เกราะแตก** รับดาเมจ +30% จนจบรอบถัดไป แล้วเกราะฟื้นเต็ม · แตกแต่ละครั้งได้ **เศษเกราะ** 1 ชิ้น ไปที่ตัวหลัก
- **มงกุฎ** อยู่บนตัวหลัก (สกิลสิงโตย้ายได้) มีพลอย 0–5 เม็ด ครบ 5 คนสวม "ลงมือเพิ่ม" ทันที แล้วพลอยดับหมด
- **ความแค้น** เกจของแท็งก์ 0–100 ได้ +10 ทุกครั้งที่รับดาเมจแทนเพื่อน กันได้ หรือโล่ดูดดาเมจ แท็งก์ส่งให้ตัวหลักด้วยอัลติ · ตัวหลักที่ชุดสกิลบอกวิธีใช้ความแค้นไว้ (ซามูไรวัว เสือขาว) ใช้ตามนั้น ตัวอื่นได้ดาเมจ +0.5% ต่อแต้มในการโจมตีครั้งถัดไป (สูงสุด +50%) · ความแค้นที่ซัพพอร์ตส่งมาไปที่แท็งก์ ถ้ามีแท็งก์สองตัว ไปที่ตัวที่เกจน้อยกว่า
- **ไฟขบวนการ** ใช้สกิลหรืออัลติแล้วไฟของตัวนั้นติด (เหมือนต้นแบบ)

### กติกาเพิ่ม (เจ้าของยืนยัน 2026-12-19)

6 ข้อนี้มาจากระบบเสริม (BUILD_TH.md) เจ้าของตอบโอเคเมื่อ 2026-12-19

- **เศษเกราะ** ตัวหลักเก็บไว้ได้สูงสุด 6 ชิ้น ตัวที่ชุดสกิลใช้เศษเอง (แกะสว่าน ด้วงคีม) ใช้ทันทีที่ได้ ตัวอื่นใช้ผ่านเจม
- **ไฟพัก** ใช้ท่ารวมพลังหรือหุ่นยนต์แล้ว ไฟติดไม่ได้จนจบรอบถัดไป ท่ารวมพลังจึงมาได้เร็วสุดทุก 2 รอบ
- **แผลของคนนอกสาย** ฮีโร่ที่ไม่มีแผลของตัวเองฝังแผลผ่านเจมได้ เป็นแผลชนิดใหม่ชื่อตามฮีโร่นั้น
- **ใครมีเกจความแค้น** แท็งก์ทุกตัว (ตัวนิ่ม กระทิง เทนงุอีกา) ซามูไรวัว และเสือขาว
- **โล่ซ้อน** โล่หลายก้อนซ้อนกันได้ รวมไม่เกิน 60% ของ HP สูงสุด
- **พลังงานขั้นต่ำ** ส่วนลดพลังงานซ้อนกันได้ แต่สกิลใช้พลังงานอย่างน้อย 10

### สถานะกลาง

- **ช้า** ข้ามการลงมือครั้งถัดไป 1 ครั้ง ถ้าเป็นบอส ท่าใหญ่ที่ประกาศไว้เลื่อนออกไป 1 รอบแทน
- **ยั่ว** ศัตรูที่ประกาศว่าจะตีเพื่อน 1 ตัว เปลี่ยนเป้ามาที่คนยั่ว (ท่าใหญ่ของบอสไม่เปลี่ยน)
- **ชา** (Numb ของแมงกะพรุน) ซ้อนได้ 3 ชั้น ชั้นละ: ศัตรูตีเบาลง 8% อยู่ 2 รอบ
- **ลงมือเพิ่ม** ลงมืออีก 1 ครั้งทันที เกมหยุดให้เลือกท่า ใช้พลังงานหรือแต้มทีมตามปกติ

## แปลงเข้าระบบรอบ

ชุดสกิลต้นฉบับเขียนตามแถบลำดับตาของ HSR เกมเราลงมือตามลำดับที่สั่ง จึงแปลงตามนี้

| ในชุดสกิลต้นฉบับ | ในเกมเรา | ตัวที่เกี่ยว |
|---|---|---|
| ดึงตาเพื่อนให้ลงมือทันที (ACT NOW) | เพื่อนที่เลือก "ลงมือเพิ่ม" ทันที | เขียว สกิล |
| เลื่อนตาเพื่อนทุกตัวไปข้างหน้า 30% | ทั้งทีมพลังงาน +15 | เขียว อัลติ |
| เพื่อนได้ลงมือเพราะเขาดึงตา | นับทุกครั้งที่เพื่อน "ลงมือเพิ่ม" เพราะเขา | เขียว พรสวรรค์ |
| SPEED −30% | ติด "ช้า" | น้ำเงิน อัลติ |
| STAGGER +1 | ศัตรูที่เกราะแตกจากท่านี้ติด "ช้า" | แรด อัลติ |
| EXTRA TURN หรือได้ตาเพิ่ม | "ลงมือเพิ่ม" ทันที | คิตสึเนะ · ชุดใหม่: ฟีนิกซ์ หมาป่า สิงโต |
| ตอนเริ่มตาของตัวเอง | ตอนเริ่มรอบ ก่อนฮีโร่ตัวแรกลงมือ | คิตสึเนะ ตัวนิ่ม |
| ตอนศัตรูได้ตา | ตอนศัตรูตัวนั้นลงมือในช่วงศัตรู | แมงมุม |
| SP | แต้มทีม | ชุดใหม่: แมงป่อง สาวลูกไม้ สิงโต |
| ACTION +25% | พลังงาน +15 | ชุดใหม่: สิงโต |
| x2 TURNS | 2 รอบ | ชุดใหม่: กัปตันปลาหมึก |

## สายคอมโบของทุกตัว

จัดใหม่ตามเอฟเฟกต์ ทุกสายมีอย่างน้อย 3 ตัว

| สาย | ตัวละคร |
|---|---|
| สายแผล | แม่มดนกฮูก · ค้างคาว · แมงมุม · แมงป่อง · ไฮยีน่า · นางฟ้าแมลงปอ · ฉลาม (ผสมส่งไม้) · นักปราชญ์นกฮูก (ผสมทุบเกราะ) |
| สายส่งไม้ | นกยูง · กัปตันปลาหมึก · หงส์ · หมีเบส · ซามูไรนกกระเรียน · ฉลาม (ผสมแผล) |
| สายทุบเกราะ | แกะสว่าน · ด้วงคีมตัวเดี่ยว · แรด · ยีราฟ · เสือ · เทนงุอีกา · นักปราชญ์นกฮูก (ผสมแผล) |
| สายมงกุฎ | คิตสึเนะ · หมาป่า · สาวลูกไม้ · สิงโต · ฟีนิกซ์ |
| สายรับแทน | ซามูไรวัว · เสือขาว · ตัวนิ่ม · กระทิง · แมงกะพรุน · ไข่มุก · ปลากัด |
| สายขบวนการ | แดง · น้ำเงิน · เขียว · เหลือง · ชมพู |

## ชุดสกิลใหม่ 19 ชุด

ในวงเล็บหลังชื่อท่าคือค่าใช้: พลังงาน 30 สำหรับสกิล แต้มทีม 3 สำหรับอัลติ

### ท่ารวมพลัง / หุ่นยนต์ขบวนการ · สายขบวนการ

เอฟเฟกต์: [จุดไฟ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/squad_finisher/lamps.html) · [ท่ารวมพลัง](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/squad_finisher/finisher.html) · [หุ่นยนต์รวมร่าง](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/squad_finisher/mecha.html)

- **จุดไฟ** เกจขบวนการมีไฟ 5 ดวงตามสีของ 5 ตัว ไฟของตัวที่ไม่ได้ลงสนามจุดได้จาก RALLY ในอัลติของแดง
- **ท่ารวมพลัง** ไฟของ 4 ตัวในสนามติดครบ: กดได้ฟรีตอนวางแผน ไม่ใช้แต้มทีม ไม่ใช้ตาใคร · เป้า 500% ศัตรูตัวอื่น 300% คิดจาก ATK เฉลี่ยของ 4 ตัว แล้วไฟดับหมด
- **หุ่นยนต์รวมร่าง** ไฟครบทั้ง 5 ดวง: ใช้แทนท่ารวมพลัง ตัวที่ 5 ลงมารวมร่าง · เป้า 800% ศัตรูตัวอื่น 450% แล้วไฟดับหมด

### แมงป่อง · พิษ · สายแผล · ตัวหลักเก็บเกี่ยว

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/scorpion/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/scorpion/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/scorpion/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/scorpion/talent.html)

- **ตีธรรมดา Hook Chain Whip** เป้า 100%
- **สกิล Venom Tail Sting** (30) เป้า 210% (3 ฮิต) แผลทุกชนิดบนเป้าสุก +1 · หมอกพิษลามไปตัวข้างๆ ติดแผล "พิษหาง" ความสุก 1
- **อัลติ Scorpion King** (3) โซ่มัดศัตรูทุกตัว 140% แล้วเก็บเกี่ยวแผลทุกแผลบนศัตรูทุกตัวทีละแผล ปิดท้ายด้วยหางยักษ์ต่อยกลางแถว ศัตรูทุกตัวติดแผลพิษหางใหม่ ความสุก 1
- **พรสวรรค์ Venom Fang** โจมตีเป้าที่มีแผลสุก 3: เขี้ยวพิษ 3 อันตีตามทันที 3 × 40% และเก็บเกี่ยวแผลนั้น ถ้าเป้าตาย แต้มทีม +1

### ไฮยีน่า · พิษ · สายแผล · ซัพพอร์ตกระจายแผล

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/hyena/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/hyena/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/hyena/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/hyena/talent.html)

- **ตีธรรมดา Spray** พ่นสีเป็นกรวย เป้า 3 × 35% ตัวข้างๆ 30% เป้าติดแผล "Paint Bite" ความสุก 1
- **สกิล City Tag** (30) วิ่งพ่นข้ามทั้งแถว ศัตรูทุกตัว 90% (8 ฮิต) ทุกตัวติด Paint Bite
- **อัลติ Bomb the City** (3) ฝนสีถล่ม ศัตรูทุกตัว 120% ติด Paint Bite 2 ชั้น (ความสุก 2) แผลทุกแผลบนศัตรูทุกตัวอยู่นานขึ้น 2 รอบ (+2 TURNS)
- **พรสวรรค์ Scavenger** ศัตรูที่มีแผลตาย แผลทั้งหมดของมันกระโดดไปติดศัตรูที่เลือดน้อยที่สุด ความสุกเท่าเดิม

### นางฟ้าแมลงปอ · ลม · สายแผล · ฮีลเลอร์

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/dragonfly_fairy/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/dragonfly_fairy/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/dragonfly_fairy/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/dragonfly_fairy/talent.html)

- **ตีธรรมดา Pollen Pierce** เป้า 100%
- **สกิล Thread of Life** (30) ฮีลเพื่อน 1 ตัว 25% แล้วด้ายพุ่งไปเย็บแผล 1 แผลบนศัตรูที่แผลเยอะที่สุด (STITCHED: สุก +1 และศัตรูล้างแผลนั้นไม่ได้)
- **อัลติ Thousand-Needle Dance** (3) เข็มยิงศัตรูทุกตัว 120% (25 ฮิต) เย็บทุกแผลบนศัตรูทุกตัว ฮีลทั้งทีม 20%
- **พรสวรรค์ Stitched Wound · Harvest** แผลที่ถูกเย็บโดนเก็บเกี่ยวหรือศัตรูตาย พลังสีเขียวไหลไปฮีลเพื่อนที่เลือดน้อยที่สุด 8% ต่อความสุก

### หมีเบส · สายฟ้า · สายส่งไม้ · ตัวส่งสัญญาณ

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/bear_bass/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/bear_bass/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/bear_bass/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/bear_bass/talent.html)

- **ตีธรรมดา Axe Bass Slam** เป้า 100%
- **สกิล Stage-Opening Riff** (30) ปิ๊กสายฟ้าลงเป้า 160% ไฟฟ้าวิ่งต่อศัตรูตัวอื่นทุกตัว 70% · ส่งสัญญาณให้เพื่อน 1 ตัว (ตีตามทันที) เพื่อนคนนั้นแรงขึ้น 20% นาน 2 รอบ
- **อัลติ Roaring Bear Solo** (3) คลื่นเสียงกับวิญญาณหมีถล่มศัตรูทุกตัว 180% (38 ฮิต) เพื่อนทุกตัวได้สัญญาณ (ตีตามทีละตัวตามลำดับทีม) แล้วเข้า SONG TIME 2 รอบ: ตีตามทุกครั้งของทีมแรงขึ้น 20%
- **พรสวรรค์ Bassline / Drop** เกจ AMP 8 ช่อง เพื่อนตีตาม 1 ครั้งได้ 1 ช่อง ครบ 8 = DROP: เสาสายฟ้าลงเป้าล่าสุด 240% (3 ฮิต) ไม่ใช้ตา แล้วเกจหมด

### กัปตันปลาหมึก · น้ำ · สายส่งไม้ · ตัวหลักรับตีตาม

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/octopus_captain/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/octopus_captain/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/octopus_captain/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/octopus_captain/talent.html)

- **ตีธรรมดา Anchor Swing** เป้า 120%
- **สกิล Drop Anchor** (30) สมอตกใส่เป้า 260% (3 ฮิต) เป้าติด ANCHORED 2 รอบ: ทุกครั้งที่เพื่อนตีเป้านี้ หนวด 1 เส้นโผล่จากพื้นฟาดตาม 60%
- **อัลติ Kraken Awakens** (3) หนวดยักษ์ 8 เส้นฟาดศัตรูทุกตัว 160% (8 ฮิต) สมอยักษ์ตกใส่เป้าที่ ANCHORED อีก 300% หนวดเติมเต็ม 8 เส้น และ 2 รอบนี้ตีตามไม่ใช้หนวด (FREE FOLLOW-UP)
- **พรสวรรค์ Eight Tentacles + Signal** มีหนวด 8 เส้น ตีตามแต่ละครั้งใช้ 1 เส้น หนวดหมดแล้วตีตามไม่ได้ (NO TENTACLES) · ได้สัญญาณ: ตีตามด้วยสมอเต็มแรง 180% และได้หนวดคืน 2 เส้น

### หงส์ · ลม · สายส่งไม้ · ซับ DPS ส่งต่อ

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/swan/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/swan/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/swan/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/swan/talent.html)

- **ตีธรรมดา Lunge** แทง 2 ครั้ง 2 × 55%
- **สกิล Pas de Deux** (30) แทง 3 จังหวะ 3 × 65% แล้วเลือกเพื่อน 1 ตัวเป็น PARTNER 2 รอบ: partner โจมตีเมื่อไร เธอตีตามเป้าเดียวกัน 60%
- **อัลติ Swan Lake** (3) หมุนตัวแทงทิ้งเส้นแสงทั่วสนาม ศัตรูทุกตัว 140% (15 ฮิต) ปิดด้วยแทงทะลุเป้าหลักอีก 250%
- **พรสวรรค์ Fouetté → Signal** โจมตี 1 ครั้ง (รวมตีตาม) ได้ไอคอนขนนก 1 อัน ครบ 4 รวมเป็นสัญญาณส่งให้ตัวหลัก

### ด้วงคีม (ตัวเดี่ยว) · มืด · สายทุบเกราะ · ตัวหลัก

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/stag_beetle/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/stag_beetle/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/stag_beetle/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/stag_beetle/talent.html)

- **ตีธรรมดา Snip** เป้า 100% เกราะ −12
- **สกิล Twin Pincers** (30) หนีบแรงใส่เป้า 200% เกราะ −27 · ถ้าเกราะเป้าแตกอยู่แล้ว หนีบซ้ำอีกครั้ง 300% (+50%)
- **อัลติ Beetle's Verdict** (3) เกราะที่ใส่อยู่ทั้งหมดบินเข้ากรรไกร กรรไกรยักษ์หนีบเป้า 400% +10% ต่อชิ้น เกราะเป้าแตกทันที รอยตัดลามไปตัวข้างๆ 150% เกราะ −24
- **พรสวรรค์ Tailored Armor** ได้เศษเกราะ ตัดเป็นเกราะใส่ตัว (ARMOR +1) DEF +6% ต่อชิ้น เก็บได้ 5 ชิ้น อัลติใช้หมด · เกราะของศัตรูแตกจากมือเขาเอง หนีบตามทันที 80% (FOLLOW-UP)

### ยีราฟ · แสง · สายทุบเกราะ · ซับ DPS จักรเด้ง

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/giraffe/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/giraffe/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/giraffe/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/giraffe/talent.html)

- **ตีธรรมดา Twin Chakram** เป้า 60% แล้วเด้งไปอีก 1 ตัว 60% เกราะ −10 ทั้งสองตัว
- **สกิล Ring Dance** (30) จักร 2 วงเด้งรวม 6 ครั้ง ไปหาตัวที่เกราะน้อยก่อน ครั้งละ 45% เกราะ −12 แล้วสองวงไขว้กันที่เป้าหลัก 80%
- **อัลติ Savanna Dance** (3) จักรหมุนรอบสนาม ศัตรูทุกตัว 160% (27 ฮิต) เกราะ −30 ทุกตัว · 2 รอบหลังจากนี้จักรเด้งเพิ่มอีก 2 ครั้ง (+2 BOUNCE)
- **พรสวรรค์ Long-Necked Lookout** เกราะของศัตรูแตก จักรบินออกไปเอง เด้ง 2 ครั้ง ครั้งละ 45% เกราะ −10 ระหว่างทางเก็บเศษเกราะไปให้ตัวหลัก (ATK +15% นาน 2 รอบ) และเพื่อนทุกตัวได้โล่ 10% · ทำงานรอบละครั้ง

### เสือ · ดิน · สายทุบเกราะ · ซัพพอร์ตนักล่า

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/tiger/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/tiger/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/tiger/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/tiger/talent.html)

- **ตีธรรมดา Stone Spear Thrust** เป้า 100% เกราะ −15
- **สกิล Declare the Hunt** (30) ปาหอกใส่เป้า 140% เกราะ −8 ติด PREY 2 รอบ: เกราะของเหยื่อโดนลดเพิ่ม 50% จากทุกคน และเหยื่อรับดาเมจ +10%
- **อัลติ Sabertooth Roar** (3) เสือเขี้ยวดาบตะปบศัตรูทุกตัว 140% เกราะ −30 ทุกตัว · เหยื่อที่เลือดต่ำกว่า 30% แตกตายทันที (ใช้กับบอสไม่ได้) ได้เศษเกราะ 2 ชิ้น
- **พรสวรรค์ Share the Kill** เกราะของเหยื่อแตก เธอโยนเศษให้ตัวหลัก ATK +20% นาน 2 รอบ และตัวเธอได้โล่ 20% (DEF+)

### เทนงุอีกา · ลม · สายทุบเกราะ · แท็งก์

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/crow_tengu/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/crow_tengu/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/crow_tengu/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/crow_tengu/talent.html)

- **ตีธรรมดา Feather Slash** เป้า 100% เกราะ −15
- **สกิล Crow Wing Guard** (30) กางปีก ยั่วศัตรูทุกตัว 2 รอบ เพื่อนทุกตัวได้โดมแสงสีฟ้าเป็นโล่ 15%
- **อัลติ Tengu Storm** (3) พายุขนนกดำ ศัตรูทุกตัว 150% (21 ฮิต) เกราะ −60 ทุกตัว (เกราะลูกน้องแตกหมด)
- **พรสวรรค์ Mountain Guardian** ระหว่างยั่ว โดนตีแล้วสวนกลับ 80% เกราะ −24 (COUNTER) · เกราะแตกจากมือเขา ขนนกเติมโล่ให้เพื่อนเลือดน้อยที่สุด 15% และเศษเกราะกลายเป็นแสงโล่ให้เพื่อนทุกตัวคนละ 5% (เศษนี้ไม่ไปที่ตัวหลัก) · ด่านละครั้ง HP ต่ำกว่า 30% จากการโดนตีหนัก ปีกห่อตัว กันการโจมตีครั้งถัดไปได้หมด (NULLIFY)

### นักปราชญ์นกฮูก · มืด · สายทุบเกราะ + สายแผล · ซัพพอร์ต

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/owl_sage/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/owl_sage/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/owl_sage/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/owl_sage/talent.html)

- **ตีธรรมดา Pointer Star** เป้า 100% เกราะ −10
- **สกิล Weakness Analysis** (30) สแกนจุดอ่อน เป้า 120% เกราะ −25% ของเกราะเต็ม ติด TOME MARK: แผลบนเป้าสุก +1 (ถ้ายังไม่มีแผล ติดแผล Tome Mark ความสุก 1)
- **อัลติ Night Tome** (3) ดาวตกถล่มศัตรูทุกตัว 140% (21 ฮิต) เกราะ −30 ทุกตัว · ตัวที่เกราะแตกจากท่านี้ แผลทุกแผลสุกเต็ม 3 ทันที
- **พรสวรรค์ Two Fields** เกราะแตกบนศัตรูที่มีแผล แผลทุกแผลบนตัวนั้นสุก +1 (TWO FIELDS)

### หมาป่า · น้ำแข็ง · สายมงกุฎ · ตัวหลัก

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/wolf/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/wolf/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/wolf/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/wolf/talent.html)

- **ตีธรรมดา Snow Slash** เป้า 110%
- **สกิล Ice Fang** (30) กัดกากบาทใส่เป้า 240% (5 ฮิต) เศษน้ำแข็งกระเด็นใส่ตัวข้างๆ 80% · ถ้าสวมมงกุฎ แรงขึ้น 10% ต่อพลอยที่ติด
- **อัลติ Winter Hunt** (3) ใช้พลอยที่ติดทั้งหมด ดาบน้ำแข็งยักษ์กวาดศัตรูทุกตัว 220% +20% ต่อพลอยที่ใช้ แล้วจุดพลอยคืน 1 เม็ด
- **พรสวรรค์ Pack Leader · Alpha Turn** ได้ลงมือเพิ่มจากมงกุฎ: ก่อนลงมือหอนเรียกฝูงหมาป่าน้ำแข็งพุ่งผ่านศัตรูทุกตัว 120% (18 ฮิต) และเพื่อนทุกตัวพลังงาน +10

### สาวลูกไม้ · มืด · สายมงกุฎ · ซัพพอร์ตบัฟ

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/lace_lady/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/lace_lady/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/lace_lady/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/lace_lady/talent.html)

- **ตีธรรมดา Parasol Tip** เป้า 100%
- **สกิล Invest** (30) ดีดเหรียญเป็นการ์ดหุ้นทองให้คนสวมมงกุฎ ATK +30% และพลอย +1 · การ์ดอยู่ 2 รอบ ตอนเริ่มรอบถัดไปได้ดอกเบี้ย พลอย +1 (INTEREST)
- **อัลติ Family Parasol** (3) ร่มลูกไม้ยักษ์ครอบคนสวมมงกุฎ โล่ 30% รับดาเมจ −50% นาน 2 รอบ และพลอย +2
- **พรสวรรค์ Dividend** พลอยมงกุฎถูกใช้ เธอได้พลังงาน +20 และทีมได้แต้มทีม +1

### สิงโต · แสง · สายมงกุฎ · ซัพพอร์ตมอบมงกุฎ

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/lion/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/lion/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/lion/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/lion/talent.html)

- **ตีธรรมดา Lion Slash** เป้า 100%
- **สกิล Knighting** (30) แต่งตั้งเพื่อน 1 ตัว มงกุฎย้ายไปอยู่กับเพื่อนคนนั้นพร้อมพลอยที่ติด เพื่อนคนนั้น ATK +25% นาน 2 รอบ และพลอย +1
- **อัลติ Lion's Roar** (3) คำรามพร้อมวิญญาณสิงโต เพื่อนทุกตัว ATK +15% นาน 2 รอบ และพลังงาน +15 (ACTION +25%) พลอย +2
- **พรสวรรค์ King's Army** คนสวมมงกุฎได้ลงมือเพิ่ม เขาพุ่งไปฟันเป้าเดียวกันตาม 120% และทีมได้แต้มทีม +1

### ฟีนิกซ์ · ไฟ · สายมงกุฎ · ฮีลเลอร์

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/phoenix/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/phoenix/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/phoenix/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/phoenix/talent.html)

- **ตีธรรมดา Falling Star** เป้า 100%
- **สกิล Star Path** (30) เสาแสงดาวฮีลเพื่อน 1 ตัว 30% เพื่อนตัวอื่น 12%
- **อัลติ Phoenix Dawn** (3) นกไฟพุ่งผ่านทีม ฮีลทุกตัว 30% และพลอย +2 (ครบ 5 ได้ลงมือเพิ่มตามกติกามงกุฎ)
- **พรสวรรค์ Phoenix Constellation** ด่านละครั้ง คนสวมมงกุฎจะตาย ดาว 5 ดวงต่อเป็นกลุ่มดาวนกไฟ ฟื้นขึ้นมาด้วย HP 60% แล้วพลอยดับหมด

### กระทิง · ไฟ · สายรับแทน · แท็งก์

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/bull/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/bull/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/bull/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/bull/talent.html)

- **ตีธรรมดา Shoulder Charge** เป้า 100%
- **สกิล Line Block** (30) ทุบพื้นสร้างกำแพงไฟหน้าทีม 2 รอบ การโจมตีเดี่ยวที่เล็งเพื่อนเลี้ยวมาโดนเขาแทน (BLOCK) เขารับดาเมจนั้นลดลง 30% และได้ความแค้น +20 ต่อครั้ง
- **อัลติ Touchdown** (3) พุ่งชนทะลุศัตรูทุกตัว 180% แล้วรวมความแค้นทั้งหมดเป็นลูกบอล ส่งให้ตัวหลัก (TOUCHDOWN!)
- **พรสวรรค์ Seeing Red · Rampage** ความแค้นเต็ม 100: ตีธรรมดาครั้งถัดไปกลายเป็น RAMPAGE ชนทะลุศัตรูทุกตัว 150% แล้วความแค้นหมด

### ไข่มุก · น้ำ · สายรับแทน · ซัพพอร์ตโล่

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/pearl/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/pearl/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/pearl/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/pearl/talent.html)

- **ตีธรรมดา Pearl Bubble** เป้า 100%
- **สกิล Shell Wrap** (30) โล่มุกให้เพื่อนทุกตัว 18% อยู่ 2 รอบ
- **อัลติ Giant Clam Embrace** (3) หอยยักษ์ปิดครอบทีม โล่ทุกตัว 30% ล้างสถานะร้ายของทีม หอยค้างอยู่ กันการโจมตีครั้งถัดไปของศัตรูได้หมด 1 ครั้ง (ท่าใหญ่ของบอสลดเหลือครึ่งแทน) และมุกเต็ม 5
- **พรสวรรค์ Layer of Nacre** ศัตรูตีโดนเพื่อน 1 ครั้ง มุก +1 (สูงสุด 5) ถ้าโล่ของเธอดูดดาเมจไว้ แท็งก์ได้ความแค้น +10 (ABSORBED) · สกิลครั้งถัดไปโล่หนาขึ้น 4% ต่อมุก แล้วมุกหมด

### ปลากัด · น้ำ · สายรับแทน · ฮีลเลอร์

เอฟเฟกต์: [ตีธรรมดา](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/betta/basic.html) · [สกิล](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/betta/skill.html) · [อัลติ](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/betta/ult.html) · [พรสวรรค์](https://gotkatha02.github.io/grow-a-garden-deluxe/effects/betta/talent.html)

- **ตีธรรมดา Water Ribbon Whip** เป้า 100%
- **สกิล Water Dance** (30) ฮีลเพื่อน 1 ตัว 30% ส่วนที่เกินเลือดเต็มกลายเป็นโล่ (OVERFLOW สูงสุด 15%) และรังได้ฟอง +1
- **อัลติ Battle Fins** (3) คลื่นฮีลทั้งทีม 25% และ 2 รอบนี้แท็งก์ได้ความแค้นเป็นสองเท่า (Grudge x2)
- **พรสวรรค์ Bubble Nest** รังเก็บฟองได้ 5 ฟอง เริ่มด่านมี 2 ฟอง ตอนจบรอบ 1 ฟองลอยไปแตกที่เพื่อนเลือดน้อยที่สุด ฮีล 15%

## 17 ตัวที่มีต้นฉบับ

ชุดสกิลอยู่ในไฟล์ต้นฉบับ ตัวเลขที่ต้นฉบับบอกไว้ใช้ตามนั้น ส่วนที่ไม่ได้บอก ใช้กรอบกลางด้านบน

| ตัวละคร | สาย | บทบาท | ไฟล์ | ที่ต้องแปลง |
|---|---|---|---|---|
| แดง ด้วงกว่าง | ขบวนการ | ตัวหลัก | [KIT.md](effects/red/KIT.md) | — |
| น้ำเงิน ด้วงคีม | ขบวนการ | ซับ DPS ล็อกเป้า | [KIT.md](effects/blue/KIT.md) | อัลติ SPEED −30% เป็น "ช้า" |
| เขียว ตั๊กแตน | ขบวนการ | ซัพพอร์ตส่งตา | [KIT.md](effects/green/KIT.md) | สกิล อัลติ พรสวรรค์ (ดูตารางแปลง) |
| เหลือง หิ่งห้อย | ขบวนการ | ซัพพอร์ตโล่และพลังงาน | [KIT.md](effects/yellow/KIT.md) | — |
| แม่มดนกฮูก | แผล | ตัวเร่งแผล | [KIT.md](effects/owl_witch/KIT.md) | — |
| ค้างคาว | แผล | ตัวหลักดูดเลือด | [KIT.md](effects/bat/KIT.md) | — |
| แมงมุม | แผล | ซับ DPS สไนเปอร์ | [KIT.md](effects/spider/KIT.md) | ใยทำงานตอนศัตรูลงมือในช่วงศัตรู |
| ฉลาม | แผล + ส่งไม้ | ตัวหลัก | [KIT.md](effects/shark/KIT.md) | — |
| นกยูง | ส่งไม้ | ตัวหลักตีตาม | [KIT.md](effects/peacock/KIT.md) | — |
| ซามูไรนกกระเรียน | ส่งไม้ | ฮีลเลอร์ | [KIT.md](effects/crane_samurai/KIT.md) | — |
| แกะสว่าน | ทุบเกราะ | ตัวหลัก | [KIT.md](effects/drill_ram/KIT.md) | — |
| แรด | ทุบเกราะ | ซับ DPS เปิดเกราะ | [KIT.md](effects/rhino/KIT.md) | อัลติ STAGGER เป็น "ช้า" |
| คิตสึเนะ | มงกุฎ | ตัวหลัก | [KIT.md](effects/kitsune/KIT.md) | EXTRA TURN เป็น "ลงมือเพิ่ม" · ลูกไฟจิ้งจอกบินตอนเริ่มรอบ |
| ซามูไรวัว | รับแทน | ตัวหลักรับความแค้น | [KIT.md](effects/ox_samurai/KIT.md) | — |
| เสือขาว | รับแทน | ตัวหลักสวนกลับ | [KIT.md](effects/white_tiger/KIT.md) | — |
| ตัวนิ่ม | รับแทน | แท็งก์ | [KIT.md](effects/armadillo/KIT.md) | เกล็ดงอกคืนตอนเริ่มรอบ |
| แมงกะพรุน | รับแทน | ซัพพอร์ตสวนกลับ | [KIT.md](effects/jellyfish/KIT.md) | Numb ใช้สถานะ "ชา" |

ยังไม่มีชุดสกิลใน repo: ชมพู ผีเสื้อ · สไนเปอร์หญิง · สไนเปอร์ชาย · นักดาบชาย
